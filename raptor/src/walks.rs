//! Walking times between stations, and from origins to stations, in seconds,
//! on OpenStreetMap's streets (the `streets` crate).
//! Walks go through station entrances,
//! each with its own time between the street and the platforms
//! (from `data/station_access.csv`, written by `mta-od-data build station-access`).
//! That time is adjusted for the platform edge where each stop's trains stop
//! (`platform_edges.csv`).
//! Where a 3D model measures a platform,
//! it instead gets its own times in and out (`lidar::access`).
//!
//! The streets are searched once, for every feed's stations (`StreetWalks`),
//! and each feed then takes the walks for its own stops (`Walks`).
//! Changing trains within a station or complex is left to the timetable.
//! Only changes between stations or complexes use the streets,
//! going out through one entrance and in through another.
//! This code was moved from `subway-sheds`,
//! which also walks from origins and draws the walks.

use rayon::iter::{IndexedParallelIterator, IntoParallelRefIterator, ParallelIterator};
use rustc_hash::{FxHashMap as HashMap, FxHashSet as HashSet};
use streets::{Graph, Mm, Search, Split};

use crate::cars::{Cars, Path, Train};
use crate::gtfs::Secs;
use crate::lidar;
use crate::plans::Plans;
use crate::speeds::Speeds;
use crate::timetable::{StopIdx, Timetable};

/// Walking speed on the streets, in millimeters a second: 3 mph, the same as R5.
pub const WALKING_SPEED_MM_PER_S: Mm = 1341;

/// The longest street walk for changing between stations, as a time.
/// It includes the time through the entrances,
/// and is about the 1000 m that R5 walked between stops.
const TRANSFER_LIMIT: Secs = 15 * 60;

/// A station entrance, with its times from the street to the platforms and back out.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Entrance {
    pub lat: f64,
    pub lon: f64,
    pub in_secs: Secs,
    pub out_secs: Secs,
}

/// A station's entrances.
/// If `platform` (an OSM way) is set,
/// they apply only to the station's stops on that platform.
/// If `stop` is also set, they apply only to that GTFS stop,
/// and are timed for the platform edge where its trains stop.
#[derive(Clone, Debug, PartialEq)]
pub struct Station {
    pub id: String,
    pub stop: Option<String>,
    pub platform: Option<String>,
    pub complex: String,
    pub entrances: Vec<Entrance>,
}

/// Every walk from origins and stations, identified by their IDs,
/// regardless of which feed has them.
pub struct StreetWalks {
    /// Each station's ID, indexed by its index in this struct.
    stations: Vec<String>,
    /// Each entry's GTFS stop, if it applies to only one stop at one platform.
    stops: Vec<Option<String>>,
    /// Each entry's platform, if it applies to only one platform.
    platforms: Vec<Option<String>>,
    /// Each station's complex, by the station's index.
    complexes: Vec<String>,
    /// For each origin, the station platforms it can walk to, by station index.
    access: HashMap<String, Vec<(u32, Secs)>>,
    /// For each station's platforms,
    /// the other stations' platforms within `TRANSFER_LIMIT`.
    near: Vec<Vec<(u32, Secs)>>,
}

/// One feed's walks, keyed by its stops' indices.
#[derive(Debug, Default)]
pub struct Walks {
    /// For each origin, the stops it can walk to.
    pub access: HashMap<String, Vec<(StopIdx, Secs)>>,
    /// `(from, to, walk)` between stops in different complexes,
    /// only to the closest stop on each pattern.
    pub transfers: Vec<(StopIdx, StopIdx, Secs)>,
    /// Every `(from, to, walk)` between them, to every stop,
    /// not just the closest on each pattern.
    /// It's used to tell which station riders walk to,
    /// separately from which stop is quickest to board at.
    pub all_transfers: Vec<(StopIdx, StopIdx, Secs)>,
    /// The walks between complexes that have a free out-of-system transfer.
    /// These go to every stop,
    /// because the closest stop on a pattern may not be one with a free transfer.
    pub free_transfers: Vec<(StopIdx, StopIdx, Secs)>,
    /// Each stop's complex, used to decide which `transfers.txt` footpaths to keep.
    pub complexes: Vec<Option<String>>,
    /// Each stop's station, as an index into `StreetWalks`' stations.
    pub stations: Vec<Option<u32>>,
}

/// A station's entrances snapped to the streets.
/// Each has its times in to and out from the platforms, converted to distances.
struct Snapped {
    entrances: Vec<(Split, Mm, Mm)>,
}

impl Snapped {
    /// The vertices to start a search from.
    /// With `inside` true, the walk starts on the platforms and goes out.
    /// With `inside` false, it starts on the street.
    fn sources(&self, inside: bool) -> Vec<(u32, Mm)> {
        self.entrances
            .iter()
            .flat_map(|&(ref split, _, out)| {
                let cost = if inside { out } else { 0 };
                split.ends().map(move |(v, d)| (v, d.saturating_add(cost)))
            })
            .collect()
    }

    /// The distance at which the latest search reached this station's platforms,
    /// coming in through its entrances.
    fn reached(&self, search: &Search) -> Option<Mm> {
        self.entrances
            .iter()
            .filter_map(|(split, into, _)| Some(search.to(split)?.saturating_add(*into)))
            .min()
    }
}

impl StreetWalks {
    /// Computes the walks from `origins`,
    /// which are station IDs, starting on the street at their entrances,
    /// and the walks between `stations`' platforms.
    /// Walking is at `speed` millimeters a second,
    /// and times are rounded down to whole seconds.
    /// Walks from origins are at most `max_secs` long.
    pub fn compute(
        graph: &Graph,
        stations: &[Station],
        origins: &[String],
        speed: Mm,
        max_secs: Secs,
    ) -> Self {
        let secs = |d: Mm| (d / speed) as Secs;
        let mm = |s: Secs| speed.saturating_mul(s as Mm);
        let snapped: Vec<Snapped> = stations
            .iter()
            .map(|station| Snapped {
                entrances: station
                    .entrances
                    .iter()
                    .filter_map(|e| {
                        Some((graph.snap(e.lat, e.lon)?, mm(e.in_secs), mm(e.out_secs)))
                    })
                    .collect(),
            })
            .collect();
        let to_stations = |search: &Search, skip: Option<usize>, limit: Mm| -> Vec<(u32, Secs)> {
            snapped
                .iter()
                .enumerate()
                .filter(|&(t, _)| Some(t) != skip)
                .filter_map(|(t, station)| {
                    let reached = station.reached(search).filter(|&r| r <= limit)?;
                    Some((t as u32, secs(reached)))
                })
                .collect()
        };

        let near = snapped
            .par_iter()
            .enumerate()
            .map_init(
                || Search::new(graph),
                |search, (s, station)| {
                    search.run_from_vertices(&station.sources(true), mm(TRANSFER_LIMIT));
                    to_stations(search, Some(s), mm(TRANSFER_LIMIT))
                },
            )
            .collect();

        // An origin starts at its whole station's entrances, not one platform's.
        let index: HashMap<&str, usize> = stations
            .iter()
            .enumerate()
            .filter(|(_, s)| s.platform.is_none())
            .map(|(i, s)| (s.id.as_str(), i))
            .collect();
        let walk_limit = mm(max_secs);
        let from_origins: Vec<_> = origins
            .par_iter()
            .map_init(
                || Search::new(graph),
                |search, origin| {
                    let Some(&o) = index.get(origin.as_str()) else {
                        return (origin.clone(), Vec::new());
                    };
                    search.run_from_vertices(&snapped[o].sources(false), walk_limit);
                    (origin.clone(), to_stations(search, None, walk_limit))
                },
            )
            .collect();
        Self {
            stations: stations.iter().map(|s| s.id.clone()).collect(),
            stops: stations.iter().map(|s| s.stop.clone()).collect(),
            platforms: stations.iter().map(|s| s.platform.clone()).collect(),
            complexes: stations.iter().map(|s| s.complex.clone()).collect(),
            access: from_origins.into_iter().collect(),
            near,
        }
    }
}

impl StreetWalks {
    /// Each station's ID, by its index.
    pub fn stations(&self) -> &[String] {
        &self.stations
    }

    /// The complex of station `id`, if it's one of these stations.
    pub fn complex(&self, id: &str) -> Option<&str> {
        let i = self.stations.iter().position(|s| s == id)?;
        Some(&self.complexes[i])
    }
}

#[derive(Clone, serde::Deserialize)]
struct AccessRow {
    station: String,
    complex: String,
    lat: f64,
    lon: f64,
    /// Time from the street to where the stairs reach the platform,
    /// or, for a long walk inside the station, to the platform's middle.
    secs: Secs,
    /// How far from the platform's middle the stairs reach it, in feet.
    /// If this is more than half the platform's length,
    /// they're past its end and connect to it by a corridor.
    platform_ft: f64,
    /// The platform's length in feet: the station's longest edge.
    /// It's blank for a long walk inside the station, which is entirely in `secs`.
    length_ft: Option<f64>,
}

/// A row of `platform_edges.csv`, which is beside `station_access.csv`.
/// It gives the length of the edge of `platform` (an OSM way)
/// where the trains of the GTFS stop `stop` (such as `127N`) stop.
#[derive(serde::Deserialize)]
struct EdgeRow {
    stop: String,
    platform: String,
    length_ft: f64,
}

/// The file with each stop's platform edge,
/// beside `station_access.csv` and `stations.csv`.
pub const PLATFORM_EDGES: &str = "platform_edges.csv";

pub const METRES_PER_FOOT: f64 = 0.3048;

impl AccessRow {
    /// This estimate's times at `speeds`.
    /// Going in, the rider boards where the stairs reach the platform.
    /// Going out, the time is the average from riders' positions along the train (`cars`)
    /// to that point.
    /// Both include any corridor past the platform's end.
    fn entrance(&self, speeds: &Speeds, cars: &Cars) -> Entrance {
        let (in_secs, out_secs) = match self.length_ft {
            None => (self.secs, self.secs),
            Some(length_ft) => {
                let length = length_ft * METRES_PER_FOOT;
                let from_middle = self.platform_ft * METRES_PER_FOOT;
                let half = length / 2.0;
                let to_end = f64::from(self.secs) + speeds.walk_secs((from_middle - half).max(0.0));
                let stairs = Path {
                    along: half + from_middle.min(half),
                    secs: to_end,
                };
                let out = cars.expected_secs(length, &[Train::WHOLE_PLATFORM], &[stairs], speeds);
                (to_end.round() as Secs, out.round() as Secs)
            }
        };
        Entrance {
            lat: self.lat,
            lon: self.lon,
            in_secs,
            out_secs,
        }
    }
}

/// Loads station entrances from `station_access.csv`
/// (written by `mta-od-data build station-access`),
/// timed at `speeds` with riders spread along the train as `cars` describes.
/// The result has, in order:
///
/// 1. Each station's entrances, in the order the file first lists the stations,
///    timed by `AccessRow::entrance`.
/// 2. A separate entry for each stop that `platform_edges.csv`, beside that file,
///    lists at a platform edge whose length differs from the station's,
///    timed for that edge.
/// 3. An entry for each modeled platform (`lidar::access`, in `dir`),
///    in its station's complex.
///    It's used instead of the entries for the stops on that platform.
pub fn load_stations(
    path: &std::path::Path,
    dir: &std::path::Path,
    plans: &Plans,
    speeds: &Speeds,
    cars: &Cars,
) -> anyhow::Result<Vec<Station>> {
    use anyhow::Context;
    let mut reader =
        csv::Reader::from_path(path).with_context(|| format!("opening {}", path.display()))?;
    let mut rows: Vec<(String, Vec<AccessRow>)> = Vec::new();
    let mut index: HashMap<String, usize> = HashMap::default();
    for row in reader.deserialize() {
        let row: AccessRow = row?;
        let i = *index.entry(row.station.clone()).or_insert_with(|| {
            rows.push((row.station.clone(), Vec::new()));
            rows.len() - 1
        });
        rows[i].1.push(row);
    }
    let station = |id: &str, stop: Option<String>, platform: Option<String>, length_ft| {
        let rows = &rows[index[id]].1;
        Station {
            id: id.to_owned(),
            stop,
            platform,
            complex: rows[0].complex.clone(),
            entrances: rows
                .iter()
                .map(|r| match (r.length_ft, length_ft) {
                    (Some(_), Some(ft)) => AccessRow {
                        length_ft: Some(ft),
                        ..r.clone()
                    },
                    _ => r.clone(),
                })
                .map(|r| r.entrance(speeds, cars))
                .collect(),
        }
    };
    let mut stations: Vec<Station> = rows
        .iter()
        .map(|(id, _)| station(id, None, None, None))
        .collect();
    let modeled: Vec<lidar::PlatformAccess> = lidar::access(dir, plans, speeds, cars)?;
    let is_modeled: HashSet<(&str, &str)> = modeled
        .iter()
        .map(|m| (m.station.as_str(), m.platform.as_str()))
        .collect();
    let edges = path.with_file_name(PLATFORM_EDGES);
    let mut reader =
        csv::Reader::from_path(&edges).with_context(|| format!("opening {}", edges.display()))?;
    for row in reader.deserialize() {
        let row: EdgeRow = row?;
        // A GTFS stop's station ID is its stop ID without the direction letter.
        let id = row.stop[..row.stop.len() - 1].to_owned();
        let id = id.as_str();
        let Some(&i) = index.get(id) else { continue };
        let longest = rows[i].1.iter().find_map(|r| r.length_ft);
        // Stops on a modeled platform use the model's times,
        // not an estimate for their edge.
        if longest.is_none_or(|ft| ft == row.length_ft)
            || is_modeled.contains(&(id, row.platform.as_str()))
        {
            continue;
        }
        stations.push(station(
            id,
            Some(row.stop),
            Some(row.platform),
            Some(row.length_ft),
        ));
    }
    for p in modeled {
        let complex = index
            .get(&p.station)
            .map(|&i| rows[i].1[0].complex.clone())
            .with_context(|| format!("{} has no entrances in {}", p.station, path.display()))?;
        stations.push(Station {
            id: p.station,
            stop: None,
            platform: Some(p.platform),
            complex,
            entrances: p.entrances,
        });
    }
    Ok(stations)
}

/// Keeps only the closest of the `reached` stops on each pattern in `tts`,
/// as R5 does (`TransferFinder.retainClosestStopsOnPatterns`),
/// taking the first stop in a tie.
/// Walking on to another stop of a pattern is never quicker than riding to it.
fn closest_on_patterns(tts: &[&Timetable], reached: &[(StopIdx, Secs)]) -> Vec<(StopIdx, Secs)> {
    let at: HashMap<StopIdx, Secs> = reached.iter().copied().collect();
    let mut kept: Vec<(StopIdx, Secs)> = tts
        .iter()
        .flat_map(|tt| &tt.patterns)
        .filter_map(|p| {
            p.stops
                .iter()
                .filter_map(|s| at.get(s).map(|&d| (d, *s)))
                .min()
                .map(|(d, s)| (s, d))
        })
        .collect();
    kept.sort_unstable();
    kept.dedup();
    kept
}

impl Walks {
    /// Takes the walks in `all` for the stops in `tts`,
    /// which are timetables of one feed on different dates
    /// and number their stops the same way.
    /// Each stop walks as its station does.
    /// Changes between stations in different complexes
    /// go only to the closest stop on each pattern,
    /// except that `free_transfers` goes to every stop.
    /// `free` lists the complexes with free transfers, each as a pair of station IDs.
    pub fn for_feed(all: &StreetWalks, tts: &[&Timetable], free: &[(String, String)]) -> Self {
        let free: HashSet<(&str, &str)> = free
            .iter()
            .filter_map(|(a, b)| Some((all.complex(a)?, all.complex(b)?)))
            .flat_map(|(a, b)| [(a, b), (b, a)])
            .collect();
        let tt = tts[0];
        let index: HashMap<(&str, Option<&str>, Option<&str>), u32> = all
            .stations
            .iter()
            .zip(&all.stops)
            .zip(&all.platforms)
            .enumerate()
            .map(|(i, ((s, stop), p))| ((s.as_str(), stop.as_deref(), p.as_deref()), i as u32))
            .collect();
        // Each stop's entry in `all`, if there is one. Only one is chosen, in this order:
        // its platform's own measured entrances,
        // or else the stop's own, timed for its platform edge,
        // or else its station's.
        let station: Vec<Option<u32>> = tt
            .stops
            .iter()
            .map(|s| {
                let station = s.station.as_str();
                let platform = s.platform.as_deref();
                platform
                    .and_then(|p| {
                        index
                            .get(&(station, None, Some(p)))
                            .or_else(|| index.get(&(station, Some(s.id.as_str()), Some(p))))
                    })
                    .or_else(|| index.get(&(station, None, None)))
                    .copied()
            })
            .collect();
        // The stops of each station in `all`.
        let mut stops: Vec<Vec<StopIdx>> = vec![Vec::new(); all.stations.len()];
        for (i, s) in station.iter().enumerate() {
            if let Some(s) = s {
                stops[*s as usize].push(i as StopIdx);
            }
        }
        let mut walks = Self {
            stations: station.clone(),
            complexes: station
                .iter()
                .map(|s| s.map(|s| all.complexes[s as usize].clone()))
                .collect(),
            ..Self::default()
        };
        for (i, &s) in station.iter().enumerate() {
            let Some(s) = s else { continue };
            let complex = &all.complexes[s as usize];
            let near: Vec<(StopIdx, Secs)> = all.near[s as usize]
                .iter()
                .filter(|&&(t, _)| &all.complexes[t as usize] != complex)
                .flat_map(|&(t, walk)| stops[t as usize].iter().map(move |&b| (b, walk)))
                .collect();
            walks
                .all_transfers
                .extend(near.iter().map(|&(to, walk)| (i as StopIdx, to, walk)));
            for (to, walk) in closest_on_patterns(tts, &near) {
                walks.transfers.push((i as StopIdx, to, walk));
            }
            for &(t, walk) in &all.near[s as usize] {
                if free.contains(&(complex.as_str(), all.complexes[t as usize].as_str())) {
                    for &b in &stops[t as usize] {
                        walks.free_transfers.push((i as StopIdx, b, walk));
                    }
                }
            }
        }
        for (origin, access) in &all.access {
            let access = access
                .iter()
                .flat_map(|&(t, walk)| stops[t as usize].iter().map(move |&b| (b, walk)))
                .collect();
            walks.access.insert(origin.clone(), access);
        }
        walks
    }
}

impl Timetable {
    /// Adds each of `transfers`, `(from, to, walk)`, as a footpath
    /// used only for changing trains (`changes_only`).
    /// Stops that already have a footpath between them are skipped,
    /// such as for the free out-of-system transfers in `transfers.txt`,
    /// or a passage inside the system.
    /// Returns the footpaths it added.
    pub fn use_street_transfers(
        &mut self,
        transfers: &[(StopIdx, StopIdx, Secs)],
    ) -> Vec<(StopIdx, StopIdx, Secs)> {
        let mut added = Vec::new();
        for &(from, to, walk) in transfers {
            let paths = &mut self.footpaths[from as usize];
            if from == to || paths.iter().any(|&(s, _)| s == to) {
                continue;
            }
            paths.push((to, walk));
            self.changes_only.insert((from, to));
            added.push((from, to, walk));
        }
        added
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn estimates_board_where_the_stairs_land_and_leave_from_along_the_train() {
        let speeds = Speeds::default();
        let cars = Cars {
            plan_share: 0.0,
            plan_sigma_m: 18.0,
        };
        let row = |platform_ft: f64, length_ft: Option<f64>| AccessRow {
            station: "A01".to_owned(),
            complex: "1".to_owned(),
            lat: 40.7,
            lon: -74.0,
            secs: 40,
            platform_ft,
            length_ft,
        };
        let times = |r: AccessRow| {
            let e = r.entrance(&speeds, &cars);
            (e.in_secs, e.out_secs)
        };
        // Stairs at the middle of a 100 m platform. In: the rider boards right there.
        // Out: 25 m on average from along the train, which is 19s at 3 mph.
        let length = Some(100.0 / METRES_PER_FOOT);
        assert_eq!(times(row(0.0, length)), (40, 59));
        // Stairs at its end: 50 m on average, 37s.
        assert_eq!(times(row(50.0 / METRES_PER_FOOT, length)), (40, 77));
        // Stairs 20 m past its end: a 15s corridor, in both directions.
        assert_eq!(times(row(70.0 / METRES_PER_FOOT, length)), (55, 92));
        // A long walk inside the station, entirely included in `secs`.
        assert_eq!(times(row(0.0, None)), (40, 40));
    }

    #[test]
    fn stops_walk_as_their_platform_model_their_edge_or_their_station() {
        // A's two directions are at an island, `wI`, and B's stop is at a modeled platform, `wM`.
        let stops = "stop_id,stop_name,location_type,parent_station\n\
            A,Alpha,1,\nAN,Alpha,,A\nAS,Alpha,,A\nB,Beta,1,\nBN,Beta,,B\nBS,Beta,,B\n";
        let files = std::collections::HashMap::from([
            ("stops.txt", stops),
            ("trips.txt", "route_id,trip_id,service_id\n1,t,Weekday\n"),
            (
                "stop_times.txt",
                "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
                 t,AN,08:00:00,08:00:00,1\nt,BN,08:10:00,08:10:00,2\n",
            ),
            (
                "calendar.txt",
                "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,\
                 start_date,end_date\nWeekday,1,1,1,1,1,0,0,20250811,20251101\n",
            ),
        ]);
        let feed = crate::gtfs::Feed::load(&mut { files }).unwrap();
        let mut tt = Timetable::build(&feed, jiff::civil::date(2025, 9, 3)).unwrap();
        let idx = |id: &str| tt.stops.iter().position(|s| s.id == id).unwrap();
        let (an, a_s, bn, bs) = (idx("AN"), idx("AS"), idx("BN"), idx("BS"));
        for i in [an, a_s] {
            tt.stops[i].platform = Some("wI".into());
        }
        tt.stops[bn].platform = Some("wM".into());
        let some = |s: &str| Some(s.to_owned());
        let all = StreetWalks {
            stations: ["A", "A", "B", "B"].map(str::to_owned).to_vec(),
            // AS is at the island's shorter edge.
            // AN is at its longer edge, which the station's entry uses.
            stops: vec![None, some("AS"), None, None],
            platforms: vec![None, some("wI"), None, some("wM")],
            complexes: ["1", "1", "2", "2"].map(str::to_owned).to_vec(),
            access: HashMap::default(),
            near: vec![Vec::new(); 4],
        };
        let walks = Walks::for_feed(&all, &[&tt], &[]);
        assert_eq!(walks.stations[an], Some(0));
        assert_eq!(walks.stations[a_s], Some(1));
        assert_eq!(walks.stations[bn], Some(3));
        // Its platform is unknown, so it uses its station's entry.
        assert_eq!(walks.stations[bs], Some(2));
    }
}

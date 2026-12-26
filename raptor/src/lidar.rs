//! Walks between platforms measured from LiDAR station maps (`raptor/lidar_walks.csv`).
//! `mta-od-data lidar-walks` makes the file from Sabrina Mielke's maps,
//! and from the 3D models that some of the maps were drawn from,
//! such as the one of 14 St-Union Sq.
//! These walks take precedence over every other walk inside the fare gates,
//! whether from OSM, `transfers.txt`, or pathways,
//! because the maps are drawn from 3D scans of the stations themselves.
//! Passage walks are also built from them.
//! A pair of platforms that the maps don't cover keeps the walk it already had.
//! OSM's indoor ways give walks in the same form (`raptor/osm_walks.csv`).
//! Those take precedence over OSM transfers,
//! but pathways and the LiDAR maps take precedence over them.
//!
//! The file holds only geometry, in metres:
//! the horizontal straight-line distance between the connectors used
//! (or the walking distance along the floors, where corridors bend
//! or were measured from a model),
//! and the distance up and down stairs and escalators, along their slopes.
//! Each flight is measured from the model,
//! or from the map where its drawing shows the whole flight.
//! The walks are timed here using `Speeds`.
//! A pair of platforms may have several rows, one for each way off the first platform.
//! Each row says where along the platform that way leaves:
//! `along_m` metres along a platform `platform_m` metres long.
//! A transfer's time is the average over riders' positions along the train (`Cars`).
//!
//! The models also give walks between stations' street entrances and their platforms
//! (`raptor/lidar_access.csv`, written by `mta-od-data lidar-access`), in the same form.
//! They're used for walks on the streets between stations (`walks.rs`),
//! in place of the estimated times for those entrances.

use std::collections::HashMap;

use anyhow::{Context, Result};
use serde::Deserialize;

use crate::cars::{Cars, Path, Train};
use crate::gtfs::Secs;
use crate::pathways::{ELEVATOR_SECS, GATE_SECS};
use crate::plans::Plans;
use crate::speeds::{Speeds, m_per_s};
use crate::timetable::{StopIdx, Timetable};
use crate::walks::Entrance;

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
pub struct LidarWalk {
    /// The horizontal straight-line distance between the two connectors used.
    pub metres: f64,
    pub stairs_up_m: f64,
    pub stairs_down_m: f64,
    pub escalator_up_m: f64,
    pub escalator_down_m: f64,
    /// How many elevators it takes. Only `drawn_walks.csv` has this column.
    #[serde(default)]
    pub elevators: u32,
    /// Where the walk leaves the first platform, measured from one end, if known,
    #[serde(default)]
    pub along_m: Option<f64>,
    /// and the first platform's length.
    #[serde(default)]
    pub platform_m: Option<f64>,
}

#[derive(Deserialize)]
struct Row {
    from_platform: String,
    to_platform: String,
    #[serde(flatten)]
    walk: LidarWalk,
}

/// Walks from one OSM platform to another, keyed by their way IDs,
/// with one walk for each way off the first platform.
pub type LidarWalks = HashMap<(String, String), Vec<LidarWalk>>;

/// Loads the walks in `lidar_walks.csv` from `dir`,
/// the directory that holds the config (`raptor/`).
/// The file is read on each run instead of being compiled in,
/// so a stale build can't keep old walks.
pub fn load(dir: &std::path::Path) -> Result<LidarWalks> {
    parse(&read(dir, "lidar_walks.csv")?, "lidar_walks.csv")
}

fn read(dir: &std::path::Path, name: &str) -> Result<String> {
    let path = dir.join(name);
    std::fs::read_to_string(&path).with_context(|| format!("reading {}", path.display()))
}

/// Loads the walks in `osm_walks.csv`, also in `dir`, in the same form.
/// `mta-od-data osm-walks` makes them along OSM's indoor ways,
/// wherever OSM connects two platforms.
/// Wherever OSM maps a walk at all, it's assumed to be right.
pub fn load_osm(dir: &std::path::Path) -> Result<LidarWalks> {
    parse(&read(dir, "osm_walks.csv")?, "osm_walks.csv")
}

/// Loads the walks in `drawn_walks.csv`, also in `dir`, in the same form.
/// They were read by hand from Candy Chan's station drawings (`mta-od-data drawn-walks`).
/// They take precedence over OSM's walks,
/// but pathways and LiDAR walks, which are surveyed, take precedence over them.
pub fn load_drawn(dir: &std::path::Path) -> Result<LidarWalks> {
    parse(&read(dir, "drawn_walks.csv")?, "drawn_walks.csv")
}

fn parse(text: &str, name: &str) -> Result<LidarWalks> {
    let mut walks = LidarWalks::new();
    let mut reader = csv::Reader::from_reader(text.as_bytes());
    for row in reader.deserialize() {
        let row: Row = row.with_context(|| format!("parsing {name}"))?;
        walks
            .entry((row.from_platform, row.to_platform))
            .or_default()
            .push(row.walk);
    }
    Ok(walks)
}

impl LidarWalk {
    /// The walk's time from where it leaves the platform, at `speeds`.
    pub fn secs(&self, speeds: &Speeds) -> f64 {
        let at = |metres: f64, mph: f64| metres / m_per_s(mph);
        at(self.metres, speeds.walk_mph)
            + at(self.stairs_up_m, speeds.stairs_up_mph)
            + at(self.stairs_down_m, speeds.stairs_down_mph)
            + at(self.escalator_up_m, speeds.escalator_up_mph)
            + at(self.escalator_down_m, speeds.escalator_down_mph)
            + f64::from(self.elevators) * f64::from(ELEVATOR_SECS)
    }
}

/// The time to change trains using any of `paths` off one platform.
/// If it's known where each path leaves the platform,
/// this is the average over riders' positions along `trains`.
/// Otherwise it's the time of the quickest path, from where it leaves the platform.
pub fn transfer_secs(paths: &[LidarWalk], trains: &[Train], speeds: &Speeds, cars: &Cars) -> Secs {
    let timed: Vec<(&LidarWalk, f64)> = paths.iter().map(|w| (w, w.secs(speeds))).collect();
    expected_secs(&timed, trains, speeds, cars).round() as Secs
}

/// Like `transfer_secs`, but each of `paths` has already been timed.
fn expected_secs(
    paths: &[(&LidarWalk, f64)],
    trains: &[Train],
    speeds: &Speeds,
    cars: &Cars,
) -> f64 {
    let placed: Option<Vec<Path>> = paths
        .iter()
        .map(|&(w, secs)| {
            Some(Path {
                along: w.along_m?,
                secs,
            })
        })
        .collect();
    match (placed, paths.first().and_then(|(w, _)| w.platform_m)) {
        (Some(placed), Some(platform_m)) => cars.expected_secs(platform_m, trains, &placed, speeds),
        _ => paths
            .iter()
            .map(|&(_, secs)| secs)
            .fold(f64::INFINITY, f64::min),
    }
}

/// Which way an entrance's walk goes: in from the street to the station, or out.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "lowercase")]
pub enum Way {
    In,
    Out,
}

#[derive(Deserialize)]
struct AccessRow {
    station: String,
    platform: String,
    lat: f64,
    lon: f64,
    way: Way,
    metres: f64,
    stairs_up_m: f64,
    stairs_down_m: f64,
    escalator_up_m: f64,
    escalator_down_m: f64,
    gates: Secs,
    // Don't flatten a `LidarWalk` here: that would read an empty `along_m` as a string.
    along_m: Option<f64>,
    platform_m: Option<f64>,
}

impl AccessRow {
    fn walk(&self) -> LidarWalk {
        LidarWalk {
            metres: self.metres,
            stairs_up_m: self.stairs_up_m,
            stairs_down_m: self.stairs_down_m,
            escalator_up_m: self.escalator_up_m,
            escalator_down_m: self.escalator_down_m,
            elevators: 0,
            along_m: self.along_m,
            platform_m: self.platform_m,
        }
    }
}

/// A platform's street entrances, with walks measured from a 3D model.
#[derive(Debug, PartialEq)]
pub struct PlatformAccess {
    /// The platform's GTFS station,
    pub station: String,
    /// its OSM way,
    pub platform: String,
    /// and its entrances.
    pub entrances: Vec<Entrance>,
}

/// Loads the walks in `lidar_access.csv` from `dir` (`raptor/`),
/// grouped by platform.
/// They run between modeled stations' street entrances and their platforms
/// (`mta-od-data lidar-access`).
/// They're timed at `speeds`, plus `GATE_SECS` for each fare gate passed.
/// The time in is the quickest walk to anywhere on the platform,
/// since riders can board where they arrive.
/// The time out is the average over riders' positions along the train (`cars`),
/// where `plans` show it stopped, as for a transfer off a platform.
pub fn access(
    dir: &std::path::Path,
    plans: &Plans,
    speeds: &Speeds,
    cars: &Cars,
) -> Result<Vec<PlatformAccess>> {
    parse_access(&read(dir, "lidar_access.csv")?, plans, speeds, cars)
}

fn parse_access(
    text: &str,
    plans: &Plans,
    speeds: &Speeds,
    cars: &Cars,
) -> Result<Vec<PlatformAccess>> {
    let mut reader = csv::Reader::from_reader(text.as_bytes());
    let rows: Vec<AccessRow> = reader
        .deserialize()
        .collect::<Result<_, _>>()
        .context("parsing lidar_access.csv")?;
    // Keep the file's order: platform by platform, then entrance by entrance.
    let mut out: Vec<PlatformAccess> = Vec::new();
    for (i, row) in rows.iter().enumerate() {
        let same = |r: &AccessRow| {
            (r.station.as_str(), r.platform.as_str(), r.lat, r.lon)
                == (
                    row.station.as_str(),
                    row.platform.as_str(),
                    row.lat,
                    row.lon,
                )
        };
        if rows[..i].iter().any(same) {
            continue;
        }
        let secs = |way: Way| -> Secs {
            let walks: Vec<(LidarWalk, Secs)> = rows
                .iter()
                .filter(|r| same(r) && r.way == way)
                .map(|r| (r.walk(), r.gates))
                .collect();
            let timed: Vec<(&LidarWalk, f64)> = walks
                .iter()
                .map(|(w, gates)| (w, w.secs(speeds) + f64::from(gates * GATE_SECS)))
                .collect();
            expected_secs(&timed, plans.trains(&row.platform), speeds, cars).round() as Secs
        };
        let entrance = Entrance {
            lat: row.lat,
            lon: row.lon,
            in_secs: secs(Way::In),
            out_secs: secs(Way::Out),
        };
        match out
            .iter_mut()
            .find(|p| (p.station.as_str(), p.platform.as_str()) == (&row.station, &row.platform))
        {
            Some(p) => p.entrances.push(entrance),
            None => out.push(PlatformAccess {
                station: row.station.clone(),
                platform: row.platform.clone(),
                entrances: vec![entrance],
            }),
        }
    }
    Ok(out)
}

impl Timetable {
    /// Applies `walks` between every two stops whose platforms they connect,
    /// with riders along the trains where `plans` show them stopped.
    /// Each replaces the existing footpath.
    /// No footpath is added where there wasn't one.
    /// The stops must already have their platforms from `split_platforms`.
    pub fn use_walks(&mut self, walks: &LidarWalks, plans: &Plans, speeds: &Speeds, cars: &Cars) {
        let on_mapped: Vec<(StopIdx, &str)> = self
            .stops
            .iter()
            .enumerate()
            .filter_map(|(i, s)| {
                let p = s.platform.as_deref()?;
                walks
                    .keys()
                    .any(|(a, b)| a == p || b == p)
                    .then_some((i as StopIdx, p))
            })
            .collect();
        for &(a, pa) in &on_mapped {
            for &(b, pb) in &on_mapped {
                let Some(walk) = walks.get(&(pa.to_owned(), pb.to_owned())) else {
                    continue;
                };
                // Only replace an existing footpath, which joins stops within a complex.
                // OSM doesn't map fare gates, so a walk it finds between complexes
                // may cross an unpaid mezzanine and not be a free transfer.
                if let Some((_, t)) = self.footpaths[a as usize].iter_mut().find(|(s, _)| *s == b) {
                    *t = transfer_secs(walk, plans.trains(pa), speeds, cars);
                }
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn loads_times_square() {
        let walks = load(std::path::Path::new(env!("CARGO_MANIFEST_DIR"))).unwrap();
        let up_to_down = &walks[&("w513706097".to_owned(), "w513706098".to_owned())];
        assert!(up_to_down[0].metres > 0.0);
        assert!(walks.contains_key(&("w513706084".to_owned(), "w513706097".to_owned())));
    }

    #[test]
    fn drawings_walk_from_the_4_5_6_down_to_the_7() {
        let walks = load_drawn(std::path::Path::new(env!("CARGO_MANIFEST_DIR"))).unwrap();
        let down = &walks[&("w907544336".to_owned(), "w903249947".to_owned())];
        assert!(
            down.iter()
                .all(|w| w.stairs_down_m > 0.0 && w.along_m.is_some())
        );
    }

    #[test]
    fn entrances_board_where_they_land_and_leave_from_along_the_train() {
        let text = "station,platform,lat,lon,way,metres,stairs_up_m,stairs_down_m,\
                    escalator_up_m,escalator_down_m,gates,along_m,platform_m,name\n\
                    A01,w1,40.7,-74.0,in,13.4112,0,0,0,0,1,,,A\n\
                    A01,w1,40.7,-74.0,out,0,0,0,0,0,1,0,100,A\n";
        let cars = Cars {
            plan_share: 0.0,
            plan_sigma_m: 18.0,
        };
        let access = parse_access(text, &Plans::default(), &Speeds::default(), &cars).unwrap();
        // In: 10s at 3 mph, then 3s for the gate, and the rider boards right there.
        // Out: riders walk 50 m on average from along the train to the stairs at its end,
        // which is 37s, plus the gate.
        assert_eq!(
            access,
            [PlatformAccess {
                station: "A01".to_owned(),
                platform: "w1".to_owned(),
                entrances: vec![Entrance {
                    lat: 40.7,
                    lon: -74.0,
                    in_secs: 13,
                    out_secs: 40,
                }],
            }]
        );
    }

    #[test]
    fn union_sq_entrances_reach_the_l() {
        let dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"));
        let access = access(
            dir,
            &Plans::load(dir).unwrap(),
            &Speeds::default(),
            &Cars::default(),
        )
        .unwrap();
        let l = access.iter().find(|p| p.station == "L03").unwrap();
        assert_eq!(l.entrances.len(), 12);
        assert!(l.entrances.iter().all(|e| e.in_secs < e.out_secs));
    }

    #[test]
    fn secs_walk_and_climb() {
        let walk = LidarWalk {
            metres: 26.8224,
            stairs_up_m: 4.9175,
            stairs_down_m: 7.1526,
            escalator_up_m: 5.8115,
            escalator_down_m: 0.0,
            elevators: 1,
            along_m: None,
            platform_m: None,
        };
        // 20s at 3 mph, then 10s each up stairs, down stairs, and up an escalator,
        // and 60s for an elevator.
        assert_eq!(walk.secs(&Speeds::default()).round(), 110.0);
    }
}

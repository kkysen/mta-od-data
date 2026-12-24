//! Passages inside the fare gates between complexes that the MTA lists separately
//! (`raptor/passages.json5`).
//! An example is the 42 St Connection
//! between 42 St-Bryant Pk/5 Av and Times Sq-42 St.
//! Neither the station data nor `transfers.txt` joins these complexes.
//!
//! A passage runs from one stop's platform to another's.
//! It's timed like a complex's other walks between platforms under OSM transfers:
//! the straight-line distance between the two stops at walking speed (`Speeds`),
//! plus one flight of stairs for each level between them, in an unknown direction.
//! A rider starting on the platform at one end of the passage
//! first takes the average walk along that platform from the train to the passage
//! (`PlatformWalks`), because it isn't known where along the platform the passage is.
//! Every stop in either complex gets a walk through the passage
//! to every stop in the other,
//! using its complex's own walks to and from the passage's ends,
//! because RAPTOR takes only one footpath per change.
//! A passage is open while its route runs at its far end,
//! from the route's first departure to its last arrival there on the date.
//! The walk can be taken only if it starts while the passage is open.

use std::collections::BTreeMap;
use std::path::Path;

use anyhow::{Context, Result};
use serde::Deserialize;

use crate::gtfs::Secs;
use crate::od::{ComplexId, Complexes};
use crate::platform_walks::PlatformWalks;
use crate::speeds::Speeds;
use crate::timetable::{StopIdx, Timetable, distance_m};

#[derive(Clone, Debug, Deserialize, PartialEq)]
#[serde(deny_unknown_fields)]
pub struct Passage {
    pub name: String,
    /// The two complexes it joins, in the order `ridership` uses to name them together.
    pub complexes: [ComplexId; 2],
    /// The stations at either end, by GTFS stop ID.
    pub from: String,
    pub to: String,
    /// Number of levels of stairs between the two ends.
    pub levels: u8,
    /// The passage is open while this route's trains are running at `to`.
    pub open_with_route: String,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct File {
    passages: Vec<Passage>,
}

/// Loads the passages in `passages.json5` from `dir`,
/// the directory that holds the config (`raptor/`).
/// The file is read on each run instead of being compiled in,
/// so a stale build can't keep old passages.
pub fn load(dir: &Path) -> Result<Vec<Passage>> {
    let path = dir.join("passages.json5");
    let text =
        std::fs::read_to_string(&path).with_context(|| format!("reading {}", path.display()))?;
    let file: File =
        json5::from_str(&text).with_context(|| format!("parsing {}", path.display()))?;
    Ok(file.passages)
}

impl Timetable {
    /// Adds walks between `complexes` through each of `passages`,
    /// counting one flight of stairs per level (`Speeds::levels_secs`).
    /// Each walk can be taken only while its passage is open.
    /// A passage is left out if its route doesn't run at its far end on this date,
    /// including when the timetable doesn't serve that end.
    pub fn use_passages(
        &mut self,
        passages: &[Passage],
        complexes: &Complexes,
        along: &PlatformWalks,
        speeds: &Speeds,
    ) {
        for p in passages {
            let (from, to) = (
                self.stops_at(&p.from).to_vec(),
                self.stops_at(&p.to).to_vec(),
            );
            let Some(hours) = self.route_hours(&p.open_with_route, &to) else {
                continue;
            };
            let climb = speeds.levels_secs(p.levels);
            // The time through the passage between each pair of stops at its two ends,
            // based on the stops' coordinates.
            let mut through: Vec<(StopIdx, StopIdx, Secs)> = Vec::new();
            for &f in &from {
                for &t in &to {
                    let (Some(a), Some(b)) =
                        (self.stops[f as usize].coords, self.stops[t as usize].coords)
                    else {
                        continue;
                    };
                    through.push((f, t, (climb + speeds.walk_secs(distance_m(a, b))) as Secs));
                }
            }
            let stops = |c: ComplexId| complexes.stops.get(&c).map_or(&[][..], Vec::as_slice);
            // Make `ours` the complex that `from` is in.
            let [mut ours, mut theirs] = p.complexes.map(stops);
            if from.iter().any(|f| theirs.contains(f)) {
                (ours, theirs) = (theirs, ours);
            }
            // A sorted map, so footpaths are added in a fixed order.
            // Then dates with equivalent timetables get identical footpaths
            // and can share one routing run (`Timetable::routes_like`).
            let mut walks: BTreeMap<(StopIdx, StopIdx), Secs> = BTreeMap::new();
            for &a in ours {
                for &b in theirs {
                    for &(f, t, secs) in &through {
                        let there = self.walk(a, f).zip(self.walk(t, b));
                        let back = self.walk(b, t).zip(self.walk(f, a));
                        for (key, legs) in [((a, b), there), ((b, a), back)] {
                            let Some((mut x, y)) = legs else { continue };
                            // The rider is already on the passage's platform,
                            // so add the walk along it.
                            // A walk from another platform already includes
                            // the walk along that platform.
                            if x == 0 {
                                x = along.secs(&self.stops[key.0 as usize]).round() as Secs;
                            }
                            let walk = walks.entry(key).or_insert(Secs::MAX);
                            *walk = (*walk).min(x + secs + y);
                        }
                    }
                }
            }
            for ((a, b), walk) in walks {
                let paths = &mut self.footpaths[a as usize];
                match paths.iter_mut().find(|(s, _)| *s == b) {
                    Some((_, t)) => *t = (*t).min(walk),
                    None => paths.push((b, walk)),
                }
                self.footpath_hours.insert((a, b), hours);
                let from = a as usize;
                if self.has_hours.len() <= from {
                    self.has_hours.resize(self.stops.len(), false);
                }
                self.has_hours[from] = true;
            }
        }
    }

    /// How long it takes to walk from `a` to `b` within a complex.
    /// It's 0 if they're the same stop.
    fn walk(&self, a: StopIdx, b: StopIdx) -> Option<Secs> {
        if a == b {
            return Some(0);
        }
        self.footpaths[a as usize]
            .iter()
            .find(|&&(s, _)| s == b)
            .map(|&(_, walk)| walk)
    }

    /// The times of `route`'s first departure from any of `stops`
    /// and its last arrival at any of them.
    fn route_hours(&self, route: &str, stops: &[StopIdx]) -> Option<(Secs, Secs)> {
        let mut hours: Option<(Secs, Secs)> = None;
        for p in self.patterns.iter().filter(|p| p.route_id == route) {
            for (pos, s) in p.stops.iter().enumerate() {
                if !stops.contains(s) {
                    continue;
                }
                // Skip the previous and next dates' trips, which are shifted into this date.
                for t in p.trips.iter().filter(|t| t.day == 0) {
                    let (arrive, depart) = t.times[pos];
                    let (open, close) = hours.get_or_insert((depart, arrive));
                    *open = (*open).min(depart);
                    *close = (*close).max(arrive);
                }
            }
        }
        hours
    }

    /// Whether a walk on the footpath from `from` to `to` may start at time `t`.
    pub fn walk_open(&self, from: StopIdx, to: StopIdx, t: Secs) -> bool {
        if !self.has_hours.get(from as usize).copied().unwrap_or(false) {
            return true;
        }
        self.footpath_hours
            .get(&(from, to))
            .is_none_or(|&(open, close)| (open..=close).contains(&t))
    }
}

#[cfg(test)]
mod tests {
    use std::collections::HashMap;

    use jiff::civil::date;

    use super::*;
    use crate::gtfs::Feed;

    #[test]
    fn passages_parse() {
        let passages = load(Path::new(env!("CARGO_MANIFEST_DIR"))).unwrap();
        assert_eq!(passages[0].complexes, [611, 609]);
    }

    #[test]
    fn timetables_built_alike_route_alike() {
        let files = HashMap::from([
            (
                "stops.txt",
                "stop_id,stop_name,stop_lat,stop_lon,location_type,parent_station\n\
                 A,Alpha,40.75,-73.98,1,\nAN,Alpha,40.75,-73.98,,A\nAS,Alpha,40.75,-73.98,,A\n\
                 B,Beta,40.75,-73.99,1,\nBN,Beta,40.75,-73.99,,B\nBS,Beta,40.75,-73.99,,B\n",
            ),
            (
                "trips.txt",
                "route_id,trip_id,service_id,direction_id\nGS,n,Weekday,0\nGS,s,Weekday,1\n",
            ),
            (
                "stop_times.txt",
                "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
                 n,AN,08:00:00,08:00:00,1\nn,BN,08:10:00,08:10:00,2\n\
                 s,BS,08:00:00,08:00:00,1\ns,AS,08:10:00,08:10:00,2\n",
            ),
            (
                "calendar.txt",
                "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,\
                 start_date,end_date\nWeekday,1,1,1,1,1,0,0,20250811,20251101\n",
            ),
        ]);
        let feed = Feed::load(&mut { files }).unwrap();
        let passage = Passage {
            name: "Passage".into(),
            complexes: [1, 2],
            from: "A".into(),
            to: "B".into(),
            levels: 1,
            open_with_route: "GS".into(),
        };
        let build = || {
            let mut tt = Timetable::build(&feed, date(2025, 9, 3)).unwrap();
            let complexes = Complexes {
                stops: [(1, "A"), (2, "B")]
                    .map(|(c, id)| (c, tt.stops_at(id).to_vec()))
                    .into(),
                unknown_stops: Vec::new(),
                unserved_stops: Vec::new(),
            };
            let before = tt.footpaths[0].len();
            tt.use_passages(
                std::slice::from_ref(&passage),
                &complexes,
                &PlatformWalks::default(),
                &Speeds::default(),
            );
            assert_eq!(tt.footpaths[0].len(), before + 2);
            tt
        };
        let first = build();
        // Build several times, because a random order can match by chance.
        assert!((0..20).all(|_| first.routes_like(&build())));
    }
}

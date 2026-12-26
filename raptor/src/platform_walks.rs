//! The walk along a platform to its stairs or escalator,
//! when nothing gives the whole walk to another platform.
//! It depends on the length of the platform edge where a stop's trains stop
//! (from `data/platform_edges.csv`, written by `mta-od-data build station-access`).
//!
//! Transfers measured from LiDAR maps, 3D models, or OSM's indoor ways
//! know where the stairs are along the platform,
//! and they average over riders' positions along the train themselves (`lidar.rs`).
//! All other transfers use the walk computed here.
//! It's to the nearest stairs that lead to other platforms, where a plan shows them (`plans.rs`),
//! or an average walk otherwise (`Cars::unknown_stairs_secs`).

use std::collections::HashMap;
use std::path::Path;

use anyhow::{Context, Result};
use serde::Deserialize;

use crate::cars::Cars;
use crate::plans::Plans;
use crate::speeds::Speeds;
use crate::timetable::Stop;
use crate::walks::METRES_PER_FOOT;

#[derive(Deserialize)]
struct Row {
    stop: String,
    platform: String,
    length_ft: f64,
}

/// Each stop's walk along its platform, in seconds. Empty by default.
#[derive(Debug, Default)]
pub struct PlatformWalks {
    /// By GTFS stop and OSM platform.
    by_platform: HashMap<(String, String), f64>,
    /// The longest walk on any of a stop's platforms, keyed by GTFS stop,
    /// used when the stop's platform isn't known.
    /// Also the longest walk anywhere in a station, keyed by GTFS station,
    /// used when a stop has no platform length at all.
    longest: HashMap<String, f64>,
}

impl PlatformWalks {
    /// Loads the platforms in `platform_edges.csv`,
    /// walked at `speeds` by riders spread along the train as `cars` describes,
    /// to the stairs in `plans`, if they show any.
    pub fn load(path: &Path, plans: &Plans, speeds: &Speeds, cars: &Cars) -> Result<Self> {
        let mut reader =
            csv::Reader::from_path(path).with_context(|| format!("opening {}", path.display()))?;
        let mut walks = Self::default();
        for row in reader.deserialize() {
            let row: Row = row.with_context(|| format!("reading {}", path.display()))?;
            let platform_m = row.length_ft * METRES_PER_FOOT;
            let secs = match plans.stairs(&row.platform) {
                Some(stairs) => {
                    let trains = plans.trains(&row.platform);
                    cars.known_stairs_secs(platform_m, trains, stairs, speeds)
                }
                None => cars.unknown_stairs_secs(platform_m, speeds),
            };
            walks.add(row.stop, row.platform, secs);
        }
        Ok(walks)
    }

    fn add(&mut self, stop: String, platform: String, secs: f64) {
        // A GTFS stop's station ID is its stop ID without the direction letter.
        let station = stop[..stop.len() - 1].to_owned();
        for id in [stop.clone(), station] {
            let longest = self.longest.entry(id).or_insert(0.0);
            *longest = longest.max(secs);
        }
        self.by_platform.insert((stop, platform), secs);
    }

    /// Seconds to walk along `from`'s platform to stairs whose location isn't known.
    /// It's 0 if no platform in the station has a length,
    /// as on the Staten Island Railway.
    pub fn secs(&self, from: &Stop) -> f64 {
        from.platform
            .as_ref()
            .and_then(|p| self.by_platform.get(&(from.id.clone(), p.clone())))
            .or_else(|| self.longest.get(&from.id))
            .or_else(|| self.longest.get(&from.station))
            .copied()
            .unwrap_or(0.0)
    }
}

#[cfg(test)]
impl PlatformWalks {
    /// Builds walks from `(stop, platform, seconds)` entries.
    pub fn of(walks: &[(&str, &str, f64)]) -> Self {
        let mut out = Self::default();
        for &(stop, platform, secs) in walks {
            out.add(stop.into(), platform.into(), secs);
        }
        out
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_stop_walks_its_platform_or_its_longest_or_its_stations() {
        let walks = PlatformWalks::of(&[("BN", "local", 10.0), ("BN", "island", 20.0)]);
        let stop = |id: &str, station: &str, platform: Option<&str>| Stop {
            id: id.into(),
            station: station.into(),
            platform: platform.map(Into::into),
            name: String::new(),
            coords: None,
        };
        assert_eq!(walks.secs(&stop("BN", "B", Some("local"))), 10.0);
        assert_eq!(walks.secs(&stop("BN", "B", None)), 20.0);
        assert_eq!(walks.secs(&stop("BS", "B", Some("other"))), 20.0);
        assert_eq!(walks.secs(&stop("AN", "A", None)), 0.0);
    }
}

//! The walk along a platform to its stairs or escalator where nothing says where they are,
//! by the length of the edge of the platform a stop's trains stop at
//! (`data/platform_edges.csv`, `mta-od-data build station-access`'s).
//!
//! Transfers measured off LiDAR maps, 3D models, or OSM's indoor ways
//! know where along the platform their stairs are, and average over riders' spots
//! along the train themselves (`lidar.rs`).
//! The rest take the average here (`Cars::unknown_stairs_secs`).

use std::collections::HashMap;
use std::path::Path;

use anyhow::{Context, Result};
use serde::Deserialize;

use crate::cars::Cars;
use crate::speeds::Speeds;
use crate::timetable::Stop;
use crate::walks::METRES_PER_FOOT;

#[derive(Deserialize)]
struct Row {
    stop: String,
    platform: String,
    length_ft: f64,
}

/// Each stop's walk along its platform, in seconds: none by default.
#[derive(Debug, Default)]
pub struct PlatformWalks {
    /// By GTFS stop and OSM platform.
    by_platform: HashMap<(String, String), f64>,
    /// The longest of a stop's platforms', by GTFS stop, for one whose platform isn't known,
    /// and of its station's, by GTFS station, for a stop with none.
    longest: HashMap<String, f64>,
}

impl PlatformWalks {
    /// `platform_edges.csv`'s platforms, walked at `speeds` by riders spread by `cars`.
    pub fn load(path: &Path, speeds: &Speeds, cars: &Cars) -> Result<Self> {
        let mut reader =
            csv::Reader::from_path(path).with_context(|| format!("opening {}", path.display()))?;
        let mut walks = Self::default();
        for row in reader.deserialize() {
            let row: Row = row.with_context(|| format!("reading {}", path.display()))?;
            walks.add(
                row.stop,
                row.platform,
                cars.unknown_stairs_secs(row.length_ft * METRES_PER_FOOT, speeds),
            );
        }
        Ok(walks)
    }

    fn add(&mut self, stop: String, platform: String, secs: f64) {
        // A GTFS stop's station is its ID but its direction.
        let station = stop[..stop.len() - 1].to_owned();
        for id in [stop.clone(), station] {
            let longest = self.longest.entry(id).or_insert(0.0);
            *longest = longest.max(secs);
        }
        self.by_platform.insert((stop, platform), secs);
    }

    /// Seconds along `from`'s platform to stairs whose place isn't known,
    /// or 0 where no platform of its station has a length,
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
    /// These walks, `(stop, platform, seconds)`.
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

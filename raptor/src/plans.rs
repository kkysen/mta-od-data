//! Where stairs and stopped trains are along platforms,
//! from the plans in the MTA's platform screen door study.
//! `mta-od-data platform-plans` writes both files from the tables read off the plans
//! (`src/mta_od_data/platform_plans/`).
//!
//! Positions are shares of a platform's length, measured the way its outline in OSM is.
//! That's also how the walks in `osm_walks.csv` and `drawn_walks.csv` are measured.
//! The LiDAR maps may measure a platform from its other end,
//! so their walks still take trains to fill the platform.

use std::collections::HashMap;
use std::path::Path;

use anyhow::{Context, Result, ensure};
use serde::Deserialize;

use crate::cars::Train;

#[derive(Deserialize)]
struct TrainRow {
    platform: String,
    train_from: f64,
    train_to: f64,
}

#[derive(Deserialize)]
struct StairsRow {
    platform: String,
    along: f64,
}

/// What the plans show, keyed by OSM platform. Empty by default.
#[derive(Debug, Default)]
pub struct Plans {
    /// Where each platform's trains stop.
    trains: HashMap<String, Vec<Train>>,
    /// Where the stairs that riders changing trains take leave each platform,
    /// as shares of its length.
    stairs: HashMap<String, Vec<f64>>,
}

impl Plans {
    /// Loads `platform_trains.csv` and `platform_stairs.csv` from `dir` (`raptor/`).
    pub fn load(dir: &Path) -> Result<Self> {
        let mut plans = Self::default();
        for row in rows::<TrainRow>(&dir.join("platform_trains.csv"))? {
            let train = Train {
                from: row.train_from,
                to: row.train_to,
            };
            ensure!(
                train.from < train.to,
                "{} has a train of no length",
                row.platform
            );
            plans.trains.entry(row.platform).or_default().push(train);
        }
        for row in rows::<StairsRow>(&dir.join("platform_stairs.csv"))? {
            plans
                .stairs
                .entry(row.platform)
                .or_default()
                .push(row.along);
        }
        Ok(plans)
    }

    /// Where trains stop along `platform`, which they're taken to fill if no plan shows it.
    pub fn trains(&self, platform: &str) -> &[Train] {
        self.trains
            .get(platform)
            .map_or(&[Train::WHOLE_PLATFORM], Vec::as_slice)
    }

    /// Where the stairs to other platforms leave `platform`, if a plan shows it.
    pub fn stairs(&self, platform: &str) -> Option<&[f64]> {
        self.stairs.get(platform).map(Vec::as_slice)
    }
}

fn rows<T: for<'de> Deserialize<'de>>(path: &Path) -> Result<Vec<T>> {
    csv::Reader::from_path(path)
        .with_context(|| format!("opening {}", path.display()))?
        .into_deserialize()
        .collect::<Result<_, _>>()
        .with_context(|| format!("reading {}", path.display()))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn trains_stop_within_their_platforms() {
        let plans = Plans::load(Path::new(env!("CARGO_MANIFEST_DIR"))).unwrap();
        // The Broadway Junction A/C platform to Queens.
        let trains = plans.trains("w507362400");
        assert_eq!(trains.len(), 2);
        assert!(trains.iter().all(|t| t.from >= 0.0 && t.to <= 1.0));
        assert_eq!(plans.trains("not a platform"), [Train::WHOLE_PLATFORM]);
        // The 34 St-Penn Station express platform.
        assert_eq!(plans.stairs("w739454535").unwrap().len(), 5);
    }
}

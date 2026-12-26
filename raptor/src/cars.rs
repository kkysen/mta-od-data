//! Models where on the train riders are when they change trains, set in `raptor/assign.json5`.
//! This determines how far they walk along the platform to the stairs or escalator,
//! since each walking path leaves the platform from its own spot along it
//! (`along_m` in `raptor/lidar_walks.csv` and `raptor/osm_walks.csv`).
//!
//! Riders are a mix of two kinds.
//! Some plan which car to ride in, so they're spread in a bell curve
//! around where the quickest path's stairs or escalator meet the platform.
//! The rest are spread evenly along the train.
//! The train stops where the MTA's platform screen door study draws it (`plans.rs`),
//! or it's taken to fill the platform where the study doesn't show that.
//! From each spot, a rider takes whichever path is quickest from there.
//! A transfer takes the average time over all the spots,
//! so there's no need to track which car each rider is in.
//! Where there's no data on where the stairs are, both kinds of riders walk as far as
//! riders do on average at the platforms where there is data.

use std::f64::consts::FRAC_2_PI;

use serde::Deserialize;

use crate::speeds::Speeds;

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(deny_unknown_fields)]
pub struct Cars {
    /// The share of riders who plan their car.
    pub plan_share: f64,
    /// How widely those riders are spread around where the path leaves the platform,
    /// as a standard deviation in metres.
    pub plan_sigma_m: f64,
}

impl Default for Cars {
    /// Half of riders plan their car, like the 53.4% of riders surveyed in Seoul's morning peak
    /// (`raptor/assign.json5`).
    /// They're spread within about one car, 60 ft, of the stairs, which is a placeholder.
    fn default() -> Self {
        Self {
            plan_share: 0.5,
            plan_sigma_m: 18.0,
        }
    }
}

/// One way off a platform. It leaves the platform `along` metres along it,
/// and takes `secs` from there on.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Path {
    pub along: f64,
    pub secs: f64,
}

/// Where a train stops along a platform, as shares of the platform's length.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Train {
    pub from: f64,
    pub to: f64,
}

impl Train {
    /// A train as long as its platform.
    pub const WHOLE_PLATFORM: Self = Self { from: 0.0, to: 1.0 };
}

/// The average distance that riders spread evenly along the train walk along the platform
/// to stairs whose location isn't known, as a share of the platform's length.
/// It's what riders walk at the platforms measured from LiDAR maps and 3D models,
/// which is 0.31 averaged by pair of platforms and 0.32 by station,
/// and 0.29 and 0.28 at the platforms that OSM's indoor ways connect.
const UNKNOWN_STAIRS_SHARE: f64 = 0.3;

/// The spacing of the rider positions along a train that are averaged over.
const STEP_M: f64 = 1.0;

impl Cars {
    /// The average time to get off a platform `platform_m` long,
    /// with each rider walking at `speeds` from their spot along the train
    /// and taking the quickest of `paths` from there.
    /// It's the average over `trains`, which stop at different spots along the platform.
    pub fn expected_secs(
        &self,
        platform_m: f64,
        trains: &[Train],
        paths: &[Path],
        speeds: &Speeds,
    ) -> f64 {
        let Some(best) = paths.iter().min_by(|a, b| a.secs.total_cmp(&b.secs)) else {
            return f64::INFINITY;
        };
        self.expected_secs_by(platform_m, trains, paths, best.along, speeds)
    }

    /// Like `expected_secs`, but planners are spread around `planned_m` along the platform.
    fn expected_secs_by(
        &self,
        platform_m: f64,
        trains: &[Train],
        paths: &[Path],
        planned_m: f64,
        speeds: &Speeds,
    ) -> f64 {
        let on_train = |train: &Train| {
            let from = train.from * platform_m;
            let length = (train.to - train.from) * platform_m;
            let spots = (length / STEP_M).ceil().max(1.0) as usize;
            let (mut planned, mut weight, mut anywhere) = (0.0, 0.0, 0.0);
            for i in 0..spots {
                let x = from + (i as f64 + 0.5) * length / spots as f64;
                let secs = paths
                    .iter()
                    .map(|p| speeds.walk_secs((x - p.along).abs()) + p.secs)
                    .fold(f64::INFINITY, f64::min);
                let w = (-0.5 * ((x - planned_m) / self.plan_sigma_m).powi(2)).exp();
                planned += w * secs;
                weight += w;
                anywhere += secs;
            }
            self.plan_share * planned / weight + (1.0 - self.plan_share) * anywhere / spots as f64
        };
        trains.iter().map(on_train).sum::<f64>() / trains.len() as f64
    }

    /// The average time to walk along a platform `platform_m` long, at `speeds`,
    /// to the nearest of its `stairs`, which are at these shares of its length.
    /// Nothing says which stairs are the best ones to stand by,
    /// so riders who plan their car are split evenly between them.
    pub fn known_stairs_secs(
        &self,
        platform_m: f64,
        trains: &[Train],
        stairs: &[f64],
        speeds: &Speeds,
    ) -> f64 {
        let paths: Vec<Path> = stairs
            .iter()
            .map(|share| Path {
                along: share * platform_m,
                secs: 0.0,
            })
            .collect();
        let by_stairs = paths
            .iter()
            .map(|p| self.expected_secs_by(platform_m, trains, &paths, p.along, speeds));
        by_stairs.sum::<f64>() / paths.len() as f64
    }

    /// The average time to walk along a platform `platform_m` long to stairs whose location isn't known,
    /// at `speeds`.
    /// Riders spread evenly along the train walk `UNKNOWN_STAIRS_SHARE` of the length.
    /// Riders who plan their car walk their bell curve's average distance from its middle,
    /// but no farther than the other riders.
    pub fn unknown_stairs_secs(&self, platform_m: f64, speeds: &Speeds) -> f64 {
        let anywhere = UNKNOWN_STAIRS_SHARE * platform_m;
        let planned = (self.plan_sigma_m * FRAC_2_PI.sqrt()).min(anywhere);
        speeds.walk_secs(self.plan_share * planned + (1.0 - self.plan_share) * anywhere)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn spread_riders_walk_to_the_stairs() {
        let speeds = Speeds::default();
        let cars = Cars {
            plan_share: 0.0,
            plan_sigma_m: 18.0,
        };
        // The stairs are at one end of a 100 m platform, so riders walk 50 m on average, 37s at 3 mph.
        let end = [Path {
            along: 0.0,
            secs: 10.0,
        }];
        assert_eq!(
            cars.expected_secs(100.0, &[Train::WHOLE_PLATFORM], &end, &speeds)
                .round(),
            47.0
        );
        // With stairs at each end, riders use the nearer one, so they walk 25 m on average.
        let ends = [
            end[0],
            Path {
                along: 100.0,
                secs: 10.0,
            },
        ];
        assert_eq!(
            cars.expected_secs(100.0, &[Train::WHOLE_PLATFORM], &ends, &speeds)
                .round(),
            29.0
        );
    }

    #[test]
    fn riders_are_only_where_the_train_is() {
        let speeds = Speeds::default();
        let cars = Cars {
            plan_share: 0.0,
            plan_sigma_m: 18.0,
        };
        let end = [Path {
            along: 0.0,
            secs: 0.0,
        }];
        let walk = |trains: &[Train]| cars.expected_secs(100.0, trains, &end, &speeds).round();
        // Riders on a train 20 to 60 m from the stairs walk 40 m on average, 30s at 3 mph,
        // and those on one 40 to 100 m away walk 70 m, 52s.
        let near = Train { from: 0.2, to: 0.6 };
        let far = Train { from: 0.4, to: 1.0 };
        assert_eq!(
            (walk(&[near]), walk(&[far]), walk(&[near, far])),
            (30.0, 52.0, 41.0)
        );
    }

    #[test]
    fn known_stairs_are_a_walk_to_the_nearest() {
        let speeds = Speeds::default();
        let cars = |plan_share| Cars {
            plan_share,
            plan_sigma_m: 0.1,
        };
        let secs = |plan_share| {
            cars(plan_share)
                .known_stairs_secs(100.0, &[Train::WHOLE_PLATFORM], &[0.0, 1.0], &speeds)
                .round()
        };
        // Riders walk 25 m on average to the nearer end, unless they plan to be right by one.
        assert_eq!((secs(0.0), secs(1.0)), (19.0, 0.0));
    }

    #[test]
    fn unknown_stairs_are_an_average_walk_away() {
        let speeds = Speeds::default();
        let cars = |plan_share| Cars {
            plan_share,
            plan_sigma_m: 18.0,
        };
        // Riders anywhere along the train walk 0.3 of 180 m, which is 54 m, at 3 mph.
        // Riders who plan their car walk 0.8 of 18 m, which is 14.4 m. A 50/50 mix is halfway between.
        let secs = |plan_share| cars(plan_share).unknown_stairs_secs(180.0, &speeds).round();
        assert_eq!((secs(0.0), secs(1.0), secs(0.5)), (40.0, 11.0, 25.0));
        // On a platform shorter than the spread, planners walk no farther than the other riders.
        assert_eq!(cars(1.0).unknown_stairs_secs(30.0, &speeds).round(), 7.0);
    }

    #[test]
    fn planners_stand_by_the_quickest_path() {
        let speeds = Speeds::default();
        let cars = Cars {
            plan_share: 1.0,
            plan_sigma_m: 0.1,
        };
        let paths = [
            Path {
                along: 0.0,
                secs: 30.0,
            },
            Path {
                along: 60.0,
                secs: 10.0,
            },
        ];
        assert_eq!(
            cars.expected_secs(100.0, &[Train::WHOLE_PLATFORM], &paths, &speeds)
                .round(),
            10.0
        );
    }
}

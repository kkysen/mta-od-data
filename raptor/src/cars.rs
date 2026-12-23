//! Where on the train riders changing trains are, set in `raptor/assign.json5`,
//! so how far along the platform they walk to the stairs or escalator,
//! as each walk's paths leave from their own spots along it
//! (`raptor/lidar_walks.csv` and `raptor/osm_walks.csv`'s `along_m`).
//!
//! Riders are a mix: some plan their car, so they're in a bell curve
//! around where the quickest path's stairs or escalator meet the platform;
//! the rest are anywhere along the train, which fills the platform.
//! From each spot, a rider takes whichever path is quickest from there,
//! and a transfer takes the average over all of them,
//! with no need to track which car each rider is in.
//! Where nothing says where the stairs are, both kinds walk as far as
//! they do on average at the platforms where something does.

use std::f64::consts::FRAC_2_PI;

use serde::Deserialize;

use crate::speeds::Speeds;

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(deny_unknown_fields)]
pub struct Cars {
    /// The share of riders who plan their car.
    pub plan_share: f64,
    /// How far those riders spread around where the path leaves, a standard deviation,
    /// in metres.
    pub plan_sigma_m: f64,
}

impl Default for Cars {
    /// Half plan their car, as 53.4% of riders asked in Seoul's morning peak did
    /// (`raptor/assign.json5`), within about a car, 60 ft, of the stairs, a placeholder.
    fn default() -> Self {
        Self {
            plan_share: 0.5,
            plan_sigma_m: 18.0,
        }
    }
}

/// One way off a platform, leaving it `along` metres along it,
/// and `secs` from there on.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Path {
    pub along: f64,
    pub secs: f64,
}

/// How far riders anywhere along the train walk along the platform, on average,
/// to stairs whose place isn't known, as a share of its length:
/// what they do at the platforms measured off LiDAR maps and 3D models,
/// 0.31 by pair of platforms and 0.32 by station,
/// and 0.29 and 0.28 at those OSM's indoor ways join.
const UNKNOWN_STAIRS_SHARE: f64 = 0.3;

/// Riders' spots along a train, for the average.
const STEP_M: f64 = 1.0;

impl Cars {
    /// The average time off a platform `platform_m` long by the quickest of `paths`
    /// from each rider's spot along it, walking there at `speeds`.
    pub fn expected_secs(&self, platform_m: f64, paths: &[Path], speeds: &Speeds) -> f64 {
        let Some(best) = paths.iter().min_by(|a, b| a.secs.total_cmp(&b.secs)) else {
            return f64::INFINITY;
        };
        let spots = (platform_m / STEP_M).ceil().max(1.0) as usize;
        let (mut planned, mut weight, mut anywhere) = (0.0, 0.0, 0.0);
        for i in 0..spots {
            let x = (i as f64 + 0.5) * platform_m / spots as f64;
            let secs = paths
                .iter()
                .map(|p| speeds.walk_secs((x - p.along).abs()) + p.secs)
                .fold(f64::INFINITY, f64::min);
            let w = (-0.5 * ((x - best.along) / self.plan_sigma_m).powi(2)).exp();
            planned += w * secs;
            weight += w;
            anywhere += secs;
        }
        self.plan_share * planned / weight + (1.0 - self.plan_share) * anywhere / spots as f64
    }

    /// The average time along a platform `platform_m` long to stairs whose place isn't known,
    /// at `speeds`: `UNKNOWN_STAIRS_SHARE` of it for riders anywhere along the train,
    /// and for those who plan their car, their bell curve's average distance from its middle,
    /// but no farther than the rest.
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
        // Stairs at one end of a 100 m platform: 50 m on average, 37s at 3 mph.
        let end = [Path {
            along: 0.0,
            secs: 10.0,
        }];
        assert_eq!(cars.expected_secs(100.0, &end, &speeds).round(), 47.0);
        // Stairs at each end, the nearer from each spot: 25 m on average.
        let ends = [
            end[0],
            Path {
                along: 100.0,
                secs: 10.0,
            },
        ];
        assert_eq!(cars.expected_secs(100.0, &ends, &speeds).round(), 29.0);
    }

    #[test]
    fn unknown_stairs_are_an_average_walk_away() {
        let speeds = Speeds::default();
        let cars = |plan_share| Cars {
            plan_share,
            plan_sigma_m: 18.0,
        };
        // 0.3 of 180 m, 54 m at 3 mph, for riders anywhere along the train;
        // 0.8 of 18 m, 14.4 m, for those who plan their car; and halfway between.
        let secs = |plan_share| cars(plan_share).unknown_stairs_secs(180.0, &speeds).round();
        assert_eq!((secs(0.0), secs(1.0), secs(0.5)), (40.0, 11.0, 25.0));
        // On a platform shorter than that spread, no farther than the rest walk.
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
        assert_eq!(cars.expected_secs(100.0, &paths, &speeds).round(), 10.0);
    }
}

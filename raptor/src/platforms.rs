//! The physical platform where each route stops at each station, from OpenStreetMap
//! (`platforms.csv`, written by `mta-od-data build platforms`),
//! and which platforms are stacked directly over one another
//! (`stacked_platforms.csv`, in the same directory).

use std::collections::HashMap;
use std::path::Path;

use anyhow::{Context, Result};
use serde::Deserialize;

/// `(route, previous stop, stop, next stop)`, as station IDs,
/// with "" when there is no previous or next stop.
type Key = (String, String, String, String);

#[derive(Debug, Default)]
pub struct Platforms {
    platforms: HashMap<Key, String>,
    /// Pairs of platforms where one is directly over the other,
    /// stored in both orders,
    /// with the number of levels the second is above the first.
    stacked: HashMap<(String, String), i8>,
    /// The OSM `level` of each platform that has one.
    levels: HashMap<String, f64>,
}

#[derive(Deserialize)]
struct Row {
    route: String,
    prev_stop: String,
    stop: String,
    next_stop: String,
    platform: String,
}

#[derive(Deserialize)]
struct StackedRow {
    platform: String,
    other: String,
    /// How many levels `other` is above `platform`. Negative means below.
    levels_up: i8,
}

#[derive(Deserialize)]
struct LevelRow {
    platform: String,
    level: f64,
}

impl Platforms {
    pub fn load(path: &Path) -> Result<Self> {
        let mut reader =
            csv::Reader::from_path(path).with_context(|| format!("opening {}", path.display()))?;
        let mut platforms = HashMap::new();
        for row in reader.deserialize() {
            let row: Row = row.with_context(|| format!("reading {}", path.display()))?;
            if !row.platform.is_empty() {
                platforms.insert(
                    (row.route, row.prev_stop, row.stop, row.next_stop),
                    row.platform,
                );
            }
        }
        let stacked_path = path.with_file_name("stacked_platforms.csv");
        let mut reader = csv::Reader::from_path(&stacked_path)
            .with_context(|| format!("opening {}", stacked_path.display()))?;
        let mut stacked = HashMap::new();
        for row in reader.deserialize() {
            let row: StackedRow =
                row.with_context(|| format!("reading {}", stacked_path.display()))?;
            stacked.insert((row.other.clone(), row.platform.clone()), -row.levels_up);
            stacked.insert((row.platform, row.other), row.levels_up);
        }
        let levels_path = path.with_file_name("platform_levels.csv");
        let mut reader = csv::Reader::from_path(&levels_path)
            .with_context(|| format!("opening {}", levels_path.display()))?;
        let mut levels = HashMap::new();
        for row in reader.deserialize() {
            let row: LevelRow =
                row.with_context(|| format!("reading {}", levels_path.display()))?;
            levels.insert(row.platform, row.level);
        }
        Ok(Self {
            platforms,
            stacked,
            levels,
        })
    }

    /// The platform where `route`'s trains going from `prev` to `next` stop at `stop`,
    /// if known.
    pub fn get(&self, route: &str, prev: &str, stop: &str, next: &str) -> Option<&str> {
        let key = (route.into(), prev.into(), stop.into(), next.into());
        self.platforms.get(&key).map(String::as_str)
    }

    /// How many levels `b` is above `a` (negative means below),
    /// if one is stacked over the other.
    pub fn stacked(&self, a: &str, b: &str) -> Option<i8> {
        self.stacked.get(&(a.into(), b.into())).copied()
    }
}

impl Platforms {
    /// How many levels `b` is above `a` according to their OSM `level`s
    /// (negative means below), if both have one.
    pub fn levels_up(&self, a: &str, b: &str) -> Option<i8> {
        Some((self.levels.get(b)? - self.levels.get(a)?).round() as i8)
    }
}

#[cfg(test)]
impl Platforms {
    /// Adds these levels to these platforms.
    pub fn with_levels(mut self, levels: &[(&str, f64)]) -> Self {
        for &(p, level) in levels {
            self.levels.insert(p.into(), level);
        }
        self
    }

    /// Adds these stacked pairs, each with how many levels apart they are.
    pub fn with_stacked(mut self, pairs: &[(&str, &str, i8)]) -> Self {
        for &(a, b, levels) in pairs {
            self.stacked.insert((a.into(), b.into()), levels);
            self.stacked.insert((b.into(), a.into()), -levels);
        }
        self
    }
}

#[cfg(test)]
impl FromIterator<(Key, String)> for Platforms {
    fn from_iter<I: IntoIterator<Item = (Key, String)>>(iter: I) -> Self {
        Self {
            platforms: iter.into_iter().collect(),
            stacked: HashMap::new(),
            levels: HashMap::new(),
        }
    }
}

//! Walking speeds inside stations, set in `raptor/assign.json5`:
//! on level ground, and up and down stairs and escalators.
//! Speeds on stairs and escalators are measured along the slope.

use serde::Deserialize;

/// Walking speeds in a station, in miles an hour.
/// Speeds on stairs and escalators are measured along the slope.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(deny_unknown_fields)]
pub struct Speeds {
    pub walk_mph: f64,
    pub stairs_up_mph: f64,
    pub stairs_down_mph: f64,
    pub escalator_up_mph: f64,
    pub escalator_down_mph: f64,
}

impl Default for Speeds {
    /// Guesses that the user agreed to.
    /// Walking is 3 mph, the same as on the street
    /// (the 1.2 m/s in Anita's model also allowed for stairs).
    /// Stairs are slower going up than going down.
    /// Escalators are faster than their own 1.1 mph,
    /// because some riders walk up or down them.
    fn default() -> Self {
        Self {
            walk_mph: 3.0,
            stairs_up_mph: 1.1,
            stairs_down_mph: 1.6,
            escalator_up_mph: 1.3,
            escalator_down_mph: 1.6,
        }
    }
}

pub const METRES_PER_MILE: f64 = 1609.344;

/// Converts miles an hour to metres a second.
pub fn m_per_s(mph: f64) -> f64 {
    mph * METRES_PER_MILE / 3600.0
}

/// The height of one level, in metres, used where nothing measures it.
/// It's the median of the flights measured on the LiDAR maps,
/// 3.1 to 3.4 m from platform to mezzanine.
/// This agrees with the user's count at 125 St, 3.2 m.
/// Taller climbs, such as long escalators and the stairs beside them,
/// span more than one level.
pub const LEVEL_RISE_M: f64 = 3.3;
/// The length, along its slope, of a flight of stairs that climbs one level at 30 degrees.
pub const FLIGHT_M: f64 = 2.0 * LEVEL_RISE_M;

impl Speeds {
    /// Seconds to walk `metres` on level ground.
    pub fn walk_secs(&self, metres: f64) -> f64 {
        metres / m_per_s(self.walk_mph)
    }

    /// Seconds to climb `up` flights of stairs and descend `down` flights,
    /// each flight one level.
    pub fn flights_secs(&self, up: u8, down: u8) -> f64 {
        FLIGHT_M
            * (f64::from(up) / m_per_s(self.stairs_up_mph)
                + f64::from(down) / m_per_s(self.stairs_down_mph))
    }

    /// Seconds to walk `levels` flights of stairs when the direction is unknown:
    /// halfway between the time going up and the time going down.
    pub fn levels_secs(&self, levels: u8) -> f64 {
        (self.flights_secs(levels, 0) + self.flights_secs(0, levels)) / 2.0
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn flights() {
        let s = Speeds::default();
        // 6.6 m along the slope, at 1.1 mph up and 1.6 mph down.
        assert_eq!(s.flights_secs(1, 1).round(), 23.0);
        assert_eq!(s.levels_secs(2).round(), 23.0);
    }
}

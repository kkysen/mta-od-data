//! Walking on OpenStreetMap's streets the way R5 7.5.1 does,
//! for walks to stops, from stops, and between stops.
//!
//! Distances are in millimeters, not seconds,
//! so a walk can be timed afterwards at any speed, by dividing.
//! When walking from a point that isn't a stop,
//! R5 times each edge in whole seconds, rounded up.
//! So its walks from origins are a little longer than these,
//! by up to a second per edge.

pub mod graph;
pub mod osm;
pub mod permissions;
pub mod search;
pub mod snap;

pub use graph::Graph;
pub use search::Search;
pub use snap::Split;

/// A distance, in millimeters.
pub type Mm = u32;

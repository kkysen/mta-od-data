//! Human-readable reports of what each step found, for checking the results by hand.

use std::collections::{BTreeSet, HashSet};
use std::fmt::Write;
use std::time::Duration;

use crate::assign::DayPaths;
use crate::gtfs::{DAY, Feed, Secs};
use crate::od::{ComplexId, Complexes, OdRow, Riders};
use crate::pathways;
use crate::raptor::{Journey, Leg, Legs};
use crate::timetable::{DEPARTURES_UNTIL, SERVICE_DAY_START, Timetable};

/// The maximum number of examples shown for each problem.
const EXAMPLES: usize = 5;

// Writing to a `String` can't fail.
macro_rules! line {
    ($out:expr, $($arg:tt)*) => {
        writeln!($out, $($arg)*).expect("writing to a String")
    };
}

pub fn hms(t: Secs) -> String {
    let sign = if t < 0 { "-" } else { "" };
    let t = t.abs();
    format!("{sign}{:02}:{:02}:{:02}", t / 3600, t / 60 % 60, t % 60)
}

pub fn feed(feed: &Feed) -> String {
    let mut out = String::new();
    line!(out, "stops: {}", feed.stops.len());
    line!(out, "trips: {}", feed.trips.len());
    line!(out, "stop_times: {}", feed.stop_times.len());
    line!(out, "calendar: {}", feed.calendar.len());
    line!(out, "calendar_dates: {}", feed.calendar_dates.len());
    line!(out, "transfers: {}", feed.transfers.len());
    line!(out, "frequencies: {}", feed.frequencies.len());
    line!(out, "pathways: {}", feed.pathways.len());
    out
}

/// A report of what was found in `pathways.txt`, for a timetable.
pub fn pathways(r: &pathways::Report) -> String {
    let mut out = String::new();
    line!(
        out,
        "pathways: {}, {} without a time, so estimated, by mode {:?}, {} from nothing",
        r.pathways,
        r.estimated.values().sum::<usize>(),
        r.estimated,
        r.unknown
    );
    line!(
        out,
        "boarding areas (taken as their platforms): {}",
        r.boarding_areas
    );
    line!(
        out,
        "served stops with pathways: {}, {} walks between them, \
         {} across one platform, {} out through the fare gates and back in",
        r.stops,
        r.walks,
        r.level_walks,
        r.exit_walks
    );
    line!(
        out,
        "pairs of a station's stops with pathways but no walk between them: {}",
        r.unreached
    );
    out
}

pub fn timetable(tt: &Timetable) -> String {
    let mut out = String::new();
    let r = &tt.report;
    let trips: usize = tt.patterns.iter().map(|p| p.trips.len()).sum();
    line!(out, "date: {} ({:?})", tt.date, tt.date.weekday());
    line!(out, "services: {}", r.services.join(", "));
    line!(
        out,
        "service day from {}: {} of its trips + {} from the previous date still running",
        hms(SERVICE_DAY_START),
        r.trips,
        r.overnight_trips
    );
    line!(
        out,
        "  + {} from the next date starting before {}",
        r.next_date_trips,
        hms(DEPARTURES_UNTIL - DAY)
    );
    if r.next_date_missing {
        line!(
            out,
            "warning: the next date is outside the feed, so its early trips are missing"
        );
    }
    if r.previous_date_missing {
        line!(
            out,
            "warning: the previous date is outside the feed, so its overnight trips are missing"
        );
    }
    let served = tt
        .patterns
        .iter()
        .flat_map(|p| &p.stops)
        .collect::<HashSet<_>>();
    line!(
        out,
        "stops: {} parents, {} served",
        tt.stops.len(),
        served.len()
    );
    line!(
        out,
        "patterns: {} ({} from FIFO splits), {trips} trips",
        tt.patterns.len(),
        r.fifo_splits
    );
    line!(
        out,
        "duplicate trips: {} {:?}",
        r.duplicate_trips.len(),
        &r.duplicate_trips[..r.duplicate_trips.len().min(EXAMPLES)]
    );
    line!(out, "transfer types: {:?}", r.transfer_types);
    line!(
        out,
        "transfers without a time: {} (defaults {}s same-stop, {}s between stops)",
        r.transfers_without_time,
        r.default_change,
        r.default_footpath
    );
    line!(
        out,
        "served stops on the default {}s change (the feed's most common): {}",
        r.default_change,
        r.default_change_stops
    );
    let zero = tt.min_change.iter().filter(|&&c| c == 0).count();
    line!(out, "stops with a 0s change: {zero}");
    let footpaths: usize = tt.footpaths.iter().map(Vec::len).sum();
    line!(out, "footpaths: {footpaths}");
    line!(
        out,
        "asymmetric footpaths: {} {:?}",
        r.asymmetric_footpaths.len(),
        &r.asymmetric_footpaths[..r.asymmetric_footpaths.len().min(EXAMPLES)]
    );
    line!(
        out,
        "unclosed footpaths: {} {:?}",
        r.unclosed_footpaths.len(),
        &r.unclosed_footpaths[..r.unclosed_footpaths.len().min(EXAMPLES)]
    );
    out
}

pub fn journeys(tt: &Timetable, legs: &Legs, journeys: &[Journey]) -> String {
    let mut out = String::new();
    if journeys.is_empty() {
        line!(out, "no journey");
    }
    let name = |s: u32| {
        let stop = &tt.stops[s as usize];
        format!("{} ({})", stop.name, stop.id)
    };
    for j in journeys {
        line!(
            out,
            "depart {}, {} rides, arrive {} ({} min)",
            hms(j.depart),
            j.rides(),
            hms(j.arrive),
            (j.arrive - j.depart) / 60
        );
        for leg in legs.of(j) {
            match *leg {
                Leg::Ride(r) => line!(
                    out,
                    "  {} {} {} -> {} {}",
                    tt.patterns[r.pattern as usize].route_id,
                    hms(r.depart(tt)),
                    name(r.board_stop(tt)),
                    hms(r.arrive(tt)),
                    name(r.alight_stop(tt)),
                ),
                Leg::Walk { from, to, duration } => {
                    line!(out, "  walk {}s {} -> {}", duration, name(from), name(to))
                }
            }
        }
    }
    out
}

pub fn od(complexes: &Complexes, rows: &[OdRow]) -> String {
    let mut out = String::new();
    let total = riders(rows.iter());
    let origins: BTreeSet<_> = rows.iter().map(|r| r.origin).collect();
    let destinations: BTreeSet<_> = rows.iter().map(|r| r.destination).collect();
    let hours: BTreeSet<_> = rows.iter().map(|r| r.hour).collect();
    line!(out, "rows: {}", rows.len());
    line!(out, "riders: {total:.4}");
    line!(
        out,
        "origins: {}, destinations: {}, hours: {hours:?}",
        origins.len(),
        destinations.len()
    );
    line!(
        out,
        "stops not in the timetable: {:?}",
        complexes.unknown_stops
    );
    line!(
        out,
        "stops not served on the date: {:?}",
        complexes.unserved_stops
    );
    let stopless = |c: &ComplexId| complexes.stops.get(c).is_none_or(Vec::is_empty);
    let unmapped: BTreeSet<_> = origins
        .iter()
        .chain(&destinations)
        .filter(|c| stopless(c))
        .collect();
    let unmapped_riders = riders(
        rows.iter()
            .filter(|r| stopless(&r.origin) || stopless(&r.destination)),
    );
    line!(
        out,
        "complexes with no served stop: {unmapped:?} ({unmapped_riders:.4} riders)"
    );
    let same = riders(rows.iter().filter(|r| r.origin == r.destination));
    line!(
        out,
        "riders with the same origin and destination: {same:.4}"
    );
    out
}

/// Doesn't use `Iterator::sum`, which gives -0.0 for an empty list.
pub fn riders<'a>(rows: impl Iterator<Item = &'a OdRow>) -> f64 {
    rows.fold(0.0, |sum, r| sum + r.riders.to_f64())
}

/// The riders on all paths, summed exactly.
pub fn assigned(paths: &DayPaths) -> f64 {
    ten_thousandths(paths.iter().map(|p| u64::from(p.riders.0)).sum())
}

fn ten_thousandths(n: u64) -> f64 {
    n as f64 / 10f64.powi(Riders::SCALE.into())
}

/// How long each stage took.
/// The routing may have been shared with other dates whose timetables route alike.
pub struct Timings {
    pub loaded: Duration,
    pub assigned: Duration,
    /// How many dates shared the routing.
    pub dates: usize,
}

pub fn assignment(rows: &[OdRow], paths: &DayPaths, max_rides: usize, timings: &Timings) -> String {
    let mut out = String::new();
    line!(out, "loaded in {:.1?}", timings.loaded);
    line!(
        out,
        "assigned in {:.1?}, for {} date(s)",
        timings.assigned,
        timings.dates
    );
    line!(out, "{} paths", paths.len());
    let input = riders(rows.iter());
    let assigned = assigned(paths);
    let unassigned = &paths.unassigned;
    line!(
        out,
        "riders: {input:.4} in, {assigned:.4} assigned, {:.4} unassigned",
        unassigned.total()
    );
    line!(
        out,
        "  unassigned: {:.4} no served stop, {:.4} unreachable in {} rides, {:.4} after the last departure",
        unassigned.no_stops,
        unassigned.unreachable,
        max_rides,
        unassigned.no_departure
    );
    // The error isn't exactly 0. Each path's riders are rounded to a ten-thousandth when written,
    // and the many paths with only a tiny fraction of an OD row's riders round down,
    // which adds up to ~2 riders per date.
    line!(
        out,
        "  conservation error: {:.6} (paths' riders rounded to 0.0001)",
        input - assigned - unassigned.total()
    );
    let mut by_rides = vec![0; max_rides + 1];
    let mut seconds = 0;
    for p in paths.iter() {
        let riders = u64::from(p.riders.0);
        by_rides[p.rides as usize] += riders;
        seconds += riders * u64::from(p.total());
    }
    for (k, &r) in by_rides.iter().enumerate().skip(1) {
        line!(
            out,
            "  {k} rides: {:.1}%",
            100.0 * ten_thousandths(r) / assigned
        );
    }
    let minutes = ten_thousandths(seconds) / 60.0;
    line!(out, "  mean journey: {:.1} min", minutes / assigned);
    out
}

//! Splits each OD row's riders across the Pareto-optimal journeys between its origin and destination.
//!
//! Phase 6 of `raptor_design.md`.
//! Riders enter at an even rate over their OD row's hour.
//! A rider entering at `t` chooses among the journeys departing at or after `t`
//! that are Pareto-optimal over (arrival, rides),
//! using a logit model over each journey's generalized cost.
//! That set of journeys only changes when a departure passes,
//! and `t` affects every journey's cost in the same way (through the wait at the origin),
//! so each journey's share is constant between consecutive departures.

use std::ops::{Index, Range};
use std::path::Path;
use std::sync::Mutex;
use std::sync::atomic::{AtomicI64, AtomicU64, Ordering};

use anyhow::{Context, Result};
use parquet::arrow::ArrowWriter;
use parquet::arrow::arrow_writer::{ArrowColumnChunk, ArrowColumnWriter, compute_leaves};
use parquet::basic::{Compression, Encoding, ZstdLevel};
use parquet::file::properties::{WriterProperties, WriterPropertiesBuilder};
use rayon::iter::{IndexedParallelIterator, IntoParallelRefIterator, ParallelIterator};
use rayon::slice::ParallelSliceMut;
use rustc_hash::FxHashMap;
use serde::Deserialize;

use crate::cars::Cars;
use crate::gtfs::Secs;
use crate::od::{ComplexId, Complexes, OdRow, Riders};
use crate::raptor::{DEFAULT_MAX_RIDES, Found, Labels, NONE, Reach, Ride, Router, Targets};
use crate::speeds::Speeds;
use crate::timetable::{
    DEPARTURES_UNTIL, Pattern, SERVICE_DAY_END, SERVICE_DAY_START, StopIdx, Timetable,
};

const HOUR: Secs = 60 * 60;

#[derive(Clone, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Config {
    pub wait_weight: f64,
    pub walk_weight: f64,
    pub transfer_penalty_min: f64,
    pub logit_scale_per_min: f64,
    #[serde(default)]
    pub transfers: Transfers,
    /// The most rides a journey may have.
    #[serde(default = "default_max_rides")]
    pub max_rides: usize,
    /// Minutes of penalty for each walk out through the fare gates and back in,
    /// on top of the walking time, where `pathways.txt` shows such walks.
    /// It stands for paying again, or for the bother of doing it.
    #[serde(default = "default_fare_gate_penalty_min")]
    pub fare_gate_penalty_min: f64,
    /// Walking speeds inside stations.
    /// They also set the time to climb the flights of stairs in OSM transfers and passages.
    #[serde(default)]
    pub speeds: Speeds,
    /// Where on the train riders are when they change trains,
    /// which determines how far they walk along the platform.
    #[serde(default)]
    pub cars: Cars,
}

fn default_fare_gate_penalty_min() -> f64 {
    DEFAULT_FARE_GATE_PENALTY_MIN
}

/// A placeholder, like `logit_scale_per_min`: no source gives a value.
pub const DEFAULT_FARE_GATE_PENALTY_MIN: f64 = 10.0;

fn default_max_rides() -> usize {
    DEFAULT_MAX_RIDES
}

/// Where transfer times come from, for the transfers that `pathways.txt` doesn't cover
/// (`Timetable::use_pathways` applies it whenever a feed has it).
#[derive(Clone, Copy, Debug, Default, Deserialize, PartialEq)]
#[serde(rename_all = "snake_case")]
pub enum Transfers {
    /// The times in `transfers.txt`, taken as given (`Timetable::build`).
    #[default]
    Gtfs,
    /// Times from OSM's platforms (`Timetable::use_osm_transfers`).
    Osm,
}

impl Config {
    pub fn load(path: &Path) -> Result<(Self, String)> {
        let text =
            std::fs::read_to_string(path).with_context(|| format!("reading {}", path.display()))?;
        let config =
            json5::from_str(&text).with_context(|| format!("parsing {}", path.display()))?;
        Ok((config, text))
    }
}

/// One path taken by an OD row's riders, combined over every departure in the hour.
#[derive(Clone, Debug, PartialEq)]
pub struct PathRow {
    pub hour: u8,
    pub origin: ComplexId,
    pub destination: ComplexId,
    /// The path's rides, written as `<route> <board stop>><each stop passed>><alight stop>`,
    /// and its walks, written as `walk <from>><to>`,
    /// joined by ` | `, with GTFS stop IDs.
    /// Every stop a ride passes is listed,
    /// so the riders on a stretch of track can be found,
    /// whatever their origin and destination.
    /// The text itself is in the routing's `PathTexts`,
    /// which every date routed together shares.
    pub path: PathId,
    pub rides: u8,
    /// Rounded the same way the path Parquet stores it.
    pub riders: Riders,
    /// The wait, time on trains, and walking time, each averaged over the row's riders on this path,
    /// in whole seconds, as the path Parquet stores them.
    pub wait: u32,
    pub in_vehicle: u32,
    pub walk: u32,
}

impl PathRow {
    /// Seconds from entering the origin station to leaving the train at the destination.
    pub fn total(&self) -> u32 {
        self.wait + self.in_vehicle + self.walk
    }
}

/// Riders not assigned to any journey, by reason.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Unassigned {
    /// The origin or destination complex has no stop that trains serve.
    pub no_stops: f64,
    /// No journey of at most `Config::max_rides` rides departs that day.
    pub unreachable: f64,
    /// The riders entered after the day's last journey had departed.
    pub no_departure: f64,
}

impl Unassigned {
    fn add(&mut self, other: &Self) {
        self.no_stops += other.no_stops;
        self.unreachable += other.unreachable;
        self.no_departure += other.no_departure;
    }

    pub fn total(&self) -> f64 {
        self.no_stops + self.unreachable + self.no_departure
    }
}

/// The paths of every origin on one of the timetable's dates.
#[derive(Debug, Default)]
pub struct DayPaths {
    /// One list of rows per origin, in origin order, each sorted by (destination, path, hour).
    pub by_origin: Vec<Vec<PathRow>>,
    pub unassigned: Unassigned,
}

impl DayPaths {
    pub fn iter(&self) -> impl Iterator<Item = &PathRow> {
        self.by_origin.iter().flatten()
    }

    pub fn len(&self) -> usize {
        self.by_origin.iter().map(Vec::len).sum()
    }

    pub fn is_empty(&self) -> bool {
        self.len() == 0
    }
}

/// `assign_days` for a single date's `rows`, discarding the train and platform loads.
pub fn assign(
    tt: &Timetable,
    complexes: &Complexes,
    rows: &[OdRow],
    config: &Config,
) -> (Vec<PathRow>, PathTexts, Unassigned) {
    let loads = [TripLoads::new(tt)];
    let (mut days, texts) = assign_days(tt, complexes, &[rows], config, &loads);
    let day = days.pop().expect("one day per rows");
    (day.by_origin.concat(), texts, day.unassigned)
}

/// Routes each OD pair in `days`' rows on `tt`, the one timetable for all those dates,
/// and splits each row's riders over their journeys using the weights in `config`.
/// The riders on each ride are added to the boardings and alightings of its train,
/// and to the riders waiting for it, in that date's `loads`.
///
/// Each origin is routed and its rows are split in one go, on one thread.
/// Nothing the routing found for an origin is kept afterwards,
/// only its output rows and the texts of their paths.
/// Keeping every origin's journeys until all origins were routed took over 4 GB,
/// mostly for hours when no rider enters and destinations no rider goes to.
pub fn assign_days(
    tt: &Timetable,
    complexes: &Complexes,
    days: &[&[OdRow]],
    config: &Config,
    loads: &[TripLoads],
) -> (Vec<DayPaths>, PathTexts) {
    assert_eq!(days.len(), loads.len(), "loads for each day");
    let sorted: Vec<Vec<OdRow>> = days
        .par_iter()
        .map(|&rows| {
            let mut rows = rows.to_vec();
            rows.par_sort_unstable_by_key(|r| (r.origin, r.destination, r.hour));
            rows
        })
        .collect();
    let mut origins: Vec<ComplexId> = Vec::new();
    for rows in &sorted {
        origins.extend(
            rows.chunk_by(|a, b| a.origin == b.origin)
                .map(|c| c[0].origin),
        );
    }
    origins.sort_unstable();
    origins.dedup();

    let router = Router::with_max_rides(tt, config.max_rides);
    let names = Names::new(tt);
    let job = Assigning {
        tt,
        router: &router,
        names: &names,
        complexes,
        config,
        loads,
    };
    // Workers that aren't in use, so that there are only as many as there are threads,
    // not one per origin: a worker's labels alone are most of a megabyte.
    let workers: Mutex<Vec<Worker>> = Mutex::default();
    let by_origin: Vec<OriginPaths> = origins
        .par_iter()
        .with_max_len(1)
        .map(|&origin| {
            let idle = workers.lock().expect("no thread panicked").pop();
            let mut worker = idle.unwrap_or_else(|| Worker::new(&job));
            let rows: Vec<&[OdRow]> = sorted.iter().map(|rows| of_origin(rows, origin)).collect();
            let paths = worker.assign(&job, origin, &rows);
            workers.lock().expect("no thread panicked").push(worker);
            paths
        })
        .collect();
    for worker in workers.into_inner().expect("no thread panicked") {
        for (loads, histogram) in loads.iter().zip(&worker.histograms) {
            let mut all = loads.histogram.lock().expect("no thread panicked");
            all.merge(histogram);
        }
    }

    let mut result: Vec<DayPaths> = days.iter().map(|_| DayPaths::default()).collect();
    let mut texts = PathTexts::default();
    for origin in by_origin {
        // No two origins share a path, since each path starts at one of its own origin's stops.
        let offset = texts.push(origin.texts);
        for (day, (mut rows, unassigned)) in result.iter_mut().zip(origin.days) {
            for row in &mut rows {
                row.path.0 += offset;
            }
            day.by_origin.push(rows);
            day.unassigned.add(&unassigned);
        }
    }
    (result, texts)
}

/// The rows of `rows` from `origin`. `rows` must be sorted by origin.
fn of_origin(rows: &[OdRow], origin: ComplexId) -> &[OdRow] {
    let first = rows.partition_point(|r| r.origin < origin);
    let end = rows.partition_point(|r| r.origin <= origin);
    &rows[first..end]
}

/// The riders boarding and alighting each train at each of its stops, over a date's rows,
/// and the riders waiting on each platform each minute, in billionths of a rider.
/// The counts are integers, added atomically from every origin's thread at once,
/// because integer sums come out the same in any order, and floating-point sums don't.
pub struct TripLoads<'a> {
    tt: &'a Timetable,
    /// Each pattern's first slot and number of stops. A trip's stops are in consecutive slots.
    patterns: Vec<(usize, usize)>,
    on: Vec<AtomicU64>,
    off: Vec<AtomicU64>,
    /// For each pattern, the slot in `waits` for boarding at each of its stops.
    /// Patterns that board on the same route, direction, and stop, heading to the same next stop,
    /// share one slot, since a platform is identified by a route's trains between two stops.
    board_slots: Vec<Vec<u32>>,
    /// The first pattern and stop position that board at each slot.
    boardings: Vec<(u32, u16)>,
    waits: Waits,
    histogram: Mutex<WaitHistogram>,
}

/// The riders waiting to board each slot's trains at the start of each minute.
/// They're stored as differences, so a rider's whole wait takes only a few additions (`ramp`).
struct Waits {
    steps: Vec<AtomicI64>,
    slopes: Vec<AtomicI64>,
}

/// The number of minutes a platform's waits are counted over,
/// on the service day's clock, extending past the last departure a journey can take.
pub const WAIT_MINUTES: usize = (DEPARTURES_UNTIL / 60) as usize + 4 * 60;

fn minute(t: Secs) -> usize {
    usize::try_from(t.div_euclid(60))
        .unwrap_or(0)
        .min(WAIT_MINUTES - 1)
}

impl Waits {
    fn new(slots: usize) -> Self {
        let zeros = || {
            (0..slots * WAIT_MINUTES)
                .map(|_| AtomicI64::new(0))
                .collect()
        };
        Self {
            steps: zeros(),
            slopes: zeros(),
        }
    }

    fn slot(platform: usize, t: Secs) -> usize {
        platform * WAIT_MINUTES + minute(t)
    }

    /// Adds `nano` riders waiting on `platform` from `from` until `until`.
    fn wait(&self, platform: usize, from: Secs, until: Secs, nano: i64) {
        if from >= until {
            return;
        }
        self.steps[Self::slot(platform, from)].fetch_add(nano, Ordering::Relaxed);
        self.steps[Self::slot(platform, until)].fetch_sub(nano, Ordering::Relaxed);
    }

    /// Adds one set of per-minute `steps` and `slopes` to those of `platform`.
    fn add(&self, platform: usize, steps: &[i64], slopes: &[i64]) {
        let first = platform * WAIT_MINUTES;
        for (all, counts) in [(&self.steps, steps), (&self.slopes, slopes)] {
            for (all, &n) in all[first..].iter().zip(counts) {
                if n != 0 {
                    all.fetch_add(n, Ordering::Relaxed);
                }
            }
        }
    }

    /// The riders waiting on `platform` at each minute, in billionths.
    fn at(&self, platform: usize) -> impl Iterator<Item = i64> + '_ {
        let first = platform * WAIT_MINUTES;
        let (mut count, mut rise, mut ramped) = (0i64, 0i64, 0i64);
        (0..WAIT_MINUTES).map(move |m| {
            ramped += rise;
            rise += self.slopes[first + m].load(Ordering::Relaxed);
            count += self.steps[first + m].load(Ordering::Relaxed);
            count + ramped
        })
    }
}

/// Which part of a rider's waiting a wait histogram counts.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum WaitKind {
    /// All of the rider's waiting: the time from entering until leaving the train at the destination,
    /// minus the riding and walking.
    /// This is the path Parquet's `wait_s`, covering the first platform and every transfer.
    Total,
    /// The time from entering until the first train leaves, minus the walks before that train.
    FirstPlatform,
}

impl WaitKind {
    pub const ALL: [Self; 2] = [Self::Total, Self::FirstPlatform];

    pub fn name(self) -> &'static str {
        match self {
            Self::Total => "total",
            Self::FirstPlatform => "first_platform",
        }
    }
}

/// The number of seconds of waiting that a wait histogram distinguishes.
/// Riders who wait longer share one open-ended bin, which records their exact mean wait.
/// The subway runs all night, so few journeys involve waits anywhere near this long.
pub const WAIT_SECS: usize = 3 * 60 * 60;

/// The width of a wait histogram's bins, in seconds.
/// It's narrow enough that a percentile read from within a bin is off by a few seconds at most,
/// in a report that shows whole seconds,
/// and wide enough that a date's bins come to only ~50k rows.
pub const WAIT_BIN: usize = 10;

const _: () = assert!(WAIT_SECS.is_multiple_of(WAIT_BIN));

/// The service day's hours, 4 to 27. Each hour is used as its own index.
const WAIT_HOURS: usize = (SERVICE_DAY_END / HOUR) as usize;

/// For each hour of entry and each `WaitKind`, how long riders wait, in billionths of a rider.
/// The riders who take one journey during an interval enter at an even rate,
/// so their waits are spread evenly over a range of seconds.
/// The riders at each second are stored as differences, like the minutes in `Waits`,
/// so adding a range takes only a few additions, however long it is.
/// Each thread fills its own histogram, and they're merged at the end.
struct WaitHistogram {
    /// `WAIT_SECS` seconds of differences for each (kind, hour).
    steps: Vec<i64>,
    /// For each (kind, hour), the riders waiting `WAIT_SECS` or longer,
    /// and twice their total rider-seconds, both in billionths.
    /// The rider-seconds can exceed 2^63.
    over: Vec<(i64, i128)>,
}

/// One bin of a wait histogram: riders entering in `hour`
/// who wait at least `start` seconds but less than `start + WAIT_BIN`.
/// The bin with `start` = `WAIT_SECS` holds every longer wait.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct WaitBin {
    pub kind: WaitKind,
    pub hour: u8,
    pub start: u32,
    pub riders: f64,
    /// The mean wait of these riders, in seconds.
    pub mean: f64,
}

impl WaitHistogram {
    fn new() -> Self {
        let rows = WaitKind::ALL.len() * WAIT_HOURS;
        Self {
            steps: vec![0; rows * WAIT_SECS],
            over: vec![(0, 0); rows],
        }
    }

    fn merge(&mut self, other: &Self) {
        for (all, n) in self.steps.iter_mut().zip(&other.steps) {
            *all += n;
        }
        for (all, (nano, halves)) in self.over.iter_mut().zip(&other.over) {
            all.0 += nano;
            all.1 += halves;
        }
    }

    fn row(kind: WaitKind, hour: u8) -> usize {
        let hour = usize::from(hour);
        assert!(hour < WAIT_HOURS, "hour {hour}: past the service day");
        kind as usize * WAIT_HOURS + hour
    }

    /// Adds `nano` riders entering in `hour`, with waits spread evenly from `from` to `until` seconds.
    fn spread(&mut self, kind: WaitKind, hour: u8, from: Secs, until: Secs, nano: i64) {
        assert!(
            0 <= from && from < until,
            "{kind:?} waits from {from} s to {until} s"
        );
        let seconds = i64::from(until - from);
        let each = nano / seconds;
        self.add(kind, hour, from, until, each);
        // Spread the remainder from rounding `each` down, one billionth per second, starting at `from`.
        // The remainder is less than `seconds` billionths.
        let left = Secs::try_from(nano - each * seconds).expect("under `seconds`");
        self.add(kind, hour, from, from + left, 1);
    }

    /// Adds `each` riders at every second of waiting from `from` to `until`.
    fn add(&mut self, kind: WaitKind, hour: u8, from: Secs, until: Secs, each: i64) {
        if each == 0 || from >= until {
            return;
        }
        let row = Self::row(kind, hour);
        let first = row * WAIT_SECS;
        let (from, until) = (from as usize, until as usize);
        if from < WAIT_SECS {
            self.steps[first + from] += each;
            if until < WAIT_SECS {
                self.steps[first + until] -= each;
            }
        }
        if until > WAIT_SECS {
            // Riders in second `s` wait `s + 0.5` on average, which is `2s + 1` half-seconds.
            let from = from.max(WAIT_SECS);
            let seconds = (until - from) as i128;
            self.over[row].0 += each * seconds as i64;
            self.over[row].1 += i128::from(each) * seconds * (from + until) as i128;
        }
    }

    /// Every bin that has riders, ordered by kind, hour, and start.
    fn bins(&self) -> Vec<WaitBin> {
        let mut bins = Vec::new();
        for kind in WaitKind::ALL {
            for hour in 0..WAIT_HOURS as u8 {
                let row = Self::row(kind, hour);
                let steps = &self.steps[row * WAIT_SECS..(row + 1) * WAIT_SECS];
                let mut each = 0i64;
                for (b, bin) in steps.chunks(WAIT_BIN).enumerate() {
                    let start = b * WAIT_BIN;
                    let (mut nano, mut halves) = (0i64, 0.0);
                    for (s, step) in bin.iter().enumerate() {
                        each += step;
                        nano += each;
                        halves += each as f64 * (2 * (start + s) + 1) as f64;
                    }
                    if nano != 0 {
                        bins.push(WaitBin {
                            kind,
                            hour,
                            start: start as u32,
                            riders: nano as f64 / NANO,
                            mean: halves / 2.0 / nano as f64,
                        });
                    }
                }
                let (nano, halves) = self.over[row];
                if nano != 0 {
                    bins.push(WaitBin {
                        kind,
                        hour,
                        start: WAIT_SECS as u32,
                        riders: nano as f64 / NANO,
                        mean: halves as f64 / 2.0 / nano as f64,
                    });
                }
            }
        }
        bins
    }
}

/// The duration of a footpath in `tt`, the same value the router used.
fn footpath(tt: &Timetable, from: StopIdx, to: StopIdx) -> Secs {
    tt.footpath(from, to).expect("a walk has its footpath")
}

/// The number of billionths in a rider.
/// An OD row's share for one journey is often well under 1e-4,
/// the precision used for riders elsewhere, and rounding each share to that would lose them.
pub const NANO: f64 = 1e9;

impl<'a> TripLoads<'a> {
    pub fn new(tt: &'a Timetable) -> Self {
        let mut patterns = Vec::with_capacity(tt.patterns.len());
        let mut slots = 0;
        for p in &tt.patterns {
            patterns.push((slots, p.stops.len()));
            slots += p.trips.len() * p.stops.len();
        }
        let zeros = || (0..slots).map(|_| AtomicU64::new(0)).collect();
        let mut by_key = FxHashMap::default();
        let mut boardings = Vec::new();
        let board_slots = tt
            .patterns
            .iter()
            .enumerate()
            .map(|(i, p)| {
                (0..p.stops.len().saturating_sub(1))
                    .map(|k| {
                        let key = (&p.route_id, p.direction_id, p.stops[k], p.stops[k + 1]);
                        *by_key.entry(key).or_insert_with(|| {
                            boardings.push((i as u32, k as u16));
                            (boardings.len() - 1) as u32
                        })
                    })
                    .collect()
            })
            .collect();
        Self {
            tt,
            patterns,
            on: zeros(),
            off: zeros(),
            waits: Waits::new(boardings.len()),
            histogram: Mutex::new(WaitHistogram::new()),
            board_slots,
            boardings,
        }
    }

    /// The slot for the platform where `pattern`'s riders board at `pos`.
    fn platform(&self, pattern: u16, pos: u16) -> usize {
        self.board_slots[usize::from(pattern)][usize::from(pos)] as usize
    }

    /// For each hour of entry and each `WaitKind`, how long riders wait.
    pub fn wait_histogram(&self) -> Vec<WaitBin> {
        let histogram = self.histogram.lock().expect("no thread panicked");
        histogram.bins()
    }

    /// The riders waiting to board at each platform each minute, as
    /// `(pattern, stop position in the pattern, minute, billionths)`, only for minutes with riders.
    pub fn waits(&self) -> impl Iterator<Item = (&Pattern, usize, usize, i64)> + '_ {
        self.boardings
            .iter()
            .enumerate()
            .flat_map(move |(slot, &(pattern, pos))| {
                let p = &self.tt.patterns[pattern as usize];
                self.waits
                    .at(slot)
                    .enumerate()
                    .filter(|&(_, n)| n != 0)
                    .map(move |(m, n)| (p, usize::from(pos), m, n))
            })
    }

    fn slot(&self, pattern: usize, trip: usize, pos: usize) -> usize {
        let (first, stops) = self.patterns[pattern];
        first + trip * stops + pos
    }

    fn add(&self, ride: &Ride, nano: u64) {
        let (pattern, trip) = (ride.pattern as usize, ride.trip as usize);
        let on = self.slot(pattern, trip, ride.board_pos.into());
        let off = self.slot(pattern, trip, ride.alight_pos.into());
        self.on[on].fetch_add(nano, Ordering::Relaxed);
        self.off[off].fetch_add(nano, Ordering::Relaxed);
    }

    /// The riders boarding and alighting `pattern`'s `trip` at stop position `pos`, in billionths.
    pub fn at(&self, pattern: usize, trip: usize, pos: usize) -> (u64, u64) {
        let slot = self.slot(pattern, trip, pos);
        (
            self.on[slot].load(Ordering::Relaxed),
            self.off[slot].load(Ordering::Relaxed),
        )
    }
}

/// A path's index in its routing's `PathTexts`.
/// A date has ~1.5M distinct paths, so this needs a `u32`, not a `u16`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct PathId(u32);

/// Several texts stored end to end in one string, with the position where each one ends.
#[derive(Debug, Default)]
struct Texts {
    text: String,
    ends: Vec<u32>,
}

impl Texts {
    /// Marks the end of the text appended to `text` since the previous end.
    fn end(&mut self) {
        let end = u32::try_from(self.text.len()).expect("under 4 GB of texts");
        self.ends.push(end);
    }

    fn get(&self, i: usize) -> &str {
        let start = i.checked_sub(1).map_or(0, |i| self.ends[i]);
        &self.text[start as usize..self.ends[i] as usize]
    }
}

/// The text of every path, indexed by `PathId`.
/// Each origin's texts follow those of the origins before it.
#[derive(Debug, Default)]
pub struct PathTexts {
    origins: Vec<(PathId, Texts)>,
    len: u32,
}

impl PathTexts {
    /// Adds an origin's texts, and returns the id of the first one.
    fn push(&mut self, texts: Texts) -> u32 {
        let first = self.len;
        let len = u32::try_from(texts.ends.len()).expect("under 2^32 paths");
        self.len = first.checked_add(len).expect("under 2^32 paths");
        self.origins.push((PathId(first), texts));
        first
    }

    pub fn iter(&self) -> impl Iterator<Item = &str> {
        self.origins
            .iter()
            .flat_map(|(_, texts)| (0..texts.ends.len()).map(|i| texts.get(i)))
    }
}

impl Index<PathId> for PathTexts {
    type Output = str;

    fn index(&self, id: PathId) -> &str {
        let origin = self.origins.partition_point(|&(first, _)| first <= id) - 1;
        let (first, texts) = &self.origins[origin];
        texts.get((id.0 - first.0) as usize)
    }
}

fn stops_of(complexes: &Complexes, c: ComplexId) -> &[u32] {
    complexes.stops.get(&c).map_or(&[], Vec::as_slice)
}

/// How a timetable's rides and walks are written in a path's text, prepared once for all paths.
/// It works by station, so a change between stops of one station adds no walk leg,
/// just as if the station were a single stop.
struct Names<'a> {
    /// Each stop's station, as an index and an ID.
    stations: Vec<(u32, &'a str)>,
    /// Each pattern's index in `lines`.
    lines_of: Vec<u32>,
    lines: Vec<Line<'a>>,
}

/// The patterns of one route that call at the same stations.
/// A route has at least one per direction, plus one for each pattern that overtakes another.
struct Line<'a> {
    route: &'a str,
    /// The station IDs, each followed by a `>`.
    /// `starts` holds where each ID starts, and where the last one ends.
    stations: String,
    starts: Vec<u32>,
    /// A number for each ride, looked up by its board and alight positions.
    /// Rides that are written the same get the same number, even on different lines.
    rides: Vec<u32>,
}

impl Line<'_> {
    fn ride(&self, board: usize, alight: usize) -> &str {
        &self.stations[self.starts[board] as usize..self.starts[alight + 1] as usize - 1]
    }

    fn number(&self, board: u16, alight: u16) -> u32 {
        let stops = self.starts.len() - 1;
        self.rides[usize::from(board) * stops + usize::from(alight)]
    }
}

impl<'a> Names<'a> {
    fn new(tt: &'a Timetable) -> Self {
        let mut numbers: FxHashMap<&str, u32> = FxHashMap::default();
        let stations: Vec<(u32, &str)> = tt
            .stops
            .iter()
            .map(|s| {
                let next = numbers.len() as u32;
                (*numbers.entry(&s.station).or_insert(next), &*s.station)
            })
            .collect();
        let mut lines: Vec<Line> = Vec::new();
        let mut index: FxHashMap<(&str, Vec<u32>), u32> = FxHashMap::default();
        let lines_of = tt
            .patterns
            .iter()
            .map(|p| {
                let at: Vec<u32> = p.stops.iter().map(|&s| stations[s as usize].0).collect();
                *index.entry((&p.route_id, at)).or_insert_with(|| {
                    let mut line = Line {
                        route: &p.route_id,
                        stations: String::new(),
                        starts: vec![0],
                        rides: Vec::new(),
                    };
                    for &s in &p.stops {
                        line.stations += stations[s as usize].1;
                        line.stations.push('>');
                        line.starts.push(line.stations.len() as u32);
                    }
                    lines.push(line);
                    (lines.len() - 1) as u32
                })
            })
            .collect();
        let mut rides: FxHashMap<(&str, &str), u32> = FxHashMap::default();
        let numbers: Vec<Vec<u32>> = lines
            .iter()
            .map(|line| {
                let stops = line.starts.len() - 1;
                let mut numbers = vec![u32::MAX; stops * stops];
                for board in 0..stops {
                    for alight in board + 1..stops {
                        let next = rides.len() as u32;
                        let ride = (line.route, line.ride(board, alight));
                        numbers[board * stops + alight] = *rides.entry(ride).or_insert(next);
                    }
                }
                numbers
            })
            .collect();
        for (line, rides) in lines.iter_mut().zip(numbers) {
            line.rides = rides;
        }
        Self {
            stations,
            lines_of,
            lines,
        }
    }

    fn line(&self, ride: &Ride) -> &Line<'a> {
        &self.lines[self.lines_of[ride.pattern as usize] as usize]
    }
}

/// Everything needed to assign any origin's riders.
struct Assigning<'a> {
    tt: &'a Timetable,
    router: &'a Router<'a>,
    names: &'a Names<'a>,
    complexes: &'a Complexes,
    config: &'a Config,
    /// One per date.
    loads: &'a [TripLoads<'a>],
}

/// An origin's paths on each date. Their path ids are local to this origin, and index `texts`.
struct OriginPaths {
    days: Vec<(Vec<PathRow>, Unassigned)>,
    texts: Texts,
}

/// Riders entering after `after`, up to and including `until`, choose among the same journeys:
/// `Worker::candidates[first..end]`.
#[derive(Clone, Copy, Debug)]
struct Interval {
    after: Secs,
    until: Secs,
    first: u32,
    end: u32,
}

/// A journey's index in `Worker::choices`.
type ChoiceIdx = u32;

/// A journey that some riders may choose, or the first few rides of such a journey.
/// Its fields are totals over the rides so far, each computed from the previous ride's choice.
/// Journeys share their first rides, and every journey is looked at for each hour and date,
/// so these totals are stored.
#[derive(Clone, Debug)]
struct Choice {
    /// The choice covering all rides but the last, or `NONE`.
    before: ChoiceIdx,
    /// The path's number. Journeys that are written the same get the same number.
    path: u32,
    rides: u8,
    /// The number of times the journey walks out through the fare gates and back in.
    exits: u8,
    arrive: Secs,
    /// Time on trains.
    in_vehicle: Secs,
    /// Time spent walking: footpaths, plus the minimum change time for each change at the same stop.
    walk: Secs,
    /// When the first train leaves, minus all the walking before it.
    first: Secs,
    /// The walk to the first train's station (walking within a station doesn't count),
    /// the first train's platform as an index into `FirstWaits`, and when that train leaves.
    walk_in: Secs,
    first_platform: u32,
    first_depart: Secs,
    /// The last ride, and, if boarding it needed a walk between two stations,
    /// the stops walked from and to.
    ride: Ride,
    walked: Option<(StopIdx, StopIdx)>,
}

/// The riders waiting for each of an origin's first trains, by platform.
/// It's like `Waits`, but only for the few platforms where this origin's riders start,
/// and not shared with other threads.
#[derive(Default)]
struct FirstWaits {
    /// The `TripLoads` platform that each entry here stands for.
    platforms: Vec<usize>,
    /// For each platform and date, `WAIT_MINUTES` of steps followed by `WAIT_MINUTES` of slopes.
    counts: Vec<i64>,
    days: usize,
}

impl FirstWaits {
    fn start(&mut self, days: usize) {
        self.platforms.clear();
        self.counts.clear();
        self.days = days;
    }

    /// The index of `platform` in this struct, adding it if it's new.
    fn index(&mut self, platform: usize) -> u32 {
        let known = self.platforms.iter().position(|&p| p == platform);
        let i = known.unwrap_or_else(|| {
            self.platforms.push(platform);
            let len = self.platforms.len() * self.days * 2 * WAIT_MINUTES;
            self.counts.resize(len, 0);
            self.platforms.len() - 1
        });
        i as u32
    }

    fn counts(&mut self, platform: u32, day: usize) -> (&mut [i64], &mut [i64]) {
        let first = (platform as usize * self.days + day) * 2 * WAIT_MINUTES;
        self.counts[first..first + 2 * WAIT_MINUTES].split_at_mut(WAIT_MINUTES)
    }

    /// Adds all the counts to each date's loads.
    fn flush(&mut self, loads: &[TripLoads]) {
        for (i, &platform) in self.platforms.clone().iter().enumerate() {
            for (day, loads) in loads.iter().enumerate() {
                let (steps, slopes) = self.counts(i as u32, day);
                loads.waits.add(platform, steps, slopes);
            }
        }
    }
}

/// One path's totals for an hour, summed over the intervals in which its riders enter.
struct Sum {
    path: u32,
    /// One choice that takes this path, used to write the path's text.
    choice: ChoiceIdx,
    rides: u8,
    share: f64,
    wait: f64,
    in_vehicle: f64,
    walk: f64,
}

/// The share of an hour's riders who enter after `lo`, up to `hi`, and take one choice,
/// along with what's needed from that choice to count them.
#[derive(Clone, Copy)]
struct Entering {
    choice: ChoiceIdx,
    lo: Secs,
    hi: Secs,
    share: f64,
    walk_in: Secs,
    first_platform: u32,
    first_depart: Secs,
    /// For a rider who enters at time `t`, `total_wait - t` is their total wait,
    /// and `first_wait - t` is their wait on the first platform.
    total_wait: Secs,
    first_wait: Secs,
}

/// How an hour's riders to one destination split between paths.
/// It's the same on every date routed together; only the number of riders differs.
/// It owns the entries of `Worker::entering` and `Worker::sums`
/// from where the previous hour's split ends up to the ends given here.
#[derive(Clone, Copy)]
struct HourSplit {
    hour: u8,
    entering_end: usize,
    sums_end: usize,
    /// The share of the hour's riders who are assigned.
    /// The rest entered after the last departure.
    assigned: f64,
}

/// A thread's reusable working memory, used for one origin at a time.
struct Worker<'a> {
    labels: Labels<'a>,
    /// The journeys to each destination, latest departure first.
    found: Vec<Vec<Found>>,
    choices: Vec<Choice>,
    /// The choice for each `Reach`, if one has been made.
    choice_of: Vec<ChoiceIdx>,
    /// The riders on each choice for each date, in billionths,
    /// not yet including the riders of longer choices that start with it.
    riders: Vec<u64>,
    /// Each path's number, keyed by the path before its last ride, the walk to that ride, and the ride.
    paths: FxHashMap<(u32, u32, u32), u32>,
    /// The id for each path number, set once an output row uses that path.
    ids: Vec<u32>,
    texts: Texts,
    /// The current destination's intervals, latest first,
    /// and the journeys for each, fewest rides first.
    intervals: Vec<Interval>,
    candidates: Vec<ChoiceIdx>,
    shares: Vec<f64>,
    /// The hours in which the destination has riders on any date, in order, and how each one splits.
    splits: Vec<HourSplit>,
    entering: Vec<Entering>,
    sums: Vec<Sum>,
    first_waits: FirstWaits,
    /// The wait histogram for each date, covering every origin this thread assigns.
    histograms: Vec<WaitHistogram>,
}

/// The hours that overlap `[from, until)`, as a bit set. They must all be in hours 0 to 31.
fn hours(from: Secs, until: Secs) -> u32 {
    if from >= until {
        return 0;
    }
    let (first, last) = (from.max(0) / HOUR, (until - 1) / HOUR);
    (u32::MAX << first) & (u32::MAX >> (31 - last))
}

const _: () = assert!(DEPARTURES_UNTIL <= 32 * HOUR);

impl<'a> Worker<'a> {
    fn new(job: &Assigning<'a>) -> Self {
        Self {
            labels: job.router.labels(),
            found: Vec::new(),
            choices: Vec::new(),
            choice_of: Vec::new(),
            riders: Vec::new(),
            paths: FxHashMap::default(),
            ids: Vec::new(),
            texts: Texts::default(),
            intervals: Vec::new(),
            candidates: Vec::new(),
            shares: Vec::new(),
            splits: Vec::new(),
            entering: Vec::new(),
            sums: Vec::new(),
            first_waits: FirstWaits::default(),
            histograms: job.loads.iter().map(|_| WaitHistogram::new()).collect(),
        }
    }

    /// Assigns `origin`'s `rows` on each date. Each date's rows are sorted by destination and hour.
    fn assign(&mut self, job: &Assigning<'a>, origin: ComplexId, rows: &[&[OdRow]]) -> OriginPaths {
        let mut days: Vec<(Vec<PathRow>, Unassigned)> =
            rows.iter().map(|_| Default::default()).collect();
        // The hours in which each destination has riders on any date.
        let mut destinations: Vec<(ComplexId, u32)> = Vec::new();
        for rows in rows {
            for rows in rows.chunk_by(|a, b| a.destination == b.destination) {
                let hours = rows.iter().fold(0, |hours, r| hours | 1 << r.hour);
                destinations.push((rows[0].destination, hours));
            }
        }
        destinations.sort_unstable();
        destinations.dedup_by(|next, kept| {
            let same = next.0 == kept.0;
            if same {
                kept.1 |= next.1;
            }
            same
        });
        let origin_stops = stops_of(job.complexes, origin);
        let targets: Vec<&[StopIdx]> = destinations
            .iter()
            .map(|&(d, _)| match origin_stops {
                [] => &[],
                _ => stops_of(job.complexes, d),
            })
            .collect();

        self.labels.reset();
        // Route on into the next date's early trips, for riders who enter late.
        self.labels.range(
            origin_stops,
            SERVICE_DAY_START,
            DEPARTURES_UNTIL,
            &Targets::new(job.tt, &targets),
            &mut self.found,
        );
        self.choices.clear();
        self.choice_of.clear();
        self.choice_of.resize(self.labels.reaches().len(), NONE);
        self.riders.clear();
        self.paths.clear();
        self.ids.clear();
        self.first_waits.start(rows.len());

        let mut rest: Vec<&[OdRow]> = rows.to_vec();
        for (t, (&(destination, hours), stops)) in destinations.iter().zip(&targets).enumerate() {
            self.set_intervals(job, t, hours);
            self.set_splits(job, hours);
            for (day, rest) in rest.iter_mut().enumerate() {
                let end = rest.partition_point(|r| r.destination == destination);
                let (rows, later) = rest.split_at(end);
                *rest = later;
                let (paths, unassigned) = &mut days[day];
                let riders = || rows.iter().map(|r| r.riders.to_f64()).sum::<f64>();
                if origin_stops.is_empty() || stops.is_empty() {
                    unassigned.no_stops += riders();
                } else if self.found[t].is_empty() {
                    unassigned.unreachable += riders();
                } else {
                    let first = paths.len();
                    self.assign_rows(job, day, rows, paths, unassigned);
                    // Sort by path and then hour, so each path's hours are together.
                    // Neighboring rows then repeat the same path id, rides, and walk,
                    // which compress to almost nothing.
                    paths[first..].sort_unstable_by_key(|p| (p.path, p.hour));
                }
            }
        }
        self.add_loads(job.loads);
        OriginPaths {
            days,
            texts: std::mem::take(&mut self.texts),
        }
    }

    /// Sets `intervals` for destination `t`, keeping only those that overlap `needed`,
    /// the hours that have riders.
    fn set_intervals(&mut self, job: &Assigning<'a>, t: usize, needed: u32) {
        self.intervals.clear();
        self.candidates.clear();
        // Move the list out instead of borrowing it, because making choices borrows the rest of `self`.
        let found = std::mem::take(&mut self.found[t]);
        // The latest journey seen for each number of rides.
        // It's the earliest-arriving one that departs at or after the current departure,
        // since the profile dropped any journey that arrives no earlier than a later-departing one.
        let mut latest = vec![NONE; job.router.max_rides() + 1];
        let mut departures = found.chunk_by(|a, b| a.depart == b.depart).peekable();
        while let Some(journeys) = departures.next() {
            for j in journeys {
                latest[usize::from(j.rides)] = j.reach;
            }
            let until = journeys[0].depart;
            let after = departures.peek().map_or(Secs::MIN, |next| next[0].depart);
            if hours(after, until) & needed == 0 {
                continue;
            }
            // Keep the Pareto set over (arrival, rides):
            // each journey kept must arrive before every kept journey with fewer rides.
            let first = self.candidates.len() as u32;
            let mut fewer = Secs::MAX;
            for &reach in latest.iter().filter(|&&reach| reach != NONE) {
                let arrive = self.labels.reaches()[reach as usize].arrive;
                if arrive < fewer {
                    fewer = arrive;
                    let choice = self.choice(job, reach);
                    self.candidates.push(choice);
                }
            }
            self.intervals.push(Interval {
                after,
                until,
                first,
                end: self.candidates.len() as u32,
            });
        }
        self.found[t] = found;
    }

    /// The choice for the journey that ends with `reach`, creating it if needed.
    fn choice(&mut self, job: &Assigning<'a>, reach: u32) -> ChoiceIdx {
        let known = self.choice_of[reach as usize];
        if known != NONE {
            return known;
        }
        let Reach {
            ride,
            arrive,
            before,
            walked_from,
        } = self.labels.reaches()[reach as usize];
        let tt = job.tt;
        let before = match before {
            NONE => NONE,
            before => self.choice(job, before),
        };
        let depart = ride.depart(tt);
        let board_stop = ride.board_stop(tt);
        let (mut walk, mut exits, mut walked) = (0, 0, None);
        if walked_from != NONE {
            walk = footpath(tt, walked_from, board_stop);
            exits = tt
                .exits
                .get(&(walked_from, board_stop))
                .copied()
                .unwrap_or(0);
            if !tt.same_station(walked_from, board_stop) {
                walked = Some((walked_from, board_stop));
            }
        } else if before != NONE {
            walk = tt.min_change[board_stop as usize];
        }
        // A walk within a station doesn't count as walking to the platform,
        // as if the station were a single stop.
        let walk_in = walked.map_or(0, |_| walk);
        let station = |s: StopIdx| job.names.stations[s as usize].0;
        let number = job
            .names
            .line(&ride)
            .number(ride.board_pos, ride.alight_pos);
        // Station indices must fit in 16 bits. `Names` numbers them, and the MTA has ~500.
        let walked_key = walked.map_or(NONE, |(a, b)| {
            assert!(station(a) < 1 << 16 && station(b) < (1 << 16) - 1);
            station(a) << 16 | station(b)
        });
        let choice = match before {
            NONE => {
                let platform = job.loads[0].platform(ride.pattern, ride.board_pos);
                Choice {
                    before,
                    path: self.path(NONE, walked_key, number),
                    rides: 1,
                    exits,
                    arrive,
                    in_vehicle: arrive - depart,
                    walk,
                    first: depart - walk,
                    walk_in,
                    first_platform: self.first_waits.index(platform),
                    first_depart: depart,
                    ride,
                    walked,
                }
            }
            _ => {
                let b = self.choices[before as usize].clone();
                Choice {
                    before,
                    path: self.path(b.path, walked_key, number),
                    rides: b.rides + 1,
                    exits: b.exits + exits,
                    arrive,
                    in_vehicle: b.in_vehicle + arrive - depart,
                    walk: b.walk + walk,
                    ride,
                    walked,
                    ..b
                }
            }
        };
        let index = u32::try_from(self.choices.len()).expect("under 2^32 choices");
        self.choices.push(choice);
        self.riders.resize(self.riders.len() + job.loads.len(), 0);
        self.choice_of[reach as usize] = index;
        index
    }

    /// The number for the path made of the path `before` (`NONE` for none),
    /// then the walk `walked`, given by stations, then the ride `number`.
    fn path(&mut self, before: u32, walked: u32, number: u32) -> u32 {
        let next = self.ids.len() as u32;
        let path = *self.paths.entry((before, walked, number)).or_insert(next);
        if path == next {
            self.ids.push(NONE);
        }
        path
    }

    /// The id of the path `path` among this origin's paths, writing its text the first time.
    /// Different journeys can be written the same,
    /// e.g. when two patterns of a route call at the same stops.
    /// Only paths with riders get their text written.
    fn path_id(&mut self, names: &Names, path: u32, choice: ChoiceIdx) -> PathId {
        if self.ids[path as usize] == NONE {
            self.ids[path as usize] = self.texts.ends.len() as u32;
            self.write_text(names, choice);
            self.texts.end();
        }
        PathId(self.ids[path as usize])
    }

    fn write_text(&mut self, names: &Names, choice: ChoiceIdx) {
        let c = &self.choices[choice as usize];
        let (ride, walked, before) = (c.ride, c.walked, c.before);
        if before != NONE {
            self.write_text(names, before);
            self.texts.text += " | ";
        }
        let text = &mut self.texts.text;
        if let Some((from, to)) = walked {
            let id = |s: StopIdx| names.stations[s as usize].1;
            for part in ["walk ", id(from), ">", id(to), " | "] {
                *text += part;
            }
        }
        let line = names.line(&ride);
        *text += line.route;
        text.push(' ');
        *text += line.ride(ride.board_pos.into(), ride.alight_pos.into());
    }

    /// Sets `splits` to the split of each hour in `hours`, using `intervals`.
    fn set_splits(&mut self, job: &Assigning<'a>, hours: u32) {
        self.splits.clear();
        self.entering.clear();
        self.sums.clear();
        // `intervals[..left]` are the intervals that end after the hour starts. The earliest is last.
        let mut left = self.intervals.len();
        let mut rest = hours;
        while rest != 0 {
            let hour = rest.trailing_zeros() as u8;
            rest &= rest - 1;
            let (start, end) = (Secs::from(hour) * HOUR, Secs::from(hour + 1) * HOUR);
            while left > 0 && self.intervals[left - 1].until <= start {
                left -= 1;
            }
            let assigned = self.split_hour(job, left, start, end);
            self.splits.push(HourSplit {
                hour,
                entering_end: self.entering.len(),
                sums_end: self.sums.len(),
                assigned,
            });
        }
    }

    /// Appends one hour's split to `entering` and `sums`, and returns the share of riders assigned.
    fn split_hour(&mut self, job: &Assigning<'a>, left: usize, start: Secs, end: Secs) -> f64 {
        let first_sum = self.sums.len();
        let mut assigned = 0.0;
        for interval in self.intervals[..left].iter().rev() {
            let (lo, hi) = (interval.after.max(start), interval.until.min(end));
            if lo >= hi {
                break;
            }
            let weight = f64::from(hi - lo) / f64::from(HOUR);
            let mid = f64::from(lo + hi) / 2.0;
            assigned += weight;
            let candidates = &self.candidates[interval.first as usize..interval.end as usize];
            // Riders entering anywhere in `(after, until]` choose as a rider entering at `until` would,
            // which is the departure that ends the interval.
            let choices = candidates.iter().map(|&c| &self.choices[c as usize]);
            shares_into(choices, interval.until, job.config, &mut self.shares);
            for (&choice, &s) in candidates.iter().zip(&self.shares) {
                let c = &self.choices[choice as usize];
                let share = weight * s;
                self.entering.push(Entering {
                    choice,
                    lo,
                    hi,
                    share,
                    walk_in: c.walk_in,
                    first_platform: c.first_platform,
                    first_depart: c.first_depart,
                    total_wait: c.arrive - c.in_vehicle - c.walk,
                    first_wait: c.first,
                });
                let known = self.sums[first_sum..].iter().position(|a| a.path == c.path);
                let sum = match known {
                    Some(i) => &mut self.sums[first_sum + i],
                    None => {
                        self.sums.push(Sum {
                            path: c.path,
                            choice,
                            rides: c.rides,
                            share: 0.0,
                            wait: 0.0,
                            in_vehicle: 0.0,
                            walk: 0.0,
                        });
                        self.sums.last_mut().expect("just pushed")
                    }
                };
                sum.share += share;
                sum.wait += share * (f64::from(c.arrive) - mid - f64::from(c.in_vehicle + c.walk));
                sum.in_vehicle += share * f64::from(c.in_vehicle);
                sum.walk += share * f64::from(c.walk);
            }
        }
        assigned
    }

    /// Assigns one destination's `rows` on date `day`, hour by hour, using each hour's split in `splits`,
    /// and appends the resulting paths to `paths`.
    fn assign_rows(
        &mut self,
        job: &Assigning<'a>,
        day: usize,
        rows: &[OdRow],
        paths: &mut Vec<PathRow>,
        unassigned: &mut Unassigned,
    ) {
        let mut rows = rows.iter().peekable();
        let (mut entering, mut sum) = (0, 0);
        for i in 0..self.splits.len() {
            let split = self.splits[i];
            let (first_entering, first_sum) = (entering, sum);
            (entering, sum) = (split.entering_end, split.sums_end);
            while let Some(row) = rows.next_if(|r| r.hour == split.hour) {
                let riders = row.riders.to_f64();
                self.count(
                    job.loads.len(),
                    day,
                    row.hour,
                    riders,
                    first_entering..entering,
                );
                unassigned.no_departure += riders * (1.0 - split.assigned);
                for s in first_sum..sum {
                    let a = &self.sums[s];
                    let (path, choice) = (a.path, a.choice);
                    let path = self.path_id(job.names, path, choice);
                    let a = &self.sums[s];
                    paths.push(PathRow {
                        hour: row.hour,
                        origin: row.origin,
                        destination: row.destination,
                        path,
                        rides: a.rides,
                        riders: Riders::from_f64(a.share * riders),
                        wait: (a.wait / a.share).round() as u32,
                        in_vehicle: (a.in_vehicle / a.share).round() as u32,
                        walk: (a.walk / a.share).round() as u32,
                    });
                }
            }
        }
        debug_assert!(rows.next().is_none(), "a row in an hour with no split");
    }

    /// Counts `riders` entering in `hour` on date `day`, one of `days` dates.
    /// It splits them over the choices in `self.entering[entering]`,
    /// and counts them as waiting for each choice's first train.
    fn count(&mut self, days: usize, day: usize, hour: u8, riders: f64, entering: Range<usize>) {
        let histogram = &mut self.histograms[day];
        for e in &self.entering[entering] {
            let nano = (e.share * riders * NANO).round() as u64;
            if nano == 0 {
                continue;
            }
            self.riders[e.choice as usize * days + day] += nano;
            let nano = i64::try_from(nano).expect("under 2^63 billionths");
            let (steps, slopes) = self.first_waits.counts(e.first_platform, day);
            let (from, to) = (e.lo + e.walk_in, e.hi + e.walk_in);
            ramp(steps, slopes, from, to, e.first_depart, nano);
            // Each rider entering at `t` waits `w - t`, where `w` is `total_wait` or `first_wait`,
            // so their waits are spread evenly from `w - hi` to `w - lo`.
            for (kind, w) in [
                (WaitKind::Total, e.total_wait),
                (WaitKind::FirstPlatform, e.first_wait),
            ] {
                histogram.spread(kind, hour, w - e.hi, w - e.lo, nano);
            }
        }
    }

    /// Adds every choice's riders to its trains' loads and its platforms' waits.
    /// Each choice adds its riders only to its last ride, then passes them on to the previous choice,
    /// so a ride that many journeys start with is added just once.
    fn add_loads(&mut self, loads: &[TripLoads]) {
        let days = loads.len();
        for i in (0..self.choices.len()).rev() {
            let c = &self.choices[i];
            for (day, loads) in loads.iter().enumerate() {
                let nano = self.riders[i * days + day];
                if nano == 0 {
                    continue;
                }
                loads.add(&c.ride, nano);
                if c.before == NONE {
                    continue;
                }
                self.riders[c.before as usize * days + day] += nano;
                // Transferring riders wait from the time they reach the next platform.
                let walk = c.walked.map_or(0, |(a, b)| footpath(loads.tt, a, b));
                let ready = self.choices[c.before as usize].arrive + walk;
                let platform = loads.platform(c.ride.pattern, c.ride.board_pos);
                let nano = i64::try_from(nano).expect("under 2^63 billionths");
                loads
                    .waits
                    .wait(platform, ready, c.ride.depart(loads.tt), nano);
            }
        }
        self.first_waits.flush(loads);
    }
}

/// Adds `nano` riders who reach a platform at an even rate from `from` to `to`,
/// and who all wait until `until`.
/// The counts are stored as per-minute differences:
/// `steps` changes the count from its minute on,
/// and `slopes` changes how fast the count rises each minute from its minute on.
fn ramp(steps: &mut [i64], slopes: &mut [i64], from: Secs, to: Secs, until: Secs, nano: i64) {
    let to = to.min(until);
    let (a, b) = (minute(from), minute(to));
    if a >= b {
        if to < until {
            steps[minute(to)] += nano;
            steps[minute(until)] -= nano;
        }
        return;
    }
    let minutes = (b - a) as i64;
    let slope = nano / minutes;
    slopes[a] += slope;
    slopes[b] -= slope;
    // Add the remainder from rounding the slope, so that all the riders are counted from `to` on.
    steps[b] += nano - slope * minutes;
    steps[minute(until)] -= nano;
}

/// Sets `shares` to the share of each of `choices`,
/// using a logit model over generalized cost for a rider entering at `t`.
fn shares_into<'c>(
    choices: impl ExactSizeIterator<Item = &'c Choice>,
    t: Secs,
    config: &Config,
    shares: &mut Vec<f64>,
) {
    shares.clear();
    // Usually there's only one choice.
    if choices.len() == 1 {
        shares.push(1.0);
        return;
    }
    let cost = |o: &Choice| {
        let wait = (o.arrive - t - o.in_vehicle - o.walk) as f64;
        (o.in_vehicle as f64 + config.wait_weight * wait + config.walk_weight * o.walk as f64)
            / 60.0
            + config.transfer_penalty_min * f64::from(o.rides - 1)
            + config.fare_gate_penalty_min * f64::from(o.exits)
    };
    // `shares` holds each choice's cost first, then its weight, and finally its share.
    shares.extend(choices.map(cost));
    let min = shares.iter().copied().fold(f64::INFINITY, f64::min);
    for s in shares.iter_mut() {
        *s = (-config.logit_scale_per_min * (*s - min)).exp();
    }
    let sum: f64 = shares.iter().sum();
    for s in shares.iter_mut() {
        *s /= sum;
    }
}

/// The precision of riders in the path Parquet, matching the OD Parquet's `DECIMAL(9,4)`.
const RIDERS_PRECISION: u8 = 9;

/// The rows per row group of the path Parquets. A group ends with the origin that reaches this count.
/// This gives a few groups per thread, which can be encoded, and read by DuckDB, independently.
const ROW_GROUP_SIZE: usize = 1 << 18;

/// Writes path rows as zstd Parquet, with `metadata` as its key-value metadata.
///
/// Riders are stored like the OD Parquet's `DECIMAL(9,4)`, and times in whole seconds.
/// As `f64`s, a split rider count or an averaged time would use every bit,
/// which barely compresses.
/// There is no share or total time column:
/// the share is the riders divided by the OD row's riders, and the total is the sum of the times.
/// Paths are stored as their `path_id`s.
/// `write_path_texts` writes their texts once for all the dates routed together.
pub fn write_paths(
    out: &Path,
    paths: &DayPaths,
    date: jiff::civil::Date,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::{
        ArrayRef, Decimal128Array, RecordBatch, StringArray, UInt8Array, UInt16Array, UInt32Array,
    };

    let batch = |paths: &[Vec<PathRow>]| -> Result<RecordBatch> {
        let n = paths.iter().map(Vec::len).sum();
        let u8s = |f: fn(&PathRow) -> u8| -> ArrayRef {
            Arc::new(UInt8Array::from_iter_values(paths.iter().flatten().map(f)))
        };
        let u32s = |f: fn(&PathRow) -> u32| -> ArrayRef {
            Arc::new(UInt32Array::from_iter_values(paths.iter().flatten().map(f)))
        };
        let riders = paths.iter().flatten().map(|p| i128::from(p.riders.0));
        let riders = Decimal128Array::from_iter_values(riders)
            .with_precision_and_scale(RIDERS_PRECISION, Riders::SCALE)?;
        Ok(RecordBatch::try_from_iter([
            (
                "year",
                Arc::new(UInt16Array::from(vec![date.year() as u16; n])) as ArrayRef,
            ),
            (
                "month",
                Arc::new(UInt8Array::from(vec![date.month() as u8; n])),
            ),
            (
                "day_of_week",
                Arc::new(StringArray::from(vec![crate::od::day_of_week(date); n])),
            ),
            ("hour", u8s(|p| p.hour)),
            ("origin", u32s(|p| p.origin.into())),
            ("destination", u32s(|p| p.destination.into())),
            ("path_id", u32s(|p| p.path.0)),
            ("rides", u8s(|p| p.rides)),
            ("riders", Arc::new(riders)),
            ("wait_s", u32s(|p| p.wait)),
            ("in_vehicle_s", u32s(|p| p.in_vehicle)),
            ("walk_s", u32s(|p| p.walk)),
        ])?)
    };
    // Use delta encoding for columns where consecutive rows have close values,
    // given how `Worker::assign` sorts them.
    // That includes in-vehicle times, but not waits or walks, which delta encoding made bigger.
    // It also includes riders, which comes out ~7% smaller than plain encoding
    // (byte stream split was smaller still, but DuckDB only reads it for floats).
    let mut props = properties(metadata, zstd_level)?;
    for column in [
        "hour",
        "destination",
        "path_id",
        "rides",
        "riders",
        "in_vehicle_s",
    ] {
        props = props.set_column_encoding(column.into(), Encoding::DELTA_BINARY_PACKED);
    }
    let groups = row_groups(&paths.by_origin, Vec::len);
    write_row_groups(
        out,
        batch(&[])?.schema(),
        props.build(),
        &groups,
        |origins| batch(origins),
    )
}

/// Writes each path's riders over the whole day as zstd Parquet,
/// split by whether they enter on the path's date (`next_day` 0) or the next day (1),
/// since the two have their own fare evasion rates and OD slices.
/// That's everything needed to sum over paths,
/// in a third of the rows of `write_paths` and a sixth of the bytes.
pub fn write_path_riders(
    out: &Path,
    paths: &DayPaths,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::{ArrayRef, Decimal128Array, RecordBatch, UInt8Array, UInt32Array};

    let next_day = |p: &PathRow| p.hour >= 24;
    let same = |a: &PathRow, b: &PathRow| {
        (a.destination, a.path, next_day(a)) == (b.destination, b.path, next_day(b))
    };
    let batch = |origins: &[Vec<PathRow>]| -> Result<RecordBatch> {
        // `Worker::assign` leaves each path's rows together, ordered by hour.
        let sums: Vec<(&PathRow, u32)> = origins
            .iter()
            .flat_map(|rows| rows.chunk_by(same))
            .map(|rows| (&rows[0], rows.iter().map(|p| p.riders.0).sum()))
            .collect();
        let u32s = |f: fn(&PathRow) -> u32| -> ArrayRef {
            Arc::new(UInt32Array::from_iter_values(
                sums.iter().map(|(p, _)| f(p)),
            ))
        };
        let next_days = sums.iter().map(|(p, _)| u8::from(next_day(p)));
        let riders = sums.iter().map(|&(_, riders)| i128::from(riders));
        let riders = Decimal128Array::from_iter_values(riders)
            .with_precision_and_scale(RIDERS_PRECISION, Riders::SCALE)?;
        Ok(RecordBatch::try_from_iter([
            (
                "next_day",
                Arc::new(UInt8Array::from_iter_values(next_days)) as ArrayRef,
            ),
            ("origin", u32s(|p| p.origin.into())),
            ("destination", u32s(|p| p.destination.into())),
            ("path_id", u32s(|p| p.path.0)),
            ("riders", Arc::new(riders)),
        ])?)
    };
    let mut props = properties(metadata, zstd_level)?;
    for column in ["destination", "path_id", "riders"] {
        props = props.set_column_encoding(column.into(), Encoding::DELTA_BINARY_PACKED);
    }
    let groups = row_groups(&paths.by_origin, Vec::len);
    write_row_groups(
        out,
        batch(&[])?.schema(),
        props.build(),
        &groups,
        |origins| batch(origins),
    )
}

/// Splits `items`, where `len` gives each one's rows, into runs.
/// Every run but the last has at least `ROW_GROUP_SIZE` rows.
fn row_groups<T>(items: &[T], len: impl Fn(&T) -> usize) -> Vec<&[T]> {
    let (mut groups, mut first, mut rows) = (Vec::new(), 0, 0);
    for (i, item) in items.iter().enumerate() {
        rows += len(item);
        if rows >= ROW_GROUP_SIZE {
            groups.push(&items[first..=i]);
            (first, rows) = (i + 1, 0);
        }
    }
    if rows > 0 {
        groups.push(&items[first..]);
    }
    groups
}

/// Writes `groups` as the row groups of a Parquet file.
/// `batch` builds each group, and each is encoded on its own thread,
/// with no more groups in progress at once than there are threads.
/// On a single thread, encoding took longer than routing.
fn write_row_groups<T: Sync>(
    out: &Path,
    schema: arrow_schema::SchemaRef,
    props: WriterProperties,
    groups: &[T],
    batch: impl Fn(&T) -> Result<arrow_array::RecordBatch> + Sync,
) -> Result<()> {
    let writer = ArrowWriter::try_new(create(out)?, std::sync::Arc::clone(&schema), Some(props))?;
    let (mut writer, factory) = writer.into_serialized_writer()?;
    for (n, some) in groups.chunks(rayon::current_num_threads()).enumerate() {
        let first = n * rayon::current_num_threads();
        let encoded: Vec<Vec<ArrowColumnChunk>> = some
            .par_iter()
            .enumerate()
            .map(|(i, group)| -> Result<_> {
                let batch = batch(group)?;
                let mut columns = factory.create_column_writers(first + i)?;
                let mut next = columns.iter_mut();
                for (field, column) in schema.fields().iter().zip(batch.columns()) {
                    for leaf in compute_leaves(field, column)? {
                        next.next()
                            .expect("a writer per leaf column")
                            .write(&leaf)?;
                    }
                }
                let close = |c: ArrowColumnWriter| Ok(c.close()?);
                columns.into_iter().map(close).collect()
            })
            .collect::<Result<_>>()?;
        for columns in encoded {
            let mut group = writer.next_row_group()?;
            for column in columns {
                column.append_to_row_group(&mut group)?;
            }
            group.close()?;
        }
    }
    writer.close()?;
    Ok(())
}

/// Writes the text of every path, with columns `path_id` and `path`,
/// for the path Parquets of each date assigned with these paths.
pub fn write_path_texts(
    out: &Path,
    texts: &PathTexts,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::builder::StringBuilder;
    use arrow_array::{ArrayRef, RecordBatch, UInt32Array};
    use arrow_schema::{DataType, Field, Schema};

    let schema = Arc::new(Schema::new(vec![
        Field::new("path_id", DataType::UInt32, false),
        Field::new("path", DataType::Utf8, false),
    ]));
    let props = properties(metadata, zstd_level)?
        // Ids count up by 1, so their deltas compress to almost nothing.
        .set_column_encoding("path_id".into(), Encoding::DELTA_BINARY_PACKED)
        .build();
    let groups = row_groups(&texts.origins, |(_, texts)| texts.ends.len());
    write_row_groups(out, Arc::clone(&schema), props, &groups, |origins| {
        let n = origins.iter().map(|(_, t)| t.ends.len()).sum();
        let bytes = origins.iter().map(|(_, t)| t.text.len()).sum();
        // Allocate the full size up front, so the builder doesn't grow (and copy) as it fills.
        let mut builder = StringBuilder::with_capacity(n, bytes);
        for (_, texts) in *origins {
            for i in 0..texts.ends.len() {
                builder.append_value(texts.get(i));
            }
        }
        let first = origins[0].0.0;
        Ok(RecordBatch::try_new(
            Arc::clone(&schema),
            vec![
                Arc::new(UInt32Array::from_iter_values(first..first + n as u32)) as ArrayRef,
                Arc::new(builder.finish()),
            ],
        )?)
    })
}

/// Writes the riders on each train at each of its stops as zstd Parquet.
/// The columns are the trip ID (from `trip_ids`, listed by pattern, for this date),
/// the route, the direction, and the service date the trip runs on, relative to the timetable's.
/// Then each stop's position and GTFS parent stop ID (e.g. `127`; `direction_id` gives the direction),
/// its scheduled arrival and departure
/// (in seconds from noon less 12h on the timetable's date),
/// the riders boarding and alighting there, and the riders on board as the train leaves.
/// Riders are summed exactly in billionths, so every trip's load ends at exactly 0,
/// which this function checks.
pub fn write_trips(
    out: &Path,
    tt: &Timetable,
    trip_ids: &[Vec<String>],
    loads: &TripLoads,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::builder::{
        Float64Builder, Int8Builder, Int32Builder, StringBuilder, UInt8Builder, UInt16Builder,
    };
    use arrow_array::{ArrayRef, RecordBatch};
    use arrow_schema::{DataType, Field, Schema};

    let schema = Arc::new(Schema::new(vec![
        Field::new("trip_id", DataType::Utf8, false),
        Field::new("route_id", DataType::Utf8, false),
        Field::new("direction_id", DataType::UInt8, true),
        Field::new("day", DataType::Int8, false),
        Field::new("stop_sequence", DataType::UInt16, false),
        Field::new("stop_id", DataType::Utf8, false),
        Field::new("arrival", DataType::Int32, false),
        Field::new("departure", DataType::Int32, false),
        Field::new("boardings", DataType::Float64, false),
        Field::new("alightings", DataType::Float64, false),
        Field::new("load", DataType::Float64, false),
    ]));
    let (mut trip, mut route, mut direction, mut day) = (
        StringBuilder::new(),
        StringBuilder::new(),
        UInt8Builder::new(),
        Int8Builder::new(),
    );
    let (mut seq, mut stop, mut arrival, mut departure) = (
        UInt16Builder::new(),
        StringBuilder::new(),
        Int32Builder::new(),
        Int32Builder::new(),
    );
    let (mut on, mut off, mut load) = (
        Float64Builder::new(),
        Float64Builder::new(),
        Float64Builder::new(),
    );
    for (p, (pattern, ids)) in tt.patterns.iter().zip(trip_ids).enumerate() {
        anyhow::ensure!(ids.len() == pattern.trips.len(), "a trip ID per trip");
        for (t, (times, id)) in pattern.trips.iter().zip(ids).enumerate() {
            let mut aboard: i128 = 0;
            for (k, (&s, &(arrive, depart))) in pattern.stops.iter().zip(&times.times).enumerate() {
                let (boarded, alighted) = loads.at(p, t, k);
                aboard += i128::from(boarded) - i128::from(alighted);
                anyhow::ensure!(aboard >= 0, "{id}: fewer riders than alight at {k}");
                trip.append_value(id);
                route.append_value(&pattern.route_id);
                direction.append_option(pattern.direction_id);
                day.append_value(times.day);
                seq.append_value(u16::try_from(k)?);
                stop.append_value(&tt.stops[s as usize].station);
                arrival.append_value(arrive);
                departure.append_value(depart);
                on.append_value(boarded as f64 / NANO);
                off.append_value(alighted as f64 / NANO);
                load.append_value(aboard as f64 / NANO);
            }
            anyhow::ensure!(
                aboard == 0,
                "{id}: {aboard} billionths still aboard at its end"
            );
        }
    }
    let batch = RecordBatch::try_new(
        Arc::clone(&schema),
        vec![
            Arc::new(trip.finish()) as ArrayRef,
            Arc::new(route.finish()),
            Arc::new(direction.finish()),
            Arc::new(day.finish()),
            Arc::new(seq.finish()),
            Arc::new(stop.finish()),
            Arc::new(arrival.finish()),
            Arc::new(departure.finish()),
            Arc::new(on.finish()),
            Arc::new(off.finish()),
            Arc::new(load.finish()),
        ],
    )?;
    let props = properties(metadata, zstd_level)?.build();
    let mut writer = ArrowWriter::try_new(create(out)?, schema, Some(props))?;
    writer.write(&batch)?;
    writer.close()?;
    Ok(())
}

/// Writes the riders waiting to board at the start of each minute to `out`, by where they board.
/// Where they board is given by the route, `direction_id`, GTFS parent stop ID,
/// and the next stop's ID, which together identify the platform.
/// The other columns are the minute on the service day's clock (240 is 4 AM)
/// and the number of riders waiting.
/// Riders starting their trip wait from when they enter, spread evenly over their hour.
/// Transferring riders wait from when their last train reaches the stop,
/// or from when they finish walking to it.
pub fn write_platform_waits(
    out: &Path,
    tt: &Timetable,
    loads: &TripLoads,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::builder::{Float64Builder, StringBuilder, UInt8Builder, UInt16Builder};
    use arrow_array::{ArrayRef, RecordBatch};
    use arrow_schema::{DataType, Field, Schema};

    let schema = Arc::new(Schema::new(vec![
        Field::new("route_id", DataType::Utf8, false),
        Field::new("direction_id", DataType::UInt8, true),
        Field::new("stop_id", DataType::Utf8, false),
        Field::new("next_stop", DataType::Utf8, false),
        Field::new("minute", DataType::UInt16, false),
        Field::new("riders", DataType::Float64, false),
    ]));
    let (mut route, mut direction, mut stop, mut next) = (
        StringBuilder::new(),
        UInt8Builder::new(),
        StringBuilder::new(),
        StringBuilder::new(),
    );
    let (mut minute, mut riders) = (UInt16Builder::new(), Float64Builder::new());
    for (p, k, m, nano) in loads.waits() {
        let id = |k: usize| &tt.stops[p.stops[k] as usize].station;
        anyhow::ensure!(nano > 0, "{nano} billionths waiting at {}", id(k));
        route.append_value(&p.route_id);
        direction.append_option(p.direction_id);
        stop.append_value(id(k));
        next.append_value(id(k + 1));
        minute.append_value(u16::try_from(m)?);
        riders.append_value(nano as f64 / NANO);
    }
    let batch = RecordBatch::try_new(
        Arc::clone(&schema),
        vec![
            Arc::new(route.finish()) as ArrayRef,
            Arc::new(direction.finish()),
            Arc::new(stop.finish()),
            Arc::new(next.finish()),
            Arc::new(minute.finish()),
            Arc::new(riders.finish()),
        ],
    )?;
    let props = properties(metadata, zstd_level)?.build();
    let mut writer = ArrowWriter::try_new(create(out)?, schema, Some(props))?;
    writer.write(&batch)?;
    writer.close()?;
    Ok(())
}

/// Writes the wait histogram of `loads` as zstd Parquet, with `metadata` as its key-value metadata.
/// It shows how long the riders entering each `hour` wait, for each `kind`.
/// Each bin is `WAIT_BIN` seconds wide, starts at `bin_s`, and has its riders' mean wait, `mean_s`,
/// so a mean taken across bins is exact.
/// Riders waiting `WAIT_SECS` or longer are all in the one bin starting there.
pub fn write_wait_histogram(
    out: &Path,
    loads: &TripLoads,
    metadata: Vec<(String, String)>,
    zstd_level: i32,
) -> Result<()> {
    use std::sync::Arc;

    use arrow_array::{ArrayRef, Float64Array, RecordBatch, StringArray, UInt8Array, UInt32Array};

    let bins = loads.wait_histogram();
    for b in &bins {
        anyhow::ensure!(
            b.riders > 0.0,
            "{} riders in a wait histogram's bin: {b:?}",
            b.riders
        );
    }
    let batch = RecordBatch::try_from_iter([
        (
            "hour",
            Arc::new(UInt8Array::from_iter_values(bins.iter().map(|b| b.hour))) as ArrayRef,
        ),
        (
            "kind",
            Arc::new(StringArray::from_iter_values(
                bins.iter().map(|b| b.kind.name()),
            )),
        ),
        (
            "bin_s",
            Arc::new(UInt32Array::from_iter_values(bins.iter().map(|b| b.start))),
        ),
        (
            "riders",
            Arc::new(Float64Array::from_iter_values(
                bins.iter().map(|b| b.riders),
            )),
        ),
        (
            "mean_s",
            Arc::new(Float64Array::from_iter_values(bins.iter().map(|b| b.mean))),
        ),
    ])?;
    let props = properties(metadata, zstd_level)?.build();
    let mut writer = ArrowWriter::try_new(create(out)?, batch.schema(), Some(props))?;
    writer.write(&batch)?;
    writer.close()?;
    Ok(())
}

/// Writes `columns` as a Parquet, compressed with `zstd` at its fastest level.
pub(crate) fn write_table(out: &Path, columns: Vec<(String, arrow_array::ArrayRef)>) -> Result<()> {
    let batch = arrow_array::RecordBatch::try_from_iter(columns)?;
    let props = properties(Vec::new(), 1)?.build();
    let mut writer = ArrowWriter::try_new(create(out)?, batch.schema(), Some(props))?;
    writer.write(&batch)?;
    writer.close()?;
    Ok(())
}

/// Creates the file `out`, and its directory if it's missing.
fn create(out: &Path) -> Result<std::fs::File> {
    if let Some(dir) = out.parent() {
        std::fs::create_dir_all(dir)?;
    }
    std::fs::File::create(out).with_context(|| format!("creating {}", out.display()))
}

/// The writer properties for the path Parquets, with `metadata` as their key-value metadata.
///
/// Compresses with zstd at `zstd_level`: use 1, the fastest, unless the files are to be kept.
/// Level 1 wrote a third faster than level 3, and the files were only ~1% bigger.
/// The path texts barely shrink until level 5:
/// September's are 21 MB at levels 1 to 4, 14.5 MB at level 6 (5 times as long to write),
/// and 13 MB at level 9 (10 times as long).
fn properties(metadata: Vec<(String, String)>, zstd_level: i32) -> Result<WriterPropertiesBuilder> {
    use parquet::file::metadata::KeyValue;
    use parquet::file::properties::EnabledStatistics;

    Ok(WriterProperties::builder()
        .set_compression(Compression::ZSTD(ZstdLevel::try_new(zstd_level)?))
        // Dictionary encoding hashed every value of every column,
        // which took ~40% of the writing time and made files only ~3% smaller than zstd alone.
        .set_dictionary_enabled(false)
        // Nothing uses the min and max of the path texts, and comparing every path's text took time.
        .set_column_statistics_enabled("path".into(), EnabledStatistics::None)
        .set_key_value_metadata(Some(
            metadata
                .into_iter()
                .map(|(k, v)| KeyValue::new(k, v))
                .collect(),
        )))
}

#[cfg(test)]
mod tests {
    use std::collections::{BTreeMap, HashMap, HashSet};

    use jiff::civil::Date;

    use super::*;
    use crate::gtfs::Feed;

    const STOPS: &str = "stop_id,stop_name\nA,A\nB,B\nC,C\nD,D\n";
    const CALENDAR: &str = "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\n\
        W,1,1,1,1,1,1,1,20250101,20251231\n";
    const NEUTRAL: Config = Config {
        wait_weight: 1.0,
        walk_weight: 1.0,
        transfer_penalty_min: 0.0,
        logit_scale_per_min: 0.2,
        transfers: Transfers::Gtfs,
        max_rides: DEFAULT_MAX_RIDES,
        fare_gate_penalty_min: DEFAULT_FARE_GATE_PENALTY_MIN,
        speeds: Speeds {
            walk_mph: 3.0,
            stairs_up_mph: 1.1,
            stairs_down_mph: 1.6,
            escalator_up_mph: 1.3,
            escalator_down_mph: 1.6,
        },
        cars: Cars {
            plan_share: 0.5,
            plan_sigma_m: 18.0,
        },
    };

    fn timetable(trips: &str, stop_times: &str, transfers: &str) -> Timetable {
        let files = HashMap::from([
            ("stops.txt", STOPS),
            ("trips.txt", trips),
            ("stop_times.txt", stop_times),
            ("calendar.txt", CALENDAR),
            ("transfers.txt", transfers),
        ]);
        let feed = Feed::load(&mut { files }).unwrap();
        Timetable::build(&feed, Date::new(2025, 9, 3).unwrap()).unwrap()
    }

    /// Complex `i` contains just stop `i`, and complex 9 has no stops.
    fn complexes(tt: &Timetable) -> Complexes {
        Complexes {
            stops: (0..tt.stops.len() as u32)
                .map(|s| (s as ComplexId, vec![s]))
                .chain([(9, vec![])])
                .collect(),
            unknown_stops: Vec::new(),
            unserved_stops: Vec::new(),
        }
    }

    fn row(origin: ComplexId, destination: ComplexId) -> OdRow {
        OdRow {
            hour: 8,
            origin,
            destination,
            riders: Riders::from_f64(60.0),
        }
    }

    const NO_TRANSFERS: &str = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n";

    #[test]
    fn riders_spread_over_departures_in_the_hour() {
        // Trains from A to C at 08:10 and 08:40. Riders entering after 08:40 have no train.
        let trips = "route_id,trip_id,service_id\n1,t1,W\n1,t2,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            t1,A,08:10:00,08:10:00,1\nt1,C,08:30:00,08:30:00,2\n\
            t2,A,08:40:00,08:40:00,1\nt2,C,09:00:00,09:00:00,2\n";
        let tt = timetable(trips, stop_times, NO_TRANSFERS);
        let (paths, texts, unassigned) = assign(&tt, &complexes(&tt), &[row(0, 2)], &NEUTRAL);

        assert_eq!(paths.len(), 1);
        let p = &paths[0];
        assert_eq!((&texts[p.path], p.rides), ("1 A>C", 1));
        assert_eq!(p.riders, Riders::from_f64(40.0));
        assert!((unassigned.no_departure - 20.0).abs() < 1e-9);
        // The average wait is 5 min for riders in the first 10 min, and 15 min for those in the next 30.
        assert_eq!(p.wait, (10 * 5 + 30 * 15) * 60 / 40);
        assert_eq!((p.in_vehicle, p.walk), (20 * 60, 0));
    }

    #[test]
    fn every_origins_path_texts_are_distinct() {
        // `write_path_texts` writes each text once, under one id, and readers rely on this:
        // `average_path_riders` joins each file's ids to the texts without removing duplicates.
        // Every origin rides the same 1 and 2 trains, so the paths share stretches of track,
        // and from B to D a rider takes either the 1 and then transfers, or just the 2.
        let trips = "route_id,trip_id,service_id\n1,a,W\n1,b,W\n2,c,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            a,A,08:00:00,08:00:00,1\na,B,08:05:00,08:05:00,2\na,C,08:10:00,08:10:00,3\n\
            b,A,08:30:00,08:30:00,1\nb,B,08:35:00,08:35:00,2\nb,C,08:40:00,08:40:00,3\n\
            c,B,08:06:00,08:06:00,1\nc,C,08:12:00,08:12:00,2\nc,D,08:20:00,08:20:00,3\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nC,C,2,60\n";
        let tt = timetable(trips, stop_times, transfers);
        let pairs = (0..4).flat_map(|o| (0..4).map(move |d| row(o, d)));
        let rows: Vec<OdRow> = pairs.filter(|r| r.origin != r.destination).collect();
        let (_, texts, _) = assign(&tt, &complexes(&tt), &rows, &NEUTRAL);
        let texts: Vec<&str> = texts.iter().collect();
        assert!(texts.len() > 3, "a few paths to compare: {texts:?}");
        let distinct: HashSet<&str> = texts.iter().copied().collect();
        assert_eq!(
            distinct.len(),
            texts.len(),
            "a text written twice: {texts:?}"
        );
    }

    /// The riders waiting at `stop` at each minute, according to `TripLoads::waits`.
    fn waits_at(tt: &Timetable, rows: &[OdRow], stop: &str) -> BTreeMap<usize, f64> {
        let loads = [TripLoads::new(tt)];
        assign_days(tt, &complexes(tt), &[rows], &NEUTRAL, &loads);
        loads[0]
            .waits()
            .filter(|&(p, k, ..)| tt.stops[p.stops[k] as usize].station == stop)
            .map(|(_, _, m, n)| (m, n as f64 / NANO))
            .collect()
    }

    #[test]
    fn riders_wait_from_entering_until_their_train() {
        // Trains from A to C at 08:10 and 08:40, with a rider entering each minute from 08:00.
        let trips = "route_id,trip_id,service_id\n1,t1,W\n1,t2,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            t1,A,08:10:00,08:10:00,1\nt1,C,08:30:00,08:30:00,2\n\
            t2,A,08:40:00,08:40:00,1\nt2,C,09:00:00,09:00:00,2\n";
        let tt = timetable(trips, stop_times, NO_TRANSFERS);
        let waits = waits_at(&tt, &[row(0, 2)], "A");
        let at = |h: usize, m: usize| waits.get(&(h * 60 + m)).copied().unwrap_or(0.0);
        assert!((at(8, 5) - 5.0).abs() < 1e-6);
        assert_eq!(at(8, 10), 0.0);
        assert!((at(8, 25) - 15.0).abs() < 1e-6);
        assert!((at(8, 39) - 29.0).abs() < 1e-6);
        assert_eq!(at(8, 40), 0.0);
        assert!(waits_at(&tt, &[row(0, 2)], "C").is_empty());
    }

    #[test]
    fn transfers_wait_from_their_last_train_until_their_next() {
        // The 2 reaches B at 08:20, and the 5 leaves it at 08:22.
        let trips = "route_id,trip_id,service_id\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            feeder,A,08:10:00,08:10:00,1\nfeeder,B,08:20:00,08:20:00,2\n\
            fast,B,08:22:00,08:22:00,1\nfast,C,08:30:00,08:30:00,2\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,60\n";
        let tt = timetable(trips, stop_times, transfers);
        let waits = waits_at(&tt, &[row(0, 2)], "B");
        // The 10 riders entering by 08:10.
        let ten = |m: usize| (waits[&(8 * 60 + m)] - 10.0).abs() < 1e-6;
        assert!(ten(20) && ten(21));
        assert_eq!(waits.keys().copied().collect::<Vec<_>>(), [500, 501]);
    }

    /// The paths for `rows`, and the wait histogram bins of `kind`, all of which must be in hour 8.
    fn wait_bins(tt: &Timetable, rows: &[OdRow], kind: WaitKind) -> (Vec<PathRow>, Vec<WaitBin>) {
        let loads = [TripLoads::new(tt)];
        let (days, _) = assign_days(tt, &complexes(tt), &[rows], &NEUTRAL, &loads);
        let paths = days[0].by_origin.concat();
        let bins: Vec<WaitBin> = loads[0]
            .wait_histogram()
            .into_iter()
            .filter(|b| b.kind == kind)
            .collect();
        assert!(bins.iter().all(|b| b.hour == 8), "{bins:?}");
        (paths, bins)
    }

    /// The total riders in `bins` and their mean wait.
    /// The means are accurate to within a millisecond, since each spread puts its rounding remainder
    /// in its first few seconds.
    fn riders_and_mean(bins: &[WaitBin]) -> (f64, f64) {
        let riders: f64 = bins.iter().map(|b| b.riders).sum();
        let mean = bins.iter().map(|b| b.riders * b.mean).sum::<f64>() / riders;
        (riders, mean)
    }

    #[test]
    fn wait_histogram_spreads_riders_evenly_over_their_waits() {
        // Same trains as in `riders_spread_over_departures_in_the_hour`:
        // A to C at 08:10 and 08:40.
        // The 10 riders entering by 08:10 wait 0 to 10 min, and the 30 entering after wait 0 to 30 min.
        let trips = "route_id,trip_id,service_id\n1,t1,W\n1,t2,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            t1,A,08:10:00,08:10:00,1\nt1,C,08:30:00,08:30:00,2\n\
            t2,A,08:40:00,08:40:00,1\nt2,C,09:00:00,09:00:00,2\n";
        let tt = timetable(trips, stop_times, NO_TRANSFERS);
        let (paths, total) = wait_bins(&tt, &[row(0, 2)], WaitKind::Total);
        assert_eq!(total.len(), 30 * 60 / WAIT_BIN);
        for b in &total {
            // There's 1/60 of a rider per second in each of the two ranges that cover a second of waiting.
            let each = if b.start < 600 { 2.0 } else { 1.0 } / 60.0;
            assert!((b.riders - each * WAIT_BIN as f64).abs() < 1e-6, "{b:?}");
            assert!((b.mean - (f64::from(b.start) + 5.0)).abs() < 1e-3, "{b:?}");
        }
        let (riders, mean) = riders_and_mean(&total);
        assert!((riders - 40.0).abs() < 1e-6);
        assert!((mean - f64::from(paths[0].wait)).abs() < 1e-3, "{mean}");
        // With only one ride, the only wait is on the first platform.
        let (_, first) = wait_bins(&tt, &[row(0, 2)], WaitKind::FirstPlatform);
        assert_eq!(
            first,
            total
                .iter()
                .map(|&b| WaitBin {
                    kind: WaitKind::FirstPlatform,
                    ..b
                })
                .collect::<Vec<_>>()
        );
    }

    #[test]
    fn wait_histogram_tells_the_first_platform_from_transfers() {
        // Same setup as `transfers_wait_from_their_last_train_until_their_next`.
        // The 10 riders entering by 08:10 wait 0 to 10 min for the 2,
        // then wait for the 5 at B: 2 min between trains, less the 1 min change time.
        let trips = "route_id,trip_id,service_id\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            feeder,A,08:10:00,08:10:00,1\nfeeder,B,08:20:00,08:20:00,2\n\
            fast,B,08:22:00,08:22:00,1\nfast,C,08:30:00,08:30:00,2\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,60\n";
        let tt = timetable(trips, stop_times, transfers);
        let (paths, total) = wait_bins(&tt, &[row(0, 2)], WaitKind::Total);
        let (_, first) = wait_bins(&tt, &[row(0, 2)], WaitKind::FirstPlatform);
        assert_eq!(paths.len(), 1);
        let (riders, mean) = riders_and_mean(&total);
        assert!((riders - 10.0).abs() < 1e-6);
        assert!((mean - 360.0).abs() < 1e-3, "{mean}");
        assert_eq!(paths[0].wait, 360);
        let (riders, mean) = riders_and_mean(&first);
        assert!((riders - 10.0).abs() < 1e-6);
        assert!((mean - 300.0).abs() < 1e-3, "{mean}");
        assert_eq!((total[0].start, total.last().unwrap().start), (60, 650));
        assert_eq!((first[0].start, first.last().unwrap().start), (0, 590));
    }

    #[test]
    fn wait_histogram_keeps_long_waits_exactly() {
        let mut histogram = WaitHistogram::new();
        let max = WAIT_SECS as Secs;
        // 3 riders from 10 s before the bins end to 20 s after.
        histogram.spread(WaitKind::Total, 8, max - 10, max + 20, 3_000_000_000);
        let bins = histogram.bins();
        assert_eq!(bins.len(), 2);
        assert_eq!(
            (bins[0].start, bins[1].start),
            ((WAIT_SECS - WAIT_BIN) as u32, WAIT_SECS as u32)
        );
        assert!((bins[0].riders - 1.0).abs() < 1e-9 && (bins[1].riders - 2.0).abs() < 1e-9);
        assert!((bins[0].mean - f64::from(max - 5)).abs() < 1e-6);
        assert!((bins[1].mean - f64::from(max + 10)).abs() < 1e-6);
    }

    #[test]
    fn logit_split_across_the_pareto_set() {
        // At 08:10 from A: the 1 to C by 08:50,
        // or the 2 to B, a 60s change, and the 5 to C by 08:30.
        let trips = "route_id,trip_id,service_id\n1,slow,W\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            slow,A,08:10:00,08:10:00,1\nslow,C,08:50:00,08:50:00,2\n\
            feeder,A,08:10:00,08:10:00,1\nfeeder,B,08:20:00,08:20:00,2\n\
            fast,B,08:21:00,08:21:00,1\nfast,C,08:30:00,08:30:00,2\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,60\n";
        let tt = timetable(trips, stop_times, transfers);
        let (paths, texts, unassigned) = assign(&tt, &complexes(&tt), &[row(0, 2)], &NEUTRAL);

        let by_path: HashMap<_, _> = paths.iter().map(|p| (&texts[p.path], p)).collect();
        let (slow, fast) = (by_path["1 A>C"], by_path["2 A>B | 5 B>C"]);
        let (slow_riders, fast_riders) = (slow.riders.to_f64(), fast.riders.to_f64());
        // Only riders entering by 08:10 have a train, which is 1/6 of the hour.
        // Each path's riders are rounded to a ten-thousandth.
        assert!((slow_riders + fast_riders - 60.0 / 6.0).abs() <= 1e-4);
        assert!((unassigned.no_departure - 50.0).abs() < 1e-9);
        // With neutral weights, the costs differ only by the 20 min difference in arrival time.
        assert!((slow_riders / fast_riders - (-0.2f64 * 20.0).exp()).abs() < 1e-5);
        // The change at the same stop counts as walking, not waiting.
        assert_eq!(fast.walk, 60);
        assert_eq!(fast.in_vehicle, 19 * 60);
        // Entering at 08:05 on average, arriving 08:30.
        assert_eq!(fast.total(), 25 * 60);
        assert_eq!(fast.wait, 5 * 60);
    }

    #[test]
    fn transfer_penalty_shifts_riders_to_fewer_rides() {
        let trips = "route_id,trip_id,service_id\n1,slow,W\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            slow,A,08:10:00,08:10:00,1\nslow,C,08:31:00,08:31:00,2\n\
            feeder,A,08:10:00,08:10:00,1\nfeeder,B,08:20:00,08:20:00,2\n\
            fast,B,08:21:00,08:21:00,1\nfast,C,08:30:00,08:30:00,2\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,60\n";
        let tt = timetable(trips, stop_times, transfers);
        let riders = |config: &Config, path: &str| {
            let (paths, texts, _) = assign(&tt, &complexes(&tt), &[row(0, 2)], config);
            paths
                .iter()
                .find(|p| &texts[p.path] == path)
                .unwrap()
                .riders
        };
        // The path with a transfer is 1 min faster, so it gets more riders when transfers are free.
        assert!(riders(&NEUTRAL, "2 A>B | 5 B>C") > riders(&NEUTRAL, "1 A>C"));
        let penalized = Config {
            transfer_penalty_min: 5.0,
            ..NEUTRAL
        };
        assert!(riders(&penalized, "2 A>B | 5 B>C") < riders(&penalized, "1 A>C"));
    }

    #[test]
    fn going_out_and_back_in_costs_the_fare_gate_penalty() {
        // Walking out of B's fare gates and in at D's gets there 3 minutes faster than staying on.
        let trips = "route_id,trip_id,service_id\n1,slow,W\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            slow,A,08:10:00,08:10:00,1\nslow,C,08:33:00,08:33:00,2\n\
            feeder,A,08:10:00,08:10:00,1\nfeeder,B,08:20:00,08:20:00,2\n\
            fast,D,08:21:00,08:21:00,1\nfast,C,08:30:00,08:30:00,2\n";
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,D,2,60\n";
        let mut tt = timetable(trips, stop_times, transfers);
        tt.exits.insert((1, 3), 1);
        let riders = |config: &Config, path: &str| {
            let (paths, texts, _) = assign(&tt, &complexes(&tt), &[row(0, 2)], config);
            paths
                .iter()
                .find(|p| &texts[p.path] == path)
                .unwrap()
                .riders
        };
        let out = "2 A>B | walk B>D | 5 D>C";
        let free = Config {
            fare_gate_penalty_min: 0.0,
            ..NEUTRAL
        };
        assert!(riders(&free, out) > riders(&free, "1 A>C"));
        assert!(riders(&NEUTRAL, out) < riders(&NEUTRAL, "1 A>C"));
    }

    #[test]
    fn path_lists_every_stop_passed() {
        let trips = "route_id,trip_id,service_id\n1,t1,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            t1,A,08:10:00,08:10:00,1\nt1,B,08:20:00,08:20:00,2\n\
            t1,C,08:30:00,08:30:00,3\nt1,D,08:40:00,08:40:00,4\n";
        let tt = timetable(trips, stop_times, NO_TRANSFERS);
        let (paths, texts, _) = assign(&tt, &complexes(&tt), &[row(0, 2)], &NEUTRAL);
        let paths: Vec<_> = paths.iter().map(|p| &texts[p.path]).collect();
        assert_eq!(paths, ["1 A>B>C"]);
    }

    #[test]
    fn unassigned_by_cause() {
        // A to C only: D is unreachable, and complex 9 has no stops.
        let trips = "route_id,trip_id,service_id\n1,t1,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            t1,A,08:10:00,08:10:00,1\nt1,C,08:30:00,08:30:00,2\n";
        let tt = timetable(trips, stop_times, NO_TRANSFERS);
        let rows = [row(0, 2), row(0, 3), row(0, 9), row(9, 2)];
        let (paths, _, unassigned) = assign(&tt, &complexes(&tt), &rows, &NEUTRAL);

        assert_eq!(unassigned.no_stops, 120.0);
        assert_eq!(unassigned.unreachable, 60.0);
        assert!((unassigned.no_departure - 50.0).abs() < 1e-9);
        // Every rider is assigned or counted as unassigned.
        let assigned: f64 = paths.iter().map(|p| p.riders.to_f64()).sum();
        assert!((assigned + unassigned.total() - 240.0).abs() <= 1e-4 * paths.len() as f64);
    }
}

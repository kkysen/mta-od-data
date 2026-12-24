//! Round-based earliest-arrival RAPTOR (Delling, Pajor, Werneck 2012).
//!
//! Phase 3 of `raptor_design.md`.
//! Round `k` finds journeys of exactly `k` rides,
//! and keeps one only if it arrives earlier than every journey with fewer rides,
//! so the rounds that reach a stop give its Pareto set over (arrival, rides).
//! Every label has its own `Reach`, which records the `Reach` it was boarded from.
//! A journey traced back through them is therefore always the one that the label's round computed,
//! even if the earlier labels are lowered later.

use std::ops::{Index, IndexMut, Range};

use crate::gtfs::Secs;
use crate::timetable::{Pattern, StopIdx, Timetable};

/// The default maximum number of rides in a journey.
/// It's 5: riders do take trips with 4 rides
/// (Anita's cap of 3 rides cut those off),
/// and one more allows for the rare fastest trip that takes 5.
pub const DEFAULT_MAX_RIDES: usize = 5;

const NEVER: Secs = Secs::MAX;

/// A ride on one trip of a pattern, between two of its stops.
/// It's both how a stop was reached by train, and one train leg of a journey.
/// Its stops and times are looked up in the timetable instead of stored,
/// since a date's profiles hold millions of rides.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Ride {
    /// A timetable has well under 2^16 patterns, and a pattern well under 2^16 trips and stops
    /// (`Router::with_max_rides` checks this).
    pub pattern: u16,
    pub trip: u16,
    /// Positions in the pattern's stops, which also give the stops passed in between.
    pub board_pos: u16,
    pub alight_pos: u16,
}

impl Ride {
    fn pattern<'tt>(&self, tt: &'tt Timetable) -> &'tt Pattern {
        &tt.patterns[self.pattern as usize]
    }

    pub fn board_stop(&self, tt: &Timetable) -> StopIdx {
        self.pattern(tt).stops[usize::from(self.board_pos)]
    }

    pub fn alight_stop(&self, tt: &Timetable) -> StopIdx {
        self.pattern(tt).stops[usize::from(self.alight_pos)]
    }

    pub fn depart(&self, tt: &Timetable) -> Secs {
        self.pattern(tt).trips[self.trip as usize].times[usize::from(self.board_pos)].1
    }

    pub fn arrive(&self, tt: &Timetable) -> Secs {
        self.pattern(tt).trips[self.trip as usize].times[usize::from(self.alight_pos)].0
    }
}

#[derive(Clone, Debug, PartialEq)]
pub enum Leg {
    Ride(Ride),
    Walk {
        from: StopIdx,
        to: StopIdx,
        duration: Secs,
    },
}

// It was 36 bytes when a ride stored its stops and times.
const _: () = assert!(size_of::<Leg>() == 16);

/// A journey. Its legs are stored in the `Legs` it was extracted into.
#[derive(Clone, Debug, PartialEq)]
pub struct Journey {
    pub depart: Secs,
    pub arrive: Secs,
    rides: u8,
    /// Where this journey's legs are in its `Legs`.
    legs: Range<u32>,
}

impl Journey {
    pub fn rides(&self) -> usize {
        usize::from(self.rides)
    }
}

/// The legs of all of a query's journeys, in a single `Vec`.
/// With one `Vec` per journey, assigning a sample of a date's OD rows
/// had ~900k allocations live at once.
#[derive(Debug, Default)]
pub struct Legs(Vec<Leg>);

impl Legs {
    pub fn of(&self, j: &Journey) -> &[Leg] {
        &self.0[j.legs.start as usize..j.legs.end as usize]
    }
}

/// A `Reach`'s index in its `Labels`.
pub(crate) type ReachIdx = u32;

/// No `Reach`, or no stop.
pub(crate) const NONE: u32 = u32::MAX;

/// A stop reached by train: the last ride there, and how that ride was boarded.
/// A journey is a chain of these, followed from its last ride back to its first.
#[derive(Clone, Copy, Debug)]
pub(crate) struct Reach {
    pub ride: Ride,
    pub arrive: Secs,
    /// The ride before, or `NONE` for the first.
    pub before: ReachIdx,
    /// The stop walked from in order to board, either after the previous ride or from an origin.
    /// It's `NONE` if the ride was boarded where the previous ride alighted, or at an origin.
    pub walked_from: StopIdx,
}

/// How a stop became ready to board from. It fills `Reach::before` and `Reach::walked_from`.
#[derive(Clone, Copy, Debug)]
struct Ready {
    before: ReachIdx,
    walked_from: StopIdx,
}

/// A train leaving a stop, in the ordered list of all the trains leaving that stop.
/// Like everything else a query looks up, it uses as few bytes as a feed's values fit in
/// (`Router::with_max_rides` checks this),
/// because a query spends more time waiting on memory than computing.
#[derive(Clone, Copy, Debug)]
struct Departure {
    depart: Secs,
    /// The stop's position in the train's pattern, as an index into `Router::positions`.
    position: u16,
    trip: u16,
}

/// One stop's appearance in one pattern.
#[derive(Clone, Copy, Debug)]
struct Position {
    stop: u16,
    pattern: u16,
}

/// Where one pattern's positions and times are in its `Router`'s flat arrays.
/// With a `Vec` per trip instead, every trip looked at was a cache miss.
#[derive(Clone, Copy, Debug)]
struct PatternTimes {
    /// The index of the pattern's first position in `Router::positions`, and one past its last.
    first: u32,
    end: u32,
    /// Where the arrivals of the pattern's trips start in `Router::arrives`,
    /// and where its trips start in `Router::starts`.
    arrives: u32,
    starts: u32,
}

/// Indices for one timetable, built once and shared by every query.
pub struct Router<'a> {
    tt: &'a Timetable,
    /// Every pattern's stops, pattern by pattern.
    positions: Vec<Position>,
    patterns: Vec<PatternTimes>,
    /// Each stop's trains, ordered by departure time. Stop `s`'s start at `first_departure[s]`.
    departures: Vec<Departure>,
    first_departure: Vec<u32>,
    /// For each pattern, trip by trip, the arrival of the trip at each of its stops in order,
    /// in seconds after the trip's first arrival, which is in `starts`.
    arrives: Vec<u16>,
    starts: Vec<Secs>,
    /// For each position, its pattern's trip count: the value of `Labels::ridden` when nothing is ridden.
    none_ridden: Vec<u16>,
    /// The most rides in a journey. Queries run this many rounds.
    max_rides: usize,
    /// How long before a train leaves a rider must be ready in order to board it,
    /// whether starting a journey, changing trains, or after a walk.
    board_slack: Secs,
}

/// The labels for each round, kept across the runs of one range query.
///
/// A label is only ever lowered, never reset.
/// So after runs at departures `d1 > d2 > ...`,
/// a label that the run at `d` lowered is a journey leaving at `d`
/// that beats every later-departing journey with the same number of rides or fewer.
///
/// Similarly, once a train has been ridden from a stop, in an earlier run or round,
/// it has lowered every label it can, and so has every later train of its pattern
/// (trains of one pattern never overtake each other).
/// `ridden` records the earliest such train, and only trains earlier than it are ridden again.
/// Nearly every train that a run could board was already ridden for a later departure,
/// so this makes a run's cost depend on what it changes, not on everything it can reach.
/// It never changes a label, not even which of two rides arriving at the same time is kept:
/// that choice is only made between rides that first lower a label in the same run and round,
/// and a train no earlier than one already ridden can't arrive before the label already there.
///
/// As a result, a ride is only boarded at a stop that the same run made ready,
/// and every ride of a journey was found by that journey's own run.
pub struct Labels<'a> {
    router: &'a Router<'a>,
    /// The latest run's departure, and the number of `reaches` that existed before that run.
    depart: Secs,
    before_run: ReachIdx,
    reaches: Vec<Reach>,
    /// `reached[(k, s)]`: the `Reach` for arriving at `s` on the `k`th ride, or `NONE`.
    reached: Rounds<ReachIdx>,
    /// The earliest arrival at each stop using at most `k` rides,
    /// and the earliest time a rider is ready to board there after those rides.
    best_arrival: Rounds<Secs>,
    best_ready: Rounds<Secs>,
    /// How the latest lowering of `best_ready` by round `k` itself happened.
    ready: Rounds<Ready>,
    /// For each stop, the first of its trains caught after at most `k` rides,
    /// as an index into `Router::departures`. All later trains were caught too.
    caught: Rounds<u32>,
    /// For each position, the earliest trip of its pattern ridden onward from there,
    /// with at most `k` rides. It's the pattern's trip count if none was ridden.
    ridden: Rounds<u16>,
    /// The stops at which the latest run lowered `reached`, listed round by round,
    /// and where each round's list ends.
    lowered: Vec<StopIdx>,
    lowered_ends: Vec<usize>,
    /// Working memory for one round: the stops where riders are ready,
    /// the positions where a train worth riding is boarded, and which train,
    /// and the stops that rides lowered.
    marked: Vec<StopIdx>,
    boarding: BitSet,
    boarding_trip: Vec<u16>,
    improved: BitSet,
}

/// A set of small integers, removed in increasing order.
#[derive(Debug)]
struct BitSet(Vec<u64>);

impl BitSet {
    fn new(len: usize) -> Self {
        Self(vec![0; len.div_ceil(64)])
    }

    fn insert(&mut self, i: usize) {
        self.0[i / 64] |= 1 << (i % 64);
    }

    /// Removes `i`, and returns whether it was in the set.
    fn remove(&mut self, i: usize) -> bool {
        let (word, bit) = (&mut self.0[i / 64], 1 << (i % 64));
        let was = *word & bit != 0;
        *word &= !bit;
        was
    }

    /// Removes and returns the smallest member.
    /// There must be none in the words before `word`,
    /// and `word` is advanced to the word of the member returned.
    fn pop(&mut self, word: &mut usize) -> Option<usize> {
        while let Some(bits) = self.0.get_mut(*word) {
            if *bits != 0 {
                let i = *word * 64 + bits.trailing_zeros() as usize;
                *bits &= *bits - 1;
                return Some(i);
            }
            *word += 1;
        }
        None
    }
}

/// A label for each (round, stop), indexed with `[(k, s)]`.
/// Using one `Vec` instead of one per round made routing run ~5% fewer instructions.
/// The labels are stored round by round, not stop by stop,
/// because a round touches many stops' labels in itself and the previous round.
/// Keeping each round's labels together caused ~3% fewer L1 cache misses
/// than keeping each stop's rounds together.
struct Rounds<T> {
    labels: Vec<T>,
    rounds: usize,
    stops: usize,
}

impl<T: Clone> Rounds<T> {
    fn new(rounds: usize, stops: usize, label: T) -> Self {
        Self {
            labels: vec![label; rounds * stops],
            rounds,
            stops,
        }
    }
}

impl<T: Copy + PartialOrd> Rounds<T> {
    /// Creates the labels with every round equal to `labels`.
    fn repeat(rounds: usize, labels: &[T]) -> Self {
        Self {
            labels: labels.repeat(rounds),
            rounds,
            stops: labels.len(),
        }
    }

    /// Sets every round's labels to `labels`, like `repeat`.
    fn reset_to(&mut self, labels: &[T]) {
        for round in 0..self.rounds {
            self.labels[round * self.stops..][..self.stops].copy_from_slice(labels);
        }
    }

    /// Lowers `s`'s labels in rounds `k` and later to `label`.
    /// Each round's label is the minimum over that round and the earlier ones,
    /// so no label is above an earlier round's.
    fn lower_from(&mut self, k: usize, s: usize, label: T) {
        for l in self.labels[k * self.stops + s..]
            .iter_mut()
            .step_by(self.stops)
        {
            if *l <= label {
                break;
            }
            *l = label;
        }
    }
}

impl<T> Index<(usize, usize)> for Rounds<T> {
    type Output = T;

    fn index(&self, (k, s): (usize, usize)) -> &T {
        debug_assert!(k < self.rounds && s < self.stops);
        &self.labels[k * self.stops + s]
    }
}

impl<T> IndexMut<(usize, usize)> for Rounds<T> {
    fn index_mut(&mut self, (k, s): (usize, usize)) -> &mut T {
        debug_assert!(k < self.rounds && s < self.stops);
        &mut self.labels[k * self.stops + s]
    }
}

/// Where a query starts: its origins, and the walks from them
/// to other stops, `(from, to, walk)`, before the first train.
struct Starts<'q> {
    origins: &'q [StopIdx],
    walks: Vec<(StopIdx, StopIdx, Secs)>,
}

/// A journey to one of a range query's target sets, identified by its last `Reach`.
#[derive(Clone, Copy, Debug)]
pub(crate) struct Found {
    pub depart: Secs,
    pub reach: ReachIdx,
    pub rides: u8,
}

/// The sets of stops that a range query finds journeys to.
pub(crate) struct Targets {
    /// The sets each stop belongs to, starting at `first_set[s]`. It's almost always one set or none.
    sets: Vec<u32>,
    first_set: Vec<u32>,
    len: usize,
}

impl Targets {
    pub fn new(tt: &Timetable, targets: &[&[StopIdx]]) -> Self {
        let mut of: Vec<(StopIdx, u32)> = targets
            .iter()
            .enumerate()
            .flat_map(|(i, stops)| stops.iter().map(move |&s| (s, i as u32)))
            .collect();
        of.sort_unstable();
        of.dedup();
        let mut first_set = vec![0; tt.stops.len() + 1];
        for &(s, _) in &of {
            first_set[s as usize + 1] += 1;
        }
        for s in 0..tt.stops.len() {
            first_set[s + 1] += first_set[s];
        }
        Self {
            sets: of.into_iter().map(|(_, i)| i).collect(),
            first_set,
            len: targets.len(),
        }
    }

    fn of(&self, s: StopIdx) -> &[u32] {
        let s = s as usize;
        &self.sets[self.first_set[s] as usize..self.first_set[s + 1] as usize]
    }
}

impl<'a> Router<'a> {
    pub fn new(tt: &'a Timetable) -> Self {
        Self::with_max_rides(tt, DEFAULT_MAX_RIDES)
    }

    /// Creates a router that finds journeys of at most `max_rides` rides.
    pub fn with_max_rides(tt: &'a Timetable, max_rides: usize) -> Self {
        assert!(
            (1..=usize::from(u8::MAX)).contains(&max_rides),
            "max rides {max_rides}: a journey's rides are a `u8`, and at least 1"
        );
        let index = |i: usize| u32::try_from(i).expect("under 2^32 stop times");
        let mut patterns = Vec::with_capacity(tt.patterns.len());
        let (mut positions, mut none_ridden) = (Vec::new(), Vec::new());
        let (mut arrives, mut starts) = (Vec::new(), Vec::new());
        // Stop one short of the `u16` maximum, so that a count of them also fits.
        let small = |i: usize| -> u16 {
            u16::try_from(i)
                .ok()
                .filter(|&i| i < u16::MAX)
                .expect("under 2^16 - 1 stops, patterns, their stops in all, and trips in each")
        };
        let mut leaving = vec![Vec::new(); tt.stops.len()];
        for (p, pattern) in tt.patterns.iter().enumerate() {
            let first = positions.len();
            patterns.push(PatternTimes {
                first: index(first),
                end: index(first + pattern.stops.len()),
                arrives: index(arrives.len()),
                starts: index(starts.len()),
            });
            for (pos, &stop) in pattern.stops.iter().enumerate() {
                positions.push(Position {
                    stop: small(stop as usize),
                    pattern: small(p),
                });
                none_ridden.push(small(pattern.trips.len()));
                let trips = pattern.trips.iter().enumerate();
                leaving[stop as usize].extend(trips.map(|(trip, t)| Departure {
                    depart: t.times[pos].1,
                    position: small(first + pos),
                    trip: small(trip),
                }));
            }
            for trip in &pattern.trips {
                let start = trip.times.first().map_or(0, |&(arrive, _)| arrive);
                starts.push(start);
                arrives.extend(trip.times.iter().map(|&(arrive, _)| {
                    u16::try_from(arrive - start).expect("a trip of under 18 hours")
                }));
            }
        }
        let mut departures = Vec::with_capacity(arrives.len());
        let mut first_departure = vec![0];
        for mut trains in leaving {
            // A pattern's trips that leave at the same time stay in order, so the first of them is caught last.
            trains.sort_unstable_by_key(|d| (d.depart, d.position, d.trip));
            departures.extend(trains);
            first_departure.push(index(departures.len()));
        }
        Self {
            tt,
            positions,
            patterns,
            departures,
            first_departure,
            arrives,
            starts,
            none_ridden,
            max_rides,
            board_slack: 0,
        }
    }

    /// Only boards trains that leave at least `board_slack` after a rider is ready to board,
    /// instead of any train that leaves once the rider is ready.
    /// R5 only boards trains that leave more than 60 s after (`MINIMUM_BOARD_WAIT_SEC`),
    /// so to match R5, use 61 s.
    pub fn with_board_slack(mut self, board_slack: Secs) -> Self {
        assert!(board_slack >= 0, "board slack {board_slack}: negative");
        self.board_slack = board_slack;
        self
    }

    pub fn max_rides(&self) -> usize {
        self.max_rides
    }

    pub fn labels(&self) -> Labels<'_> {
        let n = self.tt.stops.len();
        let rounds = self.max_rides + 1;
        Labels {
            router: self,
            depart: NEVER,
            before_run: 0,
            reaches: Vec::new(),
            reached: Rounds::new(rounds, n, NONE),
            best_arrival: Rounds::new(rounds, n, NEVER),
            best_ready: Rounds::new(rounds, n, NEVER),
            ready: Rounds::new(
                rounds,
                n,
                Ready {
                    before: NONE,
                    walked_from: NONE,
                },
            ),
            // No trains caught yet: each stop's caught index starts where the next stop's trains start.
            caught: Rounds::repeat(rounds, &self.first_departure[1..]),
            ridden: Rounds::repeat(rounds, &self.none_ridden),
            lowered: Vec::new(),
            lowered_ends: Vec::new(),
            marked: Vec::new(),
            boarding: BitSet::new(self.positions.len()),
            boarding_trip: vec![0; self.positions.len()],
            improved: BitSet::new(n),
        }
    }

    /// The earliest arrivals at every stop for journeys leaving `origins` at `depart`.
    pub fn query(&self, origins: &[StopIdx], depart: Secs) -> Labels<'_> {
        let mut labels = self.labels();
        labels.run(origins, depart);
        labels
    }

    fn starts<'q>(&self, origins: &'q [StopIdx]) -> Starts<'q> {
        let tt = self.tt;
        let walks = origins
            .iter()
            .flat_map(|&o| {
                tt.footpaths[o as usize]
                    .iter()
                    .map(move |&(s, w)| (o, s, w))
            })
            .filter(|&(o, s, _)| !tt.changes_only.contains(&(o, s)))
            .collect();
        Starts { origins, walks }
    }

    /// Stop `s`'s trains, ordered by departure.
    fn leaving(&self, s: StopIdx) -> &[Departure] {
        let s = s as usize;
        let (first, end) = (self.first_departure[s], self.first_departure[s + 1]);
        &self.departures[first as usize..end as usize]
    }

    /// Every time in `[from, until)` at which a journey from `origins` can start,
    /// so as to board a train at an origin, or after a footpath from one,
    /// with the board slack to spare. They're listed latest first, the order range RAPTOR runs them in.
    pub fn departures(&self, origins: &[StopIdx], from: Secs, until: Secs) -> Vec<Secs> {
        let Starts { walks, .. } = self.starts(origins);
        // Skip walks to another origin, which is already a start without the walk.
        // Its departure times minus the walk would only give runs that find nothing new.
        let walks = walks.iter().filter(|(_, s, _)| !origins.contains(s));
        let starts = origins.iter().map(|&o| (o, 0));
        let mut times: Vec<Secs> = starts
            .chain(walks.map(|&(_, s, walk)| (s, walk)))
            .flat_map(|(s, walk)| {
                self.leaving(s)
                    .iter()
                    .map(move |d| d.depart - walk - self.board_slack)
            })
            .filter(|t| (from..until).contains(t))
            .collect();
        times.sort_unstable_by(|a, b| b.cmp(a));
        times.dedup();
        times
    }

    /// The Pareto set over (departure, arrival, rides)
    /// of the journeys from `origins` departing in `[from, until)`
    /// to each set of stops in `targets`, latest departure first.
    pub fn profile(
        &self,
        origins: &[StopIdx],
        from: Secs,
        until: Secs,
        targets: &[&[StopIdx]],
    ) -> (Legs, Vec<Vec<Journey>>) {
        let mut labels = self.labels();
        let mut found = Vec::new();
        let sets = Targets::new(self.tt, targets);
        labels.range(origins, from, until, &sets, &mut found);
        let mut legs = Legs::default();
        let journeys = found
            .iter()
            .map(|found| {
                let journey = |f: &Found| labels.extract(f.depart, f.rides, f.reach, &mut legs);
                found.iter().map(journey).collect()
            })
            .collect();
        (legs, journeys)
    }
}

impl Labels<'_> {
    /// Clears all runs, so another range query can start without allocating.
    pub(crate) fn reset(&mut self) {
        self.depart = NEVER;
        self.before_run = 0;
        self.reaches.clear();
        self.reached.labels.fill(NONE);
        self.best_arrival.labels.fill(NEVER);
        self.best_ready.labels.fill(NEVER);
        self.caught.reset_to(&self.router.first_departure[1..]);
        self.ridden.reset_to(&self.router.none_ridden);
    }

    /// Does the work of `Router::profile`, starting from labels with no runs yet.
    /// It writes each target set's journeys into `found`, clearing each of its `Vec`s first,
    /// ordered latest departure first and then fewest rides first.
    pub(crate) fn range(
        &mut self,
        origins: &[StopIdx],
        from: Secs,
        until: Secs,
        targets: &Targets,
        found: &mut Vec<Vec<Found>>,
    ) {
        found.iter_mut().for_each(Vec::clear);
        found.resize_with(targets.len, Vec::new);
        // The earliest arrival at each target set with at most `k` rides, over the runs so far.
        let mut best = Rounds::new(self.reached.rounds, targets.len, NEVER);
        let router = self.router;
        let starts = router.starts(origins);
        for depart in router.departures(origins, from, until) {
            self.run_from(&starts, depart);
            let mut first = 0;
            for (k, &end) in (1..).zip(&self.lowered_ends) {
                for &s in &self.lowered[first..end] {
                    let reach = self.reached[(k, s as usize)];
                    let arrive = self.reaches[reach as usize].arrive;
                    for &t in targets.of(s) {
                        let (t, found) = (t as usize, &mut found[t as usize]);
                        let new = Found {
                            depart,
                            reach,
                            rides: k as u8,
                        };
                        // This arrival was lowered in this run, so the journey leaves now,
                        // and it beats every journey with the same number of rides or fewer that leaves now or later.
                        if arrive < best[(k, t)] {
                            best.lower_from(k, t, arrive);
                            match found.last_mut() {
                                // An earlier arrival found in this round at another of the set's stops.
                                Some(f) if (f.depart, f.rides) == (depart, k as u8) => *f = new,
                                _ => found.push(new),
                            }
                        } else if arrive == best[(k, t)]
                            && let Some(f) = found.last_mut()
                            && (f.depart, f.rides) == (depart, k as u8)
                            && self.boarded(reach) < self.boarded(f.reach)
                        {
                            *f = new;
                        }
                    }
                }
                first = end;
            }
        }
    }

    /// When `reach`'s ride departs.
    /// Of two rides arriving at the same time, `lower_ride` and `journeys` keep the one boarded first.
    fn boarded(&self, reach: ReachIdx) -> Secs {
        self.reaches[reach as usize].ride.depart(self.router.tt)
    }

    /// Every `Reach` so far, indexed by `ReachIdx`.
    pub(crate) fn reaches(&self) -> &[Reach] {
        &self.reaches
    }

    /// Lowers labels using journeys that leave `origins` at `depart`.
    /// The runs of a range query must go from the latest departure to the earliest.
    pub fn run(&mut self, origins: &[StopIdx], depart: Secs) {
        self.run_from(&self.router.starts(origins), depart);
    }

    fn start_run(&mut self, depart: Secs) {
        debug_assert!(depart <= self.depart, "runs must go latest first");
        self.depart = depart;
        self.before_run = u32::try_from(self.reaches.len()).expect("under 2^32 stops reached");
        self.marked.clear();
    }

    fn run_from(&mut self, starts: &Starts, depart: Secs) {
        self.start_run(depart);
        let tt = self.router.tt;
        for &o in starts.origins {
            self.lower_ready(0, o, depart, NONE, NONE);
        }
        for &(o, to, walk) in &starts.walks {
            if tt.walk_open(o, to, depart) {
                self.lower_ready(0, to, depart + walk, NONE, o);
            }
        }
        self.rounds();
    }

    /// Lowers labels using journeys that leave at `depart`
    /// and reach each `(stop, walk)` of `access` after its walk.
    /// This is for starting from a place that isn't a stop on the network:
    /// the walks already go to every stop worth starting from, so no footpaths are walked after them.
    /// The runs of a range query must go from the latest departure to the earliest.
    pub fn run_access(&mut self, access: &[(StopIdx, Secs)], depart: Secs) {
        self.start_run(depart);
        for &(s, walk) in access {
            self.lower_ready(0, s, depart + walk, NONE, NONE);
        }
        self.rounds();
    }

    /// Each stop's earliest arrival by train, with any number of rides, or `NEVER` if there is none.
    /// After the runs of a range query,
    /// it covers the journeys leaving at the latest run's departure or later.
    pub fn arrivals(&self) -> impl Iterator<Item = Secs> {
        let k = self.best_arrival.rounds - 1;
        (0..self.best_arrival.stops).map(move |s| self.best_arrival[(k, s)])
    }

    /// Runs rounds 1 and up, starting from the stops `marked` as ready in round 0.
    fn rounds(&mut self) {
        self.lowered.clear();
        self.lowered_ends.clear();
        for k in 1..self.reached.rounds {
            self.board(k);
            self.ride(k);
            let first = self.lowered.len();
            let mut word = 0;
            while let Some(s) = self.improved.pop(&mut word) {
                self.lowered.push(s as StopIdx);
            }
            self.lowered_ends.push(self.lowered.len());
            if self.lowered.len() == first {
                break;
            }
            // There's no round after the last one, so nothing needs to get ready to board.
            if k + 1 < self.reached.rounds {
                self.change(k, first);
            }
        }
    }

    /// For each stop marked in round `k - 1`, finds the trains that can be caught there
    /// and are earlier than any already ridden onward from there with at most `k` rides.
    /// Only marked stops need checking: the trains at any other stop were already caught and ridden
    /// when it was last marked.
    fn board(&mut self, k: usize) {
        let router = self.router;
        for &s in &self.marked {
            let at = (k - 1, s as usize);
            let ready = self.best_ready[at] + router.board_slack;
            let (first, end) = (router.first_departure[s as usize], self.caught[at]);
            let uncaught = &router.departures[first as usize..end as usize];
            let mut caught = 0;
            // Go latest first, so each position ends up with its pattern's earliest train.
            for d in uncaught.iter().rev().take_while(|d| d.depart >= ready) {
                caught += 1;
                let position = usize::from(d.position);
                if d.trip < self.ridden[(k, position)] {
                    self.boarding.insert(position);
                    self.boarding_trip[position] = d.trip;
                }
            }
            if caught > 0 {
                self.caught.lower_from(k - 1, s as usize, end - caught);
            }
        }
        self.marked.clear();
    }

    /// Rides each of the trains that `board` found, taking patterns in order,
    /// so that the same one of two rides arriving at once is always kept.
    /// Along the way, it switches to an earlier train of the pattern wherever one was caught,
    /// and stops once a train at least as early has already been ridden from that position.
    fn ride(&mut self, k: usize) {
        let router = self.router;
        let mut word = 0;
        while let Some(first) = self.boarding.pop(&mut word) {
            let pattern = router.positions[first].pattern;
            let times = router.patterns[usize::from(pattern)];
            let (start, end) = (times.first as usize, times.end as usize);
            let arrives = &router.arrives[times.arrives as usize..];
            let starts = &router.starts[times.starts as usize..];
            let (mut board, mut trip) = (first, self.boarding_trip[first]);
            let mut trip_start = starts[usize::from(trip)];
            let mut at = first;
            loop {
                // From here on, a train this late can't lower anything that the earlier ride didn't.
                if self.ridden[(k, at)] <= trip {
                    break;
                }
                self.ridden.lower_from(k, at, trip);
                at += 1;
                if at == end {
                    break;
                }
                let after = arrives[usize::from(trip) * (end - start) + at - start];
                let arrive = trip_start + Secs::from(after);
                let s = usize::from(router.positions[at].stop);
                if arrive <= self.best_arrival[(k, s)] {
                    let ride = Ride {
                        pattern,
                        trip,
                        board_pos: (board - start) as u16,
                        alight_pos: (at - start) as u16,
                    };
                    let board_stop = router.positions[board].stop.into();
                    self.lower_ride(k, s, arrive, ride, board_stop);
                }
                if self.boarding.remove(at) && self.boarding_trip[at] < trip {
                    (board, trip) = (at, self.boarding_trip[at]);
                    trip_start = starts[usize::from(trip)];
                }
            }
        }
    }

    /// Lowers the arrival at `s` on the `k`th ride to `arrive`,
    /// which must be no later than any arrival there with the same number of rides or fewer,
    /// and only if this ride beats them.
    /// Of rides arriving at the same time in one run, the one boarded first is kept.
    /// That means changing trains at the first chance instead of riding on and changing later,
    /// e.g. going downtown, changing from a 1 to a 2 at 96 St instead of at 72 St.
    fn lower_ride(&mut self, k: usize, s: usize, arrive: Secs, ride: Ride, board_stop: StopIdx) {
        let current = self.reached[(k, s)];
        // Already lowered in this round of this run, so no later round has used it yet.
        let this_round = current != NONE && current >= self.before_run;
        if arrive == self.best_arrival[(k, s)] {
            let tt = self.router.tt;
            let ties = this_round && self.reaches[current as usize].arrive == arrive;
            if !ties || ride.depart(tt) >= self.boarded(current) {
                return;
            }
        } else {
            self.best_arrival.lower_from(k, s, arrive);
            self.improved.insert(s);
        }
        let ready = self.ready[(k - 1, board_stop as usize)];
        let reach = Reach {
            ride,
            arrive,
            before: ready.before,
            walked_from: ready.walked_from,
        };
        if this_round {
            self.reaches[current as usize] = reach;
        } else {
            self.reached[(k, s)] =
                u32::try_from(self.reaches.len()).expect("under 2^32 stops reached");
            self.reaches.push(reach);
        }
    }

    /// Makes riders ready to board again at each stop that round `k` lowered, `lowered[first..]`,
    /// after its change time, and at each stop they can walk to from there.
    fn change(&mut self, k: usize, first: usize) {
        let tt = self.router.tt;
        for i in first..self.lowered.len() {
            let s = self.lowered[i];
            let reach = self.reached[(k, s as usize)];
            let arrive = self.reaches[reach as usize].arrive;
            self.lower_ready(k, s, arrive + tt.min_change[s as usize], reach, NONE);
        }
        for i in first..self.lowered.len() {
            let s = self.lowered[i];
            let reach = self.reached[(k, s as usize)];
            let arrive = self.reaches[reach as usize].arrive;
            for &(to, walk) in &tt.footpaths[s as usize] {
                if arrive + walk < self.best_ready[(k, to as usize)] && tt.walk_open(s, to, arrive)
                {
                    self.lower_ready(k, to, arrive + walk, reach, s);
                }
            }
        }
    }

    /// Lowers the time a rider is ready to board at `s` after `k` rides to `t`,
    /// if that beats every time there with the same number of rides or fewer, and marks the stop.
    fn lower_ready(&mut self, k: usize, s: StopIdx, t: Secs, before: ReachIdx, from: StopIdx) {
        let at = (k, s as usize);
        if self.best_ready[at] <= t {
            return;
        }
        self.best_ready.lower_from(k, s as usize, t);
        self.ready[at] = Ready {
            before,
            walked_from: from,
        };
        self.marked.push(s);
    }

    /// The Pareto set of journeys to any of `targets`, fewest rides first.
    /// Each journey arrives strictly earlier than every one with fewer rides.
    /// Of journeys with the same number of rides that arrive at once,
    /// it takes the one whose last ride was boarded first.
    pub fn journeys(&self, targets: &[StopIdx]) -> (Legs, Vec<Journey>) {
        let mut legs = Legs::default();
        let mut journeys = Vec::new();
        let mut fewer = NEVER;
        for k in 1..self.reached.rounds {
            let earliest = targets
                .iter()
                .map(|&t| (self.reached[(k, t as usize)], t))
                .filter(|&(reach, _)| reach != NONE)
                .map(|(r, t)| (self.reaches[r as usize].arrive, self.boarded(r), t, r))
                .min();
            if let Some((arrive, _, _, reach)) = earliest
                && arrive < fewer
            {
                journeys.push(self.extract(self.depart, k as u8, reach, &mut legs));
                fewer = arrive;
            }
        }
        (legs, journeys)
    }

    /// The journey leaving at `depart` with `rides` rides, the last of which is `last`.
    /// Its legs are appended to `legs`.
    fn extract(&self, depart: Secs, rides: u8, last: ReachIdx, Legs(legs): &mut Legs) -> Journey {
        let tt = self.router.tt;
        let start = legs.len();
        let mut next = last;
        while next != NONE {
            let reach = self.reaches[next as usize];
            legs.push(Leg::Ride(reach.ride));
            let from = reach.walked_from;
            if from != NONE {
                let to = reach.ride.board_stop(tt);
                let duration = tt.footpath(from, to).expect("a walk has its footpath");
                legs.push(Leg::Walk { from, to, duration });
            }
            next = reach.before;
        }
        legs[start..].reverse();
        let journey = Journey {
            depart,
            arrive: self.reaches[last as usize].arrive,
            rides,
            legs: u32::try_from(start).expect("under 2^32 legs")
                ..u32::try_from(legs.len()).expect("under 2^32 legs"),
        };
        debug_assert!(journey.is_consistent(tt, &legs[start..]), "{journey:?}");
        journey
    }
}

impl Journey {
    /// Whether each leg starts no earlier than the previous one ends,
    /// and the first no earlier than the journey's departure, and the last ends at its arrival.
    fn is_consistent(&self, tt: &Timetable, legs: &[Leg]) -> bool {
        let mut t = self.depart;
        for leg in legs {
            match *leg {
                Leg::Ride(r) => {
                    if r.depart(tt) < t {
                        return false;
                    }
                    t = r.arrive(tt);
                }
                Leg::Walk { duration, .. } => t += duration,
            }
        }
        t == self.arrive
    }
}

#[cfg(test)]
mod tests {
    use std::collections::HashMap;

    use jiff::civil::Date;

    use super::*;
    use crate::gtfs::{Feed, parse_time};

    /// ```text
    /// A --1-- B --1-- C            (route 1, slow)
    ///         B --2-- D            (route 2)
    /// A --3-- E                    (route 3), E <-> B footpath
    /// ```
    const STOPS: &str = "stop_id,stop_name\nA,A\nB,B\nC,C\nD,D\nE,E\n";
    const CALENDAR: &str = "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\n\
        W,1,1,1,1,1,1,1,20250101,20251231\n";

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

    fn t(s: &str) -> Secs {
        parse_time(s).unwrap()
    }

    fn stop(tt: &Timetable, id: &str) -> StopIdx {
        tt.stops.iter().position(|s| s.id == id).unwrap() as StopIdx
    }

    /// Each ride as `(trip_id, board stop, alight stop)`, and each walk as `walk`.
    fn summary(tt: &Timetable, legs: &[Leg]) -> Vec<String> {
        legs.iter()
            .map(|l| match *l {
                Leg::Ride(r) => format!(
                    "{} {}-{}",
                    tt.patterns[r.pattern as usize].trips[r.trip as usize].trip_id,
                    tt.stops[r.board_stop(tt) as usize].id,
                    tt.stops[r.alight_stop(tt) as usize].id,
                ),
                Leg::Walk { from, to, .. } => {
                    format!(
                        "walk {}-{}",
                        tt.stops[from as usize].id, tt.stops[to as usize].id
                    )
                }
            })
            .collect()
    }

    const TRIPS: &str = "route_id,trip_id,service_id\n\
        1,r1a,W\n1,r1b,W\n2,r2a,W\n2,r2b,W\n";
    const STOP_TIMES: &str = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
        r1a,A,08:00:00,08:00:00,1\nr1a,B,08:10:00,08:10:00,2\nr1a,C,08:30:00,08:30:00,3\n\
        r1b,A,08:20:00,08:20:00,1\nr1b,B,08:30:00,08:30:00,2\nr1b,C,08:50:00,08:50:00,3\n\
        r2a,B,08:11:00,08:11:00,1\nr2a,D,08:20:00,08:20:00,2\n\
        r2b,B,08:15:00,08:15:00,1\nr2b,D,08:24:00,08:24:00,2\n";

    #[test]
    fn direct_ride_waits_for_the_next_trip() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        let router = Router::new(&tt);
        let (legs, js) = router
            .query(&[stop(&tt, "A")], t("08:01:00"))
            .journeys(&[stop(&tt, "C")]);
        assert_eq!(js.len(), 1);
        assert_eq!(summary(&tt, legs.of(&js[0])), ["r1b A-C"]);
        assert_eq!(js[0].arrive, t("08:50:00"));
    }

    #[test]
    fn access_walks_decide_the_first_train() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,0\n",
        );
        let router = Router::new(&tt);
        let mut labels = router.labels();
        // A 1 minute walk to B makes the 08:11 to D, and a 10 minute walk to A misses the 08:00 to C.
        labels.run_access(
            &[(stop(&tt, "A"), 600), (stop(&tt, "B"), 60)],
            t("07:59:00"),
        );
        let arrivals: Vec<Secs> = labels.arrivals().collect();
        assert_eq!(arrivals[stop(&tt, "D") as usize], t("08:20:00"));
        assert_eq!(arrivals[stop(&tt, "C") as usize], t("08:30:00"));
        assert_eq!(arrivals[stop(&tt, "A") as usize], NEVER);
    }

    #[test]
    fn arrivals_leave_at_the_latest_run_or_later() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        let router = Router::new(&tt);
        let mut labels = router.labels();
        let c = stop(&tt, "C") as usize;
        let a = [(stop(&tt, "A"), 0)];
        labels.run_access(&a, t("08:10:00"));
        assert_eq!(labels.arrivals().nth(c), Some(t("08:50:00")));
        // Leaving earlier still means waiting for the 08:20, since the 08:00 has gone.
        labels.run_access(&a, t("08:05:00"));
        assert_eq!(labels.arrivals().nth(c), Some(t("08:50:00")));
        labels.run_access(&a, t("08:00:00"));
        assert_eq!(labels.arrivals().nth(c), Some(t("08:30:00")));
    }

    #[test]
    fn board_slack_at_the_start_and_on_changing() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,0\n",
        );
        let a_to_d = |depart, slack| {
            let router = Router::new(&tt).with_board_slack(slack);
            let (legs, js) = router
                .query(&[stop(&tt, "A")], t(depart))
                .journeys(&[stop(&tt, "D")]);
            js.iter()
                .map(|j| summary(&tt, legs.of(j)))
                .collect::<Vec<_>>()
        };
        // The change at B is cross-platform, so the rider makes the 08:11.
        assert_eq!(a_to_d("07:59:00", 0), [["r1a A-B", "r2a B-D"]]);
        // A train must leave at least the slack after: one minute still makes the 08:00 at A and the 08:11 at B.
        assert_eq!(a_to_d("07:59:00", 60), [["r1a A-B", "r2a B-D"]]);
        // With 61 s, leaving 2 minutes before the 08:00 makes it, but misses the 08:11.
        assert_eq!(a_to_d("07:58:00", 61), [["r1a A-B", "r2b B-D"]]);
        // Leaving 1 minute before the 08:00 misses it with 61 s of slack,
        // and the 08:20 reaches B after the last train to D.
        assert!(a_to_d("07:59:00", 61).is_empty());
    }

    #[test]
    fn change_time_decides_the_connection() {
        let a_to_d = |transfers: &str| {
            let tt = timetable(TRIPS, STOP_TIMES, transfers);
            let router = Router::new(&tt);
            let (legs, js) = router
                .query(&[stop(&tt, "A")], t("08:00:00"))
                .journeys(&[stop(&tt, "D")]);
            js.iter()
                .map(|j| summary(&tt, legs.of(j)))
                .collect::<Vec<_>>()
        };
        let header = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n";
        // The change at B is cross-platform, so the rider makes the 08:11.
        assert_eq!(
            a_to_d(&format!("{header}B,B,2,0\n")),
            [["r1a A-B", "r2a B-D"]]
        );
        // A change of 180s at B misses it, so the rider takes the 08:15.
        assert_eq!(
            a_to_d(&format!("{header}B,B,2,180\n")),
            [["r1a A-B", "r2b B-D"]]
        );
        // There's no row for B, so it gets the feed's most common change time, which is A's 180s.
        assert_eq!(
            a_to_d(&format!("{header}A,A,2,180\n")),
            [["r1a A-B", "r2b B-D"]]
        );
    }

    #[test]
    fn footpath_between_stops() {
        let trips = "route_id,trip_id,service_id\n3,r3,W\n2,r2a,W\n2,r2b,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r3,A,08:00:00,08:00:00,1\nr3,E,08:09:00,08:09:00,2\n\
            r2a,B,08:11:00,08:11:00,1\nr2a,D,08:20:00,08:20:00,2\n\
            r2b,B,08:15:00,08:15:00,1\nr2b,D,08:24:00,08:24:00,2\n";
        // E's own change time isn't added on top of the walk.
        let transfers = "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n\
            E,B,2,120\nB,E,2,120\nE,E,2,600\n";
        let tt = timetable(trips, stop_times, transfers);
        let router = Router::new(&tt);
        let (legs, js) = router
            .query(&[stop(&tt, "A")], t("08:00:00"))
            .journeys(&[stop(&tt, "D")]);
        assert_eq!(js.len(), 1);
        assert_eq!(
            summary(&tt, legs.of(&js[0])),
            ["r3 A-E", "walk E-B", "r2a B-D"]
        );
        assert_eq!(
            legs.of(&js[0])[1],
            Leg::Walk {
                from: stop(&tt, "E"),
                to: stop(&tt, "B"),
                duration: 120
            }
        );
    }

    #[test]
    fn pareto_over_rides() {
        // One ride A-C at 08:50, or A-B on route 1 then B-C on a fast route 5 by 08:20.
        let trips = "route_id,trip_id,service_id\n1,r1a,W\n1,r1b,W\n5,r5,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r1b,A,08:20:00,08:20:00,1\nr1b,B,08:30:00,08:30:00,2\nr1b,C,08:50:00,08:50:00,3\n\
            r1a,A,08:00:00,08:00:00,1\nr1a,B,08:10:00,08:10:00,2\nr1a,C,09:30:00,09:30:00,3\n\
            r5,B,08:15:00,08:15:00,1\nr5,C,08:20:00,08:20:00,2\n";
        // r1a and r1b overtake each other at C, so they're in separate patterns.
        let tt = timetable(
            trips,
            stop_times,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,0\n",
        );
        let router = Router::new(&tt);
        let (legs, js) = router
            .query(&[stop(&tt, "A")], t("08:00:00"))
            .journeys(&[stop(&tt, "C")]);
        let got: Vec<_> = js
            .iter()
            .map(|j| (j.rides(), j.arrive, summary(&tt, legs.of(j))))
            .collect();
        assert_eq!(
            got,
            [
                (1, t("08:50:00"), vec!["r1b A-C".to_string()]),
                (
                    2,
                    t("08:20:00"),
                    vec!["r1a A-B".to_string(), "r5 B-C".to_string()]
                ),
            ]
        );
    }

    #[test]
    fn dominated_transfer_journey_dropped() {
        // Transferring to route 5 arrives no earlier than staying on, so there's only one journey.
        let trips = "route_id,trip_id,service_id\n1,r1a,W\n5,r5,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r1a,A,08:00:00,08:00:00,1\nr1a,B,08:10:00,08:10:00,2\nr1a,C,08:30:00,08:30:00,3\n\
            r5,B,08:15:00,08:15:00,1\nr5,C,08:30:00,08:30:00,2\n";
        let tt = timetable(
            trips,
            stop_times,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,0\n",
        );
        let router = Router::new(&tt);
        let (_, js) = router
            .query(&[stop(&tt, "A")], t("08:00:00"))
            .journeys(&[stop(&tt, "C")]);
        assert_eq!(js.len(), 1);
        assert_eq!(js[0].rides(), 1);
    }

    #[test]
    fn several_origins_and_targets() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        let router = Router::new(&tt);
        // From A or B to C or D, the earliest is B to D on r2a.
        let (legs, js) = router
            .query(&[stop(&tt, "A"), stop(&tt, "B")], t("08:05:00"))
            .journeys(&[stop(&tt, "C"), stop(&tt, "D")]);
        assert_eq!(js.len(), 1);
        assert_eq!(summary(&tt, legs.of(&js[0])), ["r2a B-D"]);
    }

    #[test]
    fn unreachable() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        let router = Router::new(&tt);
        let (_, js) = router
            .query(&[stop(&tt, "D")], t("08:00:00"))
            .journeys(&[stop(&tt, "A")]);
        assert!(js.is_empty());
    }

    fn profile(tt: &Timetable, from: &str, to: &str, window: (&str, &str)) -> Vec<String> {
        let router = Router::new(tt);
        let (origins, targets) = ([stop(tt, from)], [stop(tt, to)]);
        let (legs, journeys) = router.profile(&origins, t(window.0), t(window.1), &[&targets]);
        journeys[0]
            .iter()
            .map(|j| {
                format!(
                    "{} {}",
                    crate::report::hms(j.depart),
                    summary(tt, legs.of(j)).join(", ")
                )
            })
            .collect()
    }

    #[test]
    fn departures_latest_first_including_footpaths() {
        let trips = "route_id,trip_id,service_id\n3,r3,W\n2,r2a,W\n2,r2b,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r3,E,08:00:00,08:00:00,1\nr3,A,08:09:00,08:09:00,2\n\
            r2a,B,08:11:00,08:11:00,1\nr2a,D,08:20:00,08:20:00,2\n\
            r2b,B,08:15:00,08:15:00,1\nr2b,D,08:24:00,08:24:00,2\n";
        let transfers =
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nE,B,2,120\nB,E,2,120\n";
        let tt = timetable(trips, stop_times, transfers);
        let router = Router::new(&tt);
        // From E: its own 08:00 train, and B's trains minus the 2 min walk.
        let times = router.departures(&[stop(&tt, "E")], t("08:00:00"), t("08:13:00"));
        assert_eq!(times, [t("08:09:00"), t("08:00:00")]);
    }

    #[test]
    fn closed_footpaths_are_not_walked() {
        let trips = "route_id,trip_id,service_id\n2,r2a,W\n2,r2b,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r2a,B,08:11:00,08:11:00,1\nr2a,D,08:20:00,08:20:00,2\n\
            r2b,B,08:15:00,08:15:00,1\nr2b,D,08:24:00,08:24:00,2\n";
        let transfers =
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nE,B,2,120\nB,E,2,120\n";
        let mut tt = timetable(trips, stop_times, transfers);
        let (e, b, d) = (stop(&tt, "E"), stop(&tt, "B"), stop(&tt, "D"));
        // The footpath can only be started between 08:00 and 08:05.
        tt.footpath_hours
            .insert((e, b), (t("08:00:00"), t("08:05:00")));
        tt.has_hours = vec![false; tt.stops.len()];
        tt.has_hours[e as usize] = true;
        let router = Router::new(&tt);
        let (legs, js) = router.query(&[e], t("08:05:00")).journeys(&[d]);
        assert_eq!(summary(&tt, legs.of(&js[0])), ["walk E-B", "r2a B-D"]);
        let (_, js) = router.query(&[e], t("08:06:00")).journeys(&[d]);
        assert!(js.is_empty());
    }

    #[test]
    fn changes_only_footpaths_are_not_walked_from_origins() {
        let trips = "route_id,trip_id,service_id\n2,r2a,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            r2a,B,08:11:00,08:11:00,1\nr2a,D,08:20:00,08:20:00,2\n";
        let transfers =
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nE,B,2,120\nB,E,2,120\n";
        let mut tt = timetable(trips, stop_times, transfers);
        let (e, b, d) = (stop(&tt, "E"), stop(&tt, "B"), stop(&tt, "D"));
        tt.changes_only.insert((e, b));
        let router = Router::new(&tt);
        let (_, js) = router.query(&[e], t("08:00:00")).journeys(&[d]);
        assert!(js.is_empty());
        assert!(
            router
                .departures(&[e], t("08:00:00"), t("09:00:00"))
                .is_empty()
        );
    }

    #[test]
    fn profile_keeps_each_departure_that_arrives_earlier() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        assert_eq!(
            profile(&tt, "A", "C", ("07:00:00", "09:00:00")),
            ["08:20:00 r1b A-C", "08:00:00 r1a A-C"]
        );
        // The window is half-open, and the 08:20 is outside it.
        assert_eq!(
            profile(&tt, "A", "C", ("07:00:00", "08:20:00")),
            ["08:00:00 r1a A-C"]
        );
    }

    #[test]
    fn profile_drops_earlier_departure_arriving_later() {
        // The 08:00 local arrives after the 08:10 express.
        let trips = "route_id,trip_id,service_id\n1,local,W\n1,express,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            local,A,08:00:00,08:00:00,1\nlocal,C,09:00:00,09:00:00,2\n\
            express,A,08:10:00,08:10:00,1\nexpress,C,08:40:00,08:40:00,2\n";
        let tt = timetable(
            trips,
            stop_times,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\n",
        );
        assert_eq!(
            profile(&tt, "A", "C", ("08:00:00", "09:00:00")),
            ["08:10:00 express A-C"]
        );
    }

    #[test]
    fn profile_keeps_fewer_rides_leaving_earlier() {
        // One journey leaves at 08:00 with one ride and arrives at 08:50.
        // Another leaves at 08:05 with two rides and arrives at 08:40.
        // Neither dominates: the first leaves earlier and has fewer rides.
        // A label from the later, two-ride run must not prune the earlier one-ride journey.
        let trips = "route_id,trip_id,service_id\n1,slow,W\n2,feeder,W\n5,fast,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            slow,A,08:00:00,08:00:00,1\nslow,C,08:50:00,08:50:00,2\n\
            feeder,A,08:05:00,08:05:00,1\nfeeder,B,08:10:00,08:10:00,2\n\
            fast,B,08:10:00,08:10:00,1\nfast,C,08:40:00,08:40:00,2\n";
        let tt = timetable(
            trips,
            stop_times,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nB,B,2,0\n",
        );
        assert_eq!(
            profile(&tt, "A", "C", ("08:00:00", "09:00:00")),
            ["08:05:00 feeder A-B, fast B-C", "08:00:00 slow A-C"]
        );
    }

    #[test]
    fn departures_skip_footpaths_between_origins() {
        let tt = timetable(
            TRIPS,
            STOP_TIMES,
            "from_stop_id,to_stop_id,transfer_type,min_transfer_time\nA,B,2,60\nB,A,2,60\n",
        );
        let router = Router::new(&tt);
        // From A and B: each one's own trains, but none of either's minus the walk from the other.
        let times = router.departures(
            &[stop(&tt, "A"), stop(&tt, "B")],
            t("08:00:00"),
            t("08:12:00"),
        );
        assert_eq!(times, [t("08:11:00"), t("08:10:00"), t("08:00:00")]);
    }

    /// A timetable on `stops` where every change at the same stop is cross-platform.
    fn timetable_at(stops: &str, trips: &str, stop_times: &str) -> Timetable {
        let changes: String = stops
            .lines()
            .skip(1)
            .map(|l| {
                let id = l.split(',').next().unwrap();
                format!("{id},{id},2,0\n")
            })
            .collect();
        let transfers =
            format!("from_stop_id,to_stop_id,transfer_type,min_transfer_time\n{changes}");
        let files = HashMap::from([
            ("stops.txt", stops),
            ("trips.txt", trips),
            ("stop_times.txt", stop_times),
            ("calendar.txt", CALENDAR),
            ("transfers.txt", transfers.as_str()),
        ]);
        let feed = Feed::load(&mut { files }).unwrap();
        Timetable::build(&feed, Date::new(2025, 9, 3).unwrap()).unwrap()
    }

    #[test]
    fn local_to_express_at_the_first_chance() {
        // Going downtown from 103 St, the 1 stops at every station, and the 2 at 96 St and 72 St.
        // Changing at 96 St or at 72 St catches the same 2, so both arrive at the same time,
        // and changing at 96 St is the one to take.
        let stops = "stop_id,stop_name\n\
            S103,103 St\nS96,96 St\nS86,86 St\nS79,79 St\nS72,72 St\nTS,Times Sq\n";
        let trips = "route_id,trip_id,service_id\n1,one,W\n2,two,W\n";
        let stop_times = "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
            one,S103,08:00:00,08:00:00,1\none,S96,08:02:00,08:02:00,2\n\
            one,S86,08:04:00,08:04:00,3\none,S79,08:06:00,08:06:00,4\n\
            one,S72,08:08:00,08:08:00,5\none,TS,08:20:00,08:20:00,6\n\
            two,S96,08:05:00,08:05:00,1\ntwo,S72,08:09:00,08:09:00,2\n\
            two,TS,08:14:00,08:14:00,3\n";
        let tt = timetable_at(stops, trips, stop_times);
        let (legs, js) = Router::new(&tt)
            .query(&[stop(&tt, "S103")], t("08:00:00"))
            .journeys(&[stop(&tt, "TS")]);
        let got: Vec<_> = js.iter().map(|j| summary(&tt, legs.of(j))).collect();
        assert_eq!(
            got,
            [vec!["one S103-TS"], vec!["one S103-S96", "two S96-TS"]]
        );
    }

    /// Fulton St to Bleecker St, with two ways that arrive at the same time:
    /// the uptown 5 to Brooklyn Bridge and then the uptown 6,
    /// or the 5 on to 14 St and then a downtown 6 back.
    fn fulton_to_bleecker(uptown_at: &str, downtown_at: &str) -> Vec<String> {
        // 14 St is listed first, so its downtown 6 is scanned and found first.
        let stops = "stop_id,stop_name\n\
            US,14 St-Union Sq\nFU,Fulton St\nBB,Brooklyn Bridge-City Hall\n\
            BLN,Bleecker St\nBLS,Bleecker St\n";
        let trips = "route_id,trip_id,service_id\n5,five,W\n6,up,W\n6,down,W\n";
        let stop_times = format!(
            "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
             five,FU,08:00:00,08:00:00,1\nfive,BB,08:02:00,08:02:00,2\n\
             five,US,08:06:00,08:06:00,3\n\
             up,BB,08:04:00,08:04:00,1\nup,{uptown_at},08:10:00,08:10:00,2\n\
             down,US,08:07:00,08:07:00,1\ndown,{downtown_at},08:10:00,08:10:00,2\n"
        );
        let tt = timetable_at(stops, trips, &stop_times);
        let (legs, js) = Router::new(&tt)
            .query(&[stop(&tt, "FU")], t("08:00:00"))
            .journeys(&[stop(&tt, "BLN"), stop(&tt, "BLS")]);
        assert_eq!(js.len(), 1);
        summary(&tt, legs.of(&js[0]))
    }

    #[test]
    fn change_at_the_first_chance_not_after_riding_past() {
        let want = ["five FU-BB", "up BB-BLN"];
        // Both arrive at one stop, so the tie is between that stop's labels.
        assert_eq!(fulton_to_bleecker("BLN", "BLN"), want);
        // Each arrives at its own direction's stop, so the tie is between the destination's two stops.
        assert_eq!(fulton_to_bleecker("BLN", "BLS"), want);
    }
}

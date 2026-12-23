//! Round-based earliest-arrival RAPTOR (Delling, Pajor, Werneck 2012).
//!
//! Phase 3 of `raptor_design.md`.
//! Round `k` finds journeys of exactly `k` rides,
//! kept only if they arrive earlier than any journey with fewer,
//! so the rounds that reach a stop give its Pareto set over (arrival, rides).
//! Every label is a `Reach` of its own, with the one it was boarded from,
//! so a journey is always the one the label's round computed,
//! whatever lowers the labels before it later.

use std::ops::{Index, IndexMut, Range};

use crate::gtfs::Secs;
use crate::timetable::{Pattern, StopIdx, Timetable};

/// Most rides in a journey by default: 5, one more than the 4-ride trips riders take
/// (Anita's cap of 3 cut those off),
/// for the rare fastest trip that takes 5.
pub const DEFAULT_MAX_RIDES: usize = 5;

const NEVER: Secs = Secs::MAX;

/// A ride on one trip of a pattern, between two of its stops:
/// how a stop was reached by train, and a journey's leg on one.
/// Its stops and times are looked up, not stored:
/// a date's profiles hold millions of these.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Ride {
    /// A timetable has well under 2^16 patterns, and a pattern trips and stops
    /// (`Router::with_max_rides` checks).
    pub pattern: u16,
    pub trip: u16,
    /// Positions in the pattern's stops, for the stops passed between.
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

// Down from 36 when a ride stored its stops and times.
const _: () = assert!(size_of::<Leg>() == 16);

/// A journey, whose legs are in the `Legs` it was extracted into.
#[derive(Clone, Debug, PartialEq)]
pub struct Journey {
    pub depart: Secs,
    pub arrive: Secs,
    rides: u8,
    /// Where its legs are in its `Legs`.
    legs: Range<u32>,
}

impl Journey {
    pub fn rides(&self) -> usize {
        usize::from(self.rides)
    }
}

/// The legs of a query's journeys, all in one `Vec`:
/// a `Vec` per journey was ~900k allocations live at once,
/// assigning a sample of a date's OD rows.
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

/// A stop reached by train: the last ride there, and how it was boarded.
/// A journey is a chain of these, from its last ride back to its first.
#[derive(Clone, Copy, Debug)]
pub(crate) struct Reach {
    pub ride: Ride,
    pub arrive: Secs,
    /// The ride before, or `NONE` for the first.
    pub before: ReachIdx,
    /// The stop walked from to board, after the ride before or from an origin,
    /// or `NONE` if boarded where that ride alighted, or at an origin.
    pub walked_from: StopIdx,
}

/// How a stop came to be ready to board from: `Reach::before` and `Reach::walked_from`.
#[derive(Clone, Copy, Debug)]
struct Ready {
    before: ReachIdx,
    walked_from: StopIdx,
}

/// A train leaving a stop, among all the stop's, in order.
/// In as few bytes as hold a feed's (`Router::with_max_rides` checks), like all the rest
/// a query looks up: it waits on memory more than it computes.
#[derive(Clone, Copy, Debug)]
struct Departure {
    depart: Secs,
    /// Where in its pattern, by `Router::positions`.
    position: u16,
    trip: u16,
}

/// A stop's appearance in a pattern.
#[derive(Clone, Copy, Debug)]
struct Position {
    stop: u16,
    pattern: u16,
}

/// Where a pattern's positions and times are in its `Router`'s flat arrays:
/// a `Vec` a trip was a cache miss for each trip looked at.
#[derive(Clone, Copy, Debug)]
struct PatternTimes {
    /// Its first position's index in `Router::positions`, and its last's plus one.
    first: u32,
    end: u32,
    /// Where its trips' arrivals start in `Router::arrives`,
    /// and its trips in `Router::starts`.
    arrives: u32,
    starts: u32,
}

/// Per-timetable indices, built once and shared by every query.
pub struct Router<'a> {
    tt: &'a Timetable,
    /// Every pattern's stops, pattern by pattern.
    positions: Vec<Position>,
    patterns: Vec<PatternTimes>,
    /// Each stop's trains, by when they leave, from `first_departure[s]`.
    departures: Vec<Departure>,
    first_departure: Vec<u32>,
    /// Each pattern's trips' arrivals at each of their stops in order, trip by trip,
    /// in seconds after the trip's in `starts`, its first.
    arrives: Vec<u16>,
    starts: Vec<Secs>,
    /// Each position's pattern's trip count: `Labels::ridden` with none ridden.
    none_ridden: Vec<u16>,
    /// Most rides in a journey: queries run this many rounds.
    max_rides: usize,
    /// How long before a train leaves a rider must be ready to board it,
    /// whether starting, changing trains, or after a walk.
    board_slack: Secs,
}

/// Labels per round, kept across runs of one range query.
///
/// A label is only lowered, never reset,
/// so after runs at departures `d1 > d2 > ...`,
/// a label lowered in the run at `d` is a journey leaving at `d`
/// that beats every journey leaving later with no more rides.
///
/// Likewise a train ridden from a stop in a run, or in an earlier round,
/// has lowered every label it can, and so has every later train of its pattern
/// (none overtakes another):
/// `ridden` keeps the earliest such train, and only earlier ones are ridden again.
/// Nearly every train a run could board is one a later departure already rode,
/// so this is what makes a run cost what it changes, not what it reaches.
/// It changes no label, not even which of two rides arriving at once is kept:
/// that's only between rides that first lower a label in the same run and round,
/// and a train as late as a ridden one arrives no earlier than a label already there.
///
/// So a ride is only boarded at a stop the same run got ready at,
/// and every ride of a journey is one its own run found.
pub struct Labels<'a> {
    router: &'a Router<'a>,
    /// The latest run's departure, and how many `reaches` there were before it.
    depart: Secs,
    before_run: ReachIdx,
    reaches: Vec<Reach>,
    /// `reached[(k, s)]`: at `s` on the `k`th ride, or `NONE`.
    reached: Rounds<ReachIdx>,
    /// The earliest arrival at each stop on at most `k` rides,
    /// and the earliest a rider's ready to board there after them.
    best_arrival: Rounds<Secs>,
    best_ready: Rounds<Secs>,
    /// How the latest to lower `best_ready` in round `k` itself did.
    ready: Rounds<Ready>,
    /// Which of each stop's trains, and every later one, were caught
    /// after at most `k` rides, as an index in `Router::departures`.
    caught: Rounds<u32>,
    /// The earliest trip of its pattern ridden on from each position,
    /// on at most the `k`th ride, or how many trips it has for none.
    ridden: Rounds<u16>,
    /// Each round's stops the latest run lowered `reached` at, in order,
    /// where each round's end.
    lowered: Vec<StopIdx>,
    lowered_ends: Vec<usize>,
    /// Scratch for a round: the stops it's ready at,
    /// the positions a train worth riding is boarded at, and which,
    /// and the stops rides lower.
    marked: Vec<StopIdx>,
    boarding: BitSet,
    boarding_trip: Vec<u16>,
    improved: BitSet,
}

/// Small integers, taken out in order.
#[derive(Debug)]
struct BitSet(Vec<u64>);

impl BitSet {
    fn new(len: usize) -> Self {
        Self(vec![0; len.div_ceil(64)])
    }

    fn insert(&mut self, i: usize) {
        self.0[i / 64] |= 1 << (i % 64);
    }

    /// Takes `i` out, and whether it was in.
    fn remove(&mut self, i: usize) -> bool {
        let (word, bit) = (&mut self.0[i / 64], 1 << (i % 64));
        let was = *word & bit != 0;
        *word &= !bit;
        was
    }

    /// Takes the least out, none being in the words before `word`,
    /// which it moves on to the least's.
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

/// A label per (round, stop), indexed `[(k, s)]`.
/// One `Vec`, not one per round: routing ran ~5% fewer instructions.
/// Round-major, not stop-major: a round touches many stops' labels in it
/// and the round before, and packing each round's densely kept L1 misses
/// ~3% fewer than keeping a stop's rounds together.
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
    /// Each round's labels, all `labels`.
    fn repeat(rounds: usize, labels: &[T]) -> Self {
        Self {
            labels: labels.repeat(rounds),
            rounds,
            stops: labels.len(),
        }
    }

    /// Sets each round's labels to `labels`, as `repeat`.
    fn reset_to(&mut self, labels: &[T]) {
        for round in 0..self.rounds {
            self.labels[round * self.stops..][..self.stops].copy_from_slice(labels);
        }
    }

    /// Lowers `s`'s labels in rounds `k..` to `label`, where each is the least
    /// of its round's and those before, so none is above an earlier round's.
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

/// Where a query starts: its origins, and the stops walked to from them,
/// `(from, to, walk)`, before the first train.
struct Starts<'q> {
    origins: &'q [StopIdx],
    walks: Vec<(StopIdx, StopIdx, Secs)>,
}

/// A journey to one of a range query's target sets, as its last `Reach`.
#[derive(Clone, Copy, Debug)]
pub(crate) struct Found {
    pub depart: Secs,
    pub reach: ReachIdx,
    pub rides: u8,
}

/// A range query's sets of stops to find journeys to.
pub(crate) struct Targets {
    /// The sets each stop is in, from `first_set[s]`: almost always one or none.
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

    /// Finds journeys of at most `max_rides` rides.
    pub fn with_max_rides(tt: &'a Timetable, max_rides: usize) -> Self {
        assert!(
            (1..=usize::from(u8::MAX)).contains(&max_rides),
            "max rides {max_rides}: a journey's rides are a `u8`, and at least 1"
        );
        let index = |i: usize| u32::try_from(i).expect("under 2^32 stop times");
        let mut patterns = Vec::with_capacity(tt.patterns.len());
        let (mut positions, mut none_ridden) = (Vec::new(), Vec::new());
        let (mut arrives, mut starts) = (Vec::new(), Vec::new());
        // Fewer than the most a `u16` holds, for a count to fit too.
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
            // A pattern's trips leaving at once stay in order, so the first is caught last.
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

    /// Boards only trains leaving at least `board_slack` after a rider is ready to board,
    /// rather than any leaving once they're ready.
    /// To match R5, which boards only trains leaving more than 60 s after (`MINIMUM_BOARD_WAIT_SEC`),
    /// that's 61 s.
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
            // None caught: each stop's trains end where the next's start.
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

    /// Every stop's earliest arrivals from `origins`, leaving at `depart`.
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

    /// Stop `s`'s trains, in order.
    fn leaving(&self, s: StopIdx) -> &[Departure] {
        let s = s as usize;
        let (first, end) = (self.first_departure[s], self.first_departure[s + 1]);
        &self.departures[first as usize..end as usize]
    }

    /// Every time in `[from, until)` a journey from `origins` can start
    /// by boarding a train, at an origin or after a footpath from one,
    /// with the board slack to spare, latest first, as range RAPTOR runs them.
    pub fn departures(&self, origins: &[StopIdx], from: Secs, until: Secs) -> Vec<Secs> {
        let Starts { walks, .. } = self.starts(origins);
        // Not walking to another origin, already a start without the walk:
        // its departures less the walk would be runs finding nothing new.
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
    /// of journeys from `origins` departing in `[from, until)`,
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
    /// Forgets every run, to start another range query without allocating.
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

    /// `Router::profile`, from labels with no runs yet:
    /// each of `targets`' journeys, latest departure first and then fewest rides,
    /// into `found`, each of whose `Vec`s it clears first.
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
        // Each target set's earliest arrival on at most `k` rides, over the runs so far.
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
                        // Lowered this run, so it leaves now,
                        // and beats every journey with no more rides leaving now or later.
                        if arrive < best[(k, t)] {
                            best.lower_from(k, t, arrive);
                            match found.last_mut() {
                                // An earlier arrival at another of the set's stops this round.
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

    /// When `reach`'s ride leaves:
    /// of rides arriving at once, `lower_ride` and `earliest` keep the one boarded first.
    fn boarded(&self, reach: ReachIdx) -> Secs {
        self.reaches[reach as usize].ride.depart(self.router.tt)
    }

    /// Every stop reached, by its `ReachIdx`.
    pub(crate) fn reaches(&self) -> &[Reach] {
        &self.reaches
    }

    /// Lowers labels with journeys from `origins` leaving at `depart`.
    /// Runs of a range query must go latest first.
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

    /// Lowers labels with journeys leaving at `depart`
    /// and reaching each `(stop, walk)` of `access` after its walk,
    /// as from a place off the network, not a stop:
    /// the walks already go to every stop worth starting from, so no footpaths follow.
    /// Runs of a range query must go latest first.
    pub fn run_access(&mut self, access: &[(StopIdx, Secs)], depart: Secs) {
        self.start_run(depart);
        for &(s, walk) in access {
            self.lower_ready(0, s, depart + walk, NONE, NONE);
        }
        self.rounds();
    }

    /// Each stop's earliest arrival by train, on any number of rides, `NEVER` if none:
    /// after runs of a range query, of journeys leaving at the latest run's departure or later.
    pub fn arrivals(&self) -> impl Iterator<Item = Secs> {
        let k = self.best_arrival.rounds - 1;
        (0..self.best_arrival.stops).map(move |s| self.best_arrival[(k, s)])
    }

    /// Rounds `1..` from the stops `marked` ready in round 0.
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
            // No round follows the last to board in.
            if k + 1 < self.reached.rounds {
                self.change(k, first);
            }
        }
    }

    /// Finds every train caught at the stops marked in round `k - 1`
    /// that's earlier than any ridden on from there on at most `k` rides.
    /// Only at a stop marked: any other's were caught and ridden once it was.
    fn board(&mut self, k: usize) {
        let router = self.router;
        for &s in &self.marked {
            let at = (k - 1, s as usize);
            let ready = self.best_ready[at] + router.board_slack;
            let (first, end) = (router.first_departure[s as usize], self.caught[at]);
            let uncaught = &router.departures[first as usize..end as usize];
            let mut caught = 0;
            // Latest first, so a position is left with its pattern's earliest.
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

    /// Rides each of the trains `board` found, patterns in order,
    /// to keep the same one of rides arriving at once,
    /// changing to an earlier one of its pattern where that's caught,
    /// until one as early was ridden from there before.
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
                // From here on, no train as late lowers anything it hasn't.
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

    /// Lowers the `k`th ride's arrival at `s` to `arrive`,
    /// no later than any there on as many rides or fewer, if it beats them.
    /// Of rides arriving at once in one run, keeps the one boarded first:
    /// changing trains at the first chance, not riding on to change later,
    /// like from a 1 to a 2 at 96 St rather than at 72 St, going downtown.
    fn lower_ride(&mut self, k: usize, s: usize, arrive: Secs, ride: Ride, board_stop: StopIdx) {
        let current = self.reached[(k, s)];
        // Lowered already in this round of this run, so no later round has used it yet.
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

    /// Gets ready to board again at each stop round `k` lowered, `lowered[first..]`,
    /// after its change time, and at each it's walked to from there.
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

    /// Lowers when a rider's ready to board at `s` after `k` rides to `t`,
    /// if it beats every time there after as many or fewer, and marks it.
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

    /// The Pareto set of journeys to any of `targets`, fewest rides first:
    /// each arrives strictly earlier than every one with fewer rides.
    /// Of those arriving at once on as many, the one whose last ride boarded first.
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

    /// The journey leaving at `depart` whose last of its `rides` is `last`,
    /// its legs appended to `legs`.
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
    /// Each leg starts no earlier than the one before it ends,
    /// the first no earlier than the journey's departure.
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

    /// `(trip_id, board stop, alight stop)` of each ride, and walks as `walk`.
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
        // 1 minute to B makes the 08:11 to D; 10 minutes to A misses the 08:00 to C.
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
        // Leaving earlier still waits for the 08:20 when the 08:00 is gone.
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
        // Cross-platform at B: make the 08:11.
        assert_eq!(a_to_d("07:59:00", 0), [["r1a A-B", "r2a B-D"]]);
        // At least the slack: a minute still makes the 08:00 at A and the 08:11 at B.
        assert_eq!(a_to_d("07:59:00", 60), [["r1a A-B", "r2a B-D"]]);
        // 61 s makes the 08:00 leaving 2 minutes early, but not the 08:11.
        assert_eq!(a_to_d("07:58:00", 61), [["r1a A-B", "r2b B-D"]]);
        // Leaving 1 minute early, it misses the 08:00,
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
        // Cross-platform at B: make the 08:11.
        assert_eq!(
            a_to_d(&format!("{header}B,B,2,0\n")),
            [["r1a A-B", "r2a B-D"]]
        );
        // 180s at B: miss it, take the 08:15.
        assert_eq!(
            a_to_d(&format!("{header}B,B,2,180\n")),
            [["r1a A-B", "r2b B-D"]]
        );
        // No row for B: the feed's most common change time, 180s at A.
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
        // E's own change time doesn't apply on top of the walk.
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
        // r1a and r1b overtake each other at C, so they're separate patterns.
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
        // Transferring to route 5 arrives no earlier than staying on, so only one journey.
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
        // From A or B, to C or D: B-D on r2a is earliest.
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
        // From E: its own 08:00, and B's trains less the 2 min walk.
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
        // Open to start walking from 08:00 to 08:05.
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
        // 08:00 one ride arriving 08:50; 08:05 two rides arriving 08:40.
        // Neither dominates: one leaves earlier with fewer rides.
        // A label from the later, two-ride run mustn't prune the earlier one-ride journey.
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
        // From A and B: their own trains, and none of either's less the walk from the other.
        let times = router.departures(
            &[stop(&tt, "A"), stop(&tt, "B")],
            t("08:00:00"),
            t("08:12:00"),
        );
        assert_eq!(times, [t("08:11:00"), t("08:10:00"), t("08:00:00")]);
    }

    /// A timetable on `stops`, every same-stop change cross-platform.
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
        // Downtown from 103 St: the 1 stops everywhere, the 2 at 96 St and 72 St.
        // Changing at 96 St or 72 St catches the same 2, so arrives at once;
        // changing at 96 St is the one to take.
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

    /// Fulton St to Bleecker St, arriving at once either way:
    /// the uptown 5 to Brooklyn Bridge and the uptown 6 there,
    /// or the 5 on to 14 St and a downtown 6 back.
    fn fulton_to_bleecker(uptown_at: &str, downtown_at: &str) -> Vec<String> {
        // 14 St first, so its downtown 6 is scanned and found first.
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
        // Arriving at one stop: the tie is between its labels.
        assert_eq!(fulton_to_bleecker("BLN", "BLN"), want);
        // Arriving at each direction's stop: the tie is between the destination's stops.
        assert_eq!(fulton_to_bleecker("BLN", "BLS"), want);
    }
}

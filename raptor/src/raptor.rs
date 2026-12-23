//! Round-based earliest-arrival RAPTOR (Delling, Pajor, Werneck 2012).
//!
//! Phase 3 of `raptor_design.md`.
//! Round `k` finds journeys of exactly `k` rides,
//! kept only if they arrive earlier than any journey with fewer,
//! so the rounds that reach a stop give its Pareto set over (arrival, rides).
//! Every label has its own backpointer per round,
//! so a journey is always extracted from the round that computed it.

use std::ops::{Index, IndexMut, Range};

use crate::gtfs::Secs;
use crate::timetable::{Pattern, StopIdx, Timetable};

/// Most rides in a journey by default: 5, one more than the 4-ride trips riders take
/// (Anita's cap of 3 cut those off),
/// for the rare fastest trip that takes 5.
pub const DEFAULT_MAX_RIDES: usize = 5;

const NEVER: Secs = Secs::MAX;

/// How a stop came to be ready to board from.
#[derive(Clone, Copy, Debug, PartialEq)]
enum Ready {
    Origin,
    /// Alighted here in the same round, then waited out the stop's change time.
    Change,
    /// Walked here from another stop, after alighting there (or from an origin in round 0).
    Walk {
        from: StopIdx,
    },
}

/// A ride on one trip of a pattern, between two of its stops:
/// how a stop was reached by train, and a journey's leg on one.
/// Its stops and times are looked up, not stored:
/// a date's profiles hold millions of these.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Ride {
    pub pattern: u32,
    pub trip: u32,
    /// Positions in the pattern's stops, for the stops passed between.
    /// A pattern has well under 2^16 stops (`Router::new` checks).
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

/// The first of `departs`, in order, the last at `ready` or later, that is too.
/// Looked for from the end, further back each time, as it's mostly near it.
fn first_from(departs: &[Secs], ready: Secs) -> usize {
    let (mut late, mut step) = (departs.len() - 1, 1);
    while let Some(i) = late.checked_sub(step) {
        if departs[i] < ready {
            return i + 1 + departs[i + 1..late].partition_point(|&d| d < ready);
        }
        (late, step) = (i, step * 2);
    }
    departs[..late].partition_point(|&d| d < ready)
}

/// Per-timetable indices, built once and shared by every query.
pub struct Router<'a> {
    tt: &'a Timetable,
    /// Each stop's every appearance in a pattern.
    calls: Vec<Vec<Call>>,
    patterns: Vec<PatternTimes>,
    /// Each pattern's trips' departures, in order, at each of its stops in turn:
    /// catching a train looks along one stop's.
    departs: Vec<Secs>,
    /// Each pattern's trips' arrivals at each of their stops in order, trip by trip:
    /// riding one looks along the trip.
    arrives: Vec<Secs>,
    /// How many (pattern, position)s there are, over every pattern.
    positions: usize,
    /// Most rides in a journey: queries run this many rounds.
    max_rides: usize,
    /// How long before a train leaves a rider must be ready to board it,
    /// whether starting, changing trains, or after a walk.
    board_slack: Secs,
}

/// A stop's appearance in a pattern.
#[derive(Clone, Copy, Debug)]
struct Call {
    pattern: u32,
    pos: u32,
    /// Its index among every pattern's positions, as `Labels::ridden` has them.
    slot: u32,
    /// Where its trips' departures start in `Router::departs`.
    departs: u32,
}

/// Where a pattern's times are in its `Router`'s, all in two `Vec`s,
/// not a `Vec` a trip, which was a cache miss for each trip looked at.
#[derive(Clone, Copy, Debug)]
struct PatternTimes {
    trips: u32,
    /// Its first position's index among every pattern's.
    slot: u32,
    /// Where its times start in `Router::departs` and `Router::arrives`.
    times: u32,
}

/// A train worth boarding: earlier in its pattern than any yet ridden on from there.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord)]
struct Boarding {
    pattern: u32,
    pos: u32,
    trip: u32,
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
pub struct Labels<'a> {
    router: &'a Router<'a>,
    /// The latest run's departure.
    depart: Secs,
    /// `ride_arrival[(k, s)]`: arriving at `s` on the `k`th ride.
    ride_arrival: Rounds<Secs>,
    ride_from: Rounds<Option<Ride>>,
    /// The departure of the run that set each `ride_arrival`.
    ride_run: Rounds<Secs>,
    /// `ready[(k, s)]`: able to board at `s` after `k` rides.
    ready: Rounds<Secs>,
    ready_from: Rounds<Option<Ready>>,
    /// The earliest of `ride_arrival` and of `ready` in rounds `0..=k`.
    best_arrival: Rounds<Secs>,
    best_ready: Rounds<Secs>,
    /// The earliest trip of its pattern ridden on from each position (`Call::slot`)
    /// in rounds `0..=k`, or how many trips it has for none.
    ridden: Rounds<u32>,
    /// Stops whose `ride_arrival` the latest run lowered, more than once if in more rounds.
    lowered: Vec<StopIdx>,
    /// Scratch for a round.
    boardings: Vec<Boarding>,
    improved: Vec<StopIdx>,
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
    /// Lowers `s`'s labels in rounds `k..` to `label`, where they're a minimum
    /// over the rounds up to each, so no later round's is above an earlier one's.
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
        let mut calls = vec![Vec::new(); tt.stops.len()];
        let mut patterns = Vec::with_capacity(tt.patterns.len());
        let (mut departs, mut arrives) = (Vec::new(), Vec::new());
        let index = |i: usize| u32::try_from(i).expect("under 2^32 stop times");
        let mut positions = 0;
        for (p, pattern) in tt.patterns.iter().enumerate() {
            assert!(
                u16::try_from(pattern.stops.len()).is_ok(),
                "a pattern with {} stops: `Ride` positions are `u16`",
                pattern.stops.len()
            );
            patterns.push(PatternTimes {
                trips: index(pattern.trips.len()),
                slot: index(positions),
                times: index(departs.len()),
            });
            for (pos, &s) in pattern.stops.iter().enumerate() {
                calls[s as usize].push(Call {
                    pattern: index(p),
                    pos: index(pos),
                    slot: index(positions + pos),
                    departs: index(departs.len()),
                });
                departs.extend(pattern.trips.iter().map(|t| t.times[pos].1));
            }
            for trip in &pattern.trips {
                arrives.extend(trip.times.iter().map(|&(arrive, _)| arrive));
            }
            positions += pattern.stops.len();
        }
        Self {
            tt,
            calls,
            patterns,
            departs,
            arrives,
            positions,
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
            ride_arrival: Rounds::new(rounds, n, NEVER),
            ride_from: Rounds::new(rounds, n, None),
            ride_run: Rounds::new(rounds, n, NEVER),
            ready: Rounds::new(rounds, n, NEVER),
            ready_from: Rounds::new(rounds, n, None),
            best_arrival: Rounds::new(rounds, n, NEVER),
            best_ready: Rounds::new(rounds, n, NEVER),
            ridden: self.none_ridden(rounds),
            lowered: Vec::new(),
            boardings: Vec::new(),
            improved: Vec::new(),
        }
    }

    /// Each round's `Labels::ridden` with no trip ridden.
    fn none_ridden(&self, rounds: usize) -> Rounds<u32> {
        let mut ridden = Rounds::new(rounds, self.positions, 0);
        for round in ridden.labels.chunks_mut(self.positions.max(1)) {
            for (pattern, times) in self.tt.patterns.iter().zip(&self.patterns) {
                let first = times.slot as usize;
                round[first..first + pattern.stops.len()].fill(times.trips);
            }
        }
        ridden
    }

    /// `call`'s trips' departures from its stop.
    fn departs(&self, call: Call) -> &[Secs] {
        let first = call.departs as usize;
        &self.departs[first..first + self.patterns[call.pattern as usize].trips as usize]
    }

    /// Every stop's earliest arrivals from `origins`, leaving at `depart`.
    pub fn query(&self, origins: &[StopIdx], depart: Secs) -> Labels<'_> {
        let mut labels = self.labels();
        labels.run(origins, depart);
        labels
    }

    /// Every time in `[from, until)` a journey from `origins` can start
    /// by boarding a train, at an origin or after a footpath from one,
    /// with the board slack to spare, latest first, as range RAPTOR runs them.
    pub fn departures(&self, origins: &[StopIdx], from: Secs, until: Secs) -> Vec<Secs> {
        let mut starts: Vec<(StopIdx, Secs)> = origins.iter().map(|&o| (o, 0)).collect();
        for &o in origins {
            // Not to another origin, already a start without the walk:
            // its departures less the walk would be runs finding nothing new.
            starts.extend(self.tt.footpaths[o as usize].iter().filter(|&&(s, _)| {
                !origins.contains(&s) && !self.tt.changes_only.contains(&(o, s))
            }));
        }
        let mut times = Vec::new();
        for (s, walk) in starts {
            for &call in &self.calls[s as usize] {
                times.extend(
                    self.departs(call)
                        .iter()
                        .map(|depart| depart - walk - self.board_slack)
                        .filter(|t| (from..until).contains(t)),
                );
            }
        }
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
        let mut legs = Legs::default();
        let mut journeys = vec![Vec::new(); targets.len()];
        // Each target set's earliest arrival per round, over the runs so far.
        let mut best = vec![vec![NEVER; self.max_rides + 1]; targets.len()];
        // Which target sets each stop is in, so a run looks only at those it lowered.
        let mut sets_of: Vec<Vec<u32>> = vec![Vec::new(); self.tt.stops.len()];
        for (i, target) in targets.iter().enumerate() {
            for &s in *target {
                sets_of[s as usize].push(i as u32);
            }
        }
        let mut reached: Vec<u32> = Vec::new();
        for depart in self.departures(origins, from, until) {
            labels.run(origins, depart);
            reached.clear();
            reached.extend(labels.lowered.iter().flat_map(|&s| &sets_of[s as usize]));
            reached.sort_unstable();
            reached.dedup();
            for &i in &reached {
                let (target, best) = (targets[i as usize], &mut best[i as usize]);
                let mut fewer = NEVER;
                for (k, best) in best.iter_mut().enumerate().skip(1) {
                    let arrive = labels.arrival(k, target);
                    // Lowered this run, so it leaves now,
                    // and beats every journey with fewer rides leaving now or later.
                    if arrive < *best && arrive < fewer {
                        let (_, stop) = labels.earliest(k, target);
                        journeys[i as usize].push(labels.extract(k, stop, &mut legs));
                    }
                    *best = arrive;
                    fewer = fewer.min(arrive);
                }
            }
        }
        (legs, journeys)
    }
}

impl Labels<'_> {
    /// Lowers labels with journeys from `origins` leaving at `depart`.
    /// Runs of a range query must go latest first.
    pub fn run(&mut self, origins: &[StopIdx], depart: Secs) {
        debug_assert!(depart <= self.depart, "runs must go latest first");
        self.depart = depart;
        self.lowered.clear();
        let tt = self.router.tt;

        let mut marked = Vec::new();
        for &o in origins {
            if self.lower_ready(0, o, depart, Ready::Origin) {
                marked.push(o);
            }
        }
        for &o in origins {
            for &(to, walk) in &tt.footpaths[o as usize] {
                if !tt.changes_only.contains(&(o, to))
                    && tt.walk_open(o, to, depart)
                    && self.lower_ready(0, to, depart + walk, Ready::Walk { from: o })
                {
                    marked.push(to);
                }
            }
        }
        self.rounds(marked);
    }

    /// Lowers labels with journeys leaving at `depart`
    /// and reaching each `(stop, walk)` of `access` after its walk,
    /// as from a place off the network, not a stop:
    /// the walks already go to every stop worth starting from, so no footpaths follow.
    /// Runs of a range query must go latest first.
    pub fn run_access(&mut self, access: &[(StopIdx, Secs)], depart: Secs) {
        debug_assert!(depart <= self.depart, "runs must go latest first");
        self.depart = depart;
        self.lowered.clear();
        let mut marked = Vec::new();
        for &(s, walk) in access {
            if self.lower_ready(0, s, depart + walk, Ready::Origin) {
                marked.push(s);
            }
        }
        marked.sort_unstable();
        marked.dedup();
        self.rounds(marked);
    }

    /// Each stop's earliest arrival by train, on any number of rides, `NEVER` if none:
    /// after runs of a range query, of journeys leaving at the latest run's departure or later.
    pub fn arrivals(&self) -> impl Iterator<Item = Secs> {
        let k = self.ride_arrival.rounds - 1;
        (0..self.ride_arrival.stops).map(move |s| self.best_arrival[(k, s)])
    }

    /// Rounds `1..` from the stops `marked` ready in round 0.
    fn rounds(&mut self, mut marked: Vec<StopIdx>) {
        let router = self.router;
        let tt = router.tt;
        let mut boardings = std::mem::take(&mut self.boardings);
        let mut improved = std::mem::take(&mut self.improved);

        for k in 1..self.ride_arrival.rounds {
            if marked.is_empty() {
                break;
            }
            // Every train now caught that's earlier than any ridden on from there.
            // Only at a stop marked: any other's were caught and ridden once it was.
            boardings.clear();
            for &s in &marked {
                let ready = self.ready[(k - 1, s as usize)] + router.board_slack;
                for &call in &router.calls[s as usize] {
                    let ridden = self.ridden[(k, call.slot as usize)] as usize;
                    let before = &router.departs(call)[..ridden];
                    // Mostly the one before leaves too soon, so there's none;
                    // otherwise, it's mostly one or two before.
                    if before.last().is_none_or(|&depart| depart < ready) {
                        continue;
                    }
                    let trip = first_from(before, ready);
                    boardings.push(Boarding {
                        pattern: call.pattern,
                        pos: call.pos,
                        trip: trip as u32,
                    });
                }
            }
            // Patterns in order, to keep the same one of rides arriving at once,
            // each from its first boarding on.
            boardings.sort_unstable();

            improved.clear();
            for boardings in boardings.chunk_by(|a, b| a.pattern == b.pattern) {
                self.ride(k, boardings, &mut improved);
            }

            marked.clear();
            improved.sort_unstable();
            improved.dedup();
            self.lowered.extend_from_slice(&improved);
            for &s in &improved {
                let arrive = self.ride_arrival[(k, s as usize)];
                if self.lower_ready(k, s, arrive + tt.min_change[s as usize], Ready::Change) {
                    marked.push(s);
                }
            }
            for &s in &improved {
                let arrive = self.ride_arrival[(k, s as usize)];
                for &(to, walk) in &tt.footpaths[s as usize] {
                    if tt.walk_open(s, to, arrive)
                        && self.lower_ready(k, to, arrive + walk, Ready::Walk { from: s })
                    {
                        marked.push(to);
                    }
                }
            }
            marked.sort_unstable();
            marked.dedup();
        }
        (self.boardings, self.improved) = (boardings, improved);
    }

    /// Rides one pattern's trains from each of `boardings`, by position,
    /// changing to an earlier one where it's caught,
    /// until one as early was ridden from there before,
    /// adding the stops whose labels it lowers to `improved`.
    fn ride(&mut self, k: usize, boardings: &[Boarding], improved: &mut Vec<StopIdx>) {
        let router = self.router;
        let p = boardings[0].pattern;
        let PatternTimes { slot, times, .. } = router.patterns[p as usize];
        let stops = &router.tt.patterns[p as usize].stops;
        let mut boardings = boardings.iter().peekable();
        while let Some(first) = boardings.next() {
            let (mut trip, mut board_pos) = (first.trip, first.pos);
            let mut pos = first.pos as usize;
            loop {
                // From `pos`, no train as late lowers anything it hasn't.
                let slot = slot as usize + pos;
                if self.ridden[(k, slot)] <= trip {
                    break;
                }
                self.ridden.lower_from(k, slot, trip);
                pos += 1;
                if pos == stops.len() {
                    break;
                }
                let s = stops[pos];
                let arrive = router.arrives[times as usize + trip as usize * stops.len() + pos];
                let ride = Ride {
                    pattern: p,
                    trip,
                    board_pos: board_pos as u16,
                    alight_pos: pos as u16,
                };
                if self.lower_ride(k, s, arrive, ride) {
                    improved.push(s);
                }
                while let Some(next) = boardings.next_if(|b| b.pos as usize <= pos) {
                    if next.pos as usize == pos && next.trip < trip {
                        (trip, board_pos) = (next.trip, next.pos);
                    }
                }
            }
        }
    }

    /// Lowers `ride_arrival[(k, s)]` if `arrive` beats it
    /// and every arrival there with fewer rides.
    /// Of rides arriving at once in one run, keeps the one boarded first:
    /// changing trains at the first chance, not riding on to change later,
    /// like from a 1 to a 2 at 96 St rather than at 72 St, going downtown.
    /// Only true if `arrive` is earlier: an equal one changes no later label's time.
    fn lower_ride(&mut self, k: usize, s: StopIdx, arrive: Secs, ride: Ride) -> bool {
        let tt = self.router.tt;
        let s = s as usize;
        let best = self.best_arrival[(k, s)];
        if best < arrive {
            return false;
        }
        if best == arrive {
            if self.ride_arrival[(k, s)] == arrive
                && self.ride_run[(k, s)] == self.depart
                && self.ride_from[(k, s)].is_some_and(|r| ride.depart(tt) < r.depart(tt))
            {
                self.ride_from[(k, s)] = Some(ride);
            }
            return false;
        }
        self.best_arrival.lower_from(k, s, arrive);
        self.ride_arrival[(k, s)] = arrive;
        self.ride_from[(k, s)] = Some(ride);
        self.ride_run[(k, s)] = self.depart;
        true
    }

    /// Lowers `ready[(k, s)]` if `t` beats it and every readiness there with fewer rides.
    fn lower_ready(&mut self, k: usize, s: StopIdx, t: Secs, how: Ready) -> bool {
        let s = s as usize;
        if self.best_ready[(k, s)] <= t {
            return false;
        }
        self.best_ready.lower_from(k, s, t);
        self.ready[(k, s)] = t;
        self.ready_from[(k, s)] = Some(how);
        true
    }

    /// The earliest arrival at any of `targets` on the `k`th ride.
    fn arrival(&self, k: usize, targets: &[StopIdx]) -> Secs {
        targets
            .iter()
            .map(|&t| self.ride_arrival[(k, t as usize)])
            .min()
            .unwrap_or(NEVER)
    }

    /// The earliest arrival at any of `targets` on the `k`th ride, and where:
    /// of those arriving at once, the one whose last ride boarded first, as `lower_ride`.
    fn earliest(&self, k: usize, targets: &[StopIdx]) -> (Secs, StopIdx) {
        let tt = self.router.tt;
        targets
            .iter()
            .map(|&t| {
                let boarded = self.ride_from[(k, t as usize)].map_or(NEVER, |r| r.depart(tt));
                (self.ride_arrival[(k, t as usize)], boarded, t)
            })
            .min()
            .map_or((NEVER, 0), |(arrive, _, t)| (arrive, t))
    }

    /// The Pareto set of journeys to any of `targets`, fewest rides first:
    /// each arrives strictly earlier than every one with fewer rides.
    pub fn journeys(&self, targets: &[StopIdx]) -> (Legs, Vec<Journey>) {
        let mut legs = Legs::default();
        let mut journeys = Vec::new();
        let mut fewer = NEVER;
        for k in 1..self.ride_arrival.rounds {
            let (arrive, stop) = self.earliest(k, targets);
            if arrive < fewer {
                journeys.push(self.extract(k, stop, &mut legs));
                fewer = arrive;
            }
        }
        (legs, journeys)
    }

    /// The journey on `rides` rides to `target`, its legs appended to `legs`.
    fn extract(&self, rides: usize, target: StopIdx, Legs(legs): &mut Legs) -> Journey {
        let tt = self.router.tt;
        let start = legs.len();
        let mut stop = target;
        for k in (1..=rides).rev() {
            let r = self.ride_from[(k, stop as usize)].expect("a reached stop has a ride label");
            legs.push(Leg::Ride(r));
            stop = r.board_stop(tt);
            match self.ready_from[(k - 1, stop as usize)].expect("a boarded stop has a ready label")
            {
                Ready::Origin | Ready::Change => {}
                Ready::Walk { from } => {
                    let duration = tt.footpaths[from as usize]
                        .iter()
                        .find(|&&(to, _)| to == stop)
                        .expect("a walk label has its footpath")
                        .1;
                    legs.push(Leg::Walk {
                        from,
                        to: stop,
                        duration,
                    });
                    stop = from;
                }
            }
        }
        legs[start..].reverse();
        let journey = Journey {
            depart: self.depart,
            arrive: self.ride_arrival[(rides, target as usize)],
            rides: u8::try_from(rides).expect("`Router::max_rides` fits a `u8`"),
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

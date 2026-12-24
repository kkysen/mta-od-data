//! Walks between a feed's platforms through its `pathways.txt`.
//! This finds the quickest walk from each served stop to every other stop it can reach,
//! by running Dijkstra's algorithm over all stations' pathways at once.
//! So a walk can go from one station to another, such as through a shared concourse.

use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap, HashMap};

use crate::gtfs::{Feed, Pathway, Secs};
use crate::timetable::{StopIdx, Timetable};

/// Walking speed on level ground, in meters a second: 3 mph.
pub const LEVEL_WALK_SPEED: f64 = 1.34112;
/// Walking speed, in meters a second, on stairs for which only the length is known.
/// It's the in-station walking speed in Anita's model, which allows for stairs on the way.
pub const STAIRS_LENGTH_SPEED: f64 = 1.2;
/// Seconds per step, up or down. This is a guess, since no source gives a value.
pub const STEP_SECS: f64 = 0.6;
/// Time for an elevator without a `traversal_time`, including the wait and the ride.
pub const ELEVATOR_SECS: Secs = 60;
/// Time for a fare or exit gate without a `traversal_time`: a tap and a push through.
pub const GATE_SECS: Secs = 3;
/// Time for a pathway that has no time and nothing to estimate one from.
pub const UNKNOWN_SECS: Secs = 30;
/// The longest walk on foot that's kept, not counting the fare gate penalty.
/// Anything longer isn't really a transfer.
pub const MAX_WALK: Secs = 20 * 60;

/// The quickest walk from one served stop to another.
/// The fare gate penalty counts when choosing the walk, but isn't included in `secs`.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Walk {
    pub from: StopIdx,
    pub to: StopIdx,
    /// Time on foot.
    /// It's 0 for a walk within a station that uses only walkways,
    /// which is a walk across one platform, such as between the two sides of an island.
    pub secs: Secs,
    /// Number of times the walk leaves the paid area through the gates and comes back in.
    pub exits: u8,
}

/// What was found when reading `pathways.txt`.
#[derive(Debug, Default)]
pub struct Report {
    pub pathways: usize,
    /// Boarding areas (`location_type` 4). Each is treated as its platform.
    pub boarding_areas: usize,
    /// Pathways with no `traversal_time`, whose times were estimated, counted by mode.
    pub estimated: BTreeMap<u8, usize>,
    /// How many of those had nothing to estimate from and got `UNKNOWN_SECS`.
    pub unknown: usize,
    /// Served stops a pathway starts or ends at.
    pub stops: usize,
    /// Those same stops.
    /// `Timetable::use_pathways` trusts pathways for the walks between them.
    pub covered: Vec<StopIdx>,
    /// Pairs of covered stops in the same station with no walk between them
    /// within `max_walk`, so they get no footpath.
    pub unreached: usize,
    pub walks: usize,
    /// Free walks: those within a station that use only walkways.
    pub level_walks: usize,
    /// Walks that go out through the fare gates and back in.
    pub exit_walks: usize,
}

/// A pathway's time, whether that time is estimated,
/// and whether there was nothing to estimate it from.
fn traversal(p: &Pathway) -> (Secs, bool, bool) {
    if let Some(t) = p.traversal_time {
        return (t, false, false);
    }
    let at = |speed: f64| p.length.map(|m| (m / speed).round() as Secs);
    let by_length = at(LEVEL_WALK_SPEED);
    let estimate = match p.pathway_mode {
        // Stairs are timed by their step count, or, without one,
        // by their length at the speed that allows for stairs.
        2 => p
            .stair_count
            .map(|n| (f64::from(n.unsigned_abs()) * STEP_SECS).round() as Secs)
            .or(at(STAIRS_LENGTH_SPEED)),
        5 => Some(ELEVATOR_SECS),
        6 | 7 => Some(GATE_SECS),
        _ => by_length,
    };
    match estimate {
        Some(t) => (t, true, false),
        None => (UNKNOWN_SECS, true, true),
    }
}

/// Whether a mode is a walkway or moving walkway, which stays on one level.
/// If two of a station's platforms are connected on one level, they're one platform,
/// because getting between two separate platforms means crossing tracks.
fn is_level(mode: u8) -> bool {
    matches!(mode, 1 | 3)
}

/// Pathway modes for a fare gate into the paid area and an exit gate out of it.
const FARE_GATE: u8 = 6;
const EXIT_GATE: u8 = 7;

/// The quickest walks between `tt`'s served stops through `feed`'s pathways.
/// Each is chosen by its time plus `gate_penalty` for each time it goes out and back in.
/// None takes more than `max_walk` on foot (`MAX_WALK`).
/// The search keeps only the cheapest way to each node.
/// If that way is close to `max_walk` on foot,
/// it can hide a costlier way that takes less time on foot and could have gone farther.
/// This only matters for walks close to `max_walk`.
pub fn walks(
    feed: &Feed,
    tt: &Timetable,
    gate_penalty: Secs,
    max_walk: Secs,
) -> (Vec<Walk>, Report) {
    let mut report = Report {
        pathways: feed.pathways.len(),
        ..Report::default()
    };
    let boarding_areas: HashMap<&str, &str> = feed
        .stops
        .iter()
        .filter(|s| s.location_type == Some(4))
        .filter_map(|s| Some((s.stop_id.as_str(), s.parent_station.as_deref()?)))
        .collect();
    report.boarding_areas = boarding_areas.len();

    let mut nodes: HashMap<&str, usize> = HashMap::new();
    let mut ends = Vec::with_capacity(feed.pathways.len());
    for p in &feed.pathways {
        let [from, to] = [&p.from_stop_id, &p.to_stop_id].map(|id| {
            let id = boarding_areas.get(id.as_str()).copied().unwrap_or(id);
            let len = nodes.len();
            *nodes.entry(id).or_insert(len)
        });
        ends.push((from, to));
    }
    let mut edges: Vec<Vec<(usize, Secs, u8)>> = vec![Vec::new(); nodes.len()];
    for (p, &(from, to)) in feed.pathways.iter().zip(&ends) {
        let (secs, estimated, unknown) = traversal(p);
        if estimated {
            *report.estimated.entry(p.pathway_mode).or_default() += 1;
        }
        report.unknown += usize::from(unknown);
        edges[from].push((to, secs, p.pathway_mode));
        if p.is_bidirectional == 1 {
            // Going backward through a fare gate is an exit, with no penalty.
            let mode = if p.pathway_mode == FARE_GATE {
                EXIT_GATE
            } else {
                p.pathway_mode
            };
            edges[to].push((from, secs, mode));
        }
    }

    let served: std::collections::HashSet<StopIdx> = tt
        .patterns
        .iter()
        .flat_map(|p| p.stops.iter().copied())
        .collect();
    // Each node's served stops. There's only one, unless a stop was split by platform.
    let mut stops_of: Vec<Vec<StopIdx>> = vec![Vec::new(); edges.len()];
    for (i, stop) in tt.stops.iter().enumerate() {
        let i = i as StopIdx;
        if let Some(&n) = nodes.get(stop.id.as_str())
            && served.contains(&i)
        {
            stops_of[n].push(i);
        }
    }
    report.covered = stops_of.iter().flatten().copied().collect();
    report.covered.sort_unstable();
    report.stops = report.covered.len();

    // Each state's `(cost, secs, exits, level)`, for the current source only.
    // A state is a node plus whether the walk has left the paid area
    // through an exit gate (`node * 2 + out`).
    // If it has, a later fare gate counts as going back in.
    // Walking in from a bus stop outside the paid area
    // doesn't count as going out and back in.
    // `seen` lists the states that have been set, so they can be reset.
    let mut best: Vec<Option<(Secs, Secs, u8, bool)>> = vec![None; edges.len() * 2];
    let mut seen = Vec::new();
    let mut reached = Vec::new();
    let mut heap = BinaryHeap::new();
    let mut walks = Vec::new();
    for source in 0..edges.len() {
        if stops_of[source].is_empty() {
            continue;
        }
        for state in seen.drain(..) {
            best[state] = None;
        }
        best[source * 2] = Some((0, 0, 0, true));
        seen.push(source * 2);
        heap.push(Reverse((0, source * 2)));
        while let Some(Reverse((cost, state))) = heap.pop() {
            let (at, secs, exits, level) = best[state].expect("set before pushed");
            if cost > at {
                continue;
            }
            let (n, out) = (state / 2, state % 2 == 1);
            for &(to, t, mode) in &edges[n] {
                let back_in = out && mode == FARE_GATE;
                let next_out = match mode {
                    EXIT_GATE => true,
                    FARE_GATE => false,
                    _ => out,
                };
                let next = to * 2 + usize::from(next_out);
                let next_cost = cost + t + if back_in { gate_penalty } else { 0 };
                if secs + t > max_walk || best[next].is_some_and(|(c, ..)| c <= next_cost) {
                    continue;
                }
                if best[next].is_none() {
                    seen.push(next);
                }
                best[next] = Some((
                    next_cost,
                    secs + t,
                    exits + u8::from(back_in),
                    level && is_level(mode),
                ));
                heap.push(Reverse((next_cost, next)));
            }
        }
        // Visit each node once, using its cheapest state.
        reached.clear();
        reached.extend(seen.iter().map(|state| state / 2));
        reached.sort_unstable();
        reached.dedup();
        for &n in &reached {
            let (_, secs, exits, level) = [best[n * 2], best[n * 2 + 1]]
                .into_iter()
                .flatten()
                .min_by_key(|&(cost, ..)| cost)
                .expect("seen");
            for &from in &stops_of[source] {
                // Skip walks between the copies of one GTFS stop split by platform,
                // because pathways can't tell them apart.
                for &to in stops_of[n].iter().filter(|&&to| !tt.same_stop(from, to)) {
                    let across = level && tt.same_station(from, to);
                    walks.push(Walk {
                        from,
                        to,
                        secs: if across { 0 } else { secs },
                        exits,
                    });
                }
            }
        }
    }
    walks.sort_by_key(|w| (w.from, w.to));
    let walked: std::collections::HashSet<(StopIdx, StopIdx)> =
        walks.iter().map(|w| (w.from, w.to)).collect();
    for &a in &report.covered {
        for &b in &report.covered {
            if !tt.same_stop(a, b) && tt.same_station(a, b) && !walked.contains(&(a, b)) {
                report.unreached += 1;
            }
        }
    }
    report.walks = walks.len();
    report.level_walks = walks.iter().filter(|w| w.secs == 0).count();
    report.exit_walks = walks.iter().filter(|w| w.exits > 0).count();
    (walks, report)
}

#[cfg(test)]
mod tests {
    use std::collections::HashMap;

    use jiff::civil::Date;

    use super::*;

    // Alpha has an island platform (North and South), with stairs up to Upper.
    // Beta is a block away, reached by the street from Alpha's exit or by a long passage.
    const STOPS: &str = "stop_id,stop_name,location_type,parent_station\n\
        A,Alpha,1,\nAN,Alpha North,0,A\nAS,Alpha South,0,A\nAU,Alpha Upper,0,A\n\
        landing,Alpha landing,3,A\nstair,Alpha stair top,3,A\n\
        paid,Alpha paid side,3,A\nstreet,Alpha street,2,A\nAB,Alpha busway,0,A\n\
        B,Beta,1,\nBP,Beta platform,0,B\nbpaid,Beta paid side,3,B\nbstreet,Beta street,2,B\n";
    const CALENDAR: &str = "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\n\
        W,1,1,1,1,1,1,1,20250101,20251231\n";

    fn feed(pathways: &str) -> Feed {
        let files = HashMap::from([
            ("stops.txt", STOPS),
            (
                "trips.txt",
                "route_id,trip_id,service_id\n1,n,W\n1,s,W\n2,u,W\nbus,b,W\n",
            ),
            (
                "stop_times.txt",
                "trip_id,stop_id,arrival_time,departure_time,stop_sequence\n\
                 n,AN,08:00:00,08:00:00,1\nn,BP,08:05:00,08:05:00,2\n\
                 s,BP,08:00:00,08:00:00,1\ns,AS,08:05:00,08:05:00,2\n\
                 u,AU,08:00:00,08:00:00,1\nu,BP,08:07:00,08:07:00,2\n\
                 b,AB,08:00:00,08:00:00,1\nb,BP,08:10:00,08:10:00,2\n",
            ),
            ("calendar.txt", CALENDAR),
            ("pathways.txt", pathways),
        ]);
        Feed::load(&mut { files }).unwrap()
    }

    const HEADER: &str = "pathway_id,from_stop_id,to_stop_id,pathway_mode,is_bidirectional,length,traversal_time,stair_count\n";

    fn walks_of(pathways: &str, gate_penalty: Secs) -> (Timetable, Vec<Walk>, Report) {
        let feed = feed(&format!("{HEADER}{pathways}"));
        let tt = Timetable::build(&feed, Date::new(2025, 9, 3).unwrap()).unwrap();
        let (walks, report) = walks(&feed, &tt, gate_penalty, MAX_WALK);
        (tt, walks, report)
    }

    fn walk(tt: &Timetable, walks: &[Walk], from: &str, to: &str) -> Option<(Secs, u8)> {
        let (from, to) = (tt.stop(from).unwrap(), tt.stop(to).unwrap());
        walks
            .iter()
            .find(|w| (w.from, w.to) == (from, to))
            .map(|w| (w.secs, w.exits))
    }

    const ALPHA: &str = "\
        n,AN,landing,1,1,12,,\ns,AS,landing,1,1,12,,\n\
        up,landing,stair,2,1,,,20\nupper,stair,AU,1,1,24,,\n";

    #[test]
    fn across_an_island_is_free_and_stairs_are_estimated() {
        let (tt, walks, report) = walks_of(ALPHA, 600);
        assert_eq!(walk(&tt, &walks, "AN", "AS"), Some((0, 0)));
        // 12 m and 24 m at 3 mph, plus 20 steps at 0.6s each.
        assert_eq!(walk(&tt, &walks, "AN", "AU"), Some((9 + 12 + 18, 0)));
        assert_eq!(walk(&tt, &walks, "AU", "AS"), Some((18 + 12 + 9, 0)));
        assert_eq!(report.estimated, BTreeMap::from([(1, 3), (2, 1)]));
        assert_eq!((report.stops, report.walks, report.level_walks), (3, 6, 2));
    }

    #[test]
    fn one_way_unless_bidirectional() {
        let (tt, walks, _) = walks_of("n,AN,landing,1,0,12,,\ns,landing,AS,1,0,12,,\n", 600);
        assert_eq!(walk(&tt, &walks, "AN", "AS"), Some((0, 0)));
        assert_eq!(walk(&tt, &walks, "AS", "AN"), None);
    }

    // Going out of Alpha's gates, along the street, and in through Beta's takes 4 minutes.
    // Going along the passage takes 6 minutes.
    const TO_BETA: &str = "\
        paid,AU,paid,1,1,,0,\nexit,paid,street,7,0,,5,\n\
        road,street,bstreet,1,1,,215,\nenter,bstreet,bpaid,6,0,,5,\n\
        bplat,bpaid,BP,1,1,,15,\n";
    const PASSAGE: &str = "passage,paid,bpaid,1,1,,345,\n";

    #[test]
    fn out_and_back_in_only_when_worth_the_penalty() {
        let (tt, walks, report) = walks_of(&format!("{ALPHA}{TO_BETA}"), 600);
        // The only way is out and back in. `secs` counts only the time on foot.
        assert_eq!(walk(&tt, &walks, "AU", "BP"), Some((240, 1)));
        assert_eq!(report.exit_walks, 3);
        // There's no way back from Beta, because its fare gate only goes in.
        assert_eq!(walk(&tt, &walks, "BP", "AU"), None);

        let (tt, walks, _) = walks_of(&format!("{ALPHA}{TO_BETA}{PASSAGE}"), 600);
        assert_eq!(walk(&tt, &walks, "AU", "BP"), Some((360, 0)));
        // But if the penalty is less than the 2 minutes saved, going outside wins.
        let (tt, walks, _) = walks_of(&format!("{ALPHA}{TO_BETA}{PASSAGE}"), 60);
        assert_eq!(walk(&tt, &walks, "AU", "BP"), Some((240, 1)));
    }

    #[test]
    fn in_from_outside_is_no_going_out() {
        let bus = "busway,AB,street,1,1,,30,\nfare,street,paid,6,0,,5,\n";
        let (tt, walks, report) = walks_of(&format!("{ALPHA}{TO_BETA}{bus}"), 600);
        assert_eq!(walk(&tt, &walks, "AB", "AU"), Some((35, 0)));
        // Going out to the busway doesn't count as going back in either.
        assert_eq!(walk(&tt, &walks, "AU", "AB"), Some((35, 0)));
        // But going out of Alpha and in at Beta does count, from either stop.
        assert_eq!(walk(&tt, &walks, "AU", "BP"), Some((240, 1)));
        assert_eq!(walk(&tt, &walks, "AB", "BP"), Some((265, 0)));
        assert_eq!(report.exit_walks, 3);
    }

    #[test]
    fn a_penalty_over_the_longest_walk_still_finds_the_way_out_and_in() {
        // Alpha's Upper platform and its island are both on pathways,
        // so they get pathway walks and no fallback.
        let (mut tt, walks, report) = walks_of(&format!("{ALPHA}{TO_BETA}"), 1200);
        tt.use_pathways(&walks, &report.covered);
        let (au, bp) = (tt.stop("AU").unwrap(), tt.stop("BP").unwrap());
        let path = |a: StopIdx, b: StopIdx| {
            tt.footpaths[a as usize]
                .iter()
                .find(|p| p.0 == b)
                .map(|p| p.1)
        };
        assert_eq!(path(au, bp), Some(240));
        assert_eq!(tt.exits.get(&(au, bp)), Some(&1));
        assert_eq!(report.unreached, 0);
    }

    #[test]
    fn one_station_without_a_way_between_has_no_footpath() {
        // There's no pathway from South to North,
        // so that footpath is removed instead of keeping the station's same-stop time.
        let (mut tt, walks, report) =
            walks_of("n,AN,landing,1,0,12,,\ns,landing,AS,1,0,12,,\n", 600);
        let (an, as_) = (tt.stop("AN").unwrap(), tt.stop("AS").unwrap());
        assert!(tt.footpaths[as_ as usize].iter().any(|p| p.0 == an));
        assert_eq!(report.unreached, 1);
        tt.use_pathways(&walks, &report.covered);
        assert!(!tt.footpaths[as_ as usize].iter().any(|p| p.0 == an));
        assert!(tt.footpaths[an as usize].contains(&(as_, 0)));
    }

    #[test]
    fn pathways_replace_transfers_where_they_reach() {
        let (mut tt, walks, report) = walks_of(&format!("{ALPHA}{TO_BETA}"), 600);
        let (au, bp, an) = (
            tt.stop("AU").unwrap(),
            tt.stop("BP").unwrap(),
            tt.stop("AN").unwrap(),
        );
        assert_eq!(tt.min_change[au as usize], tt.report.default_change);
        tt.use_pathways(&walks, &report.covered);
        assert_eq!(tt.min_change[au as usize], 0);
        let path = |a: StopIdx, b: StopIdx| {
            tt.footpaths[a as usize]
                .iter()
                .find(|p| p.0 == b)
                .map(|p| p.1)
        };
        assert_eq!(path(au, bp), Some(240));
        assert_eq!(path(au, an), Some(39));
        assert_eq!(tt.exits.get(&(au, bp)), Some(&1));
        assert!(!tt.exits.contains_key(&(au, an)));
    }

    /// Runs Floyd–Warshall over every `(node, out)` state to find
    /// the cheapest cost between each pair of served stops,
    /// including the fare gate penalty.
    fn reference(feed: &Feed, tt: &Timetable, penalty: Secs) -> HashMap<(StopIdx, StopIdx), Secs> {
        let mut ids: Vec<&str> = feed
            .pathways
            .iter()
            .flat_map(|p| [p.from_stop_id.as_str(), p.to_stop_id.as_str()])
            .collect();
        ids.sort_unstable();
        ids.dedup();
        let n = ids.len() * 2;
        let at = |id: &str| ids.binary_search(&id).unwrap();
        let mut d = vec![vec![Secs::MAX / 4; n]; n];
        for (i, row) in d.iter_mut().enumerate() {
            row[i] = 0;
        }
        for p in &feed.pathways {
            let (t, ..) = traversal(p);
            let mut edges = vec![(at(&p.from_stop_id), at(&p.to_stop_id), p.pathway_mode)];
            if p.is_bidirectional == 1 {
                let back = if p.pathway_mode == FARE_GATE {
                    EXIT_GATE
                } else {
                    p.pathway_mode
                };
                edges.push((at(&p.to_stop_id), at(&p.from_stop_id), back));
            }
            for (a, b, mode) in edges {
                for out in [0, 1] {
                    let next_out = match mode {
                        EXIT_GATE => 1,
                        FARE_GATE => 0,
                        _ => out,
                    };
                    let cost = t + if out == 1 && mode == FARE_GATE {
                        penalty
                    } else {
                        0
                    };
                    let (x, y) = (a * 2 + out, b * 2 + next_out);
                    d[x][y] = d[x][y].min(cost);
                }
            }
        }
        for k in 0..n {
            for i in 0..n {
                for j in 0..n {
                    d[i][j] = d[i][j].min(d[i][k] + d[k][j]);
                }
            }
        }
        let mut costs = HashMap::new();
        for a in 0..tt.stops.len() as StopIdx {
            for b in 0..tt.stops.len() as StopIdx {
                let (Ok(x), Ok(y)) = (
                    ids.binary_search(&tt.stops[a as usize].id.as_str()),
                    ids.binary_search(&tt.stops[b as usize].id.as_str()),
                ) else {
                    continue;
                };
                let cost = d[x * 2][y * 2].min(d[x * 2][y * 2 + 1]);
                if a != b && cost < Secs::MAX / 4 {
                    costs.insert((a, b), cost);
                }
            }
        }
        costs
    }

    #[test]
    fn quickest_walks_match_floyd_warshall() {
        // Random pathways between Alpha's and Beta's platforms and some other nodes.
        // The seed is fixed, so a failure can be reproduced.
        let mut seed: u64 = 0x5eed;
        let mut next = |n: u64| {
            seed = seed
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            (seed >> 33) % n
        };
        let places = [
            "AN", "AS", "AU", "AB", "BP", "landing", "stair", "paid", "street", "bpaid", "bstreet",
        ];
        for _ in 0..200 {
            let mut pathways = String::new();
            for i in 0..12 {
                let from = places[next(places.len() as u64) as usize];
                let to = places[next(places.len() as u64) as usize];
                let mode = [1, 1, 2, 4, 5, 6, 7][next(7) as usize];
                let bidirectional = next(2);
                let time = 1 + next(300);
                pathways += &format!("p{i},{from},{to},{mode},{bidirectional},,{time},\n");
            }
            let penalty = [0, 60, 600][next(3) as usize] as Secs;
            let feed = feed(&format!("{HEADER}{pathways}"));
            let tt = Timetable::build(&feed, Date::new(2025, 9, 3).unwrap()).unwrap();
            let (walks, _) = walks(&feed, &tt, penalty, Secs::MAX / 4);
            let want = reference(&feed, &tt, penalty);
            let got: HashMap<(StopIdx, StopIdx), &Walk> =
                walks.iter().map(|w| ((w.from, w.to), w)).collect();
            assert_eq!(
                got.keys().collect::<std::collections::BTreeSet<_>>(),
                want.keys().collect::<std::collections::BTreeSet<_>>(),
                "{pathways}"
            );
            for (pair, w) in got {
                // A walk across one platform is free, whatever its cost, so skip it.
                if w.secs != 0 {
                    let cost = w.secs + penalty * Secs::from(w.exits);
                    assert_eq!(cost, want[&pair], "{pair:?} {pathways}");
                }
            }
        }
    }
}

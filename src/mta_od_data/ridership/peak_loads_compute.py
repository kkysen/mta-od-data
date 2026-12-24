"""Each route's and track's peak load point, and the loads into and out of areas,
against the trains' capacity there (`peak_loads.json5`).

A load is every rider on every train leaving one stop for the next,
in one direction, over the 60 minutes with the most,
starting on any quarter hour: riders an hour in one direction.
Its capacity is those trains', by each route's cars, and for the guideline,
by how often its trains run there.

A route's loads are its own trains', between each two stops they make in a row.
A track's are all the trains' that go over it, whatever their route,
from `ridership`'s lines (`lines.json5`), whose express and local tracks
are each their own: a train going past a station with no stop
counts between each two stations of its tracks that it goes past.
"""

from collections import defaultdict
from collections.abc import Callable, Hashable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import date
from enum import Enum, auto
from itertools import groupby, pairwise
from pathlib import Path
from typing import Any, TypedDict

import json5

from mta_od_data.analyze.common import connection
from mta_od_data.ridership.compute import base_route, pairs, track_hops
from mta_od_data.ridership.day_types import Dates, DayType

HERE = Path(__file__).parent
CONFIG = HERE / "peak_loads.json5"

# The quarter hours that start in a service day, 4 AM to 4 AM.
# A date is routed on past it, for its last riders to arrive,
# on trains that are the next date's.
SERVICE_DAY = range(4 * 4, 28 * 4)
# The quarter hours in the hour loads are counted over.
QUARTERS = 4
# The fewest trains in an hour, on average, for it to be a place's fullest.
ENOUGH = 3
# With fewer, as with the first express of the morning, it's only shown beside that one,
# and only with this many, so not if it's a train on some of the days.
FEWEST = 1

# Standing room a rider, in square feet: as the guideline for frequent trains has,
# "roughly the same" as a seated rider takes, and in NYCT's cars' specifications,
# where AW2 and AW3 are every seat taken and riders standing in all the rest at these:
# R211, https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%20Tech%20Spec.pdf,
# page 1-12, and the R262's (contract R34262) the same.
AW2_SQFT = 3
AW3_SQFT = 2

type Hop = tuple[str, str]
"""A train's stop and its next."""


class RouteTrack(TypedDict):
    """A line's track that only some routes' trains go over."""

    routes: list[str]
    stops: list[str]


class LineTracks(TypedDict, total=False):
    """A line in `lines.json5`."""

    local: list[list[str]]
    express: list[list[str]]
    express_routes: list[str]
    tracks: list[list[str] | RouteTrack]


@dataclass(frozen=True, slots=True)
class Capacity:
    """Riders that trains hold."""

    guideline: float = 0.0
    aw2: float = 0.0
    aw3: float = 0.0

    def __add__(self, other: Capacity) -> Capacity:
        return Capacity(
            self.guideline + other.guideline,
            self.aw2 + other.aw2,
            self.aw3 + other.aw3,
        )

    def __mul__(self, n: float) -> Capacity:
        return Capacity(self.guideline * n, self.aw2 * n, self.aw3 * n)


@dataclass(frozen=True, slots=True)
class Guideline:
    """A car's loading guideline."""

    # Riders by minutes between trains, in order.
    peak: list[tuple[float, float]]
    off_peak: float

    def at(self, headway: float | None) -> float:
        """At the peak with trains `headway` minutes apart,
        in proportion between two of its headways, or off-peak, if `None`."""
        if headway is None:
            return self.off_peak
        for (h0, load0), (h1, load1) in pairwise(self.peak):
            if headway <= h0:
                return load0
            if headway < h1:
                return load0 + (load1 - load0) * (headway - h0) / (h1 - h0)
        return self.peak[-1][1]

    @property
    def most(self) -> float:
        return self.peak[0][1]


@dataclass(frozen=True, slots=True)
class Car:
    """A kind of car."""

    guideline: Guideline
    seats: float

    def capacity(self, headway: float | None) -> Capacity:
        """Its riders with trains `headway` minutes apart at the peak,
        or off-peak, if `None`."""
        aw2 = self.guideline.most
        standees = (aw2 - self.seats) * AW2_SQFT / AW3_SQFT
        return Capacity(self.guideline.at(headway), aw2, self.seats + standees)


@dataclass(frozen=True, slots=True)
class Makeup:
    """How a route's trains are made up, and what share of them are."""

    cars: int
    car: Car
    share: float


@dataclass(frozen=True, slots=True)
class Config:
    # Each kind of car, by name.
    cars: dict[str, Car]
    trains: dict[str, list[Makeup]]
    # In hours.
    peak_periods: list[tuple[float, float]]
    # Each route's schedule, if it shares one, by any name.
    schedules: dict[str, str]
    passes: list[tuple[str, ...]]
    same: list[list[Hop]]
    areas: dict[str, frozenset[str]]
    # What one of each route's trains holds.
    aw2: dict[str, float]

    def capacity(self, trains: Mapping[str, float], quarter: int) -> Capacity:
        """What `trains`, each route's in the hour from `quarter`, hold together."""
        at_peak = self.at_peak(quarter)
        by_schedule: defaultdict[str, float] = defaultdict(float)
        for route, n in trains.items():
            by_schedule[self.schedule(route)] += n
        out = Capacity()
        for route, n in trains.items():
            headway = 60 / by_schedule[self.schedule(route)] if at_peak and n else None
            out += self.train(route, headway) * n
        return out

    def at_peak(self, quarter: int) -> bool:
        """Whether the hour from `quarter` is mostly in a peak period."""
        middle = quarter / QUARTERS + 0.5
        return any(start <= middle <= end for start, end in self.peak_periods)

    def train(self, route: str, headway: float | None) -> Capacity:
        """What one of `route`'s trains holds, on average,
        with its schedule's `headway` minutes apart at the peak, or off-peak."""
        out = Capacity()
        for m in self.trains[route]:
            out += m.car.capacity(headway) * (m.cars * m.share)
        return out

    def schedule(self, route: str) -> str:
        base = base_route(route)
        return self.schedules.get(base, base)


def makeups(
    trains: list[tuple[int, str] | tuple[int, str, int]], cars: dict[str, Car]
) -> list[Makeup]:
    counts = [train[2] if len(train) == 3 else 1 for train in trains]
    return [
        Makeup(train[0], cars[train[1]], n / sum(counts))
        for train, n in zip(trains, counts, strict=True)
    ]


def load_config(on: date, path: Path = CONFIG) -> Config:
    """`path`'s, with each route's trains as they were `on` a date."""
    raw = json5.loads(path.read_text(), allow_duplicate_keys=False)
    guidelines = {
        name: Guideline(
            sorted((float(h), float(load)) for h, load in g["peak"].items()),
            g["off_peak"],
        )
        for name, g in raw["guidelines"].items()
    }
    cars = {
        name: Car(guidelines[car["guideline"]], car["seats"])
        for name, car in raw["cars"].items()
    }
    trains = dict(raw["trains"])
    for since, changed in sorted(raw["trains_since"].items()):
        if date.fromisoformat(since) <= on:
            trains |= changed
    made_up = {route: makeups(t, cars) for route, t in trains.items()}
    return Config(
        cars=cars,
        trains=made_up,
        peak_periods=[(start, end) for start, end in raw["peak_periods"]],
        schedules={r: routes[0] for routes in raw["one_schedule"] for r in routes},
        passes=[tuple(p) for p in raw["passes"]],
        same=[[(a, b) for a, b in hops] for hops in raw["same"]],
        areas={name: frozenset(stops) for name, stops in raw["areas"].items()},
        aw2={
            route: sum(m.car.capacity(None).aw2 * m.cars * m.share for m in ms)
            for route, ms in made_up.items()
        },
    )


@dataclass(frozen=True, slots=True)
class Track:
    """A line's track, or a branch of it."""

    line: str
    # Its ends, if it's one of the line's several.
    ends: Hop | None = None


@dataclass(frozen=True, slots=True)
class Segment:
    """A track between two stations, one way."""

    track: Track
    a: str
    b: str
    # Whether it's the way its line's stops are listed.
    forward: bool

    def back(self) -> Segment:
        return Segment(self.track, self.b, self.a, not self.forward)


@dataclass(frozen=True, slots=True)
class Way:
    """What a hop goes over, on `routes`' trains if any, and never `not_routes`'."""

    line: str
    segments: tuple[Segment, ...]
    routes: frozenset[str] = frozenset()
    not_routes: frozenset[str] = frozenset()

    def on(self, route: str) -> bool:
        return (not self.routes or route in self.routes) and (
            route not in self.not_routes
        )


def between(stops: Sequence[str], a: str, b: str) -> Sequence[str]:
    """`stops` from `a` to `b`, or nothing if they aren't in it in order."""
    if a not in stops or b not in stops:
        return ()
    return stops[stops.index(a) : stops.index(b) + 1]


class Tracks:
    """The physical tracks each hop goes over."""

    def __init__(self, lines: Path, config: Config) -> None:
        self.ways: defaultdict[Hop, list[Way]] = defaultdict(list)
        raw = json5.loads(lines.read_text(), allow_duplicate_keys=False)
        for name, line in raw.items():
            self.add_line(name, line)
        for first, *others in config.same:
            for hop in others:
                self.reroute(hop, [first])
        for stops in config.passes:
            self.reroute((stops[0], stops[-1]), list(pairwise(stops)))

    def reroute(self, hop: Hop, over: list[Hop]) -> None:
        """Counts `hop`'s trains over the tracks of `over`, both ways."""
        (way,) = self.ways[hop]
        segments = [s for h in over for (w,) in [self.ways[h]] for s in w.segments]
        self.put(hop, Way(way.line, tuple(segments), way.routes))

    def put(self, hop: Hop, *ways: Way) -> None:
        self.ways[hop] = list(ways)
        self.ways[hop[::-1]] = [
            Way(
                w.line,
                tuple(s.back() for s in reversed(w.segments)),
                w.routes,
                w.not_routes,
            )
            for w in ways
        ]

    def add_line(self, name: str, line: LineTracks) -> None:
        local, express = line.get("local", []), line.get("express", [])
        routes = frozenset(line.get("express_routes", []))
        none = frozenset[str]()
        both = {frozenset(h) for h in pairs(local)} & {
            frozenset(h) for h in pairs(express)
        }
        for kind, lists, only, never in [
            ("local", local, none, routes),
            ("express", express, routes, none),
        ]:
            # With no express tracks, its local ones are all it has.
            track = Track(f"{name} {kind}" if express else name)
            for hop in pairs(lists):
                shared = frozenset(hop) in both
                self.add(
                    name,
                    hop,
                    [(track, stops) for stops in lists],
                    only if shared else none,
                    never if shared else none,
                )
        tracks = line.get("tracks", [])
        lists = [t if isinstance(t, list) else t["stops"] for t in tracks]
        several = len(lists) > 1 or bool(local)
        named = [
            (Track(name, (stops[0], stops[-1]) if several else None), stops)
            for stops in lists
        ]
        for h in track_hops(name, tracks):
            self.add(name, (h.a, h.b), named, frozenset(h.routes), none)

    def add(
        self,
        line: str,
        hop: Hop,
        tracks: Sequence[tuple[Track, Sequence[str]]],
        routes: frozenset[str],
        not_routes: frozenset[str],
    ) -> None:
        """A hop on the one of `tracks` with the most stops between."""
        old = self.ways[hop]
        # A line's stretch listed as a line too (`Hillside Av`) adds none,
        # but stops of the same ID on two lines' tracks are each their own.
        if any(
            w.line != line and (not w.routes or not routes or w.routes & routes)
            for w in old
        ):
            return
        track, stops = max(tracks, key=lambda t: len(between(t[1], *hop)))
        segments = tuple(
            Segment(track, a, b, True) for a, b in pairwise(between(stops, *hop))
        )
        way = Way(line, segments, routes, not_routes)
        if way not in old:
            self.put(hop, *old, way)

    def segments(self, route: str, hop: Hop) -> tuple[Segment, ...]:
        """What `route`'s trains go over on `hop`, or nothing if no line has it."""
        ways = [w for w in self.ways.get(hop, []) if w.on(route)]
        if len(ways) > 1:
            raise ValueError(f"{route} {hop}: on {ways}")
        return ways[0].segments if ways else ()


@dataclass(slots=True)
class Flow:
    """Riders and trains past one place in one direction, by quarter hour."""

    riders: defaultdict[int, float] = field(default_factory=lambda: defaultdict(float))
    # By quarter hour, then route.
    trains: defaultdict[int, defaultdict[str, float]] = field(
        default_factory=lambda: defaultdict(lambda: defaultdict(float))
    )

    def add(self, quarter: int, route: str, riders: float, trains: float) -> None:
        self.riders[quarter] += riders
        self.trains[quarter][route] += trains

    def update(self, other: Flow) -> None:
        for q, riders in other.riders.items():
            self.riders[q] += riders
        for q, trains in other.trains.items():
            for route, n in trains.items():
                self.trains[q][route] += n


@dataclass(frozen=True, slots=True)
class Peak:
    """The hour with the most riders past one place in one direction,
    or with the fullest trains (`Measure`)."""

    # The quarter hour it starts, from midnight.
    quarter: int
    riders: float
    trains: float
    capacity: Capacity
    # Its trains by route, those with the most first.
    routes: tuple[tuple[str, float], ...]
    # The kind of day it's on, if it's the highest of several's.
    day: DayType | None = None

    @property
    def share(self) -> float:
        """How full of AW2 it is."""
        return self.riders / self.capacity.aw2


class Measure(Enum):
    """What a peak is the most of."""

    RIDERS = auto()
    # How full trains are of AW2.
    SHARE = auto()
    # The same, in the hours with too few trains for `SHARE`.
    FEW = auto()

    def of(self, riders: float, trains: float, aw2: float) -> tuple[int, float]:
        """An hour's, to compare with another's of the same place."""
        if self is Measure.RIDERS:
            return 0, riders
        trains = round(trains, 1)
        share = riders / aw2 if aw2 else 0.0
        if self is Measure.FEW:
            return int(FEWEST <= trains < ENOUGH), share
        # One with fewer trains is only the fullest if none have as many.
        return (trains >= FEWEST) + (trains >= ENOUGH), share

    def __call__(self, p: Peak) -> tuple[int, float]:
        return self.of(p.riders, p.trains, p.capacity.aw2)

    def rank(self, p: Peak) -> tuple[bool, float]:
        """To compare it with other places': last if only on some of the days."""
        tier, amount = self(p)
        return self is Measure.RIDERS or tier > 0, amount


def peak(flow: Flow, config: Config, measure: Measure) -> Peak:
    first, last = min(flow.riders) - QUARTERS + 1, max(flow.riders)
    quarters = range(first, last + QUARTERS)

    def by_hour(by_quarter: Sequence[float]) -> list[float]:
        return [
            sum(by_quarter[i : i + QUARTERS])
            for i in range(len(by_quarter) - QUARTERS + 1)
        ]

    riders = by_hour([flow.riders.get(q, 0.0) for q in quarters])
    trains = aw2 = riders
    # Only what it's measured by, as there are thousands of places.
    if measure is not Measure.RIDERS:
        by_route: list[Mapping[str, float]]
        by_route = [flow.trains.get(q, {}) for q in quarters]
        trains = by_hour([sum(x.values()) for x in by_route])
        aw2 = by_hour([sum(n * config.aw2[r] for r, n in x.items()) for x in by_route])
    start = first + max(
        range(len(riders)), key=lambda i: measure.of(riders[i], trains[i], aw2[i])
    )
    hour = range(start, start + QUARTERS)
    on: defaultdict[str, float] = defaultdict(float)
    for q in hour:
        if q not in flow.trains:
            continue
        for route, n in flow.trains[q].items():
            on[route] += n
    return Peak(
        start,
        sum(flow.riders.get(q, 0.0) for q in hour),
        sum(on.values()),
        config.capacity(on, start),
        tuple(
            (r, n) for r, n in sorted(on.items(), key=lambda x: (-x[1], x[0])) if n > 0
        ),
    )


@dataclass(frozen=True, slots=True)
class Load:
    """A peak, and between which stops: each end's, one or more."""

    # A route, or a track.
    of: str | Track
    a: tuple[str, ...]
    b: tuple[str, ...]
    peak: Peak
    # Which of them each of `peak.routes`' trains go between, or most of its do,
    # or `None` if they pass one, or only go between others.
    hops: tuple[Hop | None, ...]
    # Where it is: the direction of a route's, or the track between two stations.
    at: str | Segment


@dataclass(frozen=True, slots=True)
class AreaLoads:
    """The loads across an area's edge one way: each track's, and all of them."""

    name: str
    entering: bool
    tracks: list[Load]
    total: Peak


@dataclass(frozen=True, slots=True)
class PeakLoads:
    days: int
    routes: list[Load]
    tracks: list[Load]
    # Between each two stations next to each other on a track, each way.
    interstations: list[Load]
    areas: list[AreaLoads]
    # Train trips between stops no line has, a day.
    off_lines: float
    trips: float


type TrainRow = tuple[str, str, str, str, int, float, float]
"""A route, direction, stop, next stop, quarter hour, riders, and trains."""


def load_hops() -> None:
    """`trip_stops` as a temp table `hops`: each date `d`'s trains
    between each two stops they make in a row, by the quarter hour they leave in,
    and their riders, minutes, and so on, summed over its `days`.
    Once for all of a run's dates, for any of them to be averaged from."""
    connection().execute(
        f"""
        CREATE OR REPLACE TEMP TABLE hops AS
        WITH each AS (
            SELECT d, route_id::VARCHAR AS route, dir::VARCHAR AS dir,
                stop_id::VARCHAR AS a, next_stop::VARCHAR AS b, departure, days,
                load * w AS riders,
                (lead(arrival) OVER (
                    PARTITION BY d, trip_id, day ORDER BY stop_sequence
                ) - departure) / 60 AS minutes
            FROM trip_stops
            WHERE route_id != 'SI'
        )
        SELECT d, route, dir, a, b, departure // 900 AS quarter,
            sum(riders)::DOUBLE AS riders,
            sum(days)::DOUBLE AS trains,
            sum(days * minutes)::DOUBLE AS minutes,
            sum(minutes * riders)::DOUBLE AS rider_minutes,
            -- By the riders on each of its days' trains, with evaders.
            sum(minutes * riders * riders / days)::DOUBLE AS squares
        FROM each
        -- Not the next date's trains, which can be another kind of day's.
        WHERE b IS NOT NULL AND quarter < {SERVICE_DAY.stop}
        GROUP BY ALL
        """
    )


def hop_sums(columns: Sequence[str], over: Dates) -> list[tuple[Any, ...]]:
    """`hops`' `columns` on an average one of `over`'s days,
    by route, direction, stop, next stop, and quarter hour."""
    sums = ", ".join(f"sum({c}) / {over.days}" for c in columns)
    return (
        connection()
        .execute(
            f"""
            SELECT route, dir, a, b, quarter, {sums}
            FROM hops
            WHERE list_contains(?, d)
            GROUP BY ALL
            ORDER BY ALL
            """,
            [list(over.dates)],
        )
        .fetchall()
    )


def train_rows(over: Dates) -> list[TrainRow]:
    """The riders and trains between each two stops, from `hops`."""
    return hop_sums(["riders", "trains"], over)


def crossing(
    segments: Sequence[Segment], hop: Hop, stops: frozenset[str], entering: bool
) -> Segment | None:
    """Where a hop goes into (or out of) `stops`: the segment, if a line has it,
    or `None` if it doesn't."""

    def crosses(a: str, b: str) -> bool:
        return (a in stops, b in stops) == (not entering, entering)

    if not crosses(*hop):
        return None
    return next(
        (s for s in segments if crosses(s.a, s.b)),
        Segment(Track("Other"), *hop, forward=True),
    )


def loads(
    rows: Sequence[TrainRow], tracks: Tracks, config: Config, days: int
) -> dict[Measure, PeakLoads]:
    """The peaks by each measure."""
    routes: defaultdict[tuple[str, str], defaultdict[Hop, Flow]] = defaultdict(
        lambda: defaultdict(Flow)
    )
    segments: defaultdict[Segment, Flow] = defaultdict(Flow)
    across: defaultdict[tuple[str, bool], defaultdict[Segment, Flow]] = defaultdict(
        lambda: defaultdict(Flow)
    )
    # The stops trains over each segment go between, for one with several.
    ends: defaultdict[Segment, defaultdict[Hop, float]] = defaultdict(
        lambda: defaultdict(float)
    )
    # And each route's.
    route_ends: defaultdict[tuple[Segment, str], defaultdict[Hop, float]]
    route_ends = defaultdict(lambda: defaultdict(float))
    off = trips = 0.0
    # Rows are in order of these, then of quarter hours,
    # so what they count towards is found once for all of a hop's.
    for (route, direction, a, b), quarters in groupby(rows, key=lambda r: r[:4]):
        over = tracks.segments(route, (a, b))
        flows = [routes[base_route(route), direction][a, b]]
        flows += [segments[s] for s in over]
        for name, stops in config.areas.items():
            for entering in (True, False):
                if s := crossing(over, (a, b), stops, entering):
                    flows.append(across[name, entering][s])
        for *_, quarter, riders, trains in quarters:
            in_day = trains if quarter in SERVICE_DAY else 0.0
            trips += in_day
            if not over:
                off += in_day
            for flow in flows:
                flow.add(quarter, route, riders, trains)
            if len(over) == 1:
                ends[over[0]][a, b] += trains
                route_ends[over[0], route][a, b] += trains

    def load(s: Segment, p: Peak) -> Load:
        # Those rare enough to be a reroute's aren't named.
        most = max(ends[s].values(), default=0)
        hops = sorted(
            (h for h, n in ends[s].items() if n >= most / 10), key=lambda h: -ends[s][h]
        ) or [(s.a, s.b)]
        return Load(
            s.track,
            tuple(dict.fromkeys(a for a, _ in hops)),
            tuple(dict.fromkeys(b for _, b in hops)),
            p,
            tuple(
                max(
                    (h for h in hops if route_ends[s, route].get(h)),
                    key=route_ends[s, route].__getitem__,
                    default=None,
                )
                for route, _ in p.routes
            ),
            s,
        )

    def by(measure: Measure) -> PeakLoads:
        def highest[K: (Hop, Segment)](
            peaks: Iterable[tuple[K, Peak]],
        ) -> tuple[K, Peak]:
            return max(peaks, key=lambda x: measure(x[1]))

        route_loads = []
        for (route, direction), flows in routes.items():
            (a, b), p = highest((h, peak(f, config, measure)) for h, f in flows.items())
            route_loads.append(
                Load(route, (a,), (b,), p, ((a, b),) * len(p.routes), direction)
            )

        by_track: defaultdict[tuple[Track, bool], list[tuple[Segment, Peak]]]
        by_track = defaultdict(list)
        for s, flow in segments.items():
            by_track[s.track, s.forward].append((s, peak(flow, config, measure)))

        areas = []
        for name in config.areas:
            for entering in (True, False):
                if (name, entering) not in across:
                    continue
                total = Flow()
                for flow in across[name, entering].values():
                    total.update(flow)
                areas.append(
                    AreaLoads(
                        name,
                        entering,
                        [
                            load(s, peak(f, config, measure))
                            for s, f in across[name, entering].items()
                        ],
                        peak(total, config, measure),
                    )
                )
        return PeakLoads(
            days,
            route_loads,
            [load(*highest(peaks)) for peaks in by_track.values()],
            [load(*x) for peaks in by_track.values() for x in peaks],
            areas,
            off,
            trips,
        )

    return {measure: by(measure) for measure in Measure}


def track(x: Load) -> Hashable:
    """What a track has one load of: each way on it."""
    return x.of, isinstance(x.at, Segment) and x.at.forward


def place(x: Load) -> Hashable:
    """What a route or an interstation has one load of: each way."""
    return x.of, x.at


def with_few(share: PeakLoads, few: PeakLoads) -> PeakLoads:
    """`Measure.SHARE`'s loads, and `Measure.FEW`'s that are fuller."""

    def both(
        main: Sequence[Load], extra: Sequence[Load], key: Callable[[Load], Hashable]
    ) -> list[Load]:
        fullest = {key(x): x.peak for x in main}

        def fuller(x: Load) -> bool:
            enough, most = Measure.SHARE(fullest[key(x)])
            fewer, amount = Measure.FEW(x.peak)
            # If the fullest has too few trains too, they're the same.
            return enough == 2 and fewer == 1 and amount > most

        return [*main, *(x for x in extra if fuller(x))]

    return replace(
        share,
        routes=both(share.routes, few.routes, place),
        tracks=both(share.tracks, few.tracks, track),
        interstations=both(share.interstations, few.interstations, place),
        areas=[
            replace(a, tracks=both(a.tracks, b.tracks, place))
            for a, b in zip(share.areas, few.areas, strict=True)
        ],
    )


def highest_loads(by_day: Mapping[DayType, PeakLoads], measure: Measure) -> PeakLoads:
    """Each load of `by_day`'s on the kind of day it's the highest on by `measure`."""

    def on(p: Peak, day: DayType) -> Peak:
        return replace(p, day=day)

    def highest(
        of: Mapping[DayType, Sequence[Load]], key: Callable[[Load], Hashable]
    ) -> list[Load]:
        most: dict[Hashable, Load] = {}
        for day, found in of.items():
            for x in found:
                k = key(x)
                if k not in most or measure(x.peak) > measure(most[k].peak):
                    most[k] = replace(x, peak=on(x.peak, day))
        return list(most.values())

    areas: defaultdict[tuple[str, bool], dict[DayType, AreaLoads]] = defaultdict(dict)
    for day, got in by_day.items():
        for area in got.areas:
            areas[area.name, area.entering][day] = area
    days = sum(got.days for got in by_day.values())
    return PeakLoads(
        days,
        highest({d: got.routes for d, got in by_day.items()}, place),
        highest({d: got.tracks for d, got in by_day.items()}, track),
        highest({d: got.interstations for d, got in by_day.items()}, place),
        [
            AreaLoads(
                name,
                entering,
                highest({d: x.tracks for d, x in found.items()}, place),
                max((on(x.total, d) for d, x in found.items()), key=measure),
            )
            for (name, entering), found in areas.items()
        ],
        # A day's, on average over them all.
        sum(got.off_lines * got.days for got in by_day.values()) / days,
        sum(got.trips * got.days for got in by_day.values()) / days,
    )

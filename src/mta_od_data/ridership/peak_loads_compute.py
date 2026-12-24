"""Computes each route's and track's peak load point,
and the loads into and out of areas,
compared with the trains' capacity there (`peak_loads.json5`).

A load is every rider on every train leaving one stop for the next,
in one direction, over the 60 minutes with the most riders,
starting on any quarter hour, so it's in riders per hour in one direction.
Its capacity is the capacity of those same trains, which depends on each route's cars,
and for the guideline, also on how often the trains run there.

A route's loads count only its own trains, between each two consecutive stops they make.
A track's loads count every train that goes over it, whatever its route.
The tracks come from `ridership`'s lines (`lines.json5`),
where express and local tracks are separate.
A train that passes a station without stopping
is counted between each pair of stations on its tracks that it passes.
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
# Routing a date continues past the end of its service day
# so its last riders can arrive, on trains that belong to the next date.
SERVICE_DAY = range(4 * 4, 28 * 4)
# The number of quarter hours in the hour that loads are counted over.
QUARTERS = 4
# The fewest trains, on average, for an hour to count as a place's fullest.
ENOUGH = 3
# An hour with fewer, such as the one with the first express of the morning,
# is only shown in addition to the fullest hour with `ENOUGH` trains.
# It also needs at least this many trains,
# which excludes a train that runs on only some of the days.
FEWEST = 1

# Standing room per rider, in square feet.
# The guideline for frequent trains allows a standing rider "roughly the same" space
# as a seated rider takes.
# In NYCT's cars' specifications, AW2 and AW3 are every seat taken,
# plus riders filling the rest of the floor with this much room each:
# R211, https://web.archive.org/web/20230604084254/https://transitinnovation.org/wp-content/uploads/2019/12/R211%20Tech%20Spec.pdf,
# page 1-12, and the R262's (contract R34262) the same.
AW2_SQFT = 3
AW3_SQFT = 2

type Hop = tuple[str, str]
"""A train's stop and its next stop."""


class RouteTrack(TypedDict):
    """A track of a line that only some routes' trains use."""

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
    """The number of riders that trains hold."""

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

    # `(minutes between trains, riders)` pairs, sorted by minutes.
    peak: list[tuple[float, float]]
    off_peak: float

    def at(self, headway: float | None) -> float:
        """The guideline at the peak with trains `headway` minutes apart,
        interpolated between listed headways,
        or the off-peak guideline if `headway` is `None`."""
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
        """The riders it holds with trains `headway` minutes apart at the peak,
        or off-peak if `headway` is `None`."""
        aw2 = self.guideline.most
        standees = (aw2 - self.seats) * AW2_SQFT / AW3_SQFT
        return Capacity(self.guideline.at(headway), aw2, self.seats + standees)


@dataclass(frozen=True, slots=True)
class Makeup:
    """One way a route's trains are made up, and the share of its trains like that."""

    cars: int
    car: Car
    share: float


@dataclass(frozen=True, slots=True)
class Config:
    # Each kind of car, keyed by name.
    cars: dict[str, Car]
    trains: dict[str, list[Makeup]]
    # `(start, end)` in hours.
    peak_periods: list[tuple[float, float]]
    # The schedule of each route that shares one, named after one of its routes.
    schedules: dict[str, str]
    passes: list[tuple[str, ...]]
    same: list[list[Hop]]
    areas: dict[str, frozenset[str]]
    # The AW2 capacity of one train of each route.
    aw2: dict[str, float]

    def capacity(self, trains: Mapping[str, float], quarter: int) -> Capacity:
        """The total capacity of `trains`,
        each route's number of trains in the hour starting at `quarter`."""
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
        """Whether the hour starting at `quarter` is mostly in a peak period."""
        middle = quarter / QUARTERS + 0.5
        return any(start <= middle <= end for start, end in self.peak_periods)

    def train(self, route: str, headway: float | None) -> Capacity:
        """The average capacity of one of `route`'s trains,
        with trains on its schedule `headway` minutes apart at the peak,
        or off-peak if `headway` is `None`."""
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
    """Loads the config from `path`,
    with each route's trains as they were `on` a date."""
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
    """A track of a line, or a branch of one."""

    line: str
    # Its end stops, if the line has several tracks.
    ends: Hop | None = None


@dataclass(frozen=True, slots=True)
class Segment:
    """A track between two stations, one way."""

    track: Track
    a: str
    b: str
    # Whether it goes in the order its line's stops are listed.
    forward: bool

    def back(self) -> Segment:
        return Segment(self.track, self.b, self.a, not self.forward)


@dataclass(frozen=True, slots=True)
class Way:
    """The segments a hop goes over,
    for trains of `routes` (all routes, if empty) other than `not_routes`."""

    line: str
    segments: tuple[Segment, ...]
    routes: frozenset[str] = frozenset()
    not_routes: frozenset[str] = frozenset()

    def on(self, route: str) -> bool:
        return (not self.routes or route in self.routes) and (
            route not in self.not_routes
        )


def between(stops: Sequence[str], a: str, b: str) -> Sequence[str]:
    """The stops from `a` to `b` in `stops`,
    or nothing if they aren't both in it in order."""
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
        """Counts `hop`'s trains on the tracks of the `over` hops,
        in both directions."""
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
            # Without express tracks, the local ones are the line's only tracks.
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
        """Adds a hop to whichever of `tracks` has the most stops between its ends."""
        old = self.ways[hop]
        # A stretch of one line that's also listed as its own line (`Hillside Av`)
        # adds nothing, but stops with the same ID on two lines' tracks stay separate.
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
        """The segments `route`'s trains go over on `hop`,
        or nothing if no line has it."""
        ways = [w for w in self.ways.get(hop, []) if w.on(route)]
        if len(ways) > 1:
            raise ValueError(f"{route} {hop}: on {ways}")
        return ways[0].segments if ways else ()


@dataclass(slots=True)
class Flow:
    """Riders and trains passing one place in one direction, by quarter hour."""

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
    """The hour with the most riders passing one place in one direction,
    or with the fullest trains, depending on the `Measure`."""

    # The quarter hour it starts in, counted from midnight.
    quarter: int
    riders: float
    trains: float
    capacity: Capacity
    # The number of trains of each route, most first.
    routes: tuple[tuple[str, float], ...]
    # The kind of day, if this is the highest over several kinds.
    day: DayType | None = None

    @property
    def share(self) -> float:
        """How full it is relative to AW2."""
        return self.riders / self.capacity.aw2


class Measure(Enum):
    """What a peak is ranked by."""

    RIDERS = auto()
    # How full trains are relative to AW2.
    SHARE = auto()
    # The same, but only in hours with too few trains for `SHARE`.
    FEW = auto()

    def of(self, riders: float, trains: float, aw2: float) -> tuple[int, float]:
        """A sort key to compare an hour with other hours at the same place."""
        if self is Measure.RIDERS:
            return 0, riders
        trains = round(trains, 1)
        share = riders / aw2 if aw2 else 0.0
        if self is Measure.FEW:
            return int(FEWEST <= trains < ENOUGH), share
        # An hour with fewer trains is only the fullest if no hour has enough.
        return (trains >= FEWEST) + (trains >= ENOUGH), share

    def __call__(self, p: Peak) -> tuple[int, float]:
        return self.of(p.riders, p.trains, p.capacity.aw2)

    def rank(self, p: Peak) -> tuple[bool, float]:
        """A sort key to compare peaks of different places.
        A share from a train that runs on only some days sorts last."""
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
    # Only compute what the measure needs, since there are thousands of places.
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
    """A peak and the stops it's between, with one or more stops at each end."""

    # A route, or a track.
    of: str | Track
    a: tuple[str, ...]
    b: tuple[str, ...]
    peak: Peak
    # For each of `peak.routes`, the pair of stops that most of its trains go between,
    # or `None` if they pass one of the stops or only run between other stops.
    hops: tuple[Hop | None, ...]
    # Where it is: a route's direction, or a segment of track between two stations.
    at: str | Segment


@dataclass(frozen=True, slots=True)
class AreaLoads:
    """The loads across an area's edge in one direction,
    for each track and for all together."""

    name: str
    entering: bool
    tracks: list[Load]
    total: Peak


@dataclass(frozen=True, slots=True)
class PeakLoads:
    days: int
    routes: list[Load]
    tracks: list[Load]
    # Between each two neighboring stations on a track, in each direction.
    interstations: list[Load]
    areas: list[AreaLoads]
    # Daily train runs between stops that no line has.
    off_lines: float
    trips: float


type TrainRow = tuple[str, str, str, str, int, float, float]
"""A route, direction, stop, next stop, quarter hour, riders, and trains."""


def load_hops() -> None:
    """Makes a temp table `hops` from `trip_stops`: for each date `d`,
    the trains between each two consecutive stops, by the quarter hour they leave in,
    with their riders, minutes, and so on, summed over the date's `days`.
    It's made once for all of a run's dates, so any of them can be averaged from it."""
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
            -- From the riders on each of its days' trains, including evaders.
            sum(minutes * riders * riders / days)::DOUBLE AS squares
        FROM each
        -- Exclude the next date's trains, which can be another kind of day.
        WHERE b IS NOT NULL AND quarter < {SERVICE_DAY.stop}
        GROUP BY ALL
        """
    )


def hop_sums(columns: Sequence[str], over: Dates) -> list[tuple[Any, ...]]:
    """The `columns` of `hops` for an average day of `over`,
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
    """The riders and trains between each two consecutive stops, from `hops`."""
    return hop_sums(["riders", "trains"], over)


def crossing(
    segments: Sequence[Segment], hop: Hop, stops: frozenset[str], entering: bool
) -> Segment | None:
    """The segment where a hop goes into (or out of) `stops`,
    or `None` if it doesn't.
    It's a segment of an `Other` track if no line has that crossing."""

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
    """The peaks for each measure."""
    routes: defaultdict[tuple[str, str], defaultdict[Hop, Flow]] = defaultdict(
        lambda: defaultdict(Flow)
    )
    segments: defaultdict[Segment, Flow] = defaultdict(Flow)
    across: defaultdict[tuple[str, bool], defaultdict[Segment, Flow]] = defaultdict(
        lambda: defaultdict(Flow)
    )
    # The pairs of stops that the trains over each segment go between.
    ends: defaultdict[Segment, defaultdict[Hop, float]] = defaultdict(
        lambda: defaultdict(float)
    )
    # The same for each route.
    route_ends: defaultdict[tuple[Segment, str], defaultdict[Hop, float]]
    route_ends = defaultdict(lambda: defaultdict(float))
    off = trips = 0.0
    # Rows are sorted by route, direction, and stops, then quarter hour,
    # so each hop's flows are found once for all of its quarter hours.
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
        # Stop pairs too rare to be more than reroutes aren't named.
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
    """The key of a track's single load: its track and direction."""
    return x.of, isinstance(x.at, Segment) and x.at.forward


def place(x: Load) -> Hashable:
    """The key of a route's or interstation's single load: one per direction."""
    return x.of, x.at


def with_few(share: PeakLoads, few: PeakLoads) -> PeakLoads:
    """The loads of `Measure.SHARE`, plus those of `Measure.FEW` that are fuller."""

    def both(
        main: Sequence[Load], extra: Sequence[Load], key: Callable[[Load], Hashable]
    ) -> list[Load]:
        fullest = {key(x): x.peak for x in main}

        def fuller(x: Load) -> bool:
            enough, most = Measure.SHARE(fullest[key(x)])
            fewer, amount = Measure.FEW(x.peak)
            # If the main load also has too few trains, the two are the same.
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
    """Each load from the kind of day in `by_day` where it's highest by `measure`."""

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
        # Daily averages over all of the days.
        sum(got.off_lines * got.days for got in by_day.values()) / days,
        sum(got.trips * got.days for got in by_day.values()) / days,
    )

"""How many riders pass each point of each route and each line's tracks in a year.

Every ride is laid over the shortest stretches of track there are data for,
from each station to the next, including those an express passes.
So a route's length is counted once, however many of its trains skip stops.
A line's express and local tracks are separate, as in `peak_loads_compute.py`,
and each counts every train that runs on it, whatever its route.
"""

from collections import defaultdict
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, timedelta
from itertools import pairwise
from pathlib import Path

import json5

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import filled, load_fare_evasion, read_manifest
from mta_od_data.artifacts import CACHE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.extension import extensions
from mta_od_data.ridership.compute import base_route
from mta_od_data.ridership.peak_loads_compute import (
    CONFIG,
    Tracks,
    between,
    load_config,
    load_hops,
)
from mta_od_data.ridership.service import Segment, load_feed, segment_lengths
from mta_od_data.ridership.trips import load_trip_stops
from mta_od_data.ridership.usage import M_PER_MILE

# A stretch belongs to a route or track only if it has at least this share
# of the trains on its busiest stretch.
# Less than that is a few trains a day, like the E's to Jamaica-179 St.
REGULAR = 0.1
# A core is where at least this share of the riders at the busiest point pass.
CORE_SHARE = 0.5


@dataclass(slots=True)
class Passing:
    """Riders and trains passing a stretch of track, in both directions."""

    riders: float = 0.0
    trains: float = 0.0


type Passings = dict[str, dict[Segment, Passing]]
"""For each route or track, what passes each stretch of its track."""


@dataclass(frozen=True, slots=True)
class Passed:
    """Totals over a routing run."""

    # How many days each routed date stands for.
    dates: dict[date, int]
    routes: Passings
    tracks: Passings
    # The riders of each route on each track it uses.
    route_tracks: dict[tuple[str, str], dict[Segment, float]]
    # Each route's trains on each track.
    track_trains: dict[str, dict[Segment, dict[str, float]]]
    # Each route's unlinked trips on each routed date, over the days it stands for.
    trips: dict[str, dict[date, float]]
    # The minutes each route's trains run.
    train_minutes: dict[str, float]
    # In miles.
    lengths: dict[Segment, float]

    @property
    def days(self) -> int:
        return sum(self.dates.values())


@dataclass(frozen=True, slots=True)
class Stretch:
    """Some of a route or track."""

    segments: tuple[Segment, ...]
    miles: float
    passenger_miles: float

    @property
    def intensity(self) -> float:
        """The riders passing an average point of it."""
        return self.passenger_miles / self.miles if self.miles else 0.0


class Stations:
    """Splits what a train runs between two stops into its line's shortest stretches."""

    def __init__(self, lines: Path, tracks: Tracks) -> None:
        self.tracks = tracks
        raw = json5.loads(lines.read_text(), allow_duplicate_keys=False)
        self.local: dict[str, list[list[str]]] = {
            name: line.get("local", []) for name, line in raw.items()
        }

    def over(self, route: str, a: str, b: str) -> list[tuple[str, Segment]]:
        """Each stretch that `route`'s trains run from `a` to `b`, with its line,
        where a line's express and local tracks are separate."""
        found: list[tuple[str, Segment]] = []
        for s in self.tracks.segments(route, (a, b)):
            line = s.track.line.removesuffix(" express").removesuffix(" local")
            stops: Sequence[str] = (s.a, s.b)
            for local in self.local[line]:
                for way in (local, local[::-1]):
                    if len(way := between(way, s.a, s.b)) > len(stops):
                        stops = way
            found += [(s.track.line, frozenset(pair)) for pair in pairwise(stops)]
        return found


def by_base_route(query: str) -> dict[str, float]:
    """The totals that `query` selects by route,
    with a route's express trains added to its others."""
    out: defaultdict[str, float] = defaultdict(float)
    for route, n in connection().execute(f"{query} GROUP BY 1 ORDER BY 1").fetchall():
        out[base_route(route)] += n
    return dict(out)


def passed(manifest: Path, feeds: Path, lines: Path) -> Passed:
    """What passes each stretch of track over the days of `manifest`,
    which was routed on the versions in `feeds`, including fare evaders."""
    rows = read_manifest(manifest)
    last = max(date.fromisoformat(row["date"]) for row in rows)
    # Trains running past midnight on the last date count on the next date.
    evasion = filled(load_fare_evasion(None), last + timedelta(days=1))

    def compute() -> Passed:
        load_trip_stops(manifest, evasion)
        load_hops()
        config = load_config(on=last)
        on_tracks = Stations(lines, Tracks(lines, config))
        routes: defaultdict[str, defaultdict[Segment, Passing]] = defaultdict(
            lambda: defaultdict(Passing)
        )
        by_track: defaultdict[str, defaultdict[Segment, Passing]] = defaultdict(
            lambda: defaultdict(Passing)
        )
        hops: list[tuple[str, str, str, float, float]] = (
            connection()
            .execute(
                "SELECT route, a, b, sum(riders), sum(trains) FROM hops "
                "GROUP BY ALL ORDER BY ALL"
            )
            .fetchall()
        )
        # Where trains can go between different stops over the same tunnel or bridge,
        # a route's all count between the stops that most of its trains go between.
        runs: defaultdict[tuple[str, frozenset[str]], float] = defaultdict(float)
        for route, a, b, _, trains in hops:
            runs[base_route(route), frozenset((a, b))] += trains
        on_route = {
            route: Stations(
                lines,
                Tracks(
                    lines,
                    replace(
                        config,
                        same=[
                            sorted(group, key=lambda h: -runs[route, frozenset(h)])
                            for group in config.same
                        ],
                    ),
                ),
            )
            for route in {base_route(hop[0]) for hop in hops}
        }
        route_tracks: defaultdict[tuple[str, str], defaultdict[Segment, float]]
        route_tracks = defaultdict(lambda: defaultdict(float))
        track_trains: defaultdict[
            str, defaultdict[Segment, defaultdict[str, float]]
        ] = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
        for route, a, b, riders, trains in hops:
            own = on_route[base_route(route)].over(route, a, b)
            if not own:
                raise ValueError(f"no line has {route} trains from {a} to {b}")
            for track, segment in own:
                route_tracks[base_route(route), track][segment] += riders
            passing = [routes[base_route(route)][segment] for _, segment in own]
            for track, segment in on_tracks.over(route, a, b):
                passing.append(by_track[track][segment])
                track_trains[track][segment][base_route(route)] += trains
            for p in passing:
                p.riders += riders
                p.trains += trains
        lengths: dict[Segment, float] = {}
        for row in rows:
            feed = load_feed(feeds / Path(row["feed"]).name)
            on = segment_lengths(feed.patterns_on(date.fromisoformat(row["date"])))
            lengths |= {s: m / M_PER_MILE for s, m in on.items()}
        dates = [date.fromisoformat(row["date"]) for row in rows]
        trips: defaultdict[str, defaultdict[date, float]] = defaultdict(
            lambda: defaultdict(float)
        )
        for route, d, n in (
            connection()
            .execute(
                "SELECT route_id, d, sum(boardings * w) FROM trip_stops "
                "WHERE route_id != 'SI' GROUP BY ALL ORDER BY ALL"
            )
            .fetchall()
        ):
            trips[base_route(route)][dates[d]] += n
        return Passed(
            {day: int(row["days"]) for day, row in zip(dates, rows, strict=True)},
            {r: dict(s) for r, s in routes.items()},
            {n: dict(s) for n, s in by_track.items()},
            {rt: dict(s) for rt, s in route_tracks.items()},
            {
                t: {s: dict(trains) for s, trains in segments.items()}
                for t, segments in track_trains.items()
            },
            {r: dict(by_date) for r, by_date in trips.items()},
            by_base_route("SELECT route, sum(minutes) FROM hops"),
            lengths,
        )

    entry = artifact_key(
        [
            *modules(__name__, extensions()),
            CONFIG,
            lines,
            *sorted(feeds.glob("*.zip")),
        ],
        files(manifest.parent),
        (evasion.year, sorted(evasion.rates.items())),
    )
    return cached_value(CACHE / "intensity" / f"{entry}.pickle", compute)


def stretch(
    segments: Collection[Segment],
    passing: Mapping[Segment, Passing],
    lengths: Mapping[Segment, float],
) -> Stretch:
    return Stretch(
        tuple(sorted(segments, key=sorted)),
        sum(lengths[s] for s in segments),
        sum(passing[s].riders * lengths[s] for s in segments),
    )


def regular(passing: Mapping[Segment, Passing]) -> list[Segment]:
    """The stretches that aren't only run by a few stray trains."""
    top = max(p.trains for p in passing.values())
    return [s for s, p in passing.items() if p.trains >= REGULAR * top]


def core(
    segments: Collection[Segment], passing: Mapping[Segment, Passing]
) -> list[Segment]:
    """The stretches of `segments` with at least `CORE_SHARE` of the most riders."""
    top = max(passing[s].riders for s in segments)
    return [s for s in segments if passing[s].riders >= CORE_SHARE * top]


def connected(segments: Collection[Segment]) -> list[list[Segment]]:
    """`segments` split into parts that don't touch each other."""
    left = list(segments)
    parts: list[list[Segment]] = []
    while left:
        part = [left.pop()]
        for s in part:
            touching = [t for t in left if t & s]
            left = [t for t in left if not t & s]
            part += touching
        parts.append(part)
    return parts

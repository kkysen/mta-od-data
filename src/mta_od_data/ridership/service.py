"""Each route's track and trips on a date, from its GTFS feed:
route km, trips, and train-km for `mta-od-data ridership --by route`,
and the platform directions of each route's stops.

A route's route km is the length of track its regular weekday service runs on.
A segment between two stops counts
if at least `REGULAR_SHARE` of the route's weekday trips run it,
so that a few trips a day to a far terminal don't double a line's length.
A segment that skips past a stop of another of the trips
(express track alongside local) isn't added again.
Train-km is the length of every trip on the date, including rare ones.
Lengths are measured along the feed's shapes.
"""

from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from csv import DictReader
from dataclasses import dataclass
from datetime import date
from functools import cache
from io import TextIOWrapper
from itertools import pairwise
from pathlib import Path
from statistics import median
from zipfile import ZipFile

from mta_od_data.analyze.common import Coord, haversine
from mta_od_data.artifacts import CACHE, cached_value, modules
from mta_od_data.artifacts import key as artifact_key

# The share of a route's weekday trips that must run a segment
# for it to count towards the route km.
REGULAR_SHARE = 0.10

type Segment = frozenset[str]


@dataclass(frozen=True, slots=True)
class Pattern:
    """Trips of one route that stop at the same parent stops along the same shape."""

    route: str
    service: str
    stops: tuple[str, ...]
    # Metres between each pair of consecutive stops.
    lengths: tuple[float, ...]

    @property
    def segments(self) -> Iterable[Segment]:
        return (frozenset(pair) for pair in pairwise(self.stops))


def stop_points(shape: Sequence[Coord], stops: Sequence[Coord]) -> list[int]:
    """The index in `shape` of each of `stops`:
    the nearest shape point at or after the previous stop's point."""
    indices: list[int] = []
    start = 0
    for stop in stops:
        distances = [haversine(point, stop) for point in shape[start:]]
        start += distances.index(min(distances))
        indices.append(start)
    return indices


def along_shape(shape: list[Coord], stops: list[Coord]) -> list[float]:
    """Metres along `shape` between consecutive `stops`.
    Each stop is placed at its `stop_points`.
    If there's no shape, distances are straight lines."""
    if not shape:
        return [haversine(a, b) for a, b in pairwise(stops)]
    cumulative = [0.0]
    for a, b in pairwise(shape):
        cumulative.append(cumulative[-1] + haversine(a, b))
    return [
        cumulative[j] - cumulative[i] for i, j in pairwise(stop_points(shape, stops))
    ]


@dataclass(frozen=True, slots=True)
class Feed:
    # Each pattern and its number of trips, across all services.
    patterns: dict[Pattern, int]
    # `calendar.txt` rows: service, weekdays it runs (Monday is 0), first and last date.
    calendar: list[tuple[str, frozenset[int], date, date]]
    # `calendar_dates.txt`: (service, date) to whether it's added (or removed).
    exceptions: dict[tuple[str, date], bool]
    # Maps each route's pairs of consecutive parent stops
    # to the directions of their platforms,
    # e.g. ("1", "120", "121"): ("N", "N") for `120N` then `121N`.
    directions: dict[tuple[str, str, str], tuple[str, str]]

    def services_on(self, day: date) -> set[str]:
        services = {
            service
            for service, weekdays, first, last in self.calendar
            if day.weekday() in weekdays and first <= day <= last
        }
        for (service, d), added in self.exceptions.items():
            if d == day:
                if added:
                    services.add(service)
                else:
                    services.discard(service)
        return services

    def patterns_on(self, day: date) -> dict[Pattern, int]:
        services = self.services_on(day)
        return {p: n for p, n in self.patterns.items() if p.service in services}


def parse_date(s: str) -> date:
    return date(int(s[:4]), int(s[4:6]), int(s[6:]))


# A trip's route, service, shape, and the platforms it stops at, in order.
type TripStops = tuple[str, str, str, tuple[str, ...]]


def rows(z: ZipFile, name: str) -> Iterable[dict[str, str]]:
    """The rows of the feed's table `name`."""
    with z.open(name) as f:
        yield from DictReader(TextIOWrapper(f, encoding="utf-8-sig"))


def trip_stops(z: ZipFile) -> Counter[TripStops]:
    """The number of the feed's trips with each route, service, shape,
    and list of platforms they stop at, e.g. `101N`, `103N`."""
    trips = {
        r["trip_id"]: (r["route_id"], r["service_id"], r["shape_id"])
        for r in rows(z, "trips.txt")
    }
    stop_times: defaultdict[str, list[tuple[int, str]]] = defaultdict(list)
    for r in rows(z, "stop_times.txt"):
        stop_times[r["trip_id"]].append((int(r["stop_sequence"]), r["stop_id"]))
    keys: Counter[TripStops] = Counter()
    for trip, times in stop_times.items():
        route, service, shape = trips[trip]
        keys[route, service, shape, tuple(s for _, s in sorted(times))] += 1
    return keys


def stop_directions(
    keys: Iterable[TripStops],
) -> dict[tuple[str, str, str], tuple[str, str]]:
    """Maps each route's pairs of consecutive parent stops
    to the directions of their platforms, as in `Feed.directions`."""
    directions: dict[tuple[str, str, str], tuple[str, str]] = {}
    for route, _, _, stops in keys:
        for a, b in pairwise(stops):
            directions[route, a[:-1], b[:-1]] = (a[-1], b[-1])
    return directions


@cache
def load_feed(path: Path) -> Feed:
    """The parsed feed.
    It's parsed once and cached on disk,
    keyed on the feed's content and this module's code,
    and each process reads the cache only once."""
    entry = artifact_key([*modules(__name__), path.resolve()], [], ())
    return cached_value(CACHE / "feeds" / f"{entry}.pickle", lambda: parse_feed(path))


def parse_stops(z: ZipFile) -> dict[str, Coord]:
    """Where each stop in the feed is."""
    return {
        r["stop_id"]: Coord(float(r["stop_lat"]), float(r["stop_lon"]))
        for r in rows(z, "stops.txt")
    }


def parse_shapes(z: ZipFile) -> dict[str, list[Coord]]:
    """The points along each of the feed's shapes, in order."""
    points: defaultdict[str, list[tuple[int, Coord]]] = defaultdict(list)
    for r in rows(z, "shapes.txt"):
        coord = Coord(float(r["shape_pt_lat"]), float(r["shape_pt_lon"]))
        points[r["shape_id"]].append((int(r["shape_pt_sequence"]), coord))
    return {s: [c for _, c in sorted(ps)] for s, ps in points.items()}


def parse_feed(path: Path) -> Feed:
    with ZipFile(path) as z:
        coords, shapes = parse_stops(z), parse_shapes(z)
        keys = trip_stops(z)
        calendar = [
            (
                r["service_id"],
                frozenset(
                    i
                    for i, d in enumerate(
                        (
                            "monday",
                            "tuesday",
                            "wednesday",
                            "thursday",
                            "friday",
                            "saturday",
                            "sunday",
                        )
                    )
                    if r[d] == "1"
                ),
                parse_date(r["start_date"]),
                parse_date(r["end_date"]),
            )
            for r in rows(z, "calendar.txt")
        ]
        exceptions = {
            (r["service_id"], parse_date(r["date"])): r["exception_type"] == "1"
            # It's optional, and the feed of March 2025 has none.
            for r in (
                rows(z, "calendar_dates.txt")
                if "calendar_dates.txt" in z.namelist()
                else ()
            )
        }

    patterns: Counter[Pattern] = Counter()
    for (route, service, shape, stops), n in keys.items():
        lengths = along_shape(shapes.get(shape, []), [coords[s] for s in stops])
        # Parent stops: `101N` is `101`'s northbound platform.
        parents = tuple(s[:-1] for s in stops)
        patterns[Pattern(route, service, parents, tuple(lengths))] += n
    return Feed(dict(patterns), calendar, exceptions, stop_directions(keys))


def segment_lengths(patterns: Iterable[Pattern]) -> dict[Segment, float]:
    """The median measured length of each segment, across patterns and directions."""
    measured: defaultdict[Segment, list[float]] = defaultdict(list)
    for p in patterns:
        for segment, length in zip(p.segments, p.lengths, strict=True):
            measured[segment].append(length)
    return {s: median(ls) for s, ls in measured.items()}


def regular_segments(patterns: Mapping[Pattern, int]) -> set[Segment]:
    """The segments that at least `REGULAR_SHARE` of these trips run."""
    trips: Counter[Segment] = Counter()
    for p, n in patterns.items():
        for segment in set(p.segments):
            trips[segment] += n
    total = sum(patterns.values())
    return {s for s, n in trips.items() if n >= REGULAR_SHARE * total}


def route_length(
    patterns: Mapping[Pattern, int], lengths: Mapping[Segment, float]
) -> float:
    """Metres of track that the routes of `patterns` regularly run,
    counting each segment once."""
    by_route: defaultdict[str, dict[Pattern, int]] = defaultdict(dict)
    for p, n in patterns.items():
        by_route[p.route][p] = n
    segments = set[Segment]().union(*(regular_segments(ps) for ps in by_route.values()))
    positions = [{s: i for i, s in enumerate(p.stops)} for p in patterns]

    def skipped(segment: Segment) -> bool:
        if len(segment) < 2:
            return False
        a, b = segment
        return any(a in q and b in q and abs(q[a] - q[b]) > 1 for q in positions)

    return sum(lengths[s] for s in segments if not skipped(s))

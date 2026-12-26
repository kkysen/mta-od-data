"""Where the track between each two neighboring stations goes,
from the shapes of the trains that run it (`shapes.txt` in GTFS)."""

from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from itertools import pairwise
from pathlib import Path
from zipfile import ZipFile

from mta_od_data.analyze.common import Coord, haversine
from mta_od_data.artifacts import CACHE, cached_value, key, modules
from mta_od_data.ridership.service import (
    Segment,
    parse_shapes,
    parse_stops,
    stop_points,
    trip_stops,
)

# In metres. A shape passes a stop if it has a point this close to it.
PASSES = 50


def segment_shapes(feeds: Sequence[Path]) -> dict[Segment, list[Coord]]:
    """The points along each segment that any train in `feeds` runs without stopping,
    from its end that sorts first to its other end.
    If trains run it along different shapes, it's the one that the most trains use,
    in the last feed that has it.
    Some trains have no shape, such as every B in September 2025's feed.
    Where only they stop, it's the shape of a train that goes past both stops."""

    def compute() -> dict[Segment, list[Coord]]:
        out: dict[Segment, list[Coord]] = {}
        for feed in feeds:
            out |= shapes_in(feed)
        return out

    entry = key([*modules(__name__), *feeds], [], ())
    return cached_value(CACHE / "segment-shapes" / f"{entry}.pickle", compute)


def shapes_in(feed: Path) -> dict[Segment, list[Coord]]:
    with ZipFile(feed) as z:
        coords, shapes, trips = parse_stops(z), parse_shapes(z), trip_stops(z)
    used: defaultdict[tuple[str, str], Counter[tuple[tuple[float, float], ...]]]
    used = defaultdict(Counter)
    without: dict[tuple[str, str], tuple[Coord, Coord]] = {}
    for (_, _, shape_id, stops), n in trips.items():
        if not (shape := shapes.get(shape_id)):
            for a, b in pairwise(stops):
                first, last = sorted((a, b))
                without[first[:-1], last[:-1]] = coords[first], coords[last]
            continue
        at = stop_points(shape, [coords[s] for s in stops])
        for (a, i), (b, j) in pairwise(zip(stops, at, strict=True)):
            points = [(c.lat, c.lon) for c in shape[i : j + 1]]
            if len(points) < 2:
                continue
            # Parent stops: `101N` is `101`'s northbound platform.
            first, last = a[:-1], b[:-1]
            if last < first:
                first, last = last, first
                points.reverse()
            used[first, last][tuple(points)] += n
    for ends, (a, b) in without.items():
        if ends not in used and (past := passing(shapes.values(), a, b)):
            used[ends][past] += 1
    return {
        # On a tie, the choice has to be the same each time.
        frozenset(ends): [
            Coord(*p) for p in max(counts, key=lambda points: (counts[points], points))
        ]
        for ends, counts in sorted(used.items())
    }


def passing(
    shapes: Iterable[Sequence[Coord]], a: Coord, b: Coord
) -> tuple[tuple[float, float], ...]:
    """The points from `a` to `b` on the shape that's shortest between them,
    of those that pass both, or none if no shape does."""
    found = []
    for shape in shapes:
        i, j = (
            min(range(len(shape)), key=lambda k: haversine(shape[k], stop))
            for stop in (a, b)
        )
        if i == j or max(haversine(shape[i], a), haversine(shape[j], b)) > PASSES:
            continue
        cut = shape[min(i, j) : max(i, j) + 1]
        points = tuple((c.lat, c.lon) for c in (cut if i < j else reversed(cut)))
        found.append((sum(haversine(p, q) for p, q in pairwise(cut)), points))
    return min(found, default=(0.0, ()))[1]

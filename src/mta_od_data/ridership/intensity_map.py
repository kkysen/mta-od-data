"""The map in `intensity.md`: each track drawn as wide as its riders,
beside the other tracks and routes on the same line.

Tracks that share a line's path have the same points in the GTFS feed's shapes,
so they're placed beside each other wherever their points are the same.
"""

from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from html import escape
from itertools import pairwise
from math import cos, hypot, radians
from pathlib import Path

import json5

from mta_od_data.analyze.common import Coord, Names
from mta_od_data.bullets import BULLETS, coord, letter_classes
from mta_od_data.ridership.charts import text_width
from mta_od_data.ridership.compute import base_route
from mta_od_data.ridership.intensity_compute import Passed, regular
from mta_od_data.ridership.service import Pattern, Segment

BOROUGHS = Path(__file__).with_name("boroughs.json5")

WIDTH = 1400
PAD = 30
# Above the map, for the title.
HEAD = 60
# Pixels wide for each million riders a year.
PER_MILLION = 0.16
# So the quietest lines can still be seen.
THINNEST = 0.8
# Between lines beside each other, so a line's express and local tracks look separate.
GAP = 1.0
FONT = 12
BULLET = 14
# Points closer than this to the last one drawn are left out.
SPACING = 0.7
# The fewest routes that a station in the middle of a line needs for a label.
HUB_ROUTES = 5
# A route is shown as ending at a station
# if at least this share of its trips start or end there.
# That leaves out where only its first, last, or late-night trains go.
ENDS_SHARE = 0.15

STYLE = """
svg { --bg:#dfe8ee; --land:#f7f6f2; --edge:#d3d2cb; --ink:#0b0b0b; --ink2:#52514e; }
@media (prefers-color-scheme: dark) {
  svg { --bg:#10151a; --land:#25262a; --edge:#3a3b40; --ink:#f0efec; --ink2:#c3c2b7; }
}
text { font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  font-size: %(font)spx; fill: var(--ink); }
.title { font-size: 20px; font-weight: 600; }
.sub { fill: var(--ink2); }
.land { fill: var(--land); stroke: var(--edge); stroke-width: 1; }
.track { fill: none; stroke-linecap: round; stroke-linejoin: round; }
.stop { fill: var(--land); stroke: var(--ink); stroke-width: 1.5; }
.name { paint-order: stroke; stroke: var(--land); stroke-width: 3; }
.key { stroke: var(--ink2); }
%(letters)s
"""

type Point = tuple[float, float]
type Box = tuple[float, float, float, float]
type Ribbon = tuple[int, str]
"""Routes of one color on one track: the color's place in `COLORS`, and the track."""

COLORS = list(dict.fromkeys(b.color for b in BULLETS.values()))


@dataclass(frozen=True, slots=True)
class Projection:
    """Puts coordinates on the map, fitted to its width."""

    west: float
    north: float
    scale: float

    def __call__(self, c: Coord) -> Point:
        return (
            PAD + (c.lon - self.west) * LON * self.scale,
            HEAD + PAD + (self.north - c.lat) * self.scale,
        )


# A degree of longitude in New York, in degrees of latitude.
LON = cos(radians(40.73))


def projection(points: Sequence[Coord]) -> tuple[Projection, float]:
    """The projection that fits `points`, and the map's height."""
    west, east = min(p.lon for p in points), max(p.lon for p in points)
    south, north = min(p.lat for p in points), max(p.lat for p in points)
    scale = (WIDTH - 2 * PAD) / ((east - west) * LON)
    return Projection(west, north, scale), HEAD + 2 * PAD + (north - south) * scale


def ribbons(run: Passed, per_year: float) -> dict[Ribbon, dict[Segment, float]]:
    """Each ribbon's width in pixels on each segment.
    Leaves out where only a few stray trains go."""
    out: defaultdict[Ribbon, defaultdict[Segment, float]] = defaultdict(
        lambda: defaultdict(float)
    )
    kept = {route: set(regular(p)) for route, p in run.routes.items()}
    for (route, track), riders in run.route_tracks.items():
        ribbon = (COLORS.index(BULLETS[route].color), track)
        for segment, n in riders.items():
            if segment in kept[route]:
                out[ribbon][segment] += n * per_year * PER_MILLION
    return {r: dict(s) for r, s in sorted(out.items())}


def paths(
    widths: Mapping[Ribbon, Mapping[Segment, float]],
    shapes: Mapping[Segment, Sequence[Point]],
) -> list[tuple[Ribbon, float, list[Point]]]:
    """Each ribbon's line along each segment, and its width,
    moved sideways so that ribbons on the same path are beside each other."""
    # Which ribbons go between each two neighboring points, and how wide they are.
    # The first ribbon's direction decides which side the others go on.
    across: defaultdict[frozenset[Point], dict[Ribbon, float]] = defaultdict(dict)
    facing: dict[frozenset[Point], tuple[Point, Point]] = {}
    for ribbon, segments in widths.items():
        for segment in sorted(segments, key=sorted):
            width = max(segments[segment], THINNEST)
            for a, b in pairwise(shapes[segment]):
                edge = frozenset((a, b))
                facing.setdefault(edge, (a, b))
                across[edge][ribbon] = max(across[edge].get(ribbon, 0.0), width)

    def moved(ribbon: Ribbon, edge: frozenset[Point]) -> Point:
        """How far sideways `ribbon` is moved along `edge`."""
        beside = across[edge]
        before = sum(w + GAP for r, w in sorted(beside.items()) if r < ribbon)
        whole = sum(beside.values()) + GAP * (len(beside) - 1)
        off = before + beside[ribbon] / 2 - whole / 2
        (ax, ay), (bx, by) = facing[edge]
        length = hypot(bx - ax, by - ay)
        return -(by - ay) / length * off, (bx - ax) / length * off

    out = []
    for ribbon, segments in widths.items():
        # Each point's neighbors along the ribbon, including on the next segment.
        near: defaultdict[Point, set[Point]] = defaultdict(set)
        for segment in segments:
            for a, b in pairwise(shapes[segment]):
                near[a].add(b)
                near[b].add(a)
        for segment in sorted(segments, key=sorted):
            shape = shapes[segment]
            line: list[Point] = []
            for i, p in enumerate(shape):
                beside = near[p]
                if len(beside) > 2:
                    # Where the ribbon branches, only this branch counts.
                    beside = {*shape[max(i - 1, 0) : i], *shape[i + 1 : i + 2]}
                moves = [moved(ribbon, frozenset((p, q))) for q in sorted(beside)]
                at = (
                    p[0] + sum(x for x, _ in moves) / len(moves),
                    p[1] + sum(y for _, y in moves) / len(moves),
                )
                last = i == len(shape) - 1
                if not line or last or hypot(*sub(at, line[-1])) >= SPACING:
                    line.append(at)
            out.append((ribbon, max(segments[segment], THINNEST), line))
    return out


def sub(a: Point, b: Point) -> Point:
    return a[0] - b[0], a[1] - b[1]


def without_repeats(shape: Iterable[Point]) -> list[Point]:
    out: list[Point] = []
    for p in shape:
        if not out or p != out[-1]:
            out.append(p)
    return out


@dataclass(frozen=True, slots=True)
class Label:
    """A station to name, with the routes that end there."""

    name: str
    at: Point
    routes: Sequence[str]

    @property
    def width(self) -> float:
        bullets = len(self.routes) * (BULLET + 2)
        return text_width(self.name, FONT) + (bullets + 4 if bullets else 0)


def overlap(a: Box, b: Box) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def placed(
    labels: Sequence[Label], lines: Sequence[tuple[float, Sequence[Point]]]
) -> list[tuple[Label, Point]]:
    """Where each label's text starts, for those with room:
    `labels` in order, each in the first place around its station
    where it covers no other label, and the least of the lines."""
    height = FONT + 4
    cell = 20
    points: defaultdict[tuple[int, int], list[tuple[float, Point]]] = defaultdict(list)
    for width, line in lines:
        for a, b in pairwise(line):
            steps = max(1, int(hypot(*sub(b, a)) / 3))
            for i in range(steps + 1):
                p = (
                    a[0] + (b[0] - a[0]) * i / steps,
                    a[1] + (b[1] - a[1]) * i / steps,
                )
                points[int(p[0] // cell), int(p[1] // cell)].append((width / 2, p))
    stops = [(p.at[0] - 5, p.at[1] - 5, p.at[0] + 5, p.at[1] + 5) for p in labels]
    taken: list[Box] = []
    out: list[tuple[Label, Point]] = []
    for label, stop in zip(labels, stops, strict=True):
        x, y = label.at
        w = label.width
        found: list[tuple[float, int, Point, Box]] = []
        for far in (9, 16, 26, 40):
            for i, (left, top) in enumerate(
                [
                    (x + far, y - height / 2),
                    (x - far - w, y - height / 2),
                    (x + far * 0.7, y - far * 0.7 - height),
                    (x + far * 0.7, y + far * 0.7),
                    (x - far * 0.7 - w, y - far * 0.7 - height),
                    (x - far * 0.7 - w, y + far * 0.7),
                    (x - w / 2, y - far - height),
                    (x - w / 2, y + far),
                ]
            ):
                box = (left, top, left + w, top + height)
                if left < 5 or left + w > WIDTH - 5:
                    continue
                if any(overlap(box, t) for t in taken) or any(
                    overlap(box, s) for s in stops if s != stop
                ):
                    continue
                covered = sum(
                    r + 0.5
                    for cx in range(int(left // cell) - 1, int(box[2] // cell) + 2)
                    for cy in range(int(top // cell) - 1, int(box[3] // cell) + 2)
                    for r, (px, py) in points.get((cx, cy), ())
                    if left - r < px < box[2] + r and top - r < py < box[3] + r
                )
                found.append((covered + far * 3, i, (left, top), box))
        if found:
            _, _, start, box = min(found)
            taken.append(box)
            out.append((label, start))
    return out


def terminals(patterns: Mapping[Pattern, int]) -> dict[str, set[str]]:
    """The routes that end at each stop, from the trips of each of `patterns`."""
    trips: Counter[str] = Counter()
    ends: Counter[tuple[str, str]] = Counter()
    for pattern, n in patterns.items():
        route = base_route(pattern.route)
        trips[route] += n
        for stop in {pattern.stops[0], pattern.stops[-1]}:
            ends[stop, route] += n
    out: defaultdict[str, set[str]] = defaultdict(set)
    for (stop, route), n in ends.items():
        if n >= ENDS_SHARE * trips[route]:
            out[stop].add(route)
    return dict(out)


def stations(
    run: Passed,
    ends: Mapping[str, set[str]],
    names: Names,
    at: Mapping[str, Point],
) -> list[Label]:
    """The stations to name: where routes end, then those with the most routes."""
    routes_at: defaultdict[str, set[str]] = defaultdict(set)
    # Keyed by complex, then by stop.
    ends_at: defaultdict[str, dict[str, set[str]]] = defaultdict(dict)
    stops_of: defaultdict[str, set[str]] = defaultdict(set)
    for route, passing in run.routes.items():
        for stop in {stop for segment in regular(passing) for stop in segment}:
            complex_id = names.complex_of[stop]
            stops_of[complex_id].add(stop)
            routes_at[complex_id].add(route)
            if route in ends.get(stop, ()):
                ends_at[complex_id].setdefault(stop, set()).add(route)
    order = list(BULLETS)

    def label(complex_id: str) -> Label:
        stops = sorted(stops_of[complex_id])
        ending_at = ends_at.get(complex_id, {})
        ending = {names.stop[stop] for stop in ending_at}
        return Label(
            # The complex's name comes with its routes in parentheses.
            ending.pop()
            if len(ending) == 1
            else names.complex[complex_id].partition(" (")[0],
            (
                sum(at[s][0] for s in stops) / len(stops),
                sum(at[s][1] for s in stops) / len(stops),
            ),
            sorted(
                {r for routes in ending_at.values() for r in routes}, key=order.index
            ),
        )

    ranked = sorted(ends_at, key=lambda c: (-len(ends_at[c]), c))
    hubs = sorted(
        (c for c, r in routes_at.items() if len(r) >= HUB_ROUTES and c not in ends_at),
        key=lambda c: (-len(routes_at[c]), c),
    )
    return [label(c) for c in [*ranked, *hubs]]


def path_data(points: Sequence[Point], end: str = "") -> str:
    return "M" + "L".join(f"{coord(x)},{coord(y)}" for x, y in points) + end


def intensity_map(
    run: Passed,
    shapes_of: Mapping[Segment, Sequence[Coord]],
    ends: Mapping[str, set[str]],
    per_year: float,
    names: Names,
    subtitle: str,
) -> str:
    """The map's SVG, with the routes that end at each stop (`terminals`).
    `per_year` scales riders to millions a year."""
    widths = ribbons(run, per_year)
    drawn = {s for segments in widths.values() for s in segments}
    fit, height = projection([c for s in drawn for c in shapes_of[s]])
    shapes = {s: without_repeats(map(fit, shapes_of[s])) for s in drawn}
    at: dict[str, Point] = {}
    for segment in sorted(drawn, key=sorted):
        first, last = sorted(segment)
        at.setdefault(first, shapes[segment][0])
        at.setdefault(last, shapes[segment][-1])
    lines = paths(widths, shapes)
    outlines = json5.loads(BOROUGHS.read_text(), allow_duplicate_keys=False)
    classes = letter_classes(BULLET)
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {coord(height)}" '
        f'width="{WIDTH}" height="{coord(height)}">',
        "<style>",
        STYLE.strip()
        % {
            "font": FONT,
            "letters": "\n".join(f".{c} {{ {s} }}" for s, c in classes.items()),
        },
        "</style>",
        f'<rect width="{WIDTH}" height="{coord(height)}" fill="var(--bg)"/>',
    ]
    for rings in outlines.values():
        for ring in rings:
            points = [fit(Coord(lat, lon)) for lon, lat in ring]
            out.append(f'<path class="land" d="{path_data(points, "Z")}"/>')
    # The widest go first, so they don't hide the narrow ones.
    for (color, _), width, line in sorted(lines, key=lambda x: (-x[1], x[0], x[2])):
        out.append(
            f'<path class="track" stroke="{COLORS[color]}" '
            f'stroke-width="{width:.2f}" d="{path_data(line)}"/>'
        )
    labels = stations(run, ends, names, at)
    shown = placed(labels, [(w, line) for _, w, line in lines])
    for label, _ in shown:
        x, y = label.at
        out.append(f'<circle class="stop" cx="{coord(x)}" cy="{coord(y)}" r="3.5"/>')
    for label, (x, y) in shown:
        out.append(
            f'<text class="name" x="{coord(x)}" y="{coord(y + FONT)}">'
            f"{escape(label.name)}</text>"
        )
        left = x + text_width(label.name, FONT) + 4
        for i, route in enumerate(label.routes):
            out.append(
                BULLETS[route].shapes(left + i * (BULLET + 2), y + 1, BULLET, classes)
            )
    out += legend(subtitle)
    out.append("</svg>")
    return "\n".join(out) + "\n"


def legend(subtitle: str) -> list[str]:
    out = [
        f'<text class="title" x="{PAD}" y="38">Riders on Each Track in a Year</text>',
        f'<text class="sub" x="{PAD}" y="58">{escape(subtitle)}</text>',
    ]
    for i, millions in enumerate((5, 25, 50, 100)):
        x = PAD + i * 90
        out += [
            f'<line class="key" x1="{x}" x2="{x + 60}" y1="84" y2="84" '
            f'stroke-width="{millions * PER_MILLION:.2f}"/>',
            f'<text class="sub" x="{x}" y="110">{millions} million</text>',
        ]
    return out

"""Walks between a station's platforms along OSM's indoor ways
(© OpenStreetMap contributors, under the ODbL: https://www.openstreetmap.org/copyright),
These walks are written to `raptor/osm_walks.csv`.
`raptor` uses them for transfers at stations that no LiDAR map covers,
wherever OSM connects two platforms, in place of its own guesses.

OSM maps the insides of many stations:
footways and corridors on each level,
`highway=steps` between levels (`level=-2;-1`),
escalators as steps tagged `conveying`,
and elevators.
Elevators are left out, since riders who can take stairs do.
Riders walk across platforms and indoor areas (`indoor=area` or `corridor`)
in straight lines between the nodes of their outlines
and the ends of ways that OSM draws in or next to them.

A walk is the quickest path from any node on one platform
(on its level, and on or inside it)
to any node on or inside another platform.
Paths are compared by their time at `raptor`'s default speeds,
the same as LiDAR walks (`lidar.Walk`).
The search starts from each 20 m stretch of the first platform in turn,
to find every way off it.
Each way records the last node on the platform and how far along the platform it is,
which `raptor` uses to spread riders along the train.
A way that is never the quickest from any spot is left out (`lidar.useful`).

A walk stays inside the fare gates:
it never goes through a turnstile, gate, or entrance node.

A flight of stairs climbs as many levels as its `level` spans,
each `lidar.DEFAULT_RISE` high, at the 30 degrees stairs are built at,
however long OSM draws it.
If OSM draws it longer than the climb needs, the extra length is walked level,
because OSM includes a flight's landings and the floor leading to it in the flight.
If OSM draws it shorter, the flight still climbs the full height.
Which end is the top comes from the first of these:

1. Its `incline` tag.
2. The levels of the ways at each end.
3. The areas each end is in or next to,
   when they are on one of the flight's levels and not the other.
   For example, a flight drawn from a mezzanine floor to the platform below
   has its top end only in the mezzanine,
   and its bottom end in both the mezzanine and the platform.

Each end of a flight connects only to things on its own level,
so a flight drawn entirely inside a platform still climbs from it.

An escalator runs in the direction its `conveying` tag gives.
If the tag is just `yes`, a lone escalator between two levels runs up.
Where two or more are close together, one runs each way,
so they can be used in either direction.

Two indoor floors a level apart that share a side and don't overlap
are connected along that side,
because this is how OSM draws a passage sloping down from one level to the next,
such as the one from 42 St-Port Authority to Times Sq.
Crossing the side climbs one level straight up,
and the horizontal distance is walked across the floors.

A way with no `level` doesn't connect to anything that has one.
A way with only a `layer` tag is often on the street,
like the sidewalks above the platforms at Jay St-MetroTech.
"""

import csv
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from itertools import pairwise
from math import cos, hypot, radians
from pathlib import Path
from typing import Annotated

import numpy as np
import osmium
from osmium.osm import Node, Way
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from shapely import STRtree, contains_xy
from shapely.geometry import Point, Polygon
from typer import Option, Typer

from mta_od_data.lidar import (
    DEFAULT_RISE,
    DEFAULT_RUN,
    PlatformAxis,
    Walk,
    WayOff,
    useful,
)
from mta_od_data.platforms import DEFAULT_AREAS_OUT, fetch_extract

app = Typer()

DEFAULT_OUT = Path(__file__).parents[2] / "raptor" / "osm_walks.csv"

# OSM ways within this distance of a platform are read, in metres.
NEAR_M = 400
# Platforms farther apart than this aren't part of the same station, in metres.
PAIR_M = 400
# The longest walk kept, by its level distance in metres.
MAX_WALK_M = 600
# Each stretch of a platform of this length, in metres, is searched from separately,
# to find every way off the platform and not only the quickest overall.
STRETCH_M = 20
# Two escalators between the same levels within this distance, in metres, are a pair.
ESCALATOR_PAIR_M = 30
# `barrier` values at which a walk would leave the fare-controlled area,
# so it never passes them.
BARRIERS = {"turnstile", "full-height_turnstile", "gate", "swing_gate", "lift_gate"}
WALKED = {"footway", "corridor", "pedestrian", "path", "steps", "platform"}
# A flight's end or a footway joins an area on its level
# within this distance, in metres.
SNAP_M = 3.0
# The `indoor` values for areas walked across, like a mezzanine floor or a passage.
AREAS = {"area", "corridor"}
K_LON = 111_320 * cos(radians(40.7))
K_LAT = 111_320


def xy(lon: float, lat: float) -> tuple[float, float]:
    return lon * K_LON, lat * K_LAT


def levels(tag: str | None) -> list[float]:
    out = []
    for part in (tag or "").split(";"):
        try:
            out.append(float(part))
        except ValueError:
            continue
    return out


class Platforms(osmium.SimpleHandler):
    def __init__(self, wanted: set[int]) -> None:
        super().__init__()
        self.wanted = wanted
        self.outlines: dict[str, Polygon] = {}
        self.levels: dict[str, list[float]] = {}

    def way(self, w: Way) -> None:
        if w.id not in self.wanted or not w.is_closed():
            return
        try:
            ring = [xy(n.lon, n.lat) for n in w.nodes]
        except osmium.InvalidLocationError:
            return
        if len(ring) > 3:
            self.outlines[f"w{w.id}"] = Polygon(ring).buffer(0)
            self.levels[f"w{w.id}"] = levels(w.tags.get("level"))


@dataclass
class Ways(osmium.SimpleHandler):
    near: STRtree
    ways: list[tuple[int, dict[str, str], list[int]]] = field(default_factory=list)
    at: dict[int, tuple[float, float]] = field(default_factory=dict)
    blocked: set[int] = field(default_factory=set)

    def __post_init__(self) -> None:
        super().__init__()

    def node(self, n: Node) -> None:
        t = n.tags
        if (
            t.get("barrier") in BARRIERS
            or "entrance" in t
            or t.get("railway") == "subway_entrance"
            or t.get("highway") == "elevator"
        ):
            self.blocked.add(n.id)

    def way(self, w: Way) -> None:
        t = dict(w.tags)
        hw = t.get("highway")
        if (hw not in WALKED and not is_area(t)) or t.get("access") in (
            "no",
            "private",
        ):
            return
        try:
            pts = [(n.ref, xy(n.lon, n.lat)) for n in w.nodes]
        except osmium.InvalidLocationError:
            return
        mid = pts[len(pts) // 2][1]
        if not len(self.near.query(Polygon.from_bounds(*mid, *mid).buffer(NEAR_M))):
            return
        for ref, p in pts:
            self.at[ref] = p
        self.ways.append((w.id, dict(t), [ref for ref, _ in pts]))


@dataclass(frozen=True, slots=True)
class Edge:
    a: int
    b: int
    metres: float
    # The number of levels climbed going from `a` to `b`, or `None` for level walking.
    # It's `nan` when it's unknown which end is up.
    climb: float | None = None
    escalator: bool = False
    # Whether the climb is the slope between floors, not a flight of stairs.
    # Its horizontal distance is walked separately, across the floors.
    slope: bool = False
    # Whether it can also be walked from `b` to `a`.
    both: bool = True


def is_area(t: dict[str, str]) -> bool:
    """Whether this is an area that riders walk across in straight lines:
    a platform or an indoor floor."""
    return (
        t.get("railway") == "platform"
        or t.get("public_transport") == "platform"
        or t.get("indoor") in AREAS
        or t.get("area") == "yes"
        and t.get("highway") in WALKED
    )


def edges(ways: Ways) -> tuple[list[Edge], dict[int, float]]:
    """The edges of every way, plus edges across each area,
    and the level of each node that has one.

    Each area connects every pair of nodes on its outline or attached to it.
    A flight's end or a footway on the area's level attaches within `SNAP_M`,
    because OSM often draws them inside a platform without sharing a node.

    An area's outline nodes are copies placed on its level.
    A copy is joined to the original node
    only if a way on that level runs through it,
    because a platform and the mezzanine above it may share a node.

    Two indoor floors a level apart that share a side and don't overlap
    are joined at that side's nodes, with a climb of one level (`level_changes`).
    """
    areas = [
        (t, nodes[:-1], Polygon([ways.at[n] for n in nodes]).buffer(0))
        for _, t, nodes in ways.ways
        if is_area(t) and nodes[0] == nodes[-1] and len(nodes) > 3
    ]
    tree = STRtree([poly for _, _, poly in areas])

    def within(n: int, level: float) -> list[int]:
        """The areas on `level` that node `n` is in or next to."""
        pt = Point(ways.at[n])
        return [
            i
            for i in tree.query(pt.buffer(SNAP_M))
            if levels(areas[i][0].get("level")) == [level]
            and areas[i][2].distance(pt) <= SNAP_M
        ]

    node_levels: dict[int, set[float]] = defaultdict(set)
    for _, t, nodes in ways.ways:
        lv = levels(t.get("level"))
        if t.get("highway") != "steps" and not is_area(t) and len(lv) == 1:
            for n in nodes:
                node_levels[n].add(lv[0])
    attached: dict[int, set[int]] = defaultdict(set)
    level_of = {n: next(iter(lv)) for n, lv in node_levels.items() if len(lv) == 1}
    copies: dict[tuple[int, float], int] = {}
    out = []

    def copy(n: int, level: float) -> int:
        if (n, level) not in copies:
            c = copies[(n, level)] = -(10**13) - len(copies)
            ways.at[c] = ways.at[n]
            level_of[c] = level
            if level in node_levels[n]:
                out.append(Edge(c, n, 0.0))
        return copies[(n, level)]

    escalators = [
        (t, nodes)
        for _, t, nodes in ways.ways
        if t.get("highway") == "steps" and t.get("conveying") not in (None, "no")
    ]
    for wid, t, nodes in ways.ways:
        if is_area(t) and nodes[0] == nodes[-1]:
            continue
        pts = [ways.at[n] for n in nodes]
        lengths = [hypot(p[0] - q[0], p[1] - q[1]) for p, q in pairwise(pts)]
        lv = levels(t.get("level"))
        # A footway between levels is a ramp,
        # or a flight drawn as a footway, so it's climbed like steps.
        if t.get("highway") != "steps" and len(lv) < 2:
            out.extend(
                Edge(a, b, m)
                for (a, b), m in zip(pairwise(nodes), lengths, strict=True)
            )
            if len(lv) == 1:
                for n in nodes:
                    for i in within(n, lv[0]):
                        attached[i].add(n)
            continue
        if len(lv) < 2:
            # Steps with one level or none are walked like a footway.
            out.extend(
                Edge(a, b, m)
                for (a, b), m in zip(pairwise(nodes), lengths, strict=True)
            )
            continue
        low, high = min(lv), max(lv)
        # 1 if it goes up from its first node to its last, -1 if down, 0 if unknown.
        sign = {"up": 1.0, "down": -1.0}.get(t.get("incline", ""), 0.0)
        if not sign:
            first, last = node_levels[nodes[0]], node_levels[nodes[-1]]
            if low in first or high in last:
                sign = 1.0
            elif high in first or low in last:
                sign = -1.0
        if not sign:
            sign = way_of_areas(within, nodes[0], nodes[-1], low, high)
        # Make separate nodes for its bottom and top,
        # because OSM often draws both of its end nodes
        # inside both the platform below and the floor above.
        # Each new node joins only the ways and areas on its own level at its end.
        ends = (nodes[0], nodes[-1]) if sign >= 0 else (nodes[-1], nodes[0])
        bottom, top = -2 * wid, -2 * wid - 1
        ways.at[bottom], ways.at[top] = ways.at[ends[0]], ways.at[ends[1]]
        level_of[bottom], level_of[top] = low, high
        for virtual, end, level in ((bottom, ends[0], low), (top, ends[1], high)):
            if level in node_levels[end] or (sign and not node_levels[end]):
                out.append(Edge(virtual, end, 0.0))
            for i in within(end, level):
                attached[i].add(virtual)
        total = sum(lengths) or 1.0
        span = high - low
        conveying = t.get("conveying")
        escalator = conveying not in (None, "no")
        if escalator and sign and conveying in ("forward", "backward"):
            up = (conveying == "forward") == (sign > 0)
            a, b = (bottom, top) if up else (top, bottom)
            out.append(Edge(a, b, total, span if up else -span, True, both=False))
            continue
        if escalator:
            mid = pts[len(pts) // 2]
            paired = sum(
                hypot(
                    ways.at[n2[len(n2) // 2]][0] - mid[0],
                    ways.at[n2[len(n2) // 2]][1] - mid[1],
                )
                < ESCALATOR_PAIR_M
                for t2, n2 in escalators
                if t2.get("level") == t.get("level")
            )
            if paired < 2:
                # A lone escalator is taken to run up.
                out.append(Edge(bottom, top, total, span, True, both=False))
                continue
        out.append(Edge(bottom, top, total, span, escalator))
    for i, (t, ring, _) in enumerate(areas):
        lv = levels(t.get("level"))
        ring = [copy(n, lv[0]) for n in ring] if len(lv) == 1 else ring
        across = list(dict.fromkeys([*ring, *attached[i]]))
        out.extend(
            Edge(
                a,
                b,
                hypot(ways.at[a][0] - ways.at[b][0], ways.at[a][1] - ways.at[b][1]),
            )
            for k, a in enumerate(across)
            for b in across[k + 1 :]
        )
    for n, low, high in level_changes(areas):
        out.append(Edge(copy(n, low), copy(n, high), 0.0, 1.0, slope=True))
    return out, level_of


def level_changes(
    areas: list[tuple[dict[str, str], list[int], Polygon]],
) -> list[tuple[int, float, float]]:
    """The nodes on each side shared by two indoor floors a level apart
    that don't overlap, each with the lower floor's level and the upper floor's.
    This is how OSM draws a passage sloping down from one level to the next."""
    sides: dict[frozenset[int], list[int]] = defaultdict(list)
    level: dict[int, float] = {}
    for i, (t, ring, _) in enumerate(areas):
        lv = levels(t.get("level"))
        if t.get("indoor") not in AREAS or len(lv) != 1:
            continue
        if t.get("railway") == "platform" or t.get("public_transport") == "platform":
            continue
        level[i] = lv[0]
        for a, b in pairwise([*ring, ring[0]]):
            sides[frozenset((a, b))].append(i)
    out = []
    for side, on in sides.items():
        for k, i in enumerate(on):
            for j in on[k + 1 :]:
                low, high = sorted((level[i], level[j]))
                overlap = areas[i][2].intersection(areas[j][2]).area
                if high - low == 1 and overlap <= 1.0:
                    out.extend((n, low, high) for n in side)
    return out


def way_of_areas(
    within: Callable[[int, float], list[int]],
    first: int,
    last: int,
    low: float,
    high: float,
) -> float:
    """Which way a flight climbs from its `first` node to its `last`:
    `1.0` for up, `-1.0` for down,
    and `0.0` if the areas don't say or disagree.

    It looks for an end that is in or next to an area on one of the flight's levels
    and not on the other.
    OSM draws a flight from a mezzanine down to the floor below
    with its top end in the mezzanine only and its bottom end in both."""
    on = [(bool(within(n, low)), bool(within(n, high))) for n in (first, last)]
    up = on[0] == (True, False) or on[1] == (False, True)
    down = on[0] == (False, True) or on[1] == (True, False)
    return 0.0 if up == down else 1.0 if up else -1.0


def walk_of(e: Edge, forward: bool) -> Walk:
    if e.climb is None:
        return Walk(e.metres)
    rise_levels = abs(e.climb) if e.climb == e.climb else 1.0
    if e.slope:
        slope, level = rise_levels * DEFAULT_RISE, 0.0
    else:
        slope = rise_levels * hypot(DEFAULT_RISE, DEFAULT_RUN)
        level = max(0.0, e.metres - rise_levels * DEFAULT_RUN)
    kind = "escalator" if e.escalator else "stairs"
    if e.climb != e.climb:
        # Which end is up is unknown, so count half the climb up and half down.
        w = Walk(level)
        half = slope / 2
        return w.climb(kind, 1, _f(half)).climb(kind, -1, _f(half))
    up = (e.climb > 0) == forward
    return Walk(level).climb(kind, 1 if up else -1, _f(slope))


def _f(slope: float):
    from mta_od_data.lidar import Flight

    return Flight(slope, 0.0)


def add(a: Walk, b: Walk) -> Walk:
    return Walk(
        a.metres + b.metres,
        a.stairs_up + b.stairs_up,
        a.stairs_down + b.stairs_down,
        a.escalator_up + b.escalator_up,
        a.escalator_down + b.escalator_down,
        a.elevators + b.elevators,
    )


def platform_walks(
    outlines: dict[str, Polygon], platform_levels: dict[str, list[float]], ways: Ways
) -> list[tuple[str, str, WayOff]]:
    """Every useful way between each pair of nearby platforms,
    with where each one leaves the first platform.
    They are found by searching from each stretch of the first platform in turn."""
    all_edges, level_of = edges(ways)
    es = [e for e in all_edges if e.a not in ways.blocked and e.b not in ways.blocked]
    ids = {n: i for i, n in enumerate(sorted({n for e in es for n in (e.a, e.b)}))}
    arcs: list[tuple[int, int, Walk]] = []
    for e in es:
        arcs.append((ids[e.a], ids[e.b], walk_of(e, True)))
        if e.both:
            arcs.append((ids[e.b], ids[e.a], walk_of(e, False)))
    # Keep the quickest arc between any two nodes.
    best: dict[tuple[int, int], Walk] = {}
    for a, b, w in arcs:
        if (a, b) not in best or w.secs() < best[(a, b)].secs():
            best[(a, b)] = w
    n = len(ids)
    rows = np.array([a for a, _ in best], int)
    cols = np.array([b for _, b in best], int)
    graph = csr_matrix(
        (np.array([max(w.secs(), 1e-3) for w in best.values()]), (rows, cols)), (n, n)
    )
    coords = np.array([ways.at[node] for node in ids])
    order = list(ids)
    seeds = {}
    for way, poly in outlines.items():
        inside = contains_xy(poly.buffer(1.0), coords[:, 0], coords[:, 1])
        if (lv := platform_levels.get(way)) and len(lv) == 1:
            # Keep only nodes on the platform's level,
            # or untagged nodes if none are on its level,
            # so a platform doesn't get the nodes of one stacked above it.
            on_level = np.array([level_of.get(n) == lv[0] for n in order])
            untagged = np.array([n not in level_of for n in order])
            inside &= on_level if (inside & on_level).any() else untagged
        if inside.any():
            seeds[way] = np.nonzero(inside)[0]
    names = list(seeds)
    centre = {w: outlines[w].centroid for w in names}
    tree = STRtree([centre[w] for w in names])
    out = []
    for a in names:
        near = [names[i] for i in tree.query(centre[a].buffer(PAIR_M)) if names[i] != a]
        if not near:
            continue
        axis = PlatformAxis.of(outlines[a])
        on_a = np.zeros(n, bool)
        on_a[seeds[a]] = True
        along = axis.along(coords[seeds[a]])
        paths: dict[str, dict[int, WayOff]] = defaultdict(dict)
        for stretch in np.unique((along // STRETCH_M).astype(int)):
            starts = seeds[a][(along // STRETCH_M).astype(int) == stretch]
            dist, pred, _ = dijkstra(
                graph, indices=starts, min_only=True, return_predecessors=True
            )
            for b in near:
                targets = seeds[b]
                t = targets[np.argmin(dist[targets])]
                if not np.isfinite(dist[t]):
                    continue
                # Follow the path back to where it leaves the platform.
                walk = Walk(0.0)
                node = t
                while not on_a[node] and pred[node] >= 0:
                    walk = add(walk, best[(int(pred[node]), int(node))])
                    node = pred[node]
                if walk.metres > MAX_WALK_M:
                    continue
                if node not in paths[b] or walk.secs() < paths[b][node].walk.secs():
                    paths[b][node] = WayOff(
                        walk, float(axis.along(coords[node])), axis.length
                    )
        for b, by_exit in paths.items():
            out.extend((a, b, p) for p in useful(list(by_exit.values())))
    return out


@app.command()
def osm_walks(
    out: Annotated[
        Path, Option(help="Where to write the walks between platforms, for `raptor`")
    ] = DEFAULT_OUT,
) -> None:
    """Find walks between each station's platforms along OSM's indoor ways."""
    extract = fetch_extract()
    with open(DEFAULT_AREAS_OUT) as f:
        wanted = {int(r["platform"][1:]) for r in csv.DictReader(f)}
    plats = Platforms(wanted)
    plats.apply_file(str(extract), locations=True)
    ways = Ways(STRtree(list(plats.outlines.values())))
    ways.apply_file(str(extract), locations=True)
    print(
        f"{len(plats.outlines)} platforms, {len(ways.ways)} ways near them, "
        f"{len(ways.blocked)} barrier nodes"
    )
    walks = platform_walks(plats.outlines, plats.levels, ways)
    print(f"{len(walks)} walks between {len({a for a, _, _ in walks})} platforms")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "from_platform",
                "to_platform",
                "metres",
                "stairs_up_m",
                "stairs_down_m",
                "escalator_up_m",
                "escalator_down_m",
                "along_m",
                "platform_m",
            ]
        )
        w.writerows(
            (a, b, *path.row())
            for a, b, path in sorted(walks, key=lambda t: (*t[:2], t[2].along or 0))
        )

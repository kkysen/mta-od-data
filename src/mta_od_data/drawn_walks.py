"""Walks between a station's platforms, read by hand off Candy Chan's station drawings
(Project Subway NYC, https://www.projectsubwaynyc.com/),
for `raptor`'s transfers where no LiDAR map covers a station (`raptor/drawn_walks.csv`),
over OSM's walks and `raptor`'s guesses.

The drawings aren't checked in, only what was read off them,
a table a station in `station_drawings/`:
- its platforms, by OSM way, and where along each its stairs land,
  as a share of its length from one end, as the drawings give no lengths;
- the other ends of its stairs, on its mezzanines and passages,
  by a spot on the drawing's page or a place on the ground,
  and how high each is in feet;
- its floors, each walked across in straight lines between the points on it;
- and its stairs and escalators.

A table with spots on its page says where some platforms' ends are on it,
which a turn, a scale, and a move fit to OSM's, as a view from straight above.

Stairs and escalators climb their rise at 30 degrees, as `osm_walks`' do,
and what their ends are farther apart than that is walked on the level,
unless their row says how far, as where a drawing's platform is out of place.
A walk is the quickest from each spot stairs land on one platform to any on another,
timed at `raptor`'s default speeds to pick it (`lidar.Walk`),
with where along the platform it leaves, for `raptor` to spread riders along the train;
one never the quickest from any spot is left out (`lidar.useful`).
"""

import csv
import heapq
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Annotated, Literal, NotRequired, TypedDict

import json5
import numpy as np
from typer import Option, Typer

from mta_od_data.lidar import (
    DEFAULT_RISE,
    DEFAULT_RUN,
    Flight,
    PlatformAxis,
    Walk,
    WayOff,
    useful,
)
from mta_od_data.osm_walks import Platforms, add, xy
from mta_od_data.platforms import subway_map

app = Typer()

TABLES = Path(__file__).parent / "station_drawings"
DEFAULT_OUT = Path(__file__).parents[2] / "raptor" / "drawn_walks.csv"
M_PER_FT = 0.3048
# How far a unit's rise takes stairs on the level.
RUN_PER_RISE = DEFAULT_RUN / DEFAULT_RISE

type Compass = Literal["north", "south", "east", "west"]
# Which way each end is: along `(east, north)`.
TOWARD: dict[Compass, tuple[float, float]] = {
    "north": (0, 1),
    "south": (0, -1),
    "east": (1, 0),
    "west": (-1, 0),
}


class Platform(TypedDict):
    """A platform, how high it is, and where stairs land on it by name,
    as shares of its length from its `start` end."""

    way: str
    start: Compass
    ft: float
    stairs: dict[str, float]
    # Its ends on the drawing's page, `start` first, to fit the page by.
    page: NotRequired[list[tuple[float, float]]]


class Point(TypedDict):
    """The other end of stairs, by its spot on the page or its place on the ground."""

    ft: float
    page: NotRequired[tuple[float, float]]
    lat_lon: NotRequired[tuple[float, float]]


class Climb(TypedDict):
    """Stairs, or escalators running each way, between two points."""

    between: tuple[str, str]
    by: Literal["stairs", "escalators"]
    # How far they take riders on the level, past their run, if not by their ends.
    level_m: NotRequired[float]


class Drawing(TypedDict):
    station: str
    source: str
    platforms: dict[str, Platform]
    points: dict[str, Point]
    floors: dict[str, list[str]]
    climbs: list[Climb]


def load(path: Path) -> Drawing:
    with path.open() as f:
        return json5.load(f)


@dataclass(frozen=True, slots=True)
class Placed:
    """A drawing's points on the ground, in metres, and their heights, in feet."""

    at: dict[str, np.ndarray]
    ft: dict[str, float]
    # Each stairs' platform, how far along it they land, and its length, in metres.
    on: dict[str, tuple[str, float, float]]


def fit_page(page: np.ndarray, ground: np.ndarray) -> np.ndarray:
    """The turn, scale, and move, as `(c, s, east, north)`,
    that best takes `page` spots, `y` down, to `ground`."""
    x, y = page.T
    one, zero = np.ones(len(x)), np.zeros(len(x))
    a = np.concatenate(
        [np.stack([x, y, one, zero], 1), np.stack([-y, x, zero, one], 1)]
    )
    return np.linalg.lstsq(a, np.concatenate(ground.T), rcond=None)[0]


def to_ground(fit: np.ndarray, spot: tuple[float, float]) -> np.ndarray:
    c, s, e, n = fit
    x, y = spot
    return np.array([c * x + s * y + e, s * x - c * y + n])


def place(drawing: Drawing, platforms: Platforms) -> Placed:
    at: dict[str, np.ndarray] = {}
    ft: dict[str, float] = {}
    on: dict[str, tuple[str, float, float]] = {}
    page: list[tuple[float, float]] = []
    ground: list[np.ndarray] = []
    for p in drawing["platforms"].values():
        outline = platforms.outlines[p["way"]]
        axis = PlatformAxis.of(outline)
        # Down its middle, not the side its axis is measured from.
        middle = np.array(outline.centroid.coords[0])
        first = middle - axis.unit * float(axis.along(middle))
        # Whether its axis runs from its `start`.
        forward = float(axis.unit @ np.array(TOWARD[p["start"]])) < 0
        for name, share in p["stairs"].items():
            along = axis.length * (share if forward else 1 - share)
            at[name] = first + axis.unit * along
            ft[name] = p["ft"]
            on[name] = (p["way"], along, axis.length)
        if "page" in p:
            ends = [first, first + axis.unit * axis.length]
            page += p["page"]
            ground += ends if forward else ends[::-1]
    fit = fit_page(np.array(page), np.array(ground)) if page else None
    if fit is not None:
        off = [
            np.linalg.norm(to_ground(fit, q) - g)
            for q, g in zip(page, ground, strict=True)
        ]
        print(
            f"{drawing['station']}: page fit within {max(off):.1f} m, "
            f"{np.hypot(fit[0], fit[1]):.3f} m a px"
        )
    for name, point in drawing["points"].items():
        ft[name] = point["ft"]
        if "lat_lon" in point:
            lat, lon = point["lat_lon"]
            at[name] = np.array(xy(lon, lat))
        else:
            assert fit is not None, f"{name} is on a page with no platform's ends"
            at[name] = to_ground(fit, point["page"])
    return Placed(at, ft, on)


def climb(c: Climb, placed: Placed) -> tuple[Walk, Walk]:
    """The walks from the first end of `c` to the second, and back."""
    a, b = c["between"]
    rise = (placed.ft[b] - placed.ft[a]) * M_PER_FT
    run = abs(rise) * RUN_PER_RISE
    apart = float(np.linalg.norm(placed.at[a] - placed.at[b]))
    level = c.get("level_m", max(0.0, apart - run))
    kind = "escalator" if c["by"] == "escalators" else "stairs"
    way = 1 if rise > 0 else -1
    flight = Flight(run, abs(rise))
    return (
        Walk(level).climb(kind, way, flight),
        Walk(level).climb(kind, -way, flight),
    )


def drawn_walks(
    drawing: Drawing, platforms: Platforms
) -> list[tuple[str, str, WayOff]]:
    """Every way between each two of the drawing's platforms."""
    placed = place(drawing, platforms)
    ways: dict[str, list[tuple[str, Walk]]] = {n: [] for n in placed.at}
    for floor in drawing["floors"].values():
        for a, b in combinations(floor, 2):
            walk = Walk(float(np.linalg.norm(placed.at[a] - placed.at[b])))
            ways[a].append((b, walk))
            ways[b].append((a, walk))
    for c in drawing["climbs"]:
        a, b = c["between"]
        there, back = climb(c, placed)
        ways[a].append((b, there))
        ways[b].append((a, back))
    paths: dict[tuple[str, str], list[WayOff]] = {}
    for start, (way, along, length) in placed.on.items():
        for other, walk in quickest(ways, placed, start).items():
            paths.setdefault((way, other), []).append(WayOff(walk, along, length))
    return [(a, b, w) for (a, b), ws in paths.items() for w in useful(ws)]


def quickest(
    ways: dict[str, list[tuple[str, Walk]]], placed: Placed, start: str
) -> dict[str, Walk]:
    """The quickest walk from `start` to each other platform, by its way,
    never by way of another platform."""
    home = placed.on[start][0]
    found: dict[str, Walk] = {}
    done: set[str] = set()
    queue: list[tuple[float, str, Walk]] = [(0.0, start, Walk(0.0))]
    while queue:
        _, here, walk = heapq.heappop(queue)
        if here in done:
            continue
        done.add(here)
        if here in placed.on and here != start:
            way = placed.on[here][0]
            if way != home:
                found.setdefault(way, walk)
            continue
        for there, step in ways[here]:
            if there not in done:
                total = add(walk, step)
                heapq.heappush(queue, (total.secs(), there, total))
    return found


@app.command("drawn-walks")
def write_drawn_walks(
    out: Annotated[
        Path, Option(help="Walks between platforms, for `raptor`")
    ] = DEFAULT_OUT,
) -> None:
    """Measure walks between platforms off tables read from Candy Chan's drawings."""
    drawings = [load(path) for path in sorted(TABLES.glob("*.json5"))]
    platforms = Platforms(
        {int(p["way"][1:]) for d in drawings for p in d["platforms"].values()}
    )
    platforms.apply_file(str(subway_map()), locations=True)
    with out.open("w", newline="") as f:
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
                "station",
            ]
        )
        for d in drawings:
            walks = drawn_walks(d, platforms)
            print(f"{d['station']}: {len(walks)} walks")
            w.writerows(
                (a, b, *path.row(), d["station"])
                for a, b, path in sorted(walks, key=lambda t: (*t[:2], t[2].along or 0))
            )

"""Walks between a station's platforms,
read by hand from Candy Chan's station drawings
(Project Subway NYC, https://www.projectsubwaynyc.com/),
or, for Nostrand Av (A/C), from the plan
in the MTA's platform screen door study (`platform_plans`).

These walks are written to `raptor/drawn_walks.csv`.
`raptor` uses them for transfers at stations that no LiDAR map covers,
in place of OSM's walks and its own guesses.

The drawings aren't checked in, only what was read from them,
in one table per station in `station_drawings/`.
Each table lists:

- The station's platforms, by OSM way,
  and where its stairs land along each one,
  as a share of the platform's length from one end, since the drawings give no lengths.
- The other ends of its stairs, on its mezzanines and passages,
  each given by a spot on the drawing's page or a location on the ground,
  and its height in feet.
- Its floors, which riders walk across in straight lines between the points on them.
- Its stairs, escalators, and elevators.
  Escalators run both ways, unless their row says `one_way`,
  which is from the first end to the second.
  Elevators are only listed where there are no stairs,
  and each ride takes `lidar.ELEVATOR_SECS`, with the wait.

A table that uses spots on the page
also says where some platforms' ends are on the page.
The page is then fitted to OSM's platforms by rotating, scaling, and shifting it,
treating the drawing as a view from straight above.

Stairs and escalators climb at 30 degrees, as in `osm_walks`.
If their ends are farther apart than the climb covers,
the extra distance is walked on the level,
unless their row gives the level distance,
as where the drawing puts a platform in the wrong place.

A walk is the quickest way from each spot where stairs land on one platform
to any such spot on another,
timed at `raptor`'s default speeds to pick it (`lidar.Walk`).
It records where along the platform it leaves,
which `raptor` uses to spread riders along the train.
A walk can cross a third platform, or go along it from one of its stairs to another.
A walk that is never the quickest from any spot is left out (`lidar.useful`).
"""

import csv
import heapq
import itertools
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
# The horizontal distance stairs cover per unit of rise.
RUN_PER_RISE = DEFAULT_RUN / DEFAULT_RISE

type Compass = Literal["north", "south", "east", "west"]
# The direction each compass end points, as `(east, north)`.
TOWARD: dict[Compass, tuple[float, float]] = {
    "north": (0, 1),
    "south": (0, -1),
    "east": (1, 0),
    "west": (-1, 0),
}


class Platform(TypedDict):
    """A platform: its height, and where its named stairs land on it,
    as shares of its length from its `start` end."""

    way: str
    start: Compass
    ft: float
    stairs: dict[str, float]
    # Its two ends on the drawing's page, `start` first, used to fit the page to OSM.
    page: NotRequired[list[tuple[float, float]]]


class Point(TypedDict):
    """The other end of stairs,
    given by a spot on the page or a location on the ground."""

    ft: float
    page: NotRequired[tuple[float, float]]
    lat_lon: NotRequired[tuple[float, float]]


class Climb(TypedDict):
    """Stairs, escalators, or an elevator between two points,
    running each way unless `one_way`."""

    between: tuple[str, str]
    by: Literal["stairs", "escalators", "elevator"]
    # Whether it only runs from the first point to the second, as a lone escalator does.
    one_way: NotRequired[bool]
    # The level distance walked beyond the stairs' horizontal run,
    # given when it shouldn't be worked out from the positions of the ends.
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
    # For each stairs end on a platform: the platform, how far along it they land,
    # and the platform's length, in metres.
    on: dict[str, tuple[str, float, float]]


def fit_page(page: np.ndarray, ground: np.ndarray) -> np.ndarray:
    """The rotation, scale, and shift, as `(c, s, east, north)`,
    that best maps `page` spots (with `y` pointing down) onto `ground`."""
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
        # Place points along the platform's middle,
        # not along the side its axis is measured from.
        middle = np.array(outline.centroid.coords[0])
        first = middle - axis.unit * float(axis.along(middle))
        # Whether its axis runs away from its `start` end.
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
    """The walk from the first end of `c` to the second, and the walk back."""
    a, b = c["between"]
    if c["by"] == "elevator":
        # Its two doors are taken to be right over each other,
        # so any distance between the points is walked on the level.
        apart = float(np.linalg.norm(placed.at[a] - placed.at[b]))
        ride = Walk(c.get("level_m", apart), elevators=1)
        return ride, ride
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
    """Every useful way between each pair of the drawing's platforms."""
    placed = place(drawing, platforms)
    ways: dict[str, list[tuple[str, Walk]]] = {n: [] for n in placed.at}
    for floor in drawing["floors"].values():
        for a, b in combinations(floor, 2):
            walk = Walk(float(np.linalg.norm(placed.at[a] - placed.at[b])))
            ways[a].append((b, walk))
            ways[b].append((a, walk))
    # A platform is a floor too, for walks between two others that cross it.
    for a, b in combinations(placed.on, 2):
        (way, along, _), (other, along_other, _) = placed.on[a], placed.on[b]
        if way == other:
            walk = Walk(abs(along - along_other))
            ways[a].append((b, walk))
            ways[b].append((a, walk))
    for c in drawing["climbs"]:
        a, b = c["between"]
        there, back = climb(c, placed)
        ways[a].append((b, there))
        if not c.get("one_way", False):
            ways[b].append((a, back))
    paths: dict[tuple[str, str], list[WayOff]] = {}
    for start, (way, along, length) in placed.on.items():
        for other, walk in quickest(ways, placed, start).items():
            paths.setdefault((way, other), []).append(WayOff(walk, along, length))
    return [(a, b, w) for (a, b), ws in paths.items() for w in useful(ws)]


def quickest(
    ways: dict[str, list[tuple[str, Walk]]], placed: Placed, start: str
) -> dict[str, Walk]:
    """The quickest walk from `start` to each other platform, keyed by its OSM way,
    which may cross another platform on the way, but never goes back to its own:
    `raptor` adds the walk along that one."""
    home = placed.on[start][0]
    found: dict[str, Walk] = {}
    done: set[str] = set()
    # The count orders walks that take the same time, as `Walk`s have no order.
    count = itertools.count()
    queue: list[tuple[float, int, str, Walk]] = [(0.0, next(count), start, Walk(0.0))]
    while queue:
        _, _, here, walk = heapq.heappop(queue)
        if here in done:
            continue
        done.add(here)
        if here in placed.on and here != start:
            found.setdefault(placed.on[here][0], walk)
        for there, step in ways[here]:
            at_home = there in placed.on and placed.on[there][0] == home
            if there not in done and not at_home:
                total = add(walk, step)
                heapq.heappush(queue, (total.secs(), next(count), there, total))
    return found


@app.command("drawn-walks")
def write_drawn_walks(
    out: Annotated[
        Path, Option(help="Where to write the walks between platforms, for `raptor`")
    ] = DEFAULT_OUT,
) -> None:
    """Measure walks between platforms,
    using the tables read from Candy Chan's drawings."""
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
                "elevators",
                "station",
            ]
        )
        for d in drawings:
            walks = drawn_walks(d, platforms)
            print(f"{d['station']}: {len(walks)} walks")
            w.writerows(
                (a, b, *path.row(), path.walk.elevators, d["station"])
                for a, b, path in sorted(walks, key=lambda t: (*t[:2], t[2].along or 0))
            )

"""Walks between a station's platforms,
measured from Sabrina Mielke's LiDAR station maps
(CC BY-SA 4.0, https://commons.wikimedia.org/wiki/User:Sjmielke).

These walks are written to `raptor/lidar_walks.csv`,
and `raptor` uses them for transfers in place of any other source.

Each map's main view is a parallel projection of the station,
traced from iPhone LiDAR scans.
A point on the ground lands on the page at `A @ (east, north) + b`,
moved up the page according to its depth, by one offset for each platform.
`A` and the offsets are fitted to OSM's outlines of the platforms,
by matching each platform's full-width ends on the map to the ends of its outline.
The forked tips beyond those ends are back of house, so they're left out.
A level ground plane seen from above at an angle can produce any affine map,
so the fit recovers the view itself without distorting it.

The stairs and escalators that touch each platform are found by color:
gray steps and black escalators, both wider than the map's dashed drop lines.
Each one meets the platform at its bottom, which is its end lowest on the page.
Stairs from the N/Q/R/W rise to the upper mezzanine,
and stairs from the 7 rise to the lower one.
Stairs from the 1/2/3 go to either, so they were read one by one
(`lidar_maps/times_sq_123_connectors.csv`).

Each stair and escalator that is drawn whole is measured to scale (`Flights`):
how far it rises, and how far it runs horizontally.

A walk between two platforms is the quickest route
using a connector (stair or escalator) from each platform up to a mezzanine.
It covers the straight line between where the connectors meet the platforms,
plus the distance up and down stairs and escalators along their slopes,
which `raptor` times at its own speeds (`raptor/src/lidar.rs`).
Where corridors are long and bent, as at Court Sq,
the walk follows the map's floors instead (`corridor_walks`).

For each way off the first platform, the quickest walk from each connector is kept,
with where along the platform it leaves.
Walks that are never the quickest from any spot on the platform are dropped (`useful`).
`raptor` uses these positions to spread riders along the train (`raptor/src/cars.rs`).

For some stations, such as 14 St-Union Sq,
Mielke published no map but shared the 3D Blender model she drew it from.
There, walks follow the model's floors (`model_walks`),
read from its extract (`lidar_model`).
The model is to scale in metres,
so it is fitted to OSM's platforms just by rotating and moving it.
A model also gives walks between each street entrance and each platform
(`model_access`, `raptor/lidar_access.csv`),
going through the fare gates and across floors outside them too.
`raptor` uses these for its walks on the streets between stations
(`raptor/src/walks.rs`).
"""

import csv
import json
from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import permutations, product
from pathlib import Path
from typing import Annotated, Any

import numpy as np
import osmium
from osmium.osm import Way
from PIL import Image
from scipy import ndimage
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import KDTree
from shapely import LineString, MultiPoint, Polygon, contains_xy
from shapely.geometry.base import BaseGeometry
from typer import Option, Typer

from mta_od_data import DATA, access
from mta_od_data.platforms import fetch_extract

app = Typer()

# The maps are huge, and we trust them.
Image.MAX_IMAGE_PIXELS = None

MAPS_DIR = DATA / "station-maps-lidar"
TABLES = Path(__file__).parent / "lidar_maps"
DEFAULT_OUT = Path(__file__).parents[2] / "raptor" / "lidar_walks.csv"
DEFAULT_ACCESS_OUT = Path(__file__).parents[2] / "raptor" / "lidar_access.csv"
CACHE = Path(__file__).parents[2] / "target" / "lidar"

# `raptor`'s default speeds (`raptor/assign.json5`), in metres a second,
# used to pick the quickest pair of connectors.
# Stair and escalator speeds are along the slope.
MPH = 0.44704
WALK_M_PER_S = 3.0 * MPH
STAIRS_UP_M_PER_S = 1.1 * MPH
STAIRS_DOWN_M_PER_S = 1.6 * MPH
ESCALATOR_UP_M_PER_S = 1.3 * MPH
ESCALATOR_DOWN_M_PER_S = 1.6 * MPH
# An elevator's wait and ride, as in `raptor/src/pathways.rs`.
ELEVATOR_SECS = 60.0
# The maps are read at a quarter of their size, where a pixel is still under 10 cm.
REDUCE = 4
# How many rows of a full-size map are copied at a time into its memory-mapped copy.
FULL_STRIP_ROWS = 1024
# The farthest apart, measured across the platforms on the reduced map,
# that platforms of one color at one station are drawn.
MAX_ISLAND_SPREAD = 400
# Floor within this distance of two platforms at once, on the reduced map,
# is where they're drawn crossing, so it doesn't count as a way between them.
CONTACT_PX = 6
# The most pixels, on the reduced map, in a stair or escalator's whole drawing.
# Anything bigger is joined to a floor.
FLIGHT_MAX_PX = 20_000
# Anything smaller is a mark on a floor, like a stair's tread.
FLIGHT_MIN_PX = 1_000
# How strongly a stair's brightness must repeat at the spacing of its steps,
# at least, for them to be counted.
STEP_SCORE_MIN = 30
# The measured slopes we accept, in degrees.
# Stairs are about 30 degrees.
# Escalators are also 30, but flatter overall because of their landings.
STAIR_SLOPE = (25, 38)
ESCALATOR_SLOPE = (20, 34)
ESCALATOR_RISE_MIN = 2.0
# The rise in metres assumed for a flight at a station where none is measured,
# which is the median measured here and matches `raptor`'s `LEVEL_RISE_M`,
# and its run at 30 degrees.
DEFAULT_RISE = 3.3
DEFAULT_RUN = DEFAULT_RISE * 3**0.5
# The farthest apart, on the full-size map, that a stair found by color
# and a stair in a table can be and still be the same one.
MATCH_PX = 300
# A way off a platform is dropped if, from every spot on the platform,
# another way is at most this many seconds slower.
USEFUL_SECS = 2.0
# A walk that passes this close to a flight, on the reduced map,
# takes it, or the one beside it,
ALONGSIDE_PX = 12
# if it stays that close for at least this share of the flight's length.
TAKEN_SHARE = 0.25
# Floors inside the fare gates are a gray darker than this,
# and lighter gray is outside them.
PAID_MAX = 200
# The gray of a stair's lighter treads, on a map that draws levels apart.
TREAD_MAX = 215
# The gray of the dashed drop lines, about 186, on maps that draw levels apart.
DASH_GRAY = (175, 200)
# On the reduced map: the largest gap between one dash and the next,
# the fewest dashes in a drop line,
# and the farthest its ends can be from the floors they join.
DASH_GAP_PX = 40
DASHES_MIN = 3
DASH_REACH_PX = 25
# Model floors whose names include these words are outside the fare gates.
OUTSIDE = ("outside", "street")
# For 3D models, in metres: floors are walked on a grid of points this far apart.
# Each point is joined to points within this distance of it
# and within this height above or below it.
GRID_M = 0.5
NEIGHBOUR_M = 0.75
LEVEL_DZ_M = 0.25
# A stair or escalator's bottom and top join the nearest floor point
# that is within this distance of them horizontally,
# and within this height of its lowest or highest point.
FLIGHT_REACH_M = 2.5
FLIGHT_DZ_M = 0.6
# The time to go through a fare gate or turnstile (a tap and a push),
# the same as `raptor` uses.
GATE_S = 3.0
# The collections of a model's meshes that are fare gates and turnstiles.
GATE_COLLECTIONS = ("Ticket gates", "Spin gates")
# The farthest an entrance's street stairs can be from the MTA's coordinates for it.
ENTRANCE_M = 8.0
# The spacing of the points sampled along the model's and OSM's outlines
# to fit the model to OSM.
MODEL_SAMPLE_M = 1.0
OSM_SAMPLE_M = 0.5
FIT_ITERATIONS = 50


@dataclass(frozen=True, slots=True)
class MapPlatform:
    """A platform on a map: its OSM way, its color on the map,
    and its group of platforms drawn together at one depth."""

    way: str
    color: str
    group: str
    level: int
    # The mezzanine level that every connector off it reaches, if they all reach one.
    reaches: int | None
    # Whether to fit the projection to this platform.
    # False where the map grays out part of it that OSM maps whole.
    fit: bool = True


@dataclass(frozen=True, slots=True)
class StationMap:
    name: str
    file: str
    # The rows of the full-size map that hold the main view, without its insets.
    main_rows: int
    platforms: tuple[MapPlatform, ...]
    # A table of connectors read one by one, for platforms whose `reaches` is `None`.
    table: str | None
    # Whether walks follow the map's floors (`corridor_walks`)
    # instead of a straight line between connectors,
    # for stations with long, bent corridors.
    corridors: bool = False
    # Whether the map draws levels apart and joins them with dashed drop lines,
    # which `corridor_walks` then follows up from the top of each stair.
    exploded: bool = False
    # Fare-controlled areas separate from the station's main one, as `(name, x_min)`.
    # A connector that meets its platform right of `x_min` on the full-size map
    # reaches the first such area it is right of.
    # A walk can only join two connectors that reach the same area.
    side_areas: tuple[tuple[str, float], ...] = ()
    # Whether platforms of one color are drawn end to end, staggered along one line,
    # as at Port Authority.
    # They are then told apart by position along that line rather than across it.
    end_to_end: bool = False
    # The grays of the drop lines,
    # which are darker where they're drawn behind something translucent.
    dash_gray: tuple[int, int] = DASH_GRAY
    # Whether to cut floor drawn across a group's platforms.
    # For example, Bryant Pk's 42 St Connection is drawn over its B/D/F/M
    # but is on another level.
    # Not set where platforms drawn end to end have stairs between them.
    cut_across: bool = True

    def area(self, pxy: np.ndarray) -> str:
        for name, x_min in self.side_areas:
            if pxy[0] > x_min:
                return name
        return "main"


TIMES_SQ = StationMap(
    name="Times Square-42nd Street",
    file="Times Square–42nd Street (NYC subway station map).png",
    main_rows=19360,
    platforms=(
        MapPlatform("w513706097", "red", "123", -2, None),
        MapPlatform("w513706098", "red", "123", -2, None),
        MapPlatform("w513706124", "yellow", "nqrw", -2, -1),
        MapPlatform("w513706125", "yellow", "nqrw", -2, -1),
        MapPlatform("w513706084", "magenta", "7", -4, -3),
    ),
    table="times_sq_123_connectors.csv",
    # The south ends of the N/Q/R/W and 1/2/3 each have stairs up to their own
    # mezzanine at 40 St, which isn't connected to the rest inside the gates.
    side_areas=(("40 St & Broadway", 13_000), ("40 St & 7 Av", 10_500)),
)
NEVINS_ST = StationMap(
    name="Nevins St",
    file="Nevins St (NYC subway station map).png",
    main_rows=3000,
    # Two islands on one level,
    # each serving the local and express in one direction,
    # joined by an underpass that opens onto both.
    platforms=(
        MapPlatform("w907175962", "lightgrey", "all", -1, None),
        MapPlatform("w907175963", "lightgrey", "all", -1, None),
    ),
    table="nevins_st_connectors.csv",
)
COURT_SQ = StationMap(
    name="Court Sq-23 St",
    file="Court Sq–23 St (NYC subway station map) v2.png",
    main_rows=12970,
    # Levels are OSM's.
    platforms=(
        MapPlatform("w426103113", "magenta", "7", 2, None),
        MapPlatform("w426103110", "magenta", "7", 2, None),
        MapPlatform("w818637922", "striped", "ef", -2, None),
        MapPlatform("w721007405", "striped", "ef", -2, None),
        # The map grays out the G platform's closed south end, but OSM maps it whole.
        MapPlatform("w510552245", "green", "g", -2, None, fit=False),
    ),
    table=None,
    corridors=True,
)
BRYANT_PK = StationMap(
    name="42 St-Bryant Pk/5 Av",
    file="42nd Street–Bryant Park-Fifth Avenue (NYC subway station map).png",
    main_rows=20117,
    # Levels are OSM's.
    platforms=(
        MapPlatform("w907922928", "orange", "bdfm", -2, None),
        MapPlatform("w907922927", "orange", "bdfm", -2, None),
        MapPlatform("w903249946", "magenta", "7", -4, None),
    ),
    table=None,
    corridors=True,
    exploded=True,
)
PORT_AUTHORITY = StationMap(
    name="42 St-Port Authority Bus Terminal",
    file="42nd Street–Port Authority Bus Terminal (NYC subway station map).png",
    main_rows=21666,
    # Levels are OSM's. There are two islands under one long mezzanine.
    # The passage to Times Sq runs off the edge of the map, so it isn't measured.
    platforms=(
        MapPlatform("w513706052", "blue", "ace", -2, None),
        MapPlatform("w719086603", "blue", "ace", -2, None),
    ),
    table=None,
    corridors=True,
    exploded=True,
    end_to_end=True,
    # The lines are darker behind the translucent bus terminal
    # drawn over the mezzanine.
    dash_gray=(170, 200),
    cut_across=False,
)
MAPS = (TIMES_SQ, NEVINS_ST, COURT_SQ, BRYANT_PK, PORT_AUTHORITY)


@dataclass(frozen=True, slots=True)
class StationModel:
    name: str
    # The model's extract, in `lidar_maps/`.
    file: str
    # Each platform's curve in the model, with its OSM way.
    platforms: tuple[tuple[str, str], ...]
    # Each escalator's mesh and whether it runs up.
    # The other flights are stairs: the meshes named `stairs ...`
    escalators: tuple[tuple[str, bool], ...]
    # and these.
    stairs: tuple[str, ...] = ()
    # Each platform's GTFS station, keyed by its OSM way,
    # for the walks from the station's entrances.
    stations: tuple[tuple[str, str], ...] = ()
    # Floors outside the fare gates, in addition to those named `outside` or `street`.
    unpaid: tuple[str, ...] = ()
    # Curves with unapplied modifiers that should still be treated as floors.
    drawn: tuple[str, ...] = ()
    # Meshes that stand in for fare gates the model leaves out.
    gates: tuple[str, ...] = ()

    def is_unpaid(self, floor: str) -> bool:
        return any(w in floor for w in (*OUTSIDE, *self.unpaid))


UNION_SQ = StationModel(
    name="14 St-Union Sq",
    file="union_square.json",
    platforms=(
        ("L", "w509025060"),
        ("4 downtown", "w509025007"),
        ("4 uptown", "w509025013"),
        ("Q downtown", "w509025036"),
        ("Q uptown", "w509025035"),
    ),
    # The directions of side-by-side escalators are assumed, not checked:
    # standing at the bottom facing up, the right one runs up.
    # The model's frame is right-handed with z up, and fitting it to OSM
    # doesn't mirror it.
    # So facing up the L's escalators, toward +x, the right one is toward -y,
    # which is escalator 2, at y -35.7 m.
    # At the north side of the 14 St east exit, three run side by side.
    # Facing up toward the east-southeast,
    # the right one (1) runs up and the left one (3) runs down.
    # The middle one is taken to be stairs,
    # since SubwayNut describes two escalators and a wide staircase there.
    escalators=(
        ("L escalator 1", False),
        ("L escalator 2", True),
        ("14 St east-north escalator 1", True),
        ("14 St east-north escalator 3", False),
    ),
    stairs=("14 St east-north escalator 2",),
    stations=(
        ("w509025060", "L03"),
        ("w509025007", "635"),
        ("w509025013", "635"),
        ("w509025036", "R20"),
        ("w509025035", "R20"),
    ),
    # Passages from the street stairs to the gates, each at its own height.
    unpaid=("L-skinny corr exit", "15St corridor exit plat"),
    # The street floor, with its stairs' landings cut out of it.
    drawn=("SW pavilion street",),
    # The 15 St entrance has high turnstiles, for both entry and exit
    # (https://subwaynut.com/ct/union_sqn4/, and the MTA lets riders in there).
    # The model has only an emergency door there, with a ticket machine outside it.
    gates=("emergency door black.004",),
)
MODELS = (UNION_SQ,)


def colour_mask(img: np.ndarray, color: str) -> np.ndarray:
    r, g, b = (img[..., i].astype(np.int16) for i in range(3))
    match color:
        case "red":
            return (r > 150) & (r - g > 100) & (b < 90)
        case "yellow":
            return (
                (abs(r - 212) < 30)
                & (abs(g - 192) < 30)
                & (abs(b - 119) < 35)
                & (r - b > 60)
            )
        case "lightgrey":
            return (abs(r - g) < 4) & (abs(g - b) < 4) & (r >= 218) & (r <= 226)
        case "striped":
            # Joins the E/F platform's blue and orange stripes.
            blue = (b - r > 80) & (b > 120) & (g < 120)
            orange = (r > 200) & (r - b > 120) & (g > 70) & (g < 160)
            return ndimage.binary_closing(blue | orange, iterations=6)
        case "orange":
            return (r > 190) & (r - b > 110) & (g > 70) & (g < 150)
        case "green":
            return (g - r > 40) & (g - b > 40)
        case "blue":
            return (b - r > 120) & (b > 150) & (g < 110)
        case "magenta":
            return (r > 150) & (b > 140) & (r - g > 50) & (b - g > 40)
    raise ValueError(color)


def load_map(m: StationMap) -> np.ndarray:
    """The main view, at a quarter size, cached in `target/lidar/`."""
    cached = CACHE / f"{Path(m.file).stem}.npy"
    if cached.exists():
        return np.load(cached)[: m.main_rows // REDUCE]
    with Image.open(MAPS_DIR / m.file) as im:
        im = im.convert("RGB")
        img = np.asarray(im.reduce(REDUCE))[: m.main_rows // REDUCE]
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(cached, img)
    return img


def full_map(m: StationMap) -> np.ndarray:
    """The whole map at full size, RGB, memory-mapped from a copy in `target/lidar/`,
    so cropping out a flight only reads that part.
    A PNG can only be decoded whole, which takes 2.5 GB in PIL for Port Authority's,
    so the copy is written once from one decode, a strip at a time."""
    cached = CACHE / f"{Path(m.file).stem}.full.npy"
    if not cached.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        partial = cached.with_suffix(".partial")
        with Image.open(MAPS_DIR / m.file) as im, partial.open("wb") as f:
            w, h = im.size
            header = {"descr": "|u1", "fortran_order": False, "shape": (h, w, 3)}
            np.lib.format.write_array_header_1_0(f, header)
            for y in range(0, h, FULL_STRIP_ROWS):
                strip = im.crop((0, y, w, min(h, y + FULL_STRIP_ROWS)))
                f.write(strip.convert("RGB").tobytes())
        partial.rename(cached)
    return np.load(cached, mmap_mode="r")


def crop(img: np.ndarray, box: tuple[int, int, int, int]) -> np.ndarray:
    """The pixels of `img` inside `box`, `(left, top, right, bottom)`.
    Anything past the image's edges is black, the same as PIL's crop."""
    x0, y0, x1, y1 = box
    out = np.zeros((y1 - y0, x1 - x0, img.shape[2]), img.dtype)
    h, w = img.shape[:2]
    cx0, cy0, cx1, cy1 = max(x0, 0), max(y0, 0), min(x1, w), min(y1, h)
    if cx0 < cx1 and cy0 < cy1:
        out[cy0 - y0 : cy1 - y0, cx0 - x0 : cx1 - x0] = img[cy0:cy1, cx0:cx1]
    return out


def axis(pts: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The mean of the points, their principal axis (pointing right),
    and their cross axis (pointing down the page)."""
    mean = pts.mean(0)
    _, _, vt = np.linalg.svd(pts - mean, full_matrices=False)
    return mean, vt[0] * np.sign(vt[0][0]), vt[1] * np.sign(vt[1][1])


def full_width_ends(pts: np.ndarray, step: float) -> np.ndarray:
    """The two ends of the full-width part of a platform, on its centerline."""
    mean, ax, cr = axis(pts)
    s = (pts - mean) @ ax
    t = (pts - mean) @ cr
    counts = np.bincount(((s - s.min()) / step).astype(int))
    full = np.nonzero(counts >= 0.8 * np.median(counts[counts > 0]))[0]
    s0 = s.min() + full[0] * step
    s1 = s.min() + (full[-1] + 1) * step
    centre = mean + np.median(t[(s >= s0) & (s <= s1)]) * cr
    return np.array([centre + s0 * ax, centre + s1 * ax])


def split_by_colour(img: np.ndarray, m: StationMap) -> dict[str, np.ndarray]:
    """Each platform's pixels, in full-size map coordinates.
    These are the largest pieces of its color, as many as there are platforms,
    separated across their shared axis by 2-means."""
    out = {}
    for color in dict.fromkeys(p.color for p in m.platforms):
        ways = [p.way for p in m.platforms if p.color == color]
        mask = colour_mask(img, color)
        lab, n = ndimage.label(ndimage.binary_closing(mask, iterations=3))
        sizes = ndimage.sum(mask, lab, range(1, n + 1))
        biggest = np.argsort(-sizes)[:10] + 1
        # Keep pieces at least a fifth the size of the biggest
        # that lie along its line.
        # These are one platform split by something drawn over it,
        # not another line of the same color.
        ys, xs = np.nonzero(lab == biggest[0])
        mean, _, cr = axis(np.stack([xs, ys], 1).astype(float))
        keep = []
        for i in biggest:
            if sizes[i - 1] < sizes[biggest[0] - 1] / 5:
                continue
            ys, xs = np.nonzero(lab == i)
            if abs((np.array([xs.mean(), ys.mean()]) - mean) @ cr) < MAX_ISLAND_SPREAD:
                keep.append(i)
        ys, xs = np.nonzero(np.isin(lab, keep) & mask)
        pts = np.stack([xs, ys], 1).astype(float) * REDUCE
        if len(ways) == 1:
            out[ways[0]] = pts
            continue
        mean, ax, cr = axis(pts)
        t = (pts - mean) @ (ax if m.end_to_end else cr)
        lo, hi = np.percentile(t, 25), np.percentile(t, 75)
        for _ in range(30):
            cut = (lo + hi) / 2
            lo, hi = t[t < cut].mean(), t[t >= cut].mean()
        # The fit matches these to OSM ways by trying each order.
        out[f"{color}:0"] = pts[t < cut]
        out[f"{color}:1"] = pts[t >= cut]
    return out


class Outlines(osmium.SimpleHandler):
    def __init__(self, ways: set[int]) -> None:
        super().__init__()
        self.ways = ways
        self.outlines: dict[str, list[tuple[float, float]]] = {}

    def way(self, w: Way) -> None:
        if w.id in self.ways:
            self.outlines[f"w{w.id}"] = [(n.lon, n.lat) for n in w.nodes]


def ground_outline(
    outline: list[tuple[float, float]], origin: tuple[float, float]
) -> Polygon:
    """An outline converted to metres east and north of `origin`."""
    lon0, lat0 = origin
    p = np.array(outline)
    return Polygon(
        np.stack(
            [
                (p[:, 0] - lon0) * 111_320 * np.cos(np.radians(lat0)),
                (p[:, 1] - lat0) * 110_540,
            ],
            1,
        )
    )


def ground_points(
    outline: list[tuple[float, float]], origin: tuple[float, float]
) -> np.ndarray:
    """A grid of points 10 cm apart inside an outline,
    in metres east and north of `origin`."""
    poly = ground_outline(outline, origin)
    x0, y0, x1, y1 = poly.bounds
    gx, gy = np.meshgrid(np.arange(x0, x1, 0.1), np.arange(y0, y1, 0.1))
    inside = contains_xy(poly, gx, gy)
    return np.stack([gx[inside], gy[inside]], 1)


@dataclass(frozen=True, slots=True)
class Projection:
    a: np.ndarray
    b: np.ndarray
    offsets: dict[str, float]
    rms_px: float
    # Which OSM way each map piece is.
    pieces: dict[str, str]

    def to_ground(self, pxy: np.ndarray, group: str) -> np.ndarray:
        return np.linalg.solve(
            self.a, np.asarray(pxy) - self.b - [0, self.offsets[group]]
        )


def fit(
    m: StationMap, pieces: dict[str, np.ndarray], ground: dict[str, np.ndarray]
) -> Projection:
    """The projection that best fits the platforms' full-width ends.
    It tries every way of matching the pieces of one color to their OSM ways,
    and every way of matching each piece's ends to its outline's ends."""
    fitted = [p for p in m.platforms if p.fit]
    by_way = {p.way: p for p in fitted}
    groups = list(dict.fromkeys(p.group for p in fitted))
    gends = {w: full_width_ends(g, 0.1) for w, g in ground.items() if w in by_way}
    colors = list(dict.fromkeys(p.color for p in fitted))
    pends = {
        k: full_width_ends(v, REDUCE)
        for k, v in pieces.items()
        if k in by_way or k.split(":")[0] in colors
    }
    choices = []
    for color in colors:
        ways = [p.way for p in fitted if p.color == color]
        if len(ways) == 1:
            choices.append([{ways[0]: ways[0]}])
        else:
            choices.append(
                [
                    {f"{color}:{i}": w for i, w in enumerate(order)}
                    for order in permutations(ways)
                ]
            )
    best = None
    for combo in product(*choices):
        match = {k: v for c in combo for k, v in c.items()}
        keys = list(match)
        for flips in product((0, 1), repeat=len(keys)):
            rows: list[np.ndarray] = []
            rhs: list[float] = []
            for k, f in zip(keys, flips, strict=True):
                gi = groups.index(by_way[match[k]].group)
                for j in (0, 1):
                    g = gends[match[k]][j ^ f]
                    for dim in (0, 1):
                        row = np.zeros(6 + len(groups) - 1)
                        row[2 * dim : 2 * dim + 2] = g
                        row[4 + dim] = 1
                        if dim == 1 and gi > 0:
                            row[5 + gi] = 1
                        rows.append(row)
                        rhs.append(pends[k][j][dim])
            mat, y = np.array(rows), np.array(rhs)
            sol, *_ = np.linalg.lstsq(mat, y, rcond=None)
            rms = float(np.sqrt(((mat @ sol - y).reshape(-1, 2) ** 2).sum(1).mean()))
            if best is None or rms < best[0]:
                best = (rms, sol, match)
    assert best is not None, "a map has platforms"
    rms, sol, match = best
    offsets = {groups[0]: 0.0} | {
        g: float(sol[5 + i]) for i, g in enumerate(groups) if i > 0
    }
    return Projection(sol[:4].reshape(2, 2), sol[4:6], offsets, rms, match)


def stairs_touching(
    img: np.ndarray, pts: np.ndarray, platform_mask: np.ndarray
) -> list[tuple[str, np.ndarray, np.ndarray]]:
    """Each stair or escalator that touches a platform, given as its kind,
    the point where its bottom meets the platform, in full-size map coordinates,
    and its pixels near the platform, on the reduced map, as `(x, y)` rows."""
    r, g, b = (img[..., i].astype(np.int16) for i in range(3))
    grey = (abs(r - g) < 16) & (abs(g - b) < 16)
    steps = grey & (r >= 60) & (r < 200)
    black = (r < 60) & (g < 60) & (b < 60)
    q = pts / REDUCE
    mean, ax, cr = axis(q)
    s = (q - mean) @ ax
    t = (q - mean) @ cr
    top, bottom = np.percentile(t, 2), np.percentile(t, 98)
    above = 70
    ss = np.arange(s.min(), s.max())
    tt = np.arange(top - above, bottom)
    x = np.clip(
        (mean[0] + ss[:, None] * ax[0] + tt[None, :] * cr[0]).round().astype(int),
        0,
        img.shape[1] - 1,
    )
    y = np.clip(
        (mean[1] + ss[:, None] * ax[1] + tt[None, :] * cr[1]).round().astype(int),
        0,
        img.shape[0] - 1,
    )
    # Dashed drop lines are thin, but stairs are wide.
    conn = ndimage.binary_opening((steps | black)[y, x], np.ones((4, 4)))
    lab, n = ndimage.label(conn)
    out = []
    for i in range(1, n + 1):
        si, ti = np.nonzero(lab == i)
        if len(si) < 150 or si.max() - si.min() < 12 or ti.max() < above - 2:
            continue
        # A translucent elevator shaft is a lighter gray than stairs.
        on = (y[si, ti], x[si, ti])
        if r[on].mean() > 175:
            continue
        kind = "escalator" if black[on].mean() > 0.5 else "stairs"
        bottom_si = si[ti >= np.percentile(ti, 97)]
        s_bottom = ss[int(round(bottom_si.mean()))]
        out.append(
            (kind, (mean + s_bottom * ax) * REDUCE, np.stack([x[si, ti], y[si, ti]], 1))
        )
    return out


@dataclass(frozen=True, slots=True)
class Flight:
    """A stair or escalator's climb in metres, measured to scale from a map:
    `run` is the horizontal distance along its platform,
    and `rise` is the vertical height."""

    run: float
    rise: float
    # The vector drawn from its bottom to its top, in full-size map pixels,
    # where measured.
    page: tuple[float, float] = (0.0, 0.0)


class Flights:
    """Measures each whole stair and escalator drawn in a map's main view.

    The view is to scale.
    A horizontal step along a platform lands on the page at `A @ u`.
    A step straight up moves `v` pixels per metre up the page,
    where `v` comes from `A`'s foreshortening, as in a tilted orthographic view.
    So a vector drawn along a flight can be split into its run and rise.

    A stair's drawn steps are larger and fewer than real ones,
    about 9.5 in by 16.5 in, but each flight as a whole is to scale.
    Its riser faces are the lighter of its two grays (split by Otsu's method).
    The step count is the median number of riser faces
    crossed by each of 9 lines along its run,
    checked against the flight's length along the run divided by the step spacing.
    One step is the median vector between the centroids of neighbouring faces.

    An escalator has no steps to count, so its rise comes from its two ends.
    The flat landings at either end add only run, not rise."""

    def __init__(self, m: StationMap, img: np.ndarray, proj: Projection) -> None:
        self.full = full_map(m)
        self.a = proj.a
        s = np.linalg.norm(self.a[0])
        k = np.linalg.norm(self.a[1]) / s
        self.v = s * np.sqrt(1 - k * k)
        r, g, b = (img[..., i].astype(np.int16) for i in range(3))
        grey = (abs(r - g) < 16) & (abs(g - b) < 16)
        self.stairs, _ = ndimage.label(
            ndimage.binary_opening(grey & (r >= 60) & (r < 215), np.ones((3, 3)))
        )
        black = (r < 60) & (g < 60) & (b < 60)
        self.escalators, _ = ndimage.label(
            ndimage.binary_opening(black, np.ones((3, 3)))
        )

    def crop(self, lab: np.ndarray, px: np.ndarray) -> np.ndarray | None:
        """The whole connected shape under `px` (a reduced-map point), at full size."""
        ids = np.bincount(lab[px[:, 1], px[:, 0]])
        ids[0] = 0
        if not ids.any():
            return None
        ys, xs = np.nonzero(lab == ids.argmax())
        # This big, it's joined to a floor and isn't a flight by itself.
        if len(xs) > FLIGHT_MAX_PX:
            return None
        box = (
            xs.min() * REDUCE - 8,
            ys.min() * REDUCE - 8,
            xs.max() * REDUCE + 12,
            ys.max() * REDUCE + 12,
        )
        return crop(self.full, box).astype(np.int16)

    def split(self, p: np.ndarray, axis_page: np.ndarray) -> Flight:
        """A vector drawn along a flight, split into its rise
        and its horizontal run, which points along `axis_page` on the page."""
        u = np.linalg.solve(self.a, axis_page)
        u /= np.linalg.norm(u)
        run, rise = np.linalg.solve(np.column_stack([self.a @ u, [0, -self.v]]), p)
        if rise < 0:
            p = -p
        return Flight(abs(float(run)), abs(float(rise)), (float(p[0]), float(p[1])))

    def run_across(self, edge: np.ndarray) -> np.ndarray:
        """The direction of the run on the page of a stair
        whose riser edges are drawn along `edge`.
        A riser's edge is level, so the run is at a right angle to it on the ground."""
        w = np.linalg.solve(self.a, edge)
        return self.a @ np.array([-w[1], w[0]])

    def measure(
        self, kind: str, px: np.ndarray, axis_page: np.ndarray | None
    ) -> Flight | None:
        if kind == "escalator":
            return self.escalator(px, axis_page)
        return self.stair(px, axis_page)

    def stair(self, px: np.ndarray, axis_page: np.ndarray | None) -> Flight | None:
        """The stair under `px`, with its run along `axis_page`,
        or, if that's `None`, at a right angle to its risers on the ground."""
        a = self.crop(self.stairs, px)
        if a is None:
            return None
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        stair = (abs(r - g) < 12) & (abs(g - b) < 12) & (r > 90) & (r < 215)
        ys, xs = np.nonzero(stair)
        pts = np.stack([xs, ys], 1).astype(float)
        c = pts.mean(0)
        lum = a.mean(2)
        # The run is the direction along which the brightness repeats most strongly.
        best = None
        for ang in np.radians(np.arange(0, 180, 1.0)):
            d = np.array([np.cos(ang), np.sin(ang)])
            bins = ((pts - c) @ d - ((pts - c) @ d).min()).astype(int)
            cnt = np.bincount(bins)
            prof = np.bincount(bins, weights=lum[ys, xs]) / np.maximum(cnt, 1)
            ok = cnt > 3
            if ok.sum() < 60:
                continue
            hp = np.where(ok, prof - ndimage.uniform_filter1d(prof, 41), 0)
            f = np.abs(np.fft.rfft(hp * np.hanning(len(hp))))
            freqs = np.fft.rfftfreq(len(hp))
            band = (freqs > 1 / 40) & (freqs < 1 / 12)
            if not band.any():
                continue
            i = np.argmax(np.where(band, f, 0))
            score = f[i] / (np.median(f[band]) + 1e-9)
            if best is None or score > best[0]:
                best = (score, d, 1 / freqs[i])
        if best is None or best[0] < STEP_SCORE_MIN:
            return None
        _, d, period = best
        hist = np.bincount(r[stair], minlength=256).astype(float)
        light_min = otsu(hist)
        faces = stair & (r >= light_min)
        nrm = np.array([-d[1], d[0]])
        counts = []
        for off in range(-40, 41, 10):
            line = c + off * nrm + np.arange(-600, 600, 0.5)[:, None] * d
            xi, yi = np.round(line).astype(int).T
            ok = (xi >= 0) & (yi >= 0) & (xi < a.shape[1]) & (yi < a.shape[0])
            on = faces[yi[ok], xi[ok]]
            lab, n = ndimage.label(on)
            counts.append(int((ndimage.sum(on, lab, range(1, n + 1)) >= 4).sum()))
        risers = int(np.median(counts))
        t = (pts - c) @ d
        span = (np.percentile(t, 99.5) - np.percentile(t, 0.5)) / period
        # A flat floor drawn joined to its bottom or top only makes it look longer,
        # never shorter.
        if risers < 3 or risers > span + 1.5:
            return None
        inner = faces & ndimage.binary_erosion(stair, iterations=12)
        lab, n = ndimage.label(inner)
        if n < 3:
            return None
        cents = np.array(ndimage.center_of_mass(inner, lab, range(1, n + 1)))[:, ::-1]
        cents = cents[np.argsort((cents - c) @ d)]
        diffs = np.diff(cents, axis=0)
        # Neighbouring faces must be one step apart,
        # so broken pieces of one face, or faces two steps apart, don't count.
        diffs = diffs[abs(diffs @ d / period - 1) < 0.3]
        if len(diffs) < 3:
            return None
        step = np.median(diffs, axis=0)
        if step[1] > 0:
            step = -step
        if axis_page is None:
            axis_page = self.run_across(nrm)
        flight = self.split(step * risers, axis_page)
        slope = np.degrees(np.arctan2(flight.rise, flight.run))
        return flight if STAIR_SLOPE[0] <= slope <= STAIR_SLOPE[1] else None

    def escalator(self, px: np.ndarray, axis_page: np.ndarray | None) -> Flight | None:
        """The escalator under `px`, with its run along `axis_page`,
        or, if that's `None`, at a right angle on the ground to the edges of its ends,
        which are level."""
        a = self.crop(self.escalators, px)
        if a is None:
            return None
        black = ndimage.binary_closing(
            (a[..., 0] < 60) & (a[..., 1] < 60) & (a[..., 2] < 60), np.ones((5, 5))
        )
        lab, n = ndimage.label(black)
        if not n:
            return None
        ys, xs = np.nonzero(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
        pts = np.stack([xs, ys], 1).astype(float)
        c = pts.mean(0)
        d = np.linalg.eigh(np.cov((pts - c).T))[1][:, 1]
        t = (pts - c) @ d
        p = d * (np.percentile(t, 99.5) - np.percentile(t, 0.5))
        if p[1] > 0:
            p = -p
        if axis_page is None:
            hull = np.asarray(as_polygon(MultiPoint(pts).convex_hull).exterior.coords)
            edges = np.diff(hull, axis=0)
            lens = np.linalg.norm(edges, axis=1)
            ends = abs(edges @ d) < 0.9 * lens
            if not ends.any():
                return None
            # Point the edges of its ends the same way and weight them by length.
            e = (
                edges[ends]
                * np.where(edges[ends] @ np.array([-d[1], d[0]]) < 0, -1, 1)[:, None]
            )
            axis_page = self.run_across(e.sum(0))
        flight = self.split(p, axis_page)
        # Landings make it flatter overall,
        # and a cut-off stub is too steep or too short.
        slope = np.degrees(np.arctan2(flight.rise, flight.run))
        ok = ESCALATOR_SLOPE[0] <= slope <= ESCALATOR_SLOPE[1]
        return flight if ok and flight.rise >= ESCALATOR_RISE_MIN else None


def otsu(hist: np.ndarray) -> int:
    """The threshold that splits `hist` into the two most separated classes
    (Otsu's method)."""
    levels = np.arange(len(hist))

    def between(th: int) -> float:
        lo, hi = hist[:th].sum(), hist[th:].sum()
        if not lo or not hi:
            return 0.0
        mu_lo = (hist[:th] * levels[:th]).sum() / lo
        mu_hi = (hist[th:] * levels[th:]).sum() / hi
        return float(lo * hi * (mu_lo - mu_hi) ** 2)

    return max(range(1, len(hist) - 1), key=between)


@dataclass(frozen=True, slots=True)
class Connector:
    way: str
    east: float
    north: float
    reaches: int
    kind: str
    area: str
    # Measured from the map, or `None` where its drawing is partly hidden.
    flight: Flight | None = None


def connectors(
    m: StationMap, extract: Path
) -> tuple[list[Connector], Projection, dict[str, PlatformAxis]]:
    """Each platform's stairs and escalators, the fit of the map to OSM,
    and each platform's length on the ground."""
    img = load_map(m)
    pieces = split_by_colour(img, m)
    handler = Outlines({int(p.way[1:]) for p in m.platforms})
    handler.apply_file(str(extract), locations=True)
    first = handler.outlines[m.platforms[0].way][0]
    ground = {w: ground_points(o, first) for w, o in handler.outlines.items()}
    axes = {
        w: PlatformAxis.of(ground_outline(o, first))
        for w, o in handler.outlines.items()
    }
    proj = fit(m, pieces, ground)
    by_way = {p.way: p for p in m.platforms}
    flights = Flights(m, img, proj)
    out = []
    for piece, way in proj.pieces.items():
        p = by_way[way]
        if p.reaches is None:
            continue
        _, ax, _ = axis(pieces[piece])
        for kind, pxy, px in stairs_touching(
            img, pieces[piece], colour_mask(img, p.color)
        ):
            e, n = proj.to_ground(pxy, p.group)
            flight = flights.measure(kind, px, ax)
            out.append(
                Connector(way, float(e), float(n), p.reaches, kind, m.area(pxy), flight)
            )
    if m.table:
        piece_of = {way: piece for piece, way in proj.pieces.items()}
        with open(TABLES / m.table) as f:
            for row in csv.DictReader(f):
                if row["kind"] == "elevator":
                    continue
                p = by_way[row["osm_way"]]
                piece = pieces[piece_of[p.way]]
                _, ax, _ = axis(piece)
                found = stairs_touching(img, piece, colour_mask(img, p.color))
                for x, y in zip(
                    row["landing_x"].split(";"),
                    row["landing_y"].split(";"),
                    strict=True,
                ):
                    pxy = np.array([float(x), float(y)])
                    e, n = proj.to_ground(pxy, p.group)
                    reaches = p.level + (1 if row["goes"] == "up" else -1)
                    # Two flights with a landing between them,
                    # or two stairs side by side, can't be measured as one flight.
                    flight = None
                    near = [
                        (np.linalg.norm(f - pxy), kind, px)
                        for kind, f, px in found
                        if kind == row["kind"]
                    ]
                    if near and (best := min(near, key=lambda t: t[0]))[0] < MATCH_PX:
                        flight = flights.measure(best[1], best[2], ax)
                    out.append(
                        Connector(
                            p.way,
                            float(e),
                            float(n),
                            reaches,
                            row["kind"],
                            m.area(pxy),
                            flight,
                        )
                    )
    return out, proj, axes


@dataclass(frozen=True, slots=True)
class Walk:
    """A walk between two platforms, in metres:
    the level distance, and the distances up and down stairs and escalators
    along their slopes."""

    metres: float
    stairs_up: float = 0.0
    stairs_down: float = 0.0
    escalator_up: float = 0.0
    escalator_down: float = 0.0
    # How many elevators it takes.
    elevators: int = 0

    def secs(self) -> float:
        return (
            self.metres / WALK_M_PER_S
            + self.stairs_up / STAIRS_UP_M_PER_S
            + self.stairs_down / STAIRS_DOWN_M_PER_S
            + self.escalator_up / ESCALATOR_UP_M_PER_S
            + self.escalator_down / ESCALATOR_DOWN_M_PER_S
            + self.elevators * ELEVATOR_SECS
        )

    def climb(self, kind: str, levels: int, flight: Flight) -> Walk:
        """This walk followed by `levels` flights like `flight`, going up or down."""
        slope = abs(levels) * float(np.hypot(flight.run, flight.rise))
        up = levels > 0
        if "escalator" in kind:
            return replace(
                self,
                escalator_up=self.escalator_up + slope * up,
                escalator_down=self.escalator_down + slope * (not up),
            )
        return replace(
            self,
            stairs_up=self.stairs_up + slope * up,
            stairs_down=self.stairs_down + slope * (not up),
        )

    def row(self) -> tuple[float, ...]:
        return tuple(
            round(x, 1)
            for x in (
                self.metres,
                self.stairs_up,
                self.stairs_down,
                self.escalator_up,
                self.escalator_down,
            )
        )


def as_polygon(shape: BaseGeometry) -> Polygon:
    """`shape`, a hull or box, checked to be a polygon.
    It would be a line or point if all its points lay on one."""
    assert isinstance(shape, Polygon), shape.geom_type
    return shape


@dataclass(frozen=True, slots=True)
class PlatformAxis:
    """A platform's length in metres, measured along the longest side of its outline,
    from its west end, at `start`, in the direction `unit`."""

    start: np.ndarray
    unit: np.ndarray
    length: float

    @staticmethod
    def of(outline: Polygon) -> PlatformAxis:
        box = as_polygon(outline.minimum_rotated_rectangle)
        corners = np.asarray(box.exterior.coords)[:4]
        sides = np.diff(np.vstack([corners, corners[:1]]), axis=0)
        side = sides[np.argmax(np.linalg.norm(sides, axis=1))]
        unit = side / np.linalg.norm(side)
        # Which way the box's sides run depends on rounding,
        # even on where the origin is,
        # so pick a direction for every source to agree on which end is which.
        if unit[0] < 0:
            unit = -unit
        t = np.asarray(outline.exterior.coords) @ unit
        return PlatformAxis(unit * t.min(), unit, float(t.max() - t.min()))

    def along(self, xy: np.ndarray) -> np.ndarray:
        """How far along the platform the points `xy` are, clipped to its ends."""
        return np.clip((np.asarray(xy) - self.start) @ self.unit, 0, self.length)


@dataclass(frozen=True, slots=True)
class WayOff:
    """One way from one platform to another.
    It leaves the first platform at `along` out of its `length`, if known."""

    walk: Walk
    along: float | None = None
    length: float | None = None

    def row(self) -> tuple[float | str, ...]:
        spot = (
            (round(self.along, 1), round(self.length, 1))
            if self.along is not None and self.length is not None
            else ("", "")
        )
        return (*self.walk.row(), *spot)


def useful(paths: list[WayOff]) -> list[WayOff]:
    """`paths` without those that are never the quickest
    from any spot along the platform.

    A path is dropped if walking along the platform to another path's exit
    and taking that one is no more than `USEFUL_SECS` slower.
    This happens, for example, with a floor drawn all along a platform,
    like the G platform at Court Sq."""
    out = []
    for p in sorted(paths, key=lambda p: p.walk.secs()):
        if p.along is None or not any(
            q.along is not None
            and q.walk.secs() + abs(q.along - p.along) / WALK_M_PER_S
            <= p.walk.secs() + USEFUL_SECS
            for q in out
        ):
            out.append(p)
    return out


def typical_flight(conns: list[Connector]) -> Flight:
    """The station's median measured stair, used for connectors that weren't measured,
    or a `DEFAULT_RISE` flight if none were."""
    measured = [c.flight for c in conns if c.flight and "escalator" not in c.kind]
    if not measured:
        return Flight(DEFAULT_RUN, DEFAULT_RISE)
    return Flight(
        float(np.median([f.run for f in measured])),
        float(np.median([f.rise for f in measured])),
    )


def levels_climbed(c: Connector, level: int, typical: Flight) -> int:
    """How many levels a connector climbs from its platform at `level`
    to the level it reaches.
    For a measured escalator, it's the number of typical flights in its rise."""
    if "escalator" in c.kind and c.flight:
        n = max(1, round(c.flight.rise / typical.rise))
        return n if c.reaches > level else -n
    return c.reaches - level


def rideable(c: Connector, up: int, conns: list[Connector]) -> bool:
    """Whether `c` can be taken `up` levels (down if negative).
    A lone escalator between a platform and an area is taken to run up.
    With two or more, one runs each way, but which one is unknown,
    so any of them can be taken either way."""
    if "escalator" not in c.kind or up > 0:
        return True
    return (
        sum(
            "escalator" in o.kind
            and (o.way, o.reaches, o.area) == (c.way, c.reaches, c.area)
            for o in conns
        )
        > 1
    )


def walks(
    m: StationMap, conns: list[Connector], axes: dict[str, PlatformAxis]
) -> list[tuple[str, str, WayOff]]:
    """The ways between every pair of platforms, in both directions.

    For each connector off the first platform,
    this takes the quickest route to a connector off the second:
    the straight line between where they meet the platforms,
    plus each connector's flight (as measured, or the station's typical one),
    plus typical stairs between the levels the two connectors reach.
    Ways never the quickest from any spot along the first platform
    are dropped (`useful`)."""
    level = {p.way: p.level for p in m.platforms}
    typical = typical_flight(conns)
    out = []
    for a, b in permutations(level, 2):
        ways_off = []
        for c in (c for c in conns if c.way == a):
            best: Walk | None = None
            for d in (d for d in conns if d.way == b and d.area == c.area):
                up_c = levels_climbed(c, level[a], typical)
                up_d = levels_climbed(d, level[b], typical)
                if not (rideable(c, up_c, conns) and rideable(d, -up_d, conns)):
                    continue
                walk = (
                    Walk(float(np.hypot(c.east - d.east, c.north - d.north)))
                    .climb(c.kind, up_c, c.flight or typical)
                    .climb("stairs", (level[b] + up_d) - (level[a] + up_c), typical)
                    .climb(d.kind, -up_d, d.flight or typical)
                )
                if best is None or walk.secs() < best.secs():
                    best = walk
            if best:
                spot = float(axes[a].along(np.array([c.east, c.north])))
                ways_off.append(WayOff(best, spot, axes[a].length))
        out.extend((a, b, w) for w in useful(ways_off))
    return out


def corridor_walks(
    m: StationMap,
    img: np.ndarray,
    pieces: dict[str, np.ndarray],
    proj: Projection,
    axes: dict[str, PlatformAxis],
    flights: Flights,
    typical: Flight,
) -> list[tuple[str, str, WayOff]]:
    """The shortest walk between every pair of platforms along the map's floors.

    The floors are the gray floors, stairs, and black escalators,
    not the platforms themselves,
    so a path can't jump between platforms drawn crossing over one another,
    and not the thin drop lines, so it can't walk along them.
    Each step is measured on the ground through the projection,
    which a level's offset up the page doesn't affect.

    The search starts from each stretch of floor touching the first platform,
    to find every way off it, each at that stretch's spot along the platform,
    and ends at any floor touching the second.

    Each stair the walk climbs fully is measured (`Flights.stair`)
    and counted as up or down by the direction the walk takes it.
    Its drawn length is left out of the level distance.
    A stair that can't be measured counts as one level of `typical` stairs.
    An escalator counts as one level of `typical` stairs,
    since which way it runs is unknown,
    going up or down by whether the walk goes up or down the page.

    A walk with no stairs found falls back on OSM's levels:
    it climbs as many levels as the platforms are apart,
    or one level up and back down if they are on the same level."""
    r, g, b = (img[..., i].astype(np.int16) for i in range(3))
    grey = (abs(r - g) < 16) & (abs(g - b) < 16)
    # Floors inside the gates are darker. Light gray is outside them, or closed.
    dashes = grey & (r >= m.dash_gray[0]) & (r < m.dash_gray[1])
    paid = grey & (r < PAID_MAX)
    if m.exploded:
        paid &= ~dashes
    walkable = ndimage.binary_opening(paid, np.ones((3, 3)))
    if m.exploded:
        # Fill the lighter treads of stairs hanging down from a floor,
        # so they aren't cut into stripes separate from the floor,
        # as happens at Port Authority.
        walkable |= (
            ndimage.binary_closing(walkable, iterations=3)
            & grey
            & (r < TREAD_MAX)
            & ~dashes
        )
    masks = {}
    for piece, way in proj.pieces.items() | {
        (p.way, p.way) for p in m.platforms if not p.fit
    }:
        q = (pieces[piece] / REDUCE).astype(int)
        mask = np.zeros(walkable.shape, bool)
        mask[q[:, 1], q[:, 0]] = True
        masks[way] = mask
    near = np.zeros(walkable.shape, np.int8)
    for mask in masks.values():
        walkable &= ~mask
        near += ndimage.binary_dilation(mask, iterations=CONTACT_PX)
    # Floor right next to two platforms is where they're drawn crossing,
    # not a way between them.
    walkable &= near < 2
    # Floor drawn over a group's platforms and the gap between them,
    # like Bryant Pk's 42 St Connection, is on another level and isn't a way across.
    group_of = {p.way: p.group for p in m.platforms}
    for group in set(group_of.values()) if m.exploded and m.cut_across else ():
        ways = [w for w in masks if group_of[w] == group]
        if len(ways) < 2:
            continue
        ys, xs = np.nonzero(np.logical_or.reduce([masks[w] for w in ways]))
        hull = MultiPoint(np.stack([xs, ys], 1)[:: max(1, len(xs) // 5000)]).convex_hull
        lab, _ = ndimage.label(walkable)
        touching = [
            set(np.unique(lab[ndimage.binary_dilation(masks[w], iterations=3)])) - {0}
            for w in ways
        ]
        across = set.intersection(*touching)
        if not across:
            continue
        cy, cx = np.nonzero(np.isin(lab, list(across)))
        inside = contains_xy(hull, cx, cy)
        walkable[cy[inside], cx[inside]] = False
    idx = np.full(walkable.shape, -1, np.int32)
    ys, xs = np.nonzero(walkable)
    idx[ys, xs] = np.arange(len(ys))
    drops = (
        drop_lines(walkable, dashes, (r >= 240) & (g >= 240) & (b >= 240))
        if m.exploded
        else None
    )
    graph = floor_graph(idx, proj, drops)
    starts = {
        way: ndimage.binary_dilation(mask, iterations=2) & walkable
        for way, mask in masks.items()
    }
    if m.exploded:
        # Floor drawn touching a platform there may be a level up,
        # like a passage drawn past the platform's end.
        # So a walk has to start up one of the platform's own stairs.
        steps, _ = ndimage.label(
            ndimage.binary_opening(grey & (r >= 60) & (r < 215), np.ones((3, 3)))
        )
        sizes = np.bincount(steps.ravel())
        own: dict[str, set[int]] = {}
        near_of = {
            w: ndimage.binary_dilation(mask, iterations=CONTACT_PX)
            for w, mask in masks.items()
        }
        for piece, way in proj.pieces.items():
            own[way] = set()
            for _, _, px in stairs_touching(img, pieces[piece], masks[way]):
                ids = steps[px[:, 1], px[:, 0]]
                own[way] |= set(ids[(ids > 0) & (sizes[ids] <= FLIGHT_MAX_PX)].tolist())
        # A stair drawn touching two platforms,
        # as where Port Authority's are drawn end to end,
        # belongs to the platform at its bottom (the end lowest on the page)
        # and isn't a way between the two.
        for sid in set.intersection(*own.values()) if len(own) > 1 else set():
            ys_s, xs_s = np.nonzero(steps == sid)
            bottom = ys_s >= ys_s.max() - 2
            at = {
                w: int(near_of[w][ys_s[bottom], xs_s[bottom]].sum())
                for w in own
                if sid in own[w]
            }
            keep = max(at, key=at.__getitem__)
            for w in at:
                if w != keep:
                    own[w].discard(sid)
        for way, ids in own.items():
            starts[way] &= np.isin(steps, list(ids))
    seeds = {way: idx[start] for way, start in starts.items()}
    level = {p.way: p.level for p in m.platforms}
    pxy = np.stack([xs, ys], 1)
    out = []
    for a_way in masks:
        ways_off = defaultdict(list)
        # How far along the platform, as a share of its drawn length.
        # A parallel projection keeps this share the same on the ground,
        # even for a platform that wasn't fitted.
        drawn = np.stack(np.nonzero(masks[a_way])[::-1], 1).astype(float)
        mean, ax, _ = axis(drawn)
        t = (drawn - mean) @ ax
        lab, n = ndimage.label(starts[a_way], np.ones((3, 3)))
        for k in range(1, n + 1):
            stretch = idx[lab == k]
            share = ((pxy[stretch].mean(0) - mean) @ ax - t.min()) / np.ptp(t)
            spot = float(np.clip(share, 0, 1)) * axes[a_way].length
            dist, pred, _ = dijkstra(
                graph,
                directed=False,
                indices=stretch,
                min_only=True,
                return_predecessors=True,
            )
            for b_way in masks:
                if b_way == a_way:
                    continue
                end = seeds[b_way][np.argmin(dist[seeds[b_way]])]
                if not np.isfinite(dist[end]):
                    continue
                path = [end]
                while pred[path[-1]] >= 0:
                    path.append(pred[path[-1]])
                path = np.array(path[::-1])
                diff = level[b_way] - level[a_way]
                walk = climbs(path, dist, pxy, flights, typical, diff)
                ways_off[b_way].append(WayOff(walk, spot, axes[a_way].length))
        for b_way, paths in ways_off.items():
            out.extend((a_way, b_way, w) for w in useful(paths))
    return out


def climbs(
    path: np.ndarray,
    dist: np.ndarray,
    pxy: np.ndarray,
    flights: Flights,
    typical: Flight,
    levels: int,
) -> Walk:
    """The walk along `path`, a list of nodes at `pxy` on the reduced map,
    `dist` metres long.
    It climbs or descends each stair and escalator it takes end to end, as measured,
    then adds enough `typical` stairs to make up the rest of OSM's `levels` climbed.
    If nothing was measured and both platforms are on one level,
    it adds one level up and back down."""
    walk = Walk(float(dist[path[-1]]))
    risen = 0.0
    for kind, lab in (("stairs", flights.stairs), ("escalator", flights.escalators)):
        on = lab[pxy[path, 1], pxy[path, 0]]
        sizes = np.bincount(lab.ravel())
        for comp in np.unique(on[on > 0]):
            # Skip shapes joined to a floor (they're the floor)
            # or too small to be a flight.
            if not FLIGHT_MIN_PX <= sizes[comp] <= FLIGHT_MAX_PX:
                continue
            # The walk runs alongside it.
            # This happens with stairs drawn beside an escalator
            # and joined to the floor, as at Court Sq, which climb as far.
            cy, cx = np.nonzero(lab == comp)
            near, _ = KDTree(np.stack([cx, cy], 1)).query(
                pxy[path], distance_upper_bound=ALONGSIDE_PX
            )
            i = np.nonzero(np.isfinite(near))[0]
            # The walk got on and off it,
            # which happens when one is drawn passing over another.
            first, last = i.min(), i.max()
            flight = flights.measure(kind, pxy[path[first : last + 1]], None)
            if flight is None:
                continue
            page = np.array(flight.page)
            along = (pxy[path[last]] - pxy[path[first]]) * REDUCE @ page / (page @ page)
            # The walk only clipped a corner of it.
            if abs(along) < TAKEN_SHARE:
                continue
            up = 1 if along > 0 else -1
            risen += up * flight.rise
            walk = replace(
                walk, metres=walk.metres - float(dist[path[last]] - dist[path[first]])
            ).climb(kind, up, flight)
    left = round(levels - risen / typical.rise)
    if left:
        return walk.climb("stairs", left, typical)
    if not risen and walk == Walk(walk.metres):
        return walk.climb("stairs", 1, typical).climb("stairs", -1, typical)
    return walk


def floor_graph(
    idx: np.ndarray,
    proj: Projection,
    drops: tuple[tuple[np.ndarray, np.ndarray], tuple[np.ndarray, np.ndarray]] | None,
) -> csr_matrix:
    """The steps between a map's walkable pixels, which `idx` numbers (-1 elsewhere).

    Each pixel connects to its 8 neighbours,
    with distances measured on the ground through the projection,
    and up each drop line in `drops` (`drop_lines`),
    which is timed by levels rather than distance.

    This is a separate function so that the lists of steps,
    about a gigabyte at Port Authority,
    are freed once they're joined."""
    rows: list[np.ndarray] = []
    cols: list[np.ndarray] = []
    costs: list[np.ndarray] = []
    h, w = idx.shape
    for dx, dy in ((1, 0), (0, 1), (1, 1), (-1, 1)):
        a = idx[: h - dy, max(0, -dx) : w - max(0, dx)]
        c = idx[dy:, max(0, dx) : w - max(0, -dx)]
        ok = (a >= 0) & (c >= 0)
        rows.append(a[ok])
        cols.append(c[ok])
        step = float(
            np.linalg.norm(np.linalg.solve(proj.a, [dx * REDUCE, dy * REDUCE]))
        )
        costs.append(np.full(ok.sum(), step))
    if drops is not None:
        a, c = drops
        rows.append(idx[a])
        cols.append(idx[c])
        costs.append(np.full(len(rows[-1]), 1e-6))
    n = int(idx.max()) + 1
    return csr_matrix(
        (np.concatenate(costs), (np.concatenate(rows), np.concatenate(cols))), (n, n)
    )


def drop_lines(
    walkable: np.ndarray, dashes: np.ndarray, page: np.ndarray
) -> tuple[tuple[np.ndarray, np.ndarray], tuple[np.ndarray, np.ndarray]]:
    """The floor pixels at the bottom and top of each drop line, each as `(ys, xs)`.

    A map that draws levels apart joins them with vertical dashed lines,
    each running up the page from the top of a stair or escalator on one level
    to the floor above.
    A line's dashes are thin and upright, one under another, with gaps between.
    A line may pass behind something drawn in between, such as another platform.
    Its ends join the nearest walkable floor."""
    lab, n = ndimage.label(dashes)
    boxes = ndimage.find_objects(lab)
    segs = []
    for box in boxes:
        h = box[0].stop - box[0].start
        w = box[1].stop - box[1].start
        if h >= 4 and w <= 12 and h > w:
            segs.append(((box[1].start + box[1].stop) / 2, box[0].start, box[0].stop))
    # Chain dashes one under another, by column.
    segs.sort()
    lines: list[list[tuple[float, int, int]]] = []
    for x, y0, y1 in segs:
        for line in lines:
            lx, ly0, ly1 = line[-1]
            gap = page[min(ly1, y1) : max(ly0, y0), int(x)].sum()
            if abs(lx - x) <= 2 and gap <= DASH_GAP_PX:
                line.append((x, min(y0, ly0), max(y1, ly1)))
                break
        else:
            lines.append([(x, y0, y1)])
    fy, fx = np.nonzero(walkable)
    bottoms_y: list[int] = []
    bottoms_x: list[int] = []
    tops_y: list[int] = []
    tops_x: list[int] = []
    for line in lines:
        x = line[-1][0]
        top, bottom = line[-1][1], line[-1][2]
        if len(line) < DASHES_MIN:
            continue
        ends = []
        for y in (bottom, top):
            d = np.hypot(fx - x, fy - y)
            k = int(np.argmin(d))
            if d[k] > DASH_REACH_PX:
                break
            ends.append((fy[k], fx[k]))
        if len(ends) < 2:
            continue
        (by, bx), (ty, tx) = ends
        bottoms_y.append(by)
        bottoms_x.append(bx)
        tops_y.append(ty)
        tops_x.append(tx)
    return (np.array(bottoms_y, int), np.array(bottoms_x, int)), (
        np.array(tops_y, int),
        np.array(tops_x, int),
    )


@dataclass(frozen=True, slots=True)
class Floor:
    """A model's floor: its outline minus any holes,
    and its plane, `z = a x + b y + c`, which is tilted for a slope or ramp."""

    name: str
    shape: BaseGeometry
    plane: np.ndarray

    def z(self, xy: np.ndarray) -> np.ndarray:
        return xy @ self.plane[:2] + self.plane[2]


def model_floors(
    model: dict[str, Any], unpaid: bool = False, drawn: tuple[str, ...] = ()
) -> dict[str, Floor]:
    """A model's floors inside the fare gates, by name,
    or all its floors if `unpaid` is set.

    The floors are its curves, except those outside the gates
    (named `outside` or `street`),
    and except objects with unapplied modifiers, like trash cans,
    unless they're listed in `drawn`.
    A curve's rings cut holes in one another, as Blender fills them,
    and its plane is the least-squares fit to their points."""
    floors = {}
    for c in model["curves"]:
        if c.get("unapplied") and c["name"] not in drawn:
            continue
        if not unpaid and any(w in c["name"] for w in OUTSIDE):
            continue
        rings = [np.array(r) for r in c["rings"]]
        shape = Polygon(rings[0][:, :2]).buffer(0)
        for r in rings[1:]:
            shape = shape.symmetric_difference(Polygon(r[:, :2]).buffer(0))
        pts = np.vstack(rings)
        plane, *_ = np.linalg.lstsq(
            np.c_[pts[:, :2], np.ones(len(pts))], pts[:, 2], rcond=None
        )
        floors[c["name"]] = Floor(c["name"], shape, plane)
    return floors


# The parts of a walk, matching `Walk`'s fields,
# and the speeds `raptor` times them at.
PARTS = ("metres", "stairs_up", "stairs_down", "escalator_up", "escalator_down")
PART_M_PER_S = np.array(
    [
        WALK_M_PER_S,
        STAIRS_UP_M_PER_S,
        STAIRS_DOWN_M_PER_S,
        ESCALATOR_UP_M_PER_S,
        ESCALATOR_DOWN_M_PER_S,
    ]
)


@dataclass(frozen=True, slots=True)
class ModelGraph:
    """Points `(x, y, z)` on a model's floors, the floor each point is on,
    and the one-way steps between them, sorted by `(src, dst)`.
    Each step is `length` metres of one kind of walking,
    `part`, an index into `PARTS`."""

    points: np.ndarray
    floor: np.ndarray
    src: np.ndarray
    dst: np.ndarray
    length: np.ndarray
    part: np.ndarray

    def secs(self) -> np.ndarray:
        return self.length / PART_M_PER_S[self.part]

    def matrix(self) -> csr_matrix:
        n = len(self.points)
        return csr_matrix((self.secs(), (self.src, self.dst)), (n, n))

    def steps(self, path: np.ndarray) -> np.ndarray:
        """The steps along `path`, which is a list of points."""
        n = len(self.points)
        return np.searchsorted(self.src * n + self.dst, path[:-1] * n + path[1:])

    def walk(self, steps: np.ndarray) -> Walk:
        parts = np.bincount(
            self.part[steps], weights=self.length[steps], minlength=len(PARTS)
        )
        metres, up, down, escalator_up, escalator_down = (float(x) for x in parts)
        return Walk(metres, up, down, escalator_up, escalator_down)


def nearest_at(
    points: np.ndarray, tree: KDTree, xyz: list[float], z: float
) -> int | None:
    """The floor point horizontally nearest `xyz`, within `FLIGHT_REACH_M`,
    among those within `FLIGHT_DZ_M` of height `z`."""
    near = np.array(tree.query_ball_point(xyz[:2], FLIGHT_REACH_M), int)
    near = near[abs(points[near, 2] - z) < FLIGHT_DZ_M]
    if not len(near):
        return None
    return int(near[np.argmin(np.linalg.norm(points[near, :2] - xyz[:2], axis=1))])


def highest_under(
    points: np.ndarray, tree: KDTree, xyz: list[float], z: float
) -> int | None:
    """The highest floor point below height `z`
    and within `FLIGHT_REACH_M` of `xyz` horizontally."""
    near = np.array(tree.query_ball_point(xyz[:2], FLIGHT_REACH_M), int)
    near = near[points[near, 2] < z]
    return int(near[np.argmax(points[near, 2])]) if len(near) else None


def model_graph(
    model: dict[str, Any],
    floors: dict[str, Floor],
    escalators: dict[str, bool],
    stairs: tuple[str, ...] = (),
) -> tuple[ModelGraph, list[str]]:
    """The walking graph of a model.

    Each floor gets a grid of points `GRID_M` apart, at its height.
    Each point steps to those within `NEIGHBOUR_M`, on its own floor
    or on another floor that meets it at about the same height,
    as a ramp meets the floor at its bottom.

    A stair (a mesh named `stairs ...` or listed in `stairs`)
    joins the floor nearest its bottom and top at their heights,
    with a straight step in each direction between those points.
    An escalator does the same in one direction only,
    except that its top, which includes its balustrade,
    joins the highest floor below it.

    Also returns the flights with an end joined to no floor,
    such as those outside the gates."""
    pts = []
    names: list[str] = []
    for f in floors.values():
        x0, y0, x1, y1 = f.shape.bounds
        gx, gy = np.meshgrid(np.arange(x0, x1, GRID_M), np.arange(y0, y1, GRID_M))
        inside = contains_xy(f.shape, gx, gy)
        xy = np.stack([gx[inside], gy[inside]], 1)
        if not len(xy):
            # The floor is narrower than the grid spacing.
            xy = np.array(f.shape.representative_point().coords)
        pts.append(np.c_[xy, f.z(xy)])
        names += [f.name] * len(xy)
    points = np.vstack(pts)
    tree = KDTree(points[:, :2])
    pairs = tree.query_pairs(NEIGHBOUR_M, output_type="ndarray")
    pairs = pairs[abs(points[pairs[:, 0], 2] - points[pairs[:, 1], 2]) < LEVEL_DZ_M]
    src = [pairs[:, 0], pairs[:, 1]]
    dst = [pairs[:, 1], pairs[:, 0]]
    part = [np.zeros(2 * len(pairs), int)]
    unjoined = []
    for mesh in model["meshes"]:
        name = mesh["name"]
        up = escalators.get(name)
        if up is None and not (name.lower().startswith("stairs ") or name in stairs):
            continue
        bottom = nearest_at(points, tree, mesh["bottom"], mesh["min"][2])
        top = (
            nearest_at(points, tree, mesh["top"], mesh["max"][2])
            if up is None
            else highest_under(points, tree, mesh["top"], mesh["max"][2])
        )
        if bottom is None or top is None:
            unjoined.append(name)
            continue
        both = [(bottom, top, "up"), (top, bottom, "down")]
        kind, ways = ("stairs", both) if up is None else ("escalator", [both[not up]])
        for a, b, going in ways:
            src.append(np.array([a]))
            dst.append(np.array([b]))
            part.append(np.array([PARTS.index(f"{kind}_{going}")]))
    s, d, p = np.concatenate(src), np.concatenate(dst), np.concatenate(part)
    length = np.linalg.norm(points[s] - points[d], axis=1)
    # Keep the quickest step between two points,
    # since two flights may join the same pair.
    n = len(points)
    order = np.lexsort((length / PART_M_PER_S[p], s * n + d))
    _, first = np.unique((s * n + d)[order], return_index=True)
    keep = order[first]
    graph = ModelGraph(points, np.array(names), s[keep], d[keep], length[keep], p[keep])
    return graph, unjoined


@dataclass(frozen=True, slots=True)
class Placement:
    """Where a model sits on the ground, in metres east and north of an origin:
    rotated by `turn` and moved by `shift`.
    It also records the RMS distance, by OSM way,
    between each platform's outline there and OSM's."""

    turn: np.ndarray
    shift: np.ndarray
    rms_m: dict[str, float]

    def to_ground(self, xy: np.ndarray) -> np.ndarray:
        return np.asarray(xy) @ self.turn.T + self.shift

    def degrees(self) -> float:
        return float(np.degrees(np.arctan2(self.turn[1, 0], self.turn[0, 0])))


def rigid(src: np.ndarray, dst: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The rotation and shift that bring points `src` closest to `dst`
    by least squares (Umeyama's method, without scaling)."""
    ms, md = src.mean(0), dst.mean(0)
    u, _, vt = np.linalg.svd((dst - md).T @ (src - ms))
    turn = u @ np.diag([1, np.sign(np.linalg.det(u @ vt))]) @ vt
    return turn, md - turn @ ms


def samples(ring: np.ndarray, step: float) -> np.ndarray:
    """Points spaced `step` apart around a closed ring."""
    line = LineString(np.vstack([ring, ring[:1]]))
    along = np.arange(int(line.length / step)) * step
    return np.array([line.interpolate(t).coords[0] for t in along])


def place(
    rings: dict[str, list[np.ndarray]],
    centroids: dict[str, np.ndarray],
    ground: dict[str, Polygon],
) -> Placement:
    """The rotation and shift that best fit a model's platforms
    (their `rings` and `centroids`, by OSM way) to OSM's outlines on the `ground`.

    It starts by fitting the centroids.
    Then each point of each platform's outline is matched
    to the nearest point of OSM's outline for that platform, and it fits again,
    `FIT_ITERATIONS` times (iterative closest point).
    The model is already to scale, so it isn't scaled."""
    ways = list(rings)
    model = {w: np.vstack([samples(r, MODEL_SAMPLE_M) for r in rings[w]]) for w in ways}
    osm = {
        w: samples(np.asarray(ground[w].exterior.coords)[:-1], OSM_SAMPLE_M)
        for w in ways
    }
    trees = {w: KDTree(osm[w]) for w in ways}
    turn, shift = rigid(
        np.array([centroids[w] for w in ways]),
        np.array([ground[w].centroid.coords[0] for w in ways]),
    )
    for _ in range(FIT_ITERATIONS):
        matched = [trees[w].query(model[w] @ turn.T + shift)[1] for w in ways]
        turn, shift = rigid(
            np.vstack([model[w] for w in ways]),
            np.vstack([osm[w][i] for w, i in zip(ways, matched, strict=True)]),
        )
    rms = {
        w: float(np.sqrt((trees[w].query(model[w] @ turn.T + shift)[0] ** 2).mean()))
        for w in ways
    }
    return Placement(turn, shift, rms)


def model_walks(
    m: StationModel, outlines: dict[str, list[tuple[float, float]]]
) -> tuple[list[tuple[str, str, WayOff]], Placement, list[str]]:
    """The ways between every pair of platforms, in both directions,
    along a model's floors, stairs, and escalators (`model_graph`).

    For each point where a step leaves the first platform,
    this takes the quickest walk from there to anywhere on the second,
    found by searching back from all of the second's points at once.
    Each way records that point's position along the first platform,
    using the model's fit to OSM (`place`).
    Ways never the quickest from any spot along the first platform
    are dropped (`useful`).
    Also returns the fit and the flights joined to no floor."""
    model = json.loads((TABLES / m.file).read_text())
    floors = model_floors(model)
    graph, unjoined = model_graph(model, floors, dict(m.escalators), m.stairs)
    origin = outlines[m.platforms[0][1]][0]
    ground = {w: ground_outline(o, origin) for w, o in outlines.items()}
    axes = {w: PlatformAxis.of(g) for w, g in ground.items()}
    curves = {c["name"]: c for c in model["curves"]}
    placement = place(
        {w: [np.array(r)[:, :2] for r in curves[c]["rings"]] for c, w in m.platforms},
        {w: np.array(floors[c].shape.centroid.coords[0]) for c, w in m.platforms},
        ground,
    )
    backward = graph.matrix().T.tocsr()
    secs = graph.secs()
    out = []
    for (a_curve, a), (b_curve, b) in permutations(m.platforms, 2):
        dist, toward, _ = dijkstra(
            backward,
            indices=np.nonzero(graph.floor == b_curve)[0],
            min_only=True,
            return_predecessors=True,
        )
        leaving = np.nonzero(
            (graph.floor[graph.src] == a_curve) & (graph.floor[graph.dst] != a_curve)
        )[0]
        total = secs[leaving] + dist[graph.dst[leaving]]
        ways_off = []
        for start in np.unique(graph.src[leaving]):
            mine = graph.src[leaving] == start
            first = leaving[mine][np.argmin(total[mine])]
            if not np.isfinite(total[mine].min()):
                continue
            path = [int(graph.dst[first])]
            while toward[path[-1]] >= 0:
                path.append(int(toward[path[-1]]))
            walk = graph.walk(np.r_[first, graph.steps(np.array(path))])
            spot = axes[a].along(placement.to_ground(graph.points[start, :2]))
            ways_off.append(WayOff(walk, float(spot), axes[a].length))
        out.extend((a, b, w) for w in useful(ways_off))
    return out, placement, unjoined


@dataclass(frozen=True, slots=True)
class AccessGraph:
    """`model_graph` over every floor of a model, including those outside
    the fare gates.
    The only way between inside and outside is through the gates.
    `gate` marks the steps that go through one."""

    graph: ModelGraph
    gate: np.ndarray

    def secs(self) -> np.ndarray:
        return self.graph.secs() + GATE_S * self.gate

    def matrix(self) -> csr_matrix:
        n = len(self.graph.points)
        return csr_matrix((self.secs(), (self.graph.src, self.graph.dst)), (n, n))

    def walk(self, steps: np.ndarray) -> tuple[Walk, int]:
        """The walk along `steps`, and the number of gates it goes through."""
        return self.graph.walk(steps), int(self.gate[steps].sum())


def access_graph(m: StationModel, model: dict[str, Any]) -> AccessGraph:
    """The grid, stairs, and escalators of every floor (`model_graph`),
    with no step between outside and inside the fare gates except through a gate.
    A gate is a mesh in `GATE_COLLECTIONS` or one of `m.gates`,
    and it adds a step in each direction
    between the nearest points on either side of it."""
    floors = model_floors(model, unpaid=True, drawn=m.drawn)
    g, _ = model_graph(model, floors, dict(m.escalators), m.stairs)
    outside = np.array([m.is_unpaid(f) for f in g.floor])
    keep = outside[g.src] == outside[g.dst]
    src, dst, part = [g.src[keep]], [g.dst[keep]], [g.part[keep]]
    tree = KDTree(g.points[:, :2])
    gates = 0
    for mesh in model["meshes"]:
        if mesh.get("unapplied") or not (
            mesh["name"] in m.gates
            or any(c in GATE_COLLECTIONS for c in mesh["collections"])
        ):
            continue
        lo, hi = np.array(mesh["min"]), np.array(mesh["max"])
        middle = (lo[:2] + hi[:2]) / 2
        reach = float(np.linalg.norm(hi[:2] - lo[:2]) / 2 + FLIGHT_REACH_M)
        near = np.array(tree.query_ball_point(middle, reach), int)
        near = near[abs(g.points[near, 2] - lo[2]) < FLIGHT_DZ_M]
        sides = [near[outside[near] == side] for side in (True, False)]
        if not all(len(s) for s in sides):
            continue
        a, b = (
            int(s[np.argmin(np.linalg.norm(g.points[s, :2] - middle, axis=1))])
            for s in sides
        )
        src += [np.array([a, b])]
        dst += [np.array([b, a])]
        part += [np.zeros(2, int)]
        gates += 2
    s, d, p = np.concatenate(src), np.concatenate(dst), np.concatenate(part)
    gate = np.r_[np.zeros(len(s) - gates, bool), np.ones(gates, bool)]
    # Sorted by `(src, dst)` with no duplicates, as `ModelGraph` requires.
    n = len(g.points)
    _, first = np.unique(s * n + d, return_index=True)
    s, d, p, gate = s[first], d[first], p[first], gate[first]
    length = np.linalg.norm(g.points[s] - g.points[d], axis=1)
    return AccessGraph(ModelGraph(g.points, g.floor, s, d, length, p), gate)


@dataclass(frozen=True, slots=True)
class AccessWalk:
    """A walk through `gates` fare gates between a street entrance,
    at the MTA's `lat` and `lon` for it,
    and a platform (by OSM way) of a GTFS station.
    With `into`, it goes in from the street to the quickest spot on the platform,
    where riders board.
    Otherwise it goes out, from one way off the platform, `off`."""

    station: str
    platform: str
    lat: str
    lon: str
    into: bool
    off: WayOff
    gates: int

    def row(self) -> tuple[float | str, ...]:
        return (
            self.station,
            self.platform,
            self.lat,
            self.lon,
            "in" if self.into else "out",
            *self.off.walk.row(),
            self.gates,
            *self.off.row()[len(PARTS) :],
        )


def entrances(
    m: StationModel, g: ModelGraph, placement: Placement, origin: tuple[float, float]
) -> dict[tuple[str, str], np.ndarray]:
    """The points for each of the MTA's entrances to the station
    (from `access.TABLE`, keyed by `lat` and `lon`).
    They are all the points on the model's street floors
    whose flights down start within `ENTRANCE_M` of the entrance."""
    lon0, lat0 = origin
    east_m = 111_320 * np.cos(np.radians(lat0))
    with access.TABLE.open(newline="") as f:
        mta = [(r["lat"], r["lon"]) for r in csv.DictReader(f) if r["name"] == m.name]
    mta_ground = np.array(
        [
            ((float(lon) - lon0) * east_m, (float(lat) - lat0) * 110_540)
            for lat, lon in mta
        ]
    )
    out: dict[tuple[str, str], list[int]] = defaultdict(list)
    for name in sorted({f for f in g.floor if "street" in f}):
        on = g.floor == name
        tops = g.src[on[g.src] & ~on[g.dst] & (g.part != 0)]
        if not len(tops):
            continue
        at = placement.to_ground(g.points[tops, :2]).mean(0)
        off = np.linalg.norm(mta_ground - at, axis=1)
        nearest = int(np.argmin(off))
        if off[nearest] > ENTRANCE_M:
            print(f"  {name}: no MTA entrance within {ENTRANCE_M} m")
            continue
        out[mta[nearest]] += list(np.nonzero(on)[0])
    return {e: np.array(points) for e, points in out.items()}


def model_access(
    m: StationModel, outlines: dict[str, list[tuple[float, float]]]
) -> list[AccessWalk]:
    """The walks between each street entrance and each platform of a model,
    along its floors, stairs, escalators, and fare gates (`access_graph`),
    fitted to OSM as in `model_walks`.

    - In: the quickest walk from the street to anywhere on the platform.
    - Out: for each point where a step leaves the platform,
      the quickest walk from there to the street,
      with that point's position along the platform.
      Ways never the quickest from any spot along the platform
      are dropped (`useful`)."""
    model = json.loads((TABLES / m.file).read_text())
    ag = access_graph(m, model)
    g = ag.graph
    origin = outlines[m.platforms[0][1]][0]
    ground = {w: ground_outline(o, origin) for w, o in outlines.items()}
    axes = {w: PlatformAxis.of(gr) for w, gr in ground.items()}
    paid = model_floors(model)
    curves = {c["name"]: c for c in model["curves"]}
    placement = place(
        {w: [np.array(r)[:, :2] for r in curves[c]["rings"]] for c, w in m.platforms},
        {w: np.array(paid[c].shape.centroid.coords[0]) for c, w in m.platforms},
        ground,
    )
    stations = dict(m.stations)
    forward = ag.matrix()
    backward = forward.T.tocsr()
    secs = ag.secs()
    out = []
    for (lat, lon), street in entrances(m, g, placement, origin).items():
        dist, came, _ = dijkstra(
            forward, indices=street, min_only=True, return_predecessors=True
        )
        toward_dist, toward, _ = dijkstra(
            backward, indices=street, min_only=True, return_predecessors=True
        )
        for curve, way in m.platforms:
            on = np.nonzero(g.floor == curve)[0]
            end = int(on[np.argmin(dist[on])])
            path = [end]
            while came[path[-1]] >= 0:
                path.append(int(came[path[-1]]))
            walk, gates = ag.walk(g.steps(np.array(path[::-1])))
            into = WayOff(walk)
            out.append(AccessWalk(stations[way], way, lat, lon, True, into, gates))
            leaving = np.nonzero((g.floor[g.src] == curve) & (g.floor[g.dst] != curve))[
                0
            ]
            total = secs[leaving] + toward_dist[g.dst[leaving]]
            ways_off = {}
            for start in np.unique(g.src[leaving]):
                mine = g.src[leaving] == start
                if not np.isfinite(total[mine].min()):
                    continue
                first = leaving[mine][np.argmin(total[mine])]
                path = [int(g.dst[first])]
                while toward[path[-1]] >= 0:
                    path.append(int(toward[path[-1]]))
                walk, gates = ag.walk(np.r_[first, g.steps(np.array(path))])
                spot = axes[way].along(placement.to_ground(g.points[start, :2]))
                ways_off[WayOff(walk, float(spot), axes[way].length)] = gates
            out.extend(
                AccessWalk(stations[way], way, lat, lon, False, w, ways_off[w])
                for w in useful(list(ways_off))
            )
    return out


@app.command()
def lidar_access(
    out: Annotated[
        Path,
        Option(help="Where to write the entrance-to-platform walks, for `raptor`"),
    ] = DEFAULT_ACCESS_OUT,
) -> None:
    """Measure walks between each modeled station's street entrances and platforms
    using Sabrina Mielke's 3D models."""
    extract = fetch_extract()
    rows = []
    for model in MODELS:
        handler = Outlines({int(w[1:]) for _, w in model.platforms})
        handler.apply_file(str(extract), locations=True)
        ws = model_access(model, handler.outlines)
        print(f"{model.name}: {len(ws)} walks")
        rows.extend(
            (*w.row(), model.name)
            for w in sorted(
                ws,
                key=lambda w: (w.platform, w.lat, w.lon, not w.into, w.off.along or 0),
            )
        )
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "station",
                "platform",
                "lat",
                "lon",
                "way",
                "metres",
                "stairs_up_m",
                "stairs_down_m",
                "escalator_up_m",
                "escalator_down_m",
                "gates",
                "along_m",
                "platform_m",
                "name",
            ]
        )
        w.writerows(rows)


@app.command()
def lidar_walks(
    out: Annotated[
        Path, Option(help="Where to write the walks between platforms, for `raptor`")
    ] = DEFAULT_OUT,
) -> None:
    """Measure walks between each mapped station's platforms
    using Sabrina Mielke's LiDAR maps and 3D models."""
    extract = fetch_extract()
    rows = []
    for m in MAPS:
        conns, proj, axes = connectors(m, extract)
        print(
            f"{m.name}: fit to OSM within {proj.rms_px:.0f} px RMS, "
            f"{len(conns)} connectors, pieces {json.dumps(proj.pieces)}"
        )
        for c in conns:
            if c.flight:
                print(
                    f"  {c.way} {c.kind} at ({c.east:.0f}, {c.north:.0f}) m: "
                    f"rises {c.flight.rise:.2f} m over {c.flight.run:.2f} m"
                )
        if m.corridors:
            img = load_map(m)
            ws = corridor_walks(
                m,
                img,
                split_by_colour(img, m),
                proj,
                axes,
                Flights(m, img, proj),
                typical_flight(conns),
            )
        else:
            ws = walks(m, conns, axes)
        # Sort them, because set ordering puts Court Sq's platforms
        # in a different order each run.
        rows.extend(
            (a, b, *w.row(), m.name)
            for a, b, w in sorted(ws, key=lambda t: (*t[:2], t[2].along or 0))
        )
    for model in MODELS:
        handler = Outlines({int(w[1:]) for _, w in model.platforms})
        handler.apply_file(str(extract), locations=True)
        ws, placement, unjoined = model_walks(model, handler.outlines)
        rms = ", ".join(f"{w} {r:.2f} m" for w, r in placement.rms_m.items())
        print(
            f"{model.name}: fit to OSM turned {placement.degrees():.2f} degrees, "
            f"within RMS {rms}; flights joined to no floor: {', '.join(unjoined)}"
        )
        rows.extend(
            (a, b, *w.row(), model.name)
            for a, b, w in sorted(ws, key=lambda t: (*t[:2], t[2].along or 0))
        )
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
                "station",
            ]
        )
        w.writerows(rows)

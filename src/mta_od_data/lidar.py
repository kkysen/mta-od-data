"""Walks between a station's platforms, measured off Sabrina Mielke's LiDAR station maps
(CC BY-SA 4.0, https://commons.wikimedia.org/wiki/User:Sjmielke),
for `raptor`'s transfers, over any other source (`raptor/lidar_walks.csv`).

Each map's main view is a parallel projection of the station,
traced from iPhone LiDAR scans:
a point on the ground lands at `A @ (east, north) + b`,
raised up the page by its depth, an offset a platform.
`A` and the offsets are fitted to OSM's outlines of the platforms,
matching each platform's full-width ends on the map to its outline's;
the forked tips past them, back of house, are left out.
A level ground plane viewed from above at an angle fits as well as any affine map,
so the fit is the view, not a distortion of it.

Along each platform, the stairs and escalators touching it are found by color:
gray steps, black escalators, wider than the map's dashed drop lines.
Each meets the platform at its bottom, the end of it lowest on the page.
Stairs off the N/Q/R/W rise to the upper mezzanine, and off the 7 to the lower;
the 1/2/3's go both ways, so theirs were read one by one
(`lidar_maps/times_sq_123_connectors.csv`).

Each stair and escalator drawn whole is measured to scale (`Flights`):
how far it rises, and runs on the level.

A walk between two platforms is the quickest over a connector off each
reaching mezzanines: the straight line between where they meet the platforms,
and how far up and down stairs and escalators along their slopes,
which `raptor` times by its speeds (`raptor/src/lidar.rs`).
Where corridors are long and bent, like Court Sq's,
a walk instead follows the map's floors (`corridor_walks`).
Each way off the first platform is kept, the quickest from each connector,
with where along the platform it leaves,
but those never the quickest from any spot along it (`useful`),
for `raptor` to spread riders along the train (`raptor/src/cars.rs`).

Where she published no map but shared the 3D Blender model she drew it from,
as 14 St-Union Sq's, walks follow the model's floors (`model_walks`),
from its extract (`lidar_model`), fitted to OSM's platforms by turning and moving it,
as it's to scale in metres.
A model also gives walks between each street entrance and each platform
(`model_access`, `raptor/lidar_access.csv`),
through the fare gates, on floors outside them too,
for `raptor`'s walks on the streets between stations (`raptor/src/walks.rs`).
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

# The maps are huge, and trusted.
Image.MAX_IMAGE_PIXELS = None

MAPS_DIR = DATA / "station-maps-lidar"
TABLES = Path(__file__).parent / "lidar_maps"
DEFAULT_OUT = Path(__file__).parents[2] / "raptor" / "lidar_walks.csv"
DEFAULT_ACCESS_OUT = Path(__file__).parents[2] / "raptor" / "lidar_access.csv"
CACHE = Path(__file__).parents[2] / "target" / "lidar"

# `raptor`'s default speeds (`raptor/assign.json5`), in metres a second,
# to pick the quickest pair of connectors; stairs and escalators along their slopes.
MPH = 0.44704
WALK_M_PER_S = 3.0 * MPH
STAIRS_UP_M_PER_S = 1.1 * MPH
STAIRS_DOWN_M_PER_S = 1.6 * MPH
ESCALATOR_UP_M_PER_S = 1.3 * MPH
ESCALATOR_DOWN_M_PER_S = 1.6 * MPH
# The maps are read at a quarter of their size: a pixel is still under 10 cm.
REDUCE = 4
# Rows of a full-size map copied at a time into its memory-mapped copy.
FULL_STRIP_ROWS = 1024
# How far apart, across them, a color's platforms at one station are
# on the reduced map, at most.
MAX_ISLAND_SPREAD = 400
# How near two platforms floor can be, on the reduced map, and still join them.
CONTACT_PX = 6
# A stair or escalator's whole drawing, on the reduced map, at most:
# any bigger is joined to a floor.
FLIGHT_MAX_PX = 20_000
# Smaller is a mark on a floor, like a stair's tread.
FLIGHT_MIN_PX = 1_000
# How strongly a stair's brightness repeats at its steps' spacing, at least,
# to count them.
STEP_SCORE_MIN = 30
# Measured slopes believed, in degrees: stairs are about 30,
# and escalators 30 but flatter overall for their landings.
STAIR_SLOPE = (25, 38)
ESCALATOR_SLOPE = (20, 34)
ESCALATOR_RISE_MIN = 2.0
# A flight's rise where none is measured at a station, in metres,
# the median measured here, as `raptor`'s `LEVEL_RISE_M`, and its run, at 30 degrees.
DEFAULT_RISE = 3.3
DEFAULT_RUN = DEFAULT_RISE * 3**0.5
# How near, on the full-size map, a stair found by color is to a table's,
# at most, to be the same.
MATCH_PX = 300
# A way off a platform this little slower than another from anywhere isn't kept.
USEFUL_SECS = 2.0
# A walk this near a flight, on the reduced map, takes it, or the one beside it.
ALONGSIDE_PX = 12
# ... along at least this share of its length.
TAKEN_SHARE = 0.25
# Paid floors are gray darker than this; lighter gray is outside the gates.
PAID_MAX = 200
# A stair's lighter treads, on an exploded map.
TREAD_MAX = 215
# Dashed drop lines' gray, about 186, on maps drawing levels apart.
DASH_GRAY = (175, 200)
# On the reduced map: the gap between one dash and the next, at most,
# how many dashes a drop line has, at least,
# and how near its ends are to the floors they join, at most.
DASH_GAP_PX = 40
DASHES_MIN = 3
DASH_REACH_PX = 25
# A model's floors named with these are outside the fare gates.
OUTSIDE = ("outside", "street")
# On a 3D model, in metres: floors are walked over a grid of points this far apart,
# each joined to those this near it and this little above or below it.
GRID_M = 0.5
NEIGHBOUR_M = 0.75
LEVEL_DZ_M = 0.25
# A stair or escalator's bottom and top join the nearest floor point this near them
# on the level, and this near the height of its lowest or highest point.
FLIGHT_REACH_M = 2.5
FLIGHT_DZ_M = 0.6
# Through a fare gate or turnstile, a tap and a push, as `raptor` times them.
GATE_S = 3.0
# A model's meshes that are fare gates and turnstiles.
GATE_COLLECTIONS = ("Ticket gates", "Spin gates")
# How near the MTA's coordinates for an entrance its street stairs are, at most.
ENTRANCE_M = 8.0
# How far apart outlines are sampled to fit a model to OSM: the model's and OSM's.
MODEL_SAMPLE_M = 1.0
OSM_SAMPLE_M = 0.5
FIT_ITERATIONS = 50


@dataclass(frozen=True, slots=True)
class MapPlatform:
    """A platform on a map: its OSM way, its color on the map, and its group,
    the platforms drawn at one depth together."""

    way: str
    color: str
    group: str
    level: int
    # The mezzanine level every connector off it reaches, if all reach one.
    reaches: int | None
    # Whether to fit the projection to it: not where the map grays out part of it
    # that OSM maps whole.
    fit: bool = True


@dataclass(frozen=True, slots=True)
class StationMap:
    name: str
    file: str
    # Rows of the full-size map holding the main view, not its insets.
    main_rows: int
    platforms: tuple[MapPlatform, ...]
    # Connectors read one by one, for platforms whose `reaches` is `None`.
    table: str | None
    # Whether walks follow the map's floors (`corridor_walks`),
    # not a straight line between connectors, where corridors are long and bent.
    corridors: bool = False
    # Whether the map draws levels apart, joined by dashed drop lines,
    # which `corridor_walks` then follows up from each stair's top.
    exploded: bool = False
    # Fare-controlled areas apart from the station's main one, as `(name, x_min)`:
    # a connector meeting its platform right of `x_min` on the full-size map reaches
    # the first that it's right of.
    # A walk only joins two connectors reaching one area.
    side_areas: tuple[tuple[str, float], ...] = ()
    # Whether a color's platforms are drawn end to end, staggered along one line,
    # as Port Authority's, so told apart along it, not across.
    end_to_end: bool = False
    # The drop lines' grays, darker where drawn behind something translucent.
    dash_gray: tuple[int, int] = DASH_GRAY
    # Whether floor drawn across a group's platforms is cut, as Bryant Pk's
    # 42 St Connection, drawn over its B/D/F/M, is on another level;
    # not where platforms drawn end to end have stairs between them.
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
    # The N/Q/R/W's and 1/2/3's south ends each have stairs up to their own
    # mezzanine at 40 St, not joined to the rest inside the gates.
    side_areas=(("40 St & Broadway", 13_000), ("40 St & 7 Av", 10_500)),
)
NEVINS_ST = StationMap(
    name="Nevins St",
    file="Nevins St (NYC subway station map).png",
    main_rows=3000,
    # Two islands, each a direction's local and express, one level,
    # joined by an underpass from openings in each.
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
        # The map grays out the G platform's closed south end; OSM maps it whole.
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
    # Levels are OSM's: two islands under one long mezzanine.
    # The passage to Times Sq runs off the map's edge, so isn't measured.
    platforms=(
        MapPlatform("w513706052", "blue", "ace", -2, None),
        MapPlatform("w719086603", "blue", "ace", -2, None),
    ),
    table=None,
    corridors=True,
    exploded=True,
    end_to_end=True,
    # Darker behind the translucent bus terminal drawn over the mezzanine.
    dash_gray=(170, 200),
    cut_across=False,
)
MAPS = (TIMES_SQ, NEVINS_ST, COURT_SQ, BRYANT_PK, PORT_AUTHORITY)


@dataclass(frozen=True, slots=True)
class StationModel:
    name: str
    # Its extract, in `lidar_maps/`.
    file: str
    # Each platform's curve in the model, and its OSM way.
    platforms: tuple[tuple[str, str], ...]
    # Each escalator's mesh, and whether it runs up; other flights are stairs,
    # meshes named `stairs ...`,
    escalators: tuple[tuple[str, bool], ...]
    # and these.
    stairs: tuple[str, ...] = ()
    # Each platform's GTFS station, by its OSM way, for its entrances' walks.
    stations: tuple[tuple[str, str], ...] = ()
    # Floors outside the fare gates, besides those named `outside` or `street`.
    unpaid: tuple[str, ...] = ()
    # Curves with modifiers left unapplied that are floors as they are.
    drawn: tuple[str, ...] = ()
    # Meshes standing in for fare gates the model leaves out.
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
    # Which way escalators side by side run is assumed, not checked:
    # the right one, standing at the bottom facing up, runs up.
    # The model's frame is right-handed, z up, and its fit to OSM doesn't mirror it,
    # so facing up the L's, toward +x, the right one is toward -y: 2, at y -35.7 m.
    # At the 14 St east exit's north side, of three side by side,
    # the right one facing up toward the east-southeast, 1, runs up,
    # and the left one, 3, down;
    # the middle one is taken as stairs,
    # as SubwayNut describes two escalators and a wide staircase there.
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
    # Passages from the street stairs to the gates, at their own heights.
    unpaid=("L-skinny corr exit", "15St corridor exit plat"),
    # Its street floor, its stairs' landings cut from it.
    drawn=("SW pavilion street",),
    # The 15 St entrance's high turnstiles, in and out
    # (https://subwaynut.com/ct/union_sqn4/, and the MTA lets riders in there),
    # where the model has only an emergency door, with a ticket machine outside it.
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
            # The E/F's blue and orange stripes, joined.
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
    so cropping a flight reads only its part:
    a PNG decodes only whole, 2.5 GB for Port Authority's in PIL,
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
    """`img`'s pixels in `box`, `(left, top, right, bottom)`, black past its edges,
    as PIL crops."""
    x0, y0, x1, y1 = box
    out = np.zeros((y1 - y0, x1 - x0, img.shape[2]), img.dtype)
    h, w = img.shape[:2]
    cx0, cy0, cx1, cy1 = max(x0, 0), max(y0, 0), min(x1, w), min(y1, h)
    if cx0 < cx1 and cy0 < cy1:
        out[cy0 - y0 : cy1 - y0, cx0 - x0 : cx1 - x0] = img[cy0:cy1, cx0:cx1]
    return out


def axis(pts: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Mean, principal axis (pointing right),
    and cross axis (pointing down the page)."""
    mean = pts.mean(0)
    _, _, vt = np.linalg.svd(pts - mean, full_matrices=False)
    return mean, vt[0] * np.sign(vt[0][0]), vt[1] * np.sign(vt[1][1])


def full_width_ends(pts: np.ndarray, step: float) -> np.ndarray:
    """The two ends of a platform's full-width part, on its centerline."""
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
    """Each platform's pixels, in full-size map coordinates:
    the largest pieces of its color, as many as it has platforms,
    told apart across their shared axis by 2-means."""
    out = {}
    for color in dict.fromkeys(p.color for p in m.platforms):
        ways = [p.way for p in m.platforms if p.color == color]
        mask = colour_mask(img, color)
        lab, n = ndimage.label(ndimage.binary_closing(mask, iterations=3))
        sizes = ndimage.sum(mask, lab, range(1, n + 1))
        biggest = np.argsort(-sizes)[:10] + 1
        # Pieces at least a fifth the biggest, along its line:
        # one platform split by what's drawn over it,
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
        # Matched to ways by the fit, which tries each order.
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
    """An outline in metres east and north of `origin`."""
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
    # Which map piece is which way.
    pieces: dict[str, str]

    def to_ground(self, pxy: np.ndarray, group: str) -> np.ndarray:
        return np.linalg.solve(
            self.a, np.asarray(pxy) - self.b - [0, self.offsets[group]]
        )


def fit(
    m: StationMap, pieces: dict[str, np.ndarray], ground: dict[str, np.ndarray]
) -> Projection:
    """The projection fitting the platforms' full-width ends best,
    over each way to match the pieces of a color to its ways
    and each piece's ends to its outline's."""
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
    """Each stair or escalator touching a platform, by kind,
    where its bottom meets the platform, in full-size map coordinates,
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
    # Dashed drop lines are thin; stairs are wide.
    conn = ndimage.binary_opening((steps | black)[y, x], np.ones((4, 4)))
    lab, n = ndimage.label(conn)
    out = []
    for i in range(1, n + 1):
        si, ti = np.nonzero(lab == i)
        if len(si) < 150 or si.max() - si.min() < 12 or ti.max() < above - 2:
            continue
        # A translucent elevator shaft is lighter gray than stairs.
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
    """A stair or escalator's climb, measured to scale off a map, in metres:
    `run` on the level, along its platform, and `rise` straight up."""

    run: float
    rise: float
    # Drawn from its bottom to its top, in px on the full-size map, where measured.
    page: tuple[float, float] = (0.0, 0.0)


class Flights:
    """Measures each whole stair and escalator drawn in a map's main view.

    The view is to scale: a step on the level along a platform lands at `A @ u`,
    and a step straight up at `v` px a metre up the page,
    `v` from `A`'s foreshortening, as a tilted orthographic view's.
    So a vector drawn along a flight splits into its run and rise.

    A stair's drawn steps are larger and fewer than real ones, about 9.5 in by 16.5 in,
    but each flight is to scale as a whole.
    Its riser faces are the lighter of its two grays (Otsu's split);
    the count is the median of the faces each of 9 lines along its run crosses,
    checked against its length along the run over the steps' spacing.
    A step is the median vector between neighbouring faces' centroids.
    An escalator has no steps to count, so its rise is from its two ends:
    the flat landings at either end add only run, not rise."""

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
        """The whole component under `px`, on the reduced map, at full size."""
        ids = np.bincount(lab[px[:, 1], px[:, 0]])
        ids[0] = 0
        if not ids.any():
            return None
        ys, xs = np.nonzero(lab == ids.argmax())
        # Joined to a floor, not a flight on its own.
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
        """A vector drawn along a flight, split into its run on the level
        that's `axis_page` on the page, and its rise."""
        u = np.linalg.solve(self.a, axis_page)
        u /= np.linalg.norm(u)
        run, rise = np.linalg.solve(np.column_stack([self.a @ u, [0, -self.v]]), p)
        if rise < 0:
            p = -p
        return Flight(abs(float(run)), abs(float(rise)), (float(p[0]), float(p[1])))

    def run_across(self, edge: np.ndarray) -> np.ndarray:
        """The run on the page of a stair whose risers' edges are drawn along `edge`:
        a riser's edge is level, so the run is square to it on the ground."""
        w = np.linalg.solve(self.a, edge)
        return self.a @ np.array([-w[1], w[0]])

    def measure(
        self, kind: str, px: np.ndarray, axis_page: np.ndarray | None
    ) -> Flight | None:
        if kind == "escalator":
            return self.escalator(px, axis_page)
        return self.stair(px, axis_page)

    def stair(self, px: np.ndarray, axis_page: np.ndarray | None) -> Flight | None:
        """The stair under `px`, its run along `axis_page`,
        or, if `None`, square to its risers on the ground."""
        a = self.crop(self.stairs, px)
        if a is None:
            return None
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        stair = (abs(r - g) < 12) & (abs(g - b) < 12) & (r > 90) & (r < 215)
        ys, xs = np.nonzero(stair)
        pts = np.stack([xs, ys], 1).astype(float)
        c = pts.mean(0)
        lum = a.mean(2)
        # The run is the direction brightness repeats along most strongly.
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
        # A flat floor drawn joined to its bottom or top makes it longer, never shorter.
        if risers < 3 or risers > span + 1.5:
            return None
        inner = faces & ndimage.binary_erosion(stair, iterations=12)
        lab, n = ndimage.label(inner)
        if n < 3:
            return None
        cents = np.array(ndimage.center_of_mass(inner, lab, range(1, n + 1)))[:, ::-1]
        cents = cents[np.argsort((cents - c) @ d)]
        diffs = np.diff(cents, axis=0)
        # Neighbouring faces a step apart, not broken pieces of one or two steps.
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
        """The escalator under `px`, its run along `axis_page`,
        or, if `None`, square on the ground to its ends' edges, which are level."""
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
            # Its ends' edges, pointed one way, weighted by length.
            e = (
                edges[ends]
                * np.where(edges[ends] @ np.array([-d[1], d[0]]) < 0, -1, 1)[:, None]
            )
            axis_page = self.run_across(e.sum(0))
        flight = self.split(p, axis_page)
        # Landings flatten it overall; a cut-off stub is too steep or too short.
        slope = np.degrees(np.arctan2(flight.rise, flight.run))
        ok = ESCALATOR_SLOPE[0] <= slope <= ESCALATOR_SLOPE[1]
        return flight if ok and flight.rise >= ESCALATOR_RISE_MIN else None


def otsu(hist: np.ndarray) -> int:
    """The level splitting `hist` into two classes most apart (Otsu's method)."""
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
    # Measured off the map, or `None` where its drawing is partly hidden.
    flight: Flight | None = None


def connectors(
    m: StationMap, extract: Path
) -> tuple[list[Connector], Projection, dict[str, PlatformAxis]]:
    """Each platform's stairs and escalators, the map's fit to OSM,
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
                    # Two flights with a landing between, or two stairs side by side,
                    # aren't one flight to measure.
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
    on the level, and up and down stairs and escalators along their slopes."""

    metres: float
    stairs_up: float = 0.0
    stairs_down: float = 0.0
    escalator_up: float = 0.0
    escalator_down: float = 0.0

    def secs(self) -> float:
        return (
            self.metres / WALK_M_PER_S
            + self.stairs_up / STAIRS_UP_M_PER_S
            + self.stairs_down / STAIRS_DOWN_M_PER_S
            + self.escalator_up / ESCALATOR_UP_M_PER_S
            + self.escalator_down / ESCALATOR_DOWN_M_PER_S
        )

    def climb(self, kind: str, levels: int, flight: Flight) -> Walk:
        """This walk, then `levels` flights like `flight`, up or down."""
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
    """`shape`, a hull or box, which is a line or point if its points are in one."""
    assert isinstance(shape, Polygon), shape.geom_type
    return shape


@dataclass(frozen=True, slots=True)
class PlatformAxis:
    """A platform's length, along its outline's longest side, in metres,
    from the end at `start`, in the direction `unit`."""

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
        t = np.asarray(outline.exterior.coords) @ unit
        return PlatformAxis(unit * t.min(), unit, float(t.max() - t.min()))

    def along(self, xy: np.ndarray) -> np.ndarray:
        """How far along it points `xy` are, clipped to its ends."""
        return np.clip((np.asarray(xy) - self.start) @ self.unit, 0, self.length)


@dataclass(frozen=True, slots=True)
class WayOff:
    """One way from one platform to another,
    leaving the first `along` its `length`, if known."""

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
    """`paths` but those never the quickest from any spot along the platform,
    within `USEFUL_SECS`: as quick to walk along to another and take it,
    as from a floor drawn all along a platform, like Court Sq's G."""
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
    """A station's median measured stair, for a connector not measured,
    or `DEFAULT_RISE` where none is."""
    measured = [c.flight for c in conns if c.flight and "escalator" not in c.kind]
    if not measured:
        return Flight(DEFAULT_RUN, DEFAULT_RISE)
    return Flight(
        float(np.median([f.run for f in measured])),
        float(np.median([f.rise for f in measured])),
    )


def levels_climbed(c: Connector, level: int, typical: Flight) -> int:
    """How many levels a connector climbs from its platform at `level`:
    to the level it reaches, or, for an escalator measured,
    as many as its rise is typical flights."""
    if "escalator" in c.kind and c.flight:
        n = max(1, round(c.flight.rise / typical.rise))
        return n if c.reaches > level else -n
    return c.reaches - level


def rideable(c: Connector, up: int, conns: list[Connector]) -> bool:
    """Whether `c` can be taken `up` levels, or down if negative.
    A lone escalator between a platform and an area runs up;
    of two or more, one runs each way, though which is unknown,
    so either way is taken."""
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
    """Every way between every two platforms, each way round,
    the quickest from each connector off the first to one off the second:
    the straight line between where they meet the platforms,
    and each connector's flight, as measured or the station's typical one,
    with typical stairs between the levels they reach;
    but those never the quickest from any spot along the first (`useful`)."""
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
    """The shortest walk between every two platforms along the map's floors:
    gray floors, stairs, and black escalators, not the platforms themselves,
    so a path can't jump between platforms drawn crossing over one another,
    nor along thin drop lines.
    Each step is measured on the ground through the projection,
    which a level's offset up the page doesn't change.
    It's searched from each stretch of floor touching the first platform in turn,
    for every way off it, each from that stretch's spot along it,
    and ends at any floor touching the second.
    Each stair the walk climbs whole is measured (`Flights.stair`),
    up or down by which way the walk takes it, and its drawn length is left off
    the walk on the level; it's climbed as one level of `typical` stairs if unmeasured.
    An escalator is one level of `typical` stairs, as its run's direction is unknown,
    up or down by which way the walk takes it up the page.
    A walk with no stairs found falls back on OSM's levels:
    as many as the platforms are apart,
    or one up and back down between platforms on one level."""
    r, g, b = (img[..., i].astype(np.int16) for i in range(3))
    grey = (abs(r - g) < 16) & (abs(g - b) < 16)
    # Paid floors are darker; light gray is outside the gates, or closed.
    dashes = grey & (r >= m.dash_gray[0]) & (r < m.dash_gray[1])
    paid = grey & (r < PAID_MAX)
    if m.exploded:
        paid &= ~dashes
    walkable = ndimage.binary_opening(paid, np.ones((3, 3)))
    if m.exploded:
        # A stair hanging down from a floor, across its lighter treads,
        # so it isn't cut into stripes apart from the floor, as at Port Authority.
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
    # Floor right by two platforms is where they're drawn crossing, not a way between.
    walkable &= near < 2
    # Floor drawn over a group's platforms and the gap between them,
    # like Bryant Pk's 42 St Connection, is on another level, not a way across.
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
        # Floor drawn touching a platform there may be a level up, like a passage
        # drawn past its end: a walk starts up one of its own stairs.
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
        # One drawn touching two platforms, as where Port Authority's are
        # drawn end to end, is the one's at its bottom, the end lowest on the page,
        # not a way between them.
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
        # How far along the platform as drawn, as a share of its length:
        # the same on the ground, in a parallel projection,
        # even for a platform not fitted.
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
    """A walk along `path`, nodes at `pxy` on the reduced map, `dist` metres along,
    up and down each stair and escalator it takes end to end, as measured,
    then as many `typical` stairs as are left of `levels` up, OSM's,
    or, with nothing measured on one level, one up and back down."""
    walk = Walk(float(dist[path[-1]]))
    risen = 0.0
    for kind, lab in (("stairs", flights.stairs), ("escalator", flights.escalators)):
        on = lab[pxy[path, 1], pxy[path, 0]]
        sizes = np.bincount(lab.ravel())
        for comp in np.unique(on[on > 0]):
            # Joined to a floor, so the floor, or too small to be a flight.
            if not FLIGHT_MIN_PX <= sizes[comp] <= FLIGHT_MAX_PX:
                continue
            # Alongside it, as by the stairs drawn beside an escalator,
            # joined to the floor, as at Court Sq, climbing as far.
            cy, cx = np.nonzero(lab == comp)
            near, _ = KDTree(np.stack([cx, cy], 1)).query(
                pxy[path], distance_upper_bound=ALONGSIDE_PX
            )
            i = np.nonzero(np.isfinite(near))[0]
            # On and off it, as one may be drawn passing over another.
            first, last = i.min(), i.max()
            flight = flights.measure(kind, pxy[path[first : last + 1]], None)
            if flight is None:
                continue
            page = np.array(flight.page)
            along = (pxy[path[last]] - pxy[path[first]]) * REDUCE @ page / (page @ page)
            # Only clipped a corner of it.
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
    """The steps between a map's walkable pixels, numbered by `idx`, -1 elsewhere:
    to each of their 8 neighbours, measured on the ground through the projection,
    and up each drop line in `drops` (`drop_lines`), timed by levels, not distance.
    Its own function so the steps' lists, a gigabyte or so at Port Authority,
    are freed once joined."""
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
    """Where a map drawing levels apart joins them: vertical dashed lines,
    each from a stair or escalator's top on one level up the page to the floor above.
    Each line's dashes are thin and upright, one under another a gap of `page` apart,
    or passing behind whatever's drawn between, like another platform;
    its ends join the walkable floor nearest them.
    Returns the floor pixels at each line's bottom and top, as `(ys, xs)` each."""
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
    """A model's floor: its outline, less any holes in it,
    and its plane, `z = a x + b y + c`, tilted for a slope or ramp."""

    name: str
    shape: BaseGeometry
    plane: np.ndarray

    def z(self, xy: np.ndarray) -> np.ndarray:
        return xy @ self.plane[:2] + self.plane[2]


def model_floors(
    model: dict[str, Any], unpaid: bool = False, drawn: tuple[str, ...] = ()
) -> dict[str, Floor]:
    """A model's floors inside the fare gates, by name, or with `unpaid` all of them:
    its curves but those outside them, named `outside` or `street`,
    and things with modifiers left unapplied, like trash cans, but those `drawn`.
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


# A walk's parts, as `Walk`'s fields, and the speeds `raptor` times them by.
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
    """Points on a model's floors, `(x, y, z)`, the floor each is on,
    and the one-way steps between them, sorted by `(src, dst)`:
    `length` metres along one part of a walk, `part`, an index into `PARTS`."""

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
        """The steps along `path`, a list of points."""
        n = len(self.points)
        return np.searchsorted(self.src * n + self.dst, path[:-1] * n + path[1:])

    def walk(self, steps: np.ndarray) -> Walk:
        parts = np.bincount(
            self.part[steps], weights=self.length[steps], minlength=len(PARTS)
        )
        return Walk(*(float(x) for x in parts))


def nearest_at(
    points: np.ndarray, tree: KDTree, xyz: list[float], z: float
) -> int | None:
    """The floor point nearest `xyz` on the level, within `FLIGHT_REACH_M`,
    of those within `FLIGHT_DZ_M` of `z`."""
    near = np.array(tree.query_ball_point(xyz[:2], FLIGHT_REACH_M), int)
    near = near[abs(points[near, 2] - z) < FLIGHT_DZ_M]
    if not len(near):
        return None
    return int(near[np.argmin(np.linalg.norm(points[near, :2] - xyz[:2], axis=1))])


def highest_under(
    points: np.ndarray, tree: KDTree, xyz: list[float], z: float
) -> int | None:
    """The highest floor point under `z`,
    within `FLIGHT_REACH_M` of `xyz` on the level."""
    near = np.array(tree.query_ball_point(xyz[:2], FLIGHT_REACH_M), int)
    near = near[points[near, 2] < z]
    return int(near[np.argmax(points[near, 2])]) if len(near) else None


def model_graph(
    model: dict[str, Any],
    floors: dict[str, Floor],
    escalators: dict[str, bool],
    stairs: tuple[str, ...] = (),
) -> tuple[ModelGraph, list[str]]:
    """A grid of points `GRID_M` apart on each floor, at its height,
    each a step from those within `NEIGHBOUR_M`, on its floor or another
    meeting it at about one height, as a ramp meets the floor at its bottom.
    Each stair's bottom and top, a mesh named `stairs ...` or one of `stairs`,
    join the floor nearest them at their heights,
    one step each way, the straight line between those points;
    an escalator's too, one way, but its top, which takes in its balustrade,
    joins the highest floor under it.
    Also returns the flights joined to no floor at an end,
    as those outside the gates."""
    pts = []
    names: list[str] = []
    for f in floors.values():
        x0, y0, x1, y1 = f.shape.bounds
        gx, gy = np.meshgrid(np.arange(x0, x1, GRID_M), np.arange(y0, y1, GRID_M))
        inside = contains_xy(f.shape, gx, gy)
        xy = np.stack([gx[inside], gy[inside]], 1)
        if not len(xy):
            # Narrower than the grid.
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
    # The quickest step between two points, as two flights may join the same ones.
    n = len(points)
    order = np.lexsort((length / PART_M_PER_S[p], s * n + d))
    _, first = np.unique((s * n + d)[order], return_index=True)
    keep = order[first]
    graph = ModelGraph(points, np.array(names), s[keep], d[keep], length[keep], p[keep])
    return graph, unjoined


@dataclass(frozen=True, slots=True)
class Placement:
    """A model's place on the ground, in metres east and north of an origin:
    turned by `turn` and moved by `shift`,
    and how far each platform's outline lands from OSM's, RMS, by way."""

    turn: np.ndarray
    shift: np.ndarray
    rms_m: dict[str, float]

    def to_ground(self, xy: np.ndarray) -> np.ndarray:
        return np.asarray(xy) @ self.turn.T + self.shift

    def degrees(self) -> float:
        return float(np.degrees(np.arctan2(self.turn[1, 0], self.turn[0, 0])))


def rigid(src: np.ndarray, dst: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The turn and shift taking points `src` nearest `dst`, least squares
    (Umeyama's method, without scaling)."""
    ms, md = src.mean(0), dst.mean(0)
    u, _, vt = np.linalg.svd((dst - md).T @ (src - ms))
    turn = u @ np.diag([1, np.sign(np.linalg.det(u @ vt))]) @ vt
    return turn, md - turn @ ms


def samples(ring: np.ndarray, step: float) -> np.ndarray:
    """Points `step` apart around a closed ring."""
    line = LineString(np.vstack([ring, ring[:1]]))
    along = np.arange(int(line.length / step)) * step
    return np.array([line.interpolate(t).coords[0] for t in along])


def place(
    rings: dict[str, list[np.ndarray]],
    centroids: dict[str, np.ndarray],
    ground: dict[str, Polygon],
) -> Placement:
    """The turn and shift best fitting a model's platforms, by way,
    their `rings` and `centroids`, to OSM's outlines on the `ground`:
    from the fit of their centroids, each platform's outline is matched,
    point by point, to the nearest of OSM's for it, and fitted again,
    `FIT_ITERATIONS` times (iterative closest points).
    The model is to scale, so isn't scaled."""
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
    """Every way between every two platforms, each way round,
    along a model's floors, stairs and escalators (`model_graph`):
    from each point on the first platform a step leaves it,
    the quickest walk from there to anywhere on the second,
    searched back from the second, from all its points at once,
    with that point's spot along the first, through the model's fit to OSM (`place`);
    but those never the quickest from any spot along the first (`useful`).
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
    """`model_graph` over every floor of a model, outside the fare gates too,
    crossing between them only through the gates: `gate` is which steps do."""

    graph: ModelGraph
    gate: np.ndarray

    def secs(self) -> np.ndarray:
        return self.graph.secs() + GATE_S * self.gate

    def matrix(self) -> csr_matrix:
        n = len(self.graph.points)
        return csr_matrix((self.secs(), (self.graph.src, self.graph.dst)), (n, n))

    def walk(self, steps: np.ndarray) -> tuple[Walk, int]:
        """The walk along `steps`, and how many gates it goes through."""
        return self.graph.walk(steps), int(self.gate[steps].sum())


def access_graph(m: StationModel, model: dict[str, Any]) -> AccessGraph:
    """Every floor's grid, stairs and escalators (`model_graph`),
    but no step across the fare line, outside to inside or back,
    but through a gate: a mesh of `GATE_COLLECTIONS`, or one of `m.gates`,
    each a step each way between the nearest points either side of it."""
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
    # Sorted by `(src, dst)`, once each, as `ModelGraph` is.
    n = len(g.points)
    _, first = np.unique(s * n + d, return_index=True)
    s, d, p, gate = s[first], d[first], p[first], gate[first]
    length = np.linalg.norm(g.points[s] - g.points[d], axis=1)
    return AccessGraph(ModelGraph(g.points, g.floor, s, d, length, p), gate)


@dataclass(frozen=True, slots=True)
class AccessWalk:
    """A walk between a street entrance, at the MTA's `lat` and `lon` for it,
    and a platform, by its OSM way, of a GTFS station:
    `into` it from the street, to wherever on it is quickest, where riders board,
    or out of it from one way off it, `off` it, by `gates` fare gates."""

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
    """The points of each of the MTA's entrances to the station
    (`access.TABLE`, by its `lat` and `lon`):
    its street floors', those whose flights down land within `ENTRANCE_M` of it."""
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
    """Every walk between each street entrance and each platform of a model,
    along its floors, stairs, escalators and fare gates (`access_graph`),
    fitted to OSM as for `model_walks`:
    in, the quickest from the street to anywhere on the platform;
    out, from each point on the platform a step leaves it,
    the quickest from there to the street, with that point's spot along it,
    but those never the quickest from any spot along it (`useful`)."""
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
        Path, Option(help="Walks between entrances and platforms, for `raptor`")
    ] = DEFAULT_ACCESS_OUT,
) -> None:
    """Measure walks between each modeled station's street entrances and platforms
    off Sabrina Mielke's 3D models."""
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
        Path, Option(help="Walks between platforms, for `raptor`")
    ] = DEFAULT_OUT,
) -> None:
    """Measure walks between each mapped station's platforms
    off Sabrina Mielke's LiDAR maps and 3D models."""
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
        # Sorted, as sets order Court Sq's platforms differently each run.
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

"""Which physical platform each route's trains stop at,
from OpenStreetMap's NYC Subway route relations
(© OpenStreetMap contributors, under the ODbL: https://www.openstreetmap.org/copyright).

GTFS lists each station's directions (`127N`, `127S`), not its platforms.
An island platform serves both directions,
and an express station has two platforms in each direction.
OSM maps each platform, and each route has relations there,
one for each direction and service pattern (the PTv2 scheme).
A relation lists its stops in order, each followed by its platform.
Each relation's stops are matched to the nearest GTFS stop that its route serves.
So each stop a route makes, together with the stops before and after it,
maps to the platform where the train stops.
This distinguishes the express and local platforms of one route and direction,
and it handles a route whose trains use different platforms depending on how they run,
like the 2 uptown at 34 St-Penn Station,
which runs express by day and local late at night.
Where relations differ,
the one matching more of the trains in the GTFS feeds wins.

A GTFS feed and OSM's relations can disagree on a route's stops,
for example because a station is closed or OSM doesn't have a reroute.
Then a stop's platform is taken from the first of these:

1. The same route at that stop with the same next stop.
2. The same route at that stop with the same previous stop.
3. The same route at that stop in that direction.
4. Any route at that stop in that direction.
5. `UNLISTED`, for platforms that OSM outlines but no relation lists.

If several platforms match, it's the one with the most trains.

`platform_areas.csv` has the area of each platform's OSM outline,
used to work out how crowded the platform is.
Every platform a route relation lists is mapped as a closed way,
except Elmhurst Av's northbound platform, which is a multipolygon relation,
and 66 St's, which is a line. Those get no area.
A few platforms are mapped in pieces,
which a relation lists one after another following the stop.
Newkirk Plaza's southbound platform, for example, is in four pieces.
Such a platform is identified by its first piece,
and its area is the total of all its pieces.

`stacked_platforms.csv` lists platforms stacked directly over one another:
on different levels (by OSM's `level`)
and overlapping by at least half of the smaller one.
For OSM transfers, they are a flight of stairs apart for each level between them.
For example, 7 Av's platforms on 53 St are one level apart, and W 4 St's are two.
59 St-Columbus Circle's 1 and A/B/C/D platforms don't count,
since they cross at an angle,
and neither does the 7 at 74 St-Broadway, which is on the el.

OSM is read from Geofabrik's New York extract,
because the Overpass API's public servers were too busy to answer.
The subway is cut from the extract once (`subway_map`).
The stops of each GTFS feed's trips are also read once and cached (`feed_stops`).
"""

import csv
from collections import Counter, defaultdict
from contextlib import suppress
from dataclasses import dataclass
from functools import cache
from hashlib import sha256
from itertools import pairwise
from math import cos, hypot, radians
from pathlib import Path
from typing import Annotated
from zipfile import ZipFile

import osmium
from osmium import FileProcessor
from osmium.filter import TagFilter
from osmium.osm import NODE, WAY, Node, Relation, Way
from shapely import STRtree, union_all
from shapely.geometry import Polygon
from shapely.geometry.base import BaseGeometry
from typer import Option, Typer

from mta_od_data import DATA
from mta_od_data.artifacts import CACHE, cached, cached_value, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.downloads import gtfs_feeds, release_asset
from mta_od_data.osm_cuts import cut_subway
from mta_od_data.ridership.service import stop_directions, trip_stops

app = Typer()

# Geofabrik's New York extract of the 1st of a month,
# pinned so every checkout builds from the same map.
# Moving to a newer extract means changing both of these lines.
EXTRACT = "new-york-261101.osm.pbf"
EXTRACT_SHA256 = "08e1f52bbb7c2c349bbfc8c5afad0e45092139be71ba6103473ce30d7127582c"
# Where the extract comes from. Only `repin osm` reads this,
# because Geofabrik keeps each extract for only a few months
# and often can't be reached from GitHub's runners.
EXTRACT_URL = f"https://download.geofabrik.de/north-america/us/new-york/{EXTRACT}"
# The GitHub release that holds every pinned extract under its name.
# Its files are never overwritten.
EXTRACT_RELEASE = "osm-extract"
DEFAULT_EXTRACT = DATA / "osm" / EXTRACT
DEFAULT_OUT = Path(__file__).parent / "ridership" / "platforms.csv"
DEFAULT_AREAS_OUT = Path(__file__).parent / "ridership" / "platform_areas.csv"
# Next to `platforms.csv`, where RAPTOR looks for it.
DEFAULT_STACKED_OUT = Path(__file__).parent / "ridership" / "stacked_platforms.csv"
DEFAULT_LEVELS_OUT = Path(__file__).parent / "ridership" / "platform_levels.csv"

# Two platforms on different levels are stacked
# if their overlap is at least this fraction of the smaller platform.
# In OSM, platforms a level apart overlap either 68% or more, or 28% or less.
STACKED_OVERLAP = 0.5

# A relation's stop farther than this from every GTFS stop of its route
# is skipped, as the feed doesn't have it (or OSM has a mapping error).
MAX_MATCH_METRES = 300

# Platforms that OSM's relations leave out, by stop and direction.
UNLISTED = {
    # Canal St and Bowery each have one island platform in use,
    # with the J/Z on both sides,
    # and only the uptown relations list it.
    ("M19", "S"): "w905667275",
    ("M20", "S"): "w905665582",
    # 66 St's uptown platform is the one on the east side of Broadway.
    ("124", "N"): "w449258631",
}

# OSM labels every shuttle `S`, but GTFS gives each one its own route.
SHUTTLES = {"42nd": "GS", "Franklin": "FS", "Rockaway": "H"}


@dataclass(frozen=True, slots=True)
class Member:
    role: str
    lat: float
    lon: float
    # The platform's OSM element, e.g. `w426103243`.
    id: str


class Relations(osmium.SimpleHandler):
    """The NYC Subway route relations: each one's route and its members, in order."""

    def __init__(self) -> None:
        super().__init__()
        self.relations: list[tuple[str, list[tuple[str, int, str]]]] = []

    def relation(self, r: Relation) -> None:
        tags = r.tags
        if tags.get("route") != "subway" or tags.get("network") != "NYC Subway":
            return
        ref, name = tags.get("ref") or "", tags.get("name") or ""
        if ref.startswith("<"):
            route = ref.strip("<>") + "X"
        elif ref == "S":
            route = next((v for k, v in SHUTTLES.items() if k in name), "")
        else:
            route = ref
        members = [(m.type, m.ref, m.role) for m in r.members if m.role]
        self.relations.append((route, members))


class Locations:
    """The location of each wanted node and the centroid of each wanted way,
    plus the area of each closed way.

    The subway map (`subway_map`) is read twice:
    once for the ways,
    and once for the locations of their nodes and of the wanted nodes.
    """

    def __init__(self, osm: Path, nodes: set[int], ways: set[int]) -> None:
        self.at: dict[str, tuple[float, float]] = {}
        self.areas: dict[str, float] = {}
        # Each closed way's outline, in `(lat, lon)`, and its `level`, if a number.
        self.rings: dict[str, list[tuple[float, float]]] = {}
        self.levels: dict[str, float] = {}
        # Each wanted way's nodes and `level` tag.
        outlines = {
            w.id: ([n.ref for n in w.nodes], w.tags.get("level") or "")
            for w in FileProcessor(osm, WAY)
            if isinstance(w, Way) and w.id in ways
        }
        wanted = nodes | {n for refs, _ in outlines.values() for n in refs}
        located = {
            n.id: (n.location.lat, n.location.lon)
            for n in FileProcessor(osm, NODE)
            if isinstance(n, Node) and n.id in wanted and n.location.valid()
        }
        for n in nodes & located.keys():
            self.at[f"n{n}"] = located[n]
        for w, (refs, level) in outlines.items():
            points = [located[n] for n in refs if n in located]
            if points:
                self.at[f"w{w}"] = (
                    sum(p[0] for p in points) / len(points),
                    sum(p[1] for p in points) / len(points),
                )
            if len(points) == len(refs) > 3 and refs[0] == refs[-1]:
                self.areas[f"w{w}"] = square_metres(points)
                self.rings[f"w{w}"] = points
            with suppress(ValueError):
                self.levels[f"w{w}"] = float(level)


def metres(a: tuple[float, float], b: tuple[float, float]) -> float:
    """The rough distance in metres at New York's latitude,
    accurate enough to tell stations apart."""
    return hypot((a[0] - b[0]) * 111_000, (a[1] - b[1]) * 84_000)


def square_metres(ring: list[tuple[float, float]]) -> float:
    """A closed ring's area by the shoelace formula,
    on a flat plane through its first point,
    which is accurate enough across a platform."""
    lat0 = radians(ring[0][0])
    xy = [(lon * 111_320 * cos(lat0), lat * 111_320) for lat, lon in ring]
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in pairwise(xy))) / 2


def plane(ring: list[tuple[float, float]]) -> BaseGeometry:
    """A ring as a polygon in metres, on a flat plane through New York."""
    k = 111_320 * cos(radians(40.7))
    return Polygon([(lon * k, lat * 111_320) for lat, lon in ring]).buffer(0)


def stacked(
    platforms: list[str], pieces: dict[str, set[str]], locations: Locations
) -> list[tuple[str, str, int, float]]:
    """Each pair of `platforms` stacked one over another,
    with how many levels the second is above the first (negative if below)
    and how much they overlap."""
    shapes: dict[str, BaseGeometry] = {}
    for p in platforms:
        parts = pieces.get(p) or {p}
        if p in locations.levels and all(q in locations.rings for q in parts):
            shapes[p] = union_all([plane(locations.rings[q]) for q in parts])
    names = sorted(shapes)
    tree = STRtree([shapes[p] for p in names])
    pairs = []
    for i, j in zip(*tree.query([shapes[p] for p in names], "intersects"), strict=True):
        a, b = names[i], names[j]
        levels = locations.levels[b] - locations.levels[a]
        if a >= b or abs(levels) < 1:
            continue
        overlap = shapes[a].intersection(shapes[b]).area / min(
            shapes[a].area, shapes[b].area
        )
        if overlap >= STACKED_OVERLAP:
            pairs.append((a, b, round(levels), overlap))
    return pairs


@dataclass(frozen=True, slots=True)
class FeedStops:
    """The parts of a GTFS feed that `build_platforms` reads."""

    # For each route and ordered sequence of parent stops, the number of trains.
    trains: dict[tuple[str, tuple[str, ...]], int]
    # For each route and pair of consecutive parent stops,
    # their platforms' directions, as in `Feed.directions`.
    directions: dict[tuple[str, str, str], tuple[str, str]]
    # Each parent stop's location.
    coords: dict[str, tuple[float, float]]


@cache
def source() -> tuple[Path, ...]:
    """The files of this module and everything it imports,
    found once and reused in every feed's cache key."""
    return tuple(modules(__name__))


def feed_stops(feed_zip: Path) -> FeedStops:
    """The `FeedStops` of a feed, read once and cached,
    keyed on the feed's content and this module's code.

    This reads only the trips' stops and the stops.
    It skips the shapes,
    which `load_feed` measures each trip along and which takes most of its time."""

    def read() -> FeedStops:
        with ZipFile(feed_zip) as z:
            trips = trip_stops(z)
        trains: Counter[tuple[str, tuple[str, ...]]] = Counter()
        for (route, _, _, stops), n in trips.items():
            # Parent stops: `101N` is `101`'s northbound platform.
            trains[route, tuple(s[:-1] for s in stops)] += n
        return FeedStops(dict(trains), stop_directions(trips), stop_coords(feed_zip))

    entry = artifact_key([*source(), feed_zip.resolve()], [], ())
    return cached_value(CACHE / "feed-stops" / f"{entry}.pickle", read)


def direction(
    feed: FeedStops, route: str, prev: str, stop: str, next_: str
) -> str | None:
    """The direction of `route`'s trains at `stop`
    when they come from `prev` and go to `next_`."""
    if (d := feed.directions.get((route, stop, next_))) is not None:
        return d[0]
    if (d := feed.directions.get((route, prev, stop))) is not None:
        return d[1]
    return None


def stop_coords(feed_zip: Path) -> dict[str, tuple[float, float]]:
    """Each GTFS parent stop's location."""
    from io import TextIOWrapper

    with ZipFile(feed_zip) as z, z.open("stops.txt") as f:
        return {
            r["stop_id"]: (float(r["stop_lat"]), float(r["stop_lon"]))
            for r in csv.DictReader(TextIOWrapper(f, "utf-8-sig"))
            if not r["parent_station"]
        }


def fetch_extract(extract: Path = DEFAULT_EXTRACT) -> Path:
    """Geofabrik's pinned New York extract, downloaded from the release if missing."""
    if not extract.exists():
        extract.parent.mkdir(parents=True, exist_ok=True)
        # Download to a `.part` file next to the extract,
        # and rename it into place only once its checksum matches the pinned one,
        # so an interrupted download leaves no extract behind.
        part = extract.with_name(f"{extract.name}.part")
        release_asset(EXTRACT_RELEASE, EXTRACT, part)
        digest = sha256()
        with part.open("rb") as f:
            while chunk := f.read(1 << 20):
                digest.update(chunk)
        if digest.hexdigest() != EXTRACT_SHA256:
            raise SystemExit(
                f"{part}: sha256 {digest.hexdigest()}, not the pinned {EXTRACT_SHA256}"
            )
        part.replace(extract)
    return extract


def subway_map() -> Path:
    """The subway, cut from Geofabrik's extract (`cut_subway`) and cached,
    keyed on the extract's pinned hash and on the code that cuts it.

    This way `build platforms` and `build station-access`
    read a few megabytes in each pass instead of the extract's 500,
    and the full extract is only downloaded when it needs to be cut.
    """
    entry = artifact_key(modules("mta_od_data.osm_cuts"), [], EXTRACT_SHA256)
    return cached(
        CACHE / "subway-map" / f"{entry}.osm.pbf",
        lambda tmp: cut_subway(fetch_extract(), tmp),
    )


@app.command("platforms")
def build_platforms(
    out: Annotated[
        Path, Option(help="Where to write the platform of each route's stops")
    ] = DEFAULT_OUT,
    areas_out: Annotated[
        Path, Option(help="Where to write each of those platforms' area")
    ] = DEFAULT_AREAS_OUT,
    stacked_out: Annotated[
        Path, Option(help="Where to write which platforms are stacked on each other")
    ] = DEFAULT_STACKED_OUT,
    levels_out: Annotated[
        Path, Option(help="Where to write each of those platforms' OSM `level`")
    ] = DEFAULT_LEVELS_OUT,
) -> None:
    """Map each route's consecutive stops, across every GTFS feed version,
    to the OSM platforms where its trains stop."""
    osm = subway_map()
    relations = Relations()
    relations.apply_file(str(osm), filters=[TagFilter(("route", "subway"))])
    members = [m for _, ms in relations.relations for m in ms]
    locations = Locations(
        osm,
        {ref for t, ref, _ in members if t == "n"},
        {ref for t, ref, _ in members if t == "w"},
    )
    print(f"{len(relations.relations)} route relations")

    # (route, previous stop, stop, next stop) -> platform -> trains, over every feed.
    # The previous or next stop is "" if there is none.
    exact: defaultdict[tuple[str, str, str, str], Counter[str]] = defaultdict(Counter)
    # The same counts keyed without the previous stop, and without the next stop.
    by_next: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    by_previous: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    # (route, stop, direction) and (stop, direction) -> platform -> trains.
    by_route_dir: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    by_dir: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    # The pieces of each platform, keyed by its first piece:
    # that piece and the ones listed right after it.
    pieces: defaultdict[str, set[str]] = defaultdict(set)
    # The number of trains in all feeds stopping at each
    # (route, previous stop, stop, next stop), and their direction there.
    trains: Counter[tuple[str, str, str, str]] = Counter()
    directions: dict[tuple[str, str, str, str], str] = {}
    for feed_zip in sorted(gtfs_feeds().glob("*.zip")):
        feed = feed_stops(feed_zip)
        coords = feed.coords
        served: defaultdict[str, set[str]] = defaultdict(set)
        # The number of this feed's trains stopping at each
        # (route, previous stop, stop, next stop).
        feed_trains: Counter[tuple[str, str, str, str]] = Counter()

        for (route, sequence), n in feed.trains.items():
            served[route].update(s for s in sequence if s in coords)
            padded = ("", *sequence, "")
            for key in zip(padded, padded[1:], padded[2:], strict=False):
                feed_trains[route, *key] += n
                if (d := direction(feed, route, *key)) is not None:
                    directions[route, *key] = d
        trains += feed_trains

        for route, ms in relations.relations:
            # Each matched stop, with its platform, which is the next platform member.
            stops: list[tuple[str, str]] = []
            stop = None
            # The first piece of the current platform,
            # which any platform members right after it belong to.
            first = None
            for t, ref, role in ms:
                key = f"{t[0]}{ref}"
                if not role.startswith("platform"):
                    first = None
                if role.startswith("stop") and key in locations.at and served[route]:
                    # A stop listed without a platform, such as 66 St on the uptown 1,
                    # still counts as the previous or next stop of its neighbors.
                    if stop is not None:
                        stops.append((stop, ""))
                    at = locations.at[key]
                    d, s = min((metres(at, coords[s]), s) for s in served[route])
                    stop = s if d <= MAX_MATCH_METRES else None
                elif role.startswith("platform") and first is not None:
                    pieces[first].add(key)
                elif role.startswith("platform") and stop is not None:
                    stops.append((stop, key))
                    stop, first = None, key
                    pieces[key].add(key)
            if stop is not None:
                stops.append((stop, ""))
            padded = [("", ""), *stops, ("", "")]
            for (prev, _), (stop, platform), (next_, _) in zip(
                padded, padded[1:], padded[2:], strict=False
            ):
                if not platform:
                    continue
                key = (route, prev, stop, next_)
                # Weight by the feed's trains that stop the way the relation does here.
                # So where two relations of a route differ, like the uptown 2 at Penn,
                # express by day and local by night,
                # the platform of the one with more trains wins.
                # The weight is at least 1,
                # so a relation that matches no trains in the feed still counts.
                n = max(1, feed_trains[key])
                exact[key][platform] += n
                by_next[route, stop, next_][platform] += n
                by_previous[route, prev, stop][platform] += n
                # Find the direction from just the previous or next stop,
                # because a relation may skip a stop that the feed has.
                if (d := direction(feed, *key)) is not None:
                    by_route_dir[route, stop, d][platform] += n
                    by_dir[stop, d][platform] += n

    def platform(route: str, prev: str, stop: str, next_: str, d: str) -> str:
        """The platform where trains stop,
        taken from the relations whose stops best match theirs."""
        for seen in (
            exact.get((route, prev, stop, next_)),
            by_next.get((route, stop, next_)) if next_ else None,
            by_previous.get((route, prev, stop)) if prev else None,
            by_route_dir.get((route, stop, d)),
            by_dir.get((stop, d)),
        ):
            if seen:
                return seen.most_common(1)[0][0]
        return UNLISTED.get((stop, d), "")

    rows = sorted(
        (*key, d, platform(*key, d), n)
        for key, n in trains.items()
        if (d := directions.get(key)) is not None
    )
    with out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "route",
                "prev_stop",
                "stop",
                "next_stop",
                "direction",
                "platform",
                "trains",
            ]
        )
        writer.writerows(rows)
    direct = sum(r[:4] in exact for r in rows)
    unknown = sum(not r[5] for r in rows)
    print(
        f"wrote {out}: {len(rows)} stops with the stops before and after, "
        f"{direct} from a relation directly, {unknown} with a platform unknown"
    )
    platforms = sorted({r[5] for r in rows if r[5]})

    def area(p: str) -> float | None:
        parts = pieces.get(p) or {p}
        if not all(q in locations.areas for q in parts):
            return None
        return sum(locations.areas[q] for q in parts)

    areas = {p: a for p in platforms if (a := area(p)) is not None}
    with areas_out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["platform", "area_m2"])
        writer.writerows((p, f"{a:.1f}") for p, a in areas.items())
    missing = [p for p in platforms if p not in areas]
    print(
        f"wrote {areas_out}: {len(platforms) - len(missing)} platforms' areas, "
        f"{len(missing)} not closed ways: {', '.join(missing)}"
    )

    pairs = stacked(platforms, pieces, locations)
    with stacked_out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["platform", "other", "levels_up", "overlap"])
        writer.writerows((a, b, n, f"{o:.2f}") for a, b, n, o in pairs)
    print(f"wrote {stacked_out}: {len(pairs)} pairs of platforms stacked")

    with levels_out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["platform", "level"])
        writer.writerows(
            (p, f"{locations.levels[p]:g}") for p in platforms if p in locations.levels
        )
    print(f"wrote {levels_out}: {sum(p in locations.levels for p in platforms)} levels")

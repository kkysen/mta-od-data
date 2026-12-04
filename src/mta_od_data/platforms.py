"""Which physical platform each route's trains stop at,
from OpenStreetMap's NYC Subway route relations
(© OpenStreetMap contributors, under the ODbL: https://www.openstreetmap.org/copyright).

GTFS has each station's directions (`127N`, `127S`), not its platforms:
an island platform serves both directions, and an express station has two platforms
a direction.
OSM maps each platform, and each route's relation (one a direction and service pattern,
in the PTv2 scheme) lists its stops in order, each followed by its platform.
Each relation's stops are matched to the nearest GTFS stop its route serves,
so each stop a route makes, with the stops before and after it,
maps to the platform it stops at:
which also tells express from local platforms of the same route and direction,
and a route's trains that stop at different platforms by how they run,
like the 2 uptown at 34 St-Penn Station, express by day and local late at night.
Where relations differ, the one the feeds have more trains like wins.

Where a feed's route and OSM's relations disagree on its stops
(a station closed, or a reroute OSM doesn't have),
a stop's platform falls back to its route's there with the same next stop,
then the same previous stop, then its route's at that stop in that direction,
then to the stop's in that direction if one platform serves it.

Each platform's area is its OSM outline's, for how crowded it is (`platform_areas.csv`):
every platform a route relation lists is mapped as a closed way
but one, Elmhurst Av's northbound, a multipolygon relation, left without.
A few are mapped in pieces, which a relation lists one after another after its stop,
like Newkirk Plaza's southbound, in four:
such a platform is its first piece, with all its pieces' area.

Platforms stacked one right over another, on different levels (by OSM's `level`)
and overlapping by at least half the smaller one,
are a flight of stairs a level apart, for OSM transfers (`stacked_platforms.csv`):
7 Av's on 53 St, say, one level apart, or W 4 St's, two,
but not 59 St-Columbus Circle's 1 and A/B/C/D, crossing at an angle,
nor 74 St-Broadway's 7, on the el.

Read from Geofabrik's New York extract, not the Overpass API,
whose public servers were too busy to answer,
through the subway cut from it once (`subway_map`).
Each GTFS feed's trips' stops are read once too, and kept (`feed_stops`).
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
from urllib.request import urlretrieve
from zipfile import ZipFile

import osmium
from osmium import BackReferenceWriter, FileProcessor
from osmium.filter import TagFilter
from osmium.osm import NODE, RELATION, WAY, Node, Relation, TagList, Way
from shapely import STRtree, union_all
from shapely.geometry import Polygon
from shapely.geometry.base import BaseGeometry
from typer import Option, Typer

from mta_od_data import DATA
from mta_od_data.artifacts import CACHE, cached, cached_value, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.downloads import gtfs_feeds
from mta_od_data.ridership.service import stop_directions, trip_stops

app = Typer()

# Geofabrik's New York extract of the 1st of a month, which it keeps a few months,
# pinned so every checkout builds from the same map; a newer one moves both lines.
EXTRACT = "new-york-261101.osm.pbf"
EXTRACT_SHA256 = "08e1f52bbb7c2c349bbfc8c5afad0e45092139be71ba6103473ce30d7127582c"
EXTRACT_URL = f"https://download.geofabrik.de/north-america/us/new-york/{EXTRACT}"
DEFAULT_EXTRACT = DATA / "osm" / EXTRACT
DEFAULT_OUT = Path(__file__).parent / "ridership" / "platforms.csv"
DEFAULT_AREAS_OUT = Path(__file__).parent / "ridership" / "platform_areas.csv"
# Beside `platforms.csv`, where RAPTOR looks for it.
DEFAULT_STACKED_OUT = Path(__file__).parent / "ridership" / "stacked_platforms.csv"
DEFAULT_LEVELS_OUT = Path(__file__).parent / "ridership" / "platform_levels.csv"
# The ways OSM maps a platform's trains' tracks as.
TRACKS = {"subway", "rail", "light_rail"}

# Two platforms on different levels overlapping by at least this much of the smaller
# are stacked: on OSM's, those a level apart overlap 68% or more, or 28% or less.
STACKED_OVERLAP = 0.5

# A relation's stop more than this far from every GTFS stop of its route
# is one the feed doesn't have (or a mapping error), and is skipped.
MAX_MATCH_METRES = 300

# Shuttles are all `S` in OSM; GTFS has a route each.
SHUTTLES = {"42nd": "GS", "Franklin": "FS", "Rockaway": "H"}


@dataclass(frozen=True, slots=True)
class Member:
    role: str
    lat: float
    lon: float
    # The platform's OSM element, e.g. `w426103243`.
    id: str


class Relations(osmium.SimpleHandler):
    """NYC Subway route relations: each one's route and members, in order."""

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
    """Each wanted node's location, and each wanted way's centroid,
    and its area if it's closed.

    The subway map (`subway_map`) is read twice,
    for the ways, then their nodes' and the wanted nodes' locations.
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
    """Roughly, at New York's latitude: plenty to tell stations apart."""
    return hypot((a[0] - b[0]) * 111_000, (a[1] - b[1]) * 84_000)


def square_metres(ring: list[tuple[float, float]]) -> float:
    """A closed ring's area, by the shoelace formula,
    on a plane through its first point: exact enough across a platform."""
    lat0 = radians(ring[0][0])
    xy = [(lon * 111_320 * cos(lat0), lat * 111_320) for lat, lon in ring]
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in pairwise(xy))) / 2


def plane(ring: list[tuple[float, float]]) -> BaseGeometry:
    """A ring as a polygon in metres, on a plane through New York."""
    k = 111_320 * cos(radians(40.7))
    return Polygon([(lon * k, lat * 111_320) for lat, lon in ring]).buffer(0)


def stacked(
    platforms: list[str], pieces: dict[str, set[str]], locations: Locations
) -> list[tuple[str, str, int, float]]:
    """Each pair of `platforms` stacked one over another,
    how many levels the second is above the first, below if negative,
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
    """What `build_platforms` reads of a GTFS feed."""

    # Each route's parent stops, in order, and its trains stopping at them.
    trains: dict[tuple[str, tuple[str, ...]], int]
    # Each route's consecutive parent stops to their platforms' directions,
    # as in `Feed.directions`.
    directions: dict[tuple[str, str, str], tuple[str, str]]
    # Each parent stop's location.
    coords: dict[str, tuple[float, float]]


@cache
def source() -> tuple[Path, ...]:
    """This module's code, and what it imports, found once for every feed's key."""
    return tuple(modules(__name__))


def feed_stops(feed_zip: Path) -> FeedStops:
    """`FeedStops` of a feed, read once and kept in the cache,
    keyed on the feed by content and on this module's code:
    its trips' stops and its stops, not its shapes,
    which `load_feed` measures each trip along, for most of its time."""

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
    """The direction `route`'s trains stopping at `stop` between those go there."""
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
    """Geofabrik's pinned New York extract, fetched if missing."""
    if not extract.exists():
        extract.parent.mkdir(parents=True, exist_ok=True)
        print(f"fetching {EXTRACT_URL}")
        # Beside it and renamed into place, so an interrupted fetch leaves no extract,
        # and only once its checksum is the pinned one.
        part = extract.with_name(f"{extract.name}.part")
        urlretrieve(EXTRACT_URL, part)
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


def is_platform(tags: TagList) -> bool:
    """Whether OSM tags an object a subway platform."""
    return tags.get("railway") == "platform" or (
        tags.get("public_transport") == "platform" and tags.get("subway") == "yes"
    )


def subway_map(extract: Path = DEFAULT_EXTRACT) -> Path:
    """The subway, cut from Geofabrik's extract, fetched if missing,
    and kept in the cache, keyed on the extract by its size and time
    and on this module, which picks what it keeps:
    the platforms (`is_platform`), the tracks (`TRACKS`),
    and the subway's route relations,
    with the ways and nodes they're made of, with their tags,
    so `build platforms` and `build station-access` read a few megabytes
    instead of the extract's 500, in each of their passes over it.
    """
    extract = fetch_extract(extract)
    entry = artifact_key(modules("mta_od_data.platforms"), [extract.resolve()], ())

    def build(tmp: Path) -> None:
        tagged = TagFilter(
            ("railway", "platform"),
            ("public_transport", "platform"),
            *(("railway", t) for t in TRACKS),
            ("route", "subway"),
        )
        with BackReferenceWriter(
            tmp, ref_src=extract, overwrite=True, remove_tags=False
        ) as writer:
            for o in FileProcessor(extract, NODE | WAY | RELATION).with_filter(tagged):
                if (
                    is_platform(o.tags)
                    or (isinstance(o, Way) and o.tags.get("railway") in TRACKS)
                    or (isinstance(o, Relation) and o.tags.get("route") == "subway")
                ):
                    writer.add(o)

    return cached(CACHE / "subway-map" / f"{entry}.osm.pbf", build)


@app.command("platforms")
def build_platforms(
    out: Annotated[
        Path, Option(help="The platform of each route's stops")
    ] = DEFAULT_OUT,
    areas_out: Annotated[
        Path, Option(help="Each of those platforms' area")
    ] = DEFAULT_AREAS_OUT,
    stacked_out: Annotated[
        Path, Option(help="Those platforms stacked one right over another")
    ] = DEFAULT_STACKED_OUT,
    levels_out: Annotated[
        Path, Option(help="Each of those platforms' OSM `level`")
    ] = DEFAULT_LEVELS_OUT,
) -> None:
    """Map each route's consecutive stops, in every feed version,
    to the OSM platforms its trains stop at there."""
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

    # (route, previous stop, stop, next stop) -> platform -> trains, over every feed,
    # "" for no previous or next stop.
    exact: defaultdict[tuple[str, str, str, str], Counter[str]] = defaultdict(Counter)
    # The same without the previous stop, and without the next.
    by_next: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    by_previous: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    # (route, stop, direction) and (stop, direction) -> platform -> trains.
    by_route_dir: defaultdict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    by_dir: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    # Each platform's pieces, by its first: itself, and those listed right after it.
    pieces: defaultdict[str, set[str]] = defaultdict(set)
    # The feeds' trains stopping at each (route, previous stop, stop, next stop),
    # and each one's direction there.
    trains: Counter[tuple[str, str, str, str]] = Counter()
    directions: dict[tuple[str, str, str, str], str] = {}
    for feed_zip in sorted(gtfs_feeds().glob("*.zip")):
        feed = feed_stops(feed_zip)
        coords = feed.coords
        served: defaultdict[str, set[str]] = defaultdict(set)
        # This feed's trains stopping at each (route, previous stop, stop, next stop).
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
            # Each matched stop, and its platform: the platform member after it.
            stops: list[tuple[str, str]] = []
            stop = None
            # The platform being listed, so its further pieces are its.
            first = None
            for t, ref, role in ms:
                key = f"{t[0]}{ref}"
                if not role.startswith("platform"):
                    first = None
                if role.startswith("stop") and key in locations.at and served[route]:
                    # A stop listed without its platform, as 66 St on the uptown 1,
                    # still counts as the stop before and after its neighbours.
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
                # The feed's trains stopping as the relation does there,
                # so where two relations of a route differ, as the 2 express by day
                # and local by night, uptown at Penn, the busier one's platform wins.
                # At least 1, so a relation the feed has no trains like still counts.
                n = max(1, feed_trains[key])
                exact[key][platform] += n
                by_next[route, stop, next_][platform] += n
                by_previous[route, prev, stop][platform] += n
                # From the stop before or after alone,
                # as a relation may skip a stop the feed has.
                if (d := direction(feed, *key)) is not None:
                    by_route_dir[route, stop, d][platform] += n
                    by_dir[stop, d][platform] += n

    def platform(route: str, prev: str, stop: str, next_: str, d: str) -> str:
        """The platform trains stop at, from the relations stopping most like them."""
        for seen in (
            exact.get((route, prev, stop, next_)),
            by_next.get((route, stop, next_)) if next_ else None,
            by_previous.get((route, prev, stop)) if prev else None,
            by_route_dir.get((route, stop, d)),
            by_dir.get((stop, d)),
        ):
            if seen:
                return seen.most_common(1)[0][0]
        return ""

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

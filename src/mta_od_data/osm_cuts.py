"""Cuts the parts of Geofabrik's New York extract that are used:
the streets that routing walks on (`filter_streets`), and the subway (`cut_subway`).

Each pass over the extract's 500 MB takes a minute or so,
so the cut files are cached (`builds.streets`, `platforms.subway_map`).
This module is kept separate from the code that reads the cuts
and imports nothing else from the package,
so only a change to the cutting code makes them be cut again.
"""

from csv import DictReader
from pathlib import Path

from osmium import BackReferenceWriter, FileProcessor
from osmium.filter import KeyFilter, TagFilter
from osmium.osm import NODE, RELATION, WAY, Relation, TagList, Way

# The `railway` values OSM uses for the tracks that trains run on at platforms.
TRACKS = {"subway", "rail", "light_rail"}

# How far beyond the stations to keep streets, in degrees (about 2 km).
# This is farther than any walk between stations can reach
# (`TRANSFER_LIMIT`, 15 minutes).
MARGIN = 0.02

# Platforms are also part of the walking network `streets` builds, as R5 did.
# The other parts, streets, sidewalks, footpaths, and steps, are all `highway` ways.
PLATFORM_TAGS = {("railway", "platform"), ("public_transport", "platform")}


# Every key `_walkable` looks at.
WALKED_KEYS = ("highway", *sorted({key for key, _ in PLATFORM_TAGS}))


def _walkable(way: Way) -> bool:
    return "highway" in way.tags or any(
        way.tags.get(key) == value for key, value in PLATFORM_TAGS
    )


def station_bounds(stations: Path) -> tuple[float, float, float, float]:
    """`(min_lat, min_lon, max_lat, max_lon)` of a box around `stations`' coordinates,
    extended by `MARGIN` on every side."""
    with stations.open(newline="") as f:
        points = [
            (float(r["gtfs_latitude"]), float(r["gtfs_longitude"]))
            for r in DictReader(f)
        ]
    lats, lons = zip(*points, strict=True)
    return (
        min(lats) - MARGIN,
        min(lons) - MARGIN,
        max(lats) + MARGIN,
        max(lons) + MARGIN,
    )


def filter_streets(
    extract: Path, dest: Path, bounds: tuple[float, float, float, float]
) -> int:
    """Write to `dest` the ways in `extract` within `bounds` that routing walks on,
    with the nodes they use.
    Returns the number of ways kept."""
    min_lat, min_lon, max_lat, max_lon = bounds

    def in_bounds(way: Way) -> bool:
        return any(
            node.location.valid()
            and min_lon <= node.location.lon <= max_lon
            and min_lat <= node.location.lat <= max_lat
            for node in way.nodes
        )

    # `osmium` reads the format from the extension, so `.partial` goes before it.
    partial = dest.with_name(dest.name.replace(".osm.pbf", ".partial.osm.pbf"))
    kept = 0
    # Node tags are kept, for barriers, crossings, and the like.
    with BackReferenceWriter(
        partial, ref_src=extract, overwrite=True, remove_tags=False
    ) as w:
        # Nodes are read only to locate the nodes of ways,
        # and `w` adds the ones it needs.
        # Most of the extract is buildings and untagged nodes,
        # which the filter skips without making a Python object for each.
        processor = FileProcessor(extract, NODE | WAY).with_locations()
        for obj in processor.with_filter(KeyFilter(*WALKED_KEYS)):
            if isinstance(obj, Way) and _walkable(obj) and in_bounds(obj):
                w.add_way(obj)
                kept += 1
    partial.rename(dest)
    return kept


def is_platform(tags: TagList) -> bool:
    """Whether OSM tags an object as a subway platform."""
    return tags.get("railway") == "platform" or (
        tags.get("public_transport") == "platform" and tags.get("subway") == "yes"
    )


def cut_subway(extract: Path, dest: Path) -> None:
    """Write the subway from `extract` to `dest`:
    the platforms (`is_platform`), the tracks (`TRACKS`),
    and the subway's route relations,
    along with the ways and nodes that make them up, with their tags."""
    tagged = TagFilter(
        ("railway", "platform"),
        ("public_transport", "platform"),
        *(("railway", t) for t in TRACKS),
        ("route", "subway"),
    )
    with BackReferenceWriter(
        dest, ref_src=extract, overwrite=True, remove_tags=False
    ) as writer:
        for o in FileProcessor(extract, NODE | WAY | RELATION).with_filter(tagged):
            if (
                is_platform(o.tags)
                or (isinstance(o, Way) and o.tags.get("railway") in TRACKS)
                or (isinstance(o, Relation) and o.tags.get("route") == "subway")
            ):
                writer.add(o)

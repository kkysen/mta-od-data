"""The streets `mta-od-data raptor assign --street-walks` walks between stations on,
out one entrance and in another, to change trains between complexes on
(`raptor/src/walks.rs`), each run, with its own config's speeds.

The streets are cut from Geofabrik's New York extract
to what's walked on near the stations,
about 20 MB of its 500,
as `streets` keeps every node of what it reads in memory.
"""

from pathlib import Path

from mta_od_data import DATA
from mta_od_data.osm_cuts import filter_streets, station_bounds
from mta_od_data.platforms import DEFAULT_EXTRACT, fetch_extract
from mta_od_data.prepare import DEFAULT_STATIONS_CSV

DEFAULT_STREETS = DATA / "osm" / "nyc-streets.osm.pbf"


def cut(
    extract: Path = DEFAULT_EXTRACT,
    streets: Path = DEFAULT_STREETS,
    stations: Path = DEFAULT_STATIONS_CSV,
) -> Path:
    """`streets`, cut from `extract`, fetched if missing,
    unless `streets` is newer than it."""
    fetch_extract(extract)
    if not streets.exists() or streets.stat().st_mtime < extract.stat().st_mtime:
        kept = filter_streets(extract, streets, station_bounds(stations))
        print(f"cut {kept} ways to {streets}")
    return streets

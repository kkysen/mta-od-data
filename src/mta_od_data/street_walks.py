"""The streets used by `mta-od-data raptor assign --street-walks`.
Riders walk on them to change trains between station complexes,
going out one entrance and in another.
`raptor/src/walks.rs` computes these walks on each run,
using the speeds in that run's config.

The streets are the walkable ways near the stations,
cut from Geofabrik's New York extract.
The cut is about 20 MB of the extract's 500,
and it matters because `streets` keeps every node it reads in memory.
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
    """Cut `streets` from `extract`, fetching `extract` first if it's missing,
    and return `streets`.
    Nothing is cut if `streets` exists and is no older than `extract`."""
    fetch_extract(extract)
    if not streets.exists() or streets.stat().st_mtime < extract.stat().st_mtime:
        kept = filter_streets(extract, streets, station_bounds(stations))
        print(f"cut {kept} ways to {streets}")
    return streets

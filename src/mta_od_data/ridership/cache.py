"""`compute`'s rows, cached on disk (`mta_od_data.artifacts`),
so that after a change to a report's wording or names,
it can be laid out again in seconds instead of being recomputed in half a minute.

Cached rows are only used if nothing they could depend on has changed:
- the source of `compute.py` and every module of the package it imports,
  transitively (`modules`).
  This leaves out, for example, the rest of `analyze/`,
  and `ridership/__init__.py`, which only names and lays out rows;
- the built `raptor` extension, which sums the paths;
- every data file in the package (like `platforms.csv`),
  except the `.md` reports, their `.svg` charts, and the files in `RENDER_ONLY`;
- the versions of DuckDB, the other packages it needs, and Python;
- what it reads under `data/` (`DATA_INPUTS`), the argument paths,
  and every file beside the manifest (size and modification time);
- `compute`'s arguments.
This means rows are sometimes recomputed when they didn't need to be
(after a change to `platform_areas.csv`, say),
but rows computed from different inputs are never used.
The key doesn't cover every file under `data/`,
because commands also write their outputs there,
like the `--csv-out` of `one-seat-rides`.
Rewriting an output would then invalidate every cache entry.
"""

from collections.abc import Sequence
from pathlib import Path

from mta_od_data.analyze.path_riders import DEFAULT_FARE_EVASION, fetch_fare_evasion
from mta_od_data.artifacts import CACHE, PACKAGE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.extension import extensions
from mta_od_data.gtfs import DEFAULT_GTFS_DIR
from mta_od_data.ridership.compute import By, Computed, compute
from mta_od_data.ridership.day_types import DayType

# Where each report's rows are cached, named by `key`.
ROWS = CACHE / "ridership"
HERE = Path(__file__).resolve().parent
# Files that `__init__.py` reads only to lay out rows.
RENDER_ONLY = frozenset({HERE / "direction_labels.json5"})
# The module that computes the rows. Its imports are followed from here.
COMPUTE = "mta_od_data.ridership.compute"
# What `compute` reads under `data/` besides the paths passed to it:
# the GTFS feeds named by the manifest's dates, and each quarter's fare evasion.
DATA_INPUTS = [DEFAULT_GTFS_DIR, DEFAULT_FARE_EVASION]


def key(args: tuple[object, ...], paths: list[Path]) -> str:
    """A hash of everything that `compute`'s rows for `args` could depend on."""
    # Fetch it before hashing it, as `compute` would only fetch it later.
    fetch_fare_evasion()
    data = [
        f
        for f in files(PACKAGE, skip=[ROWS])
        if f.suffix not in {".py", ".md", ".svg", ".pyi", ".so"}
        and f not in RENDER_ONLY
    ]
    inputs = [f for d in DATA_INPUTS for f in (files(d) if d.is_dir() else [d])]
    return artifact_key(
        [*modules(COMPUTE, extensions()), *data], [*inputs, *paths], args
    )


def cached_compute(
    by: list[By],
    route: list[str],
    manifest: Path,
    od_factors: list[Path],
    unscaled: bool,
    fare_evasion: bool,
    lines: Path,
    top: int,
    day_types: Sequence[DayType] = (),
) -> Computed:
    """`compute`'s rows, from the cache if it has them for the same inputs."""
    args = (
        *(by, route, manifest, od_factors, unscaled, fare_evasion, lines, top),
        day_types,
    )
    # Include the manifest's directory, wherever it is, for its dates' files.
    paths = [*files(manifest.parent, skip=[ROWS]), manifest, *od_factors, lines]
    return cached_value(ROWS / f"{key(args, paths)}.pickle", lambda: compute(*args))

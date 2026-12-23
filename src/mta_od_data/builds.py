"""What the reports read, built when they need it, through the cache (`artifacts`),
so no command has to be run first, and none reads a stale earlier one's output.

- Downloads, and the OD Parquet, are fetched or built when missing, and kept in `data/`
  (`downloads`, `platforms.fetch_extract`, `scale_od.fetch_spreadsheet`).
- What's derived from them is keyed on everything it's built from:
  the streets cut for walking (`streets`),
  the subway cut for the platforms (`platforms.subway_map`),
  `scale-od`'s factors (`od_factors`),
  and a routing run (`routed`).
- What a `build` command writes, built again into the cache
  for the tests to check the checked-in files against (`built_platforms` and the rest),
  keyed on its code, checked-in inputs, and GTFS feeds by content,
  and the OSM extract or the MBTA's feed by size and modification time,
  so a commit that changes none of them checks them in no time.

A routing run is keyed on its code and everything it reads:
`routing.py` and the package modules it imports,
all of the `raptor` crate and the crates it depends on by path
but their tests and docs, as git sees them, so not their builds (`crate_sources`),
`pyproject.toml`, for how `maturin` builds it,
and the built extension itself (`extension_file`),
as a stale build, or one built differently, routes differently from the same sources,
the stations, the platform CSVs, the GTFS feed versions its dates are routed on,
and with `street_walks`, the streets and each entrance's time, all by content,
the OD Parquet by size and modification time, too big to hash on each run,
and its flags, and the dates picked to route, with the feed version and weight of each,
so a new feed version routes again only the runs it changes the picks of.
"""

import tomllib
from datetime import date
from importlib.util import find_spec
from pathlib import Path

from typer import BadParameter

from mta_od_data.access import EDGES, build_station_access
from mta_od_data.access import TABLE as DEFAULT_ACCESS
from mta_od_data.artifacts import CACHE, REPO, cached, git_files, key, modules
from mta_od_data.downloads import (
    entrances_csv,
    gtfs_feeds,
    lifts_csv,
    od_parquet,
    stations_csv,
)
from mta_od_data.mbta import build_mbta_fixture, fetch_feed
from mta_od_data.platforms import (
    DEFAULT_AREAS_OUT,
    DEFAULT_EXTRACT,
    DEFAULT_LEVELS_OUT,
    DEFAULT_STACKED_OUT,
    build_platforms,
    fetch_extract,
)
from mta_od_data.platforms import DEFAULT_OUT as DEFAULT_PLATFORMS
from mta_od_data.raptor import DEFAULT_CONFIG, DEFAULT_STATIONS, ZSTD_LEVELS
from mta_od_data.routing import pick_dates, route_range
from mta_od_data.scale_od import MAPPING, fetch_spreadsheet, fit_factors
from mta_od_data.street_walks import filter_streets, station_bounds

# The dates the reports route, as `assign-range` picks a weekday of each month in them.
REPORT_FROM = date(2025, 8, 11)
REPORT_TO = date(2025, 12, 31)
EXTENSION = "mta_od_data._raptor"


def report_dates(month: str | None) -> tuple[date, date]:
    """The dates a report routes: `month`'s (`YYYY-MM`), or else all the reports',
    for the snapshot tests to check one month on each commit, a fifth of the routing."""
    if month is None:
        return REPORT_FROM, REPORT_TO
    try:
        first = date.fromisoformat(f"{month}-01")
    except ValueError:
        raise BadParameter(
            f"{month!r} isn't a YYYY-MM month", param_hint="--month"
        ) from None
    after = date(first.year + first.month // 12, first.month % 12 + 1, 1)
    return first, date.fromordinal(after.toordinal() - 1)


def streets(stations: Path = DEFAULT_STATIONS, extract: Path = DEFAULT_EXTRACT) -> Path:
    """The streets near `stations`, cut from Geofabrik's extract."""
    extract = fetch_extract(extract)
    # The extract by its size and time, as it's 500 MB.
    entry = key(
        [*modules("mta_od_data.street_walks"), stations.resolve()],
        [extract.resolve()],
        (),
    )

    def build(tmp: Path) -> None:
        kept = filter_streets(extract, tmp, station_bounds(stations))
        print(f"cut {kept} ways from {extract}")

    return cached(CACHE / "streets" / f"{entry}.osm.pbf", build)


def od_factors(
    year: int, to_counts: bool, od_year: int = 2025, od: Path | None = None
) -> Path:
    """`scale-od --year year`'s factors, with `--to-counts` if `to_counts`."""
    od = (od or od_parquet()).resolve()
    spreadsheet = fetch_spreadsheet().resolve()
    entry = key(
        [*modules("mta_od_data.scale_od"), MAPPING.resolve(), spreadsheet],
        [od],
        (year, od_year, to_counts),
    )
    return cached(
        CACHE / "od-factors" / f"{entry}.parquet",
        lambda tmp: fit_factors(year, tmp, od, od_year, spreadsheet, to_counts),
    )


def crate_sources(crate: Path = REPO / "raptor") -> list[Path]:
    """What `crate` is built from: its files but its tests, docs, and builds,
    and the same of every crate it depends on by path, with the workspace's."""
    skip = [crate / d for d in ("tests", "examples", "benches")]
    found = [
        f
        for f in git_files(crate)
        if f.suffix != ".md" and not any(s in f.parents for s in skip)
    ]
    manifest = tomllib.loads((crate / "Cargo.toml").read_text())
    for dep in manifest.get("dependencies", {}).values():
        if isinstance(dep, dict) and "path" in dep:
            found += crate_sources((crate / dep["path"]).resolve())
    if crate == REPO / "raptor":
        found += [REPO / "Cargo.toml", REPO / "Cargo.lock", REPO / "pyproject.toml"]
        found += git_files(REPO / ".cargo")
    return sorted(set(found))


def extension_file() -> Path:
    """The `raptor` extension this process loads, built from `crate_sources`."""
    spec = find_spec(EXTENSION)
    assert spec is not None and spec.origin is not None, f"{EXTENSION} isn't built"
    return Path(spec.origin)


def routed(
    street_walks: bool = False,
    start: date = REPORT_FROM,
    end: date = REPORT_TO,
    zstd_level: str = "fast",
) -> Path:
    """`raptor assign-range --from start --to end`'s manifest,
    with `--street-walks` if `street_walks`,
    routed first if it hasn't been on these inputs."""
    picks = pick_dates(gtfs_feeds().resolve(), start, end)
    od = od_parquet().resolve()
    stations = DEFAULT_STATIONS.resolve()
    platforms = DEFAULT_PLATFORMS.resolve()
    config = DEFAULT_CONFIG.resolve()
    access = DEFAULT_ACCESS.resolve()
    walks = (streets(stations).resolve(), access) if street_walks else None
    contents = [
        *modules("mta_od_data.routing", {EXTENSION: crate_sources()}),
        extension_file(),
        stations,
        # And the platforms `raptor` reads beside it.
        *sorted(platforms.parent.glob("*.csv")),
        config,
        *sorted({version.path for _, version, _ in picks}),
        *(walks or ()),
        # And the stops' platform edges `raptor` reads beside the entrances.
        *([access.with_name(EDGES.name)] if walks else []),
    ]
    level = ZSTD_LEVELS[zstd_level]
    dates = [(day.isoformat(), version.path.name, days) for day, version, days in picks]
    entry = key(contents, [od], (dates, street_walks, level))
    run = CACHE / "routing" / entry

    def build(tmp: Path) -> None:
        print(f"routing {start} to {end} into {run}")
        route_range(
            picks,
            od,
            stations,
            platforms,
            config,
            level,
            walks,
            tmp,
            run,
        )

    return cached(run, build) / "manifest.csv"


def built_platforms() -> Path:
    """`build platforms`'s files, built into the cache rather than the package,
    for the tests to check the checked-in ones against."""
    extract = fetch_extract().resolve()
    # Every feed version it reads, by content, as `routed` keys them.
    feeds = sorted(gtfs_feeds().resolve().glob("*.zip"))
    entry = key([*modules("mta_od_data.platforms"), *feeds], [extract], ())

    def build(tmp: Path) -> None:
        tmp.mkdir(exist_ok=True)
        build_platforms(
            tmp / DEFAULT_PLATFORMS.name,
            tmp / DEFAULT_AREAS_OUT.name,
            tmp / DEFAULT_STACKED_OUT.name,
            tmp / DEFAULT_LEVELS_OUT.name,
        )

    return cached(CACHE / "platforms" / entry, build)


def built_station_access() -> Path:
    """`build station-access`'s files, built into the cache rather than `data/`,
    for the tests to check the checked-in ones against."""
    extract = fetch_extract().resolve()
    contents = [
        *modules("mta_od_data.access"),
        stations_csv().resolve(),
        entrances_csv().resolve(),
        lifts_csv().resolve(),
        # The checked-in platforms, which `osm_lengths` matches to stops.
        DEFAULT_PLATFORMS.resolve(),
    ]
    entry = key(contents, [extract], ())

    def build(tmp: Path) -> None:
        build_station_access(tmp / DEFAULT_ACCESS.name, tmp / EDGES.name)

    return cached(CACHE / "station-access" / entry, build)


def built_mbta_fixture() -> Path:
    """`build mbta-fixture`'s files, built into the cache rather than `raptor/`,
    for the tests to check the checked-in ones against."""
    # By its size and time, as `fetch_feed` checks it against its pinned hash.
    feed = fetch_feed().resolve()
    entry = key(modules("mta_od_data.mbta"), [feed], ())
    return cached(CACHE / "mbta-fixture" / entry, build_mbta_fixture)

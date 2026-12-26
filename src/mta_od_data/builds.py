"""What the reports read is built when they need it, through the cache (`artifacts`).
So no command has to be run first,
and no report reads stale output from an earlier one.

- Downloads, and the OD Parquet, are fetched or built when missing, and kept in `data/`
  (`downloads`, `platforms.fetch_extract`, `scale_od.fetch_spreadsheet`).
- What's derived from them is keyed on everything it's built from:
  the streets cut out for walking (`streets`),
  the subway cut out for the platforms (`platforms.subway_map`),
  `scale-od`'s factors (`od_factors`),
  and a routing run (`routed`).
- What each `build` command writes is also built into the cache,
  so the tests can check the checked-in files against it
  (`built_platforms` and the rest).
  It's keyed on its code, checked-in inputs, and the content of the GTFS feeds.
  The OSM extract is identified by its pinned hash,
  so it's fetched only when it has to be cut,
  and the MBTA's feed by its size and modification time.
  So a commit that changes none of them checks the files in almost no time.

Each routed date is its own entry (`routed-dates/`).
A run routes, together, only the dates that no earlier run has routed.
So after a run over all the report dates, a one-month run routes nothing,
and after a one-month run, a full run routes only the other months.
A date's entry is keyed on its code and everything it reads, including:
- `routing.py` and the package modules it imports
- the built `raptor` extension (`extension.extensions`)
- the stations
- the GTFS feed version it's routed on
  (or its copy without the MTA's known mistakes, `corrected`)
- what it reads of the platform CSVs (`platform_rows`)
- with `street_walks`, the streets and each entrance's time
- its flags
All of these are hashed by content,
except the OD Parquet, which is too big to hash on each run
and is identified by its size and modification time.

A run's entry (`routing/`) is made of hard links to its dates' files.
It's keyed on those date entries and the number of days each date stands for,
so a new feed version reroutes only the dates it's picked for.
"""

from csv import DictReader
from datetime import date
from functools import partial
from pathlib import Path
from shutil import rmtree

from typer import BadParameter

from mta_od_data._raptor import Version
from mta_od_data.access import EDGES, build_station_access
from mta_od_data.access import TABLE as DEFAULT_ACCESS
from mta_od_data.artifacts import (
    CACHE,
    cached,
    cached_value,
    key,
    locked,
    modules,
    used,
)
from mta_od_data.downloads import (
    entrances_csv,
    gtfs_feeds,
    lifts_csv,
    od_parquet,
    stations_csv,
)
from mta_od_data.extension import extensions
from mta_od_data.gtfs_corrections import CORRECTIONS, mistakes, write_corrected
from mta_od_data.mbta import build_mbta_fixture, fetch_feed
from mta_od_data.osm_cuts import filter_streets, station_bounds
from mta_od_data.platforms import (
    DEFAULT_AREAS_OUT,
    DEFAULT_LEVELS_OUT,
    DEFAULT_STACKED_OUT,
    EXTRACT_SHA256,
    build_platforms,
    fetch_extract,
)
from mta_od_data.platforms import DEFAULT_OUT as DEFAULT_PLATFORMS
from mta_od_data.prepare import od_parquet as year_parquet
from mta_od_data.raptor import DEFAULT_CONFIG, DEFAULT_STATIONS, ZSTD_LEVELS
from mta_od_data.routing import join_runs, pick_dates, route_range, split_run
from mta_od_data.scale_od import MAPPING, fetch_spreadsheet, fit_factors

# The date range the reports route.
# As `assign-range` does, they pick one date for each weekday of each month in it.
REPORT_FROM = date(2025, 8, 11)
REPORT_TO = date(2025, 12, 31)


def report_dates(month: str | None) -> tuple[date, date]:
    """The date range a report routes: `month` (`YYYY-MM`),
    or else the range for all the reports.
    A single month lets the snapshot tests check one month on each commit,
    which is a fifth of the routing."""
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


def streets(stations: Path = DEFAULT_STATIONS) -> Path:
    """The streets near `stations`, cut from Geofabrik's extract.
    The extract is fetched only when a cut is needed."""
    bounds = station_bounds(stations)
    entry = key(modules("mta_od_data.osm_cuts"), [], (EXTRACT_SHA256, bounds))

    def build(tmp: Path) -> None:
        extract = fetch_extract()
        kept = filter_streets(extract, tmp, bounds)
        print(f"cut {kept} ways from {extract}")

    return cached(CACHE / "streets" / f"{entry}.osm.pbf", build)


def od_factors(
    year: int, to_counts: bool, od_year: int = 2025, od: Path | None = None
) -> Path:
    """The factors from `scale-od --year year`,
    with `--to-counts` if `to_counts` is set."""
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


# The columns of `platforms.csv` that `raptor` reads (`platforms.rs`).
PLATFORM_COLUMNS = ["route", "prev_stop", "stop", "next_stop", "platform"]


def platform_rows(platforms: Path) -> list[tuple[str, ...]]:
    """The part of `platforms.csv` that routing reads.
    This leaves out how many trains stop at each platform,
    which changes with every new feed version."""
    with platforms.open(newline="") as f:
        return [tuple(row[c] for c in PLATFORM_COLUMNS) for row in DictReader(f)]


def picked_dates(
    start: date, end: date, weekends: bool = False, feeds: Path | None = None
) -> list[tuple[date, Path, int]]:
    """The dates that `pick_dates` chooses from `start` to `end`,
    each with its feed version's zip and the number of days it stands for.
    The versions are those in `feeds`, or by default `gtfs_versions.json5`'s.
    Cached, because working this out means reading every feed version,
    which takes seconds,
    while routing needs the versions only for the dates it actually routes."""
    gtfs = (feeds or gtfs_feeds()).resolve()
    zips = sorted(gtfs.glob("*.zip"))
    entry = key(
        [*modules("mta_od_data.routing", extensions()), *zips],
        [],
        (start, end, weekends),
    )
    picks = cached_value(
        CACHE / "picked-dates" / f"{entry}.pickle",
        lambda: [
            (day, version.path.name, days)
            for day, version, days in pick_dates(gtfs, start, end, weekends)
        ],
    )
    return [(day, gtfs / name, days) for day, name, days in picks]


def corrected(feed: Path) -> Path:
    """If `feed` has any of the MTA's known mistakes, a copy of it without them,
    and otherwise `feed` itself."""
    entry = key([*modules("mta_od_data.gtfs_corrections"), CORRECTIONS, feed], [], ())
    wrong = cached_value(
        CACHE / "gtfs-mistakes" / f"{entry}.pickle", lambda: mistakes(feed)
    )
    if not wrong:
        return feed

    def build(tmp: Path) -> None:
        tmp.mkdir()
        write_corrected(feed, tmp / feed.name, wrong)

    # The copy keeps the feed's file name,
    # because a run's manifest records by name which version each date is on.
    return cached(CACHE / "gtfs-corrected" / entry, build) / feed.name


def routed(
    street_walks: bool = False,
    start: date = REPORT_FROM,
    end: date = REPORT_TO,
    zstd_level: str = "fast",
    hourly: bool = True,
    weekends: bool = False,
    feeds: Path | None = None,
) -> Path:
    """The manifest from `raptor assign-range --from start --to end`,
    with `--street-walks` if `street_walks` is set,
    on the OD data of `start`'s year.
    The dates are routed first if they haven't been routed with the current inputs yet.
    With `weekends`, Saturdays and Sundays are included too.
    `feeds` has the feed versions to route on, if not `gtfs_versions.json5`'s.
    Without `hourly`, the run has no paths by hour, which are most of its size.
    Use that only for dates whose hourly paths no report reads (`free_transfers`),
    because a date needed both with and without them is routed twice."""
    picked = picked_dates(start, end, weekends, feeds)
    right = {feed: corrected(feed) for feed in {feed for _, feed, _ in picked}}
    picks = [(day, right[feed], days) for day, feed, days in picked]
    od = od_parquet(year_parquet(start.year)).resolve()
    stations = DEFAULT_STATIONS.resolve()
    platforms = DEFAULT_PLATFORMS.resolve()
    config = DEFAULT_CONFIG.resolve()
    access = DEFAULT_ACCESS.resolve()
    walks = (streets(stations).resolve(), access) if street_walks else None
    contents = [
        *modules("mta_od_data.routing", extensions()),
        stations,
        # The other platform files that `raptor` reads from next to `platforms.csv`.
        platforms.with_name(DEFAULT_STACKED_OUT.name),
        platforms.with_name(DEFAULT_LEVELS_OUT.name),
        config,
        # The measured walks and passages that `raptor` reads from next to its config.
        *sorted(
            {*config.parent.glob("*.csv"), *config.parent.glob("*.json5")} - {config}
        ),
        # The stops' platform edges, which it reads from next to the stations file
        # and from next to the entrances file.
        stations.with_name(EDGES.name),
        *(walks or ()),
        *([access.with_name(EDGES.name)] if walks else []),
    ]
    level = ZSTD_LEVELS[zstd_level]
    dates = CACHE / "routed-dates"
    # Hashed once and shared by all the dates, as the extension and the streets are big.
    shared = key(
        contents, [od], (street_walks, level, hourly, platform_rows(platforms))
    )
    entries = [
        dates / key([feed], [], (shared, day.isoformat())) for day, feed, _ in picks
    ]
    weighed = [
        (entry, days) for entry, (_, _, days) in zip(entries, picks, strict=True)
    ]
    run = (
        CACHE / "routing" / key([], [], [(entry.name, days) for entry, days in weighed])
    )

    def build(tmp: Path) -> None:
        # Only one run routes at a time, as each takes most of the memory there is,
        # and another may be routing the same dates.
        with locked(dates / "routing.lock"):
            missing = [
                (pick, entry)
                for pick, entry in zip(picks, entries, strict=True)
                if not entry.exists()
            ]
            if missing:
                print(f"routing {len(missing)} of {len(picks)} dates, {start} to {end}")
                # Route them in one call,
                # so that dates with the same trains are routed once.
                together = dates / f"{run.name}.partial"
                if together.exists():
                    rmtree(together)
                versions = {
                    feed: Version.open(feed) for feed in {f for (_, f, _), _ in missing}
                }
                route_range(
                    [(day, versions[feed], days) for (day, feed, days), _ in missing],
                    od,
                    stations,
                    platforms,
                    config,
                    level,
                    walks,
                    together,
                    hourly,
                )
                for (day, _, _), entry in missing:
                    cached(entry, partial(split_run, together, day))
                rmtree(together)
        join_runs(weighed, tmp, run)

    manifest = cached(run, build) / "manifest.csv"
    # Mark the date entries as used too,
    # so they're kept in case a run over other dates needs them.
    for entry in entries:
        used(entry)
    return manifest


def built_platforms() -> Path:
    """The files that `build platforms` writes,
    built into the cache rather than the package,
    so the tests can check the checked-in ones against them."""
    # Every feed version it reads, hashed by content, as in `routed`.
    feeds = sorted(gtfs_feeds().resolve().glob("*.zip"))
    entry = key([*modules("mta_od_data.platforms"), *feeds], [], EXTRACT_SHA256)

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
    """The files that `build station-access` writes,
    built into the cache rather than `data/`,
    so the tests can check the checked-in ones against them."""
    contents = [
        *modules("mta_od_data.access"),
        stations_csv().resolve(),
        entrances_csv().resolve(),
        lifts_csv().resolve(),
        # The checked-in platforms, which `osm_lengths` matches to stops.
        DEFAULT_PLATFORMS.resolve(),
    ]
    entry = key(contents, [], EXTRACT_SHA256)

    def build(tmp: Path) -> None:
        build_station_access(tmp / DEFAULT_ACCESS.name, tmp / EDGES.name)

    return cached(CACHE / "station-access" / entry, build)


def built_mbta_fixture() -> Path:
    """The files that `build mbta-fixture` writes,
    built into the cache rather than `raptor/`,
    so the tests can check the checked-in ones against them."""
    # Size and modification time are enough,
    # because `fetch_feed` checks the feed against its pinned hash.
    feed = fetch_feed().resolve()
    entry = key(modules("mta_od_data.mbta"), [feed], ())
    return cached(CACHE / "mbta-fixture" / entry, build_mbta_fixture)

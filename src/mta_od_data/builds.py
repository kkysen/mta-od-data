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
  the OSM extract by its pinned hash, so it's fetched only to be cut,
  and the MBTA's feed by size and modification time,
  so a commit that changes none of them checks them in no time.

Each date routed is an entry of its own (`routed-dates/`),
so a run routes only its dates no run has yet, together:
a month's run after all the reports' routes nothing,
and theirs after a month's routes only the other months.
It's keyed on its code and everything it reads:
`routing.py` and the package modules it imports,
the built `raptor` extension (`extension.extensions`),
the stations, the GTFS feed version it's routed on
(or its copy without the MTA's known mistakes, `corrected`),
what it reads of the platform CSVs (`platform_rows`),
and with `street_walks`, the streets and each entrance's time, all by content,
the OD Parquet by size and modification time, too big to hash on each run,
and its flags.
A run (`routing/`) is hard links to its dates' files,
keyed on those entries and the days each date stands for,
so a new feed version routes again only the dates it's picked for.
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

# The dates the reports route, as `assign-range` picks a weekday of each month in them.
REPORT_FROM = date(2025, 8, 11)
REPORT_TO = date(2025, 12, 31)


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


def streets(stations: Path = DEFAULT_STATIONS) -> Path:
    """The streets near `stations`, cut from Geofabrik's extract,
    which is fetched only to be cut."""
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


# The columns of `platforms.csv` that `raptor` reads (`platforms.rs`).
PLATFORM_COLUMNS = ["route", "prev_stop", "stop", "next_stop", "platform"]


def platform_rows(platforms: Path) -> list[tuple[str, ...]]:
    """What routing reads of `platforms.csv`: not how many trains stop at each,
    which every new feed version changes."""
    with platforms.open(newline="") as f:
        return [tuple(row[c] for c in PLATFORM_COLUMNS) for row in DictReader(f)]


def picked_dates(
    start: date, end: date, weekends: bool = False
) -> list[tuple[date, Path, int]]:
    """`pick_dates`' dates from `start` to `end`, each with its feed version's zip
    and the days it stands for: cached, as only reading every version tells,
    in seconds, which routing needs only for the dates it routes."""
    gtfs = gtfs_feeds().resolve()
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
    """`feed`, or its copy without the MTA's known mistakes, if it has any."""
    entry = key([*modules("mta_od_data.gtfs_corrections"), CORRECTIONS, feed], [], ())
    wrong = cached_value(
        CACHE / "gtfs-mistakes" / f"{entry}.pickle", lambda: mistakes(feed)
    )
    if not wrong:
        return feed

    def build(tmp: Path) -> None:
        tmp.mkdir()
        write_corrected(feed, tmp / feed.name, wrong)

    # By its own name, as a run's manifest says which version each date is on.
    return cached(CACHE / "gtfs-corrected" / entry, build) / feed.name


def routed(
    street_walks: bool = False,
    start: date = REPORT_FROM,
    end: date = REPORT_TO,
    zstd_level: str = "fast",
    hourly: bool = True,
    weekends: bool = False,
) -> Path:
    """`raptor assign-range --from start --to end`'s manifest,
    with `--street-walks` if `street_walks`, on the OD data of `start`'s year,
    routed first if it hasn't been on these inputs,
    and with `weekends`, its Saturdays and Sundays too.
    Without `hourly`, it has no paths by hour, most of a run's size:
    only for dates no report reads them of (`free_transfers`),
    as dates are routed again for each."""
    picked = picked_dates(start, end, weekends)
    feeds = {feed: corrected(feed) for feed in {feed for _, feed, _ in picked}}
    picks = [(day, feeds[feed], days) for day, feed, days in picked]
    od = od_parquet(year_parquet(start.year)).resolve()
    stations = DEFAULT_STATIONS.resolve()
    platforms = DEFAULT_PLATFORMS.resolve()
    config = DEFAULT_CONFIG.resolve()
    access = DEFAULT_ACCESS.resolve()
    walks = (streets(stations).resolve(), access) if street_walks else None
    contents = [
        *modules("mta_od_data.routing", extensions()),
        stations,
        # The platforms `raptor` reads beside `platforms.csv`.
        platforms.with_name(DEFAULT_STACKED_OUT.name),
        platforms.with_name(DEFAULT_LEVELS_OUT.name),
        config,
        # The measured walks and passages it reads beside its config.
        *sorted(
            {*config.parent.glob("*.csv"), *config.parent.glob("*.json5")} - {config}
        ),
        # The stops' platform edges it reads beside the stations,
        # and beside the entrances.
        stations.with_name(EDGES.name),
        *(walks or ()),
        *([access.with_name(EDGES.name)] if walks else []),
    ]
    level = ZSTD_LEVELS[zstd_level]
    dates = CACHE / "routed-dates"
    # Hashed once for all the dates, as the extension and the streets are big.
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
        # One run routes at a time, as each takes most of the memory there is,
        # and another may be routing the same dates.
        with locked(dates / "routing.lock"):
            missing = [
                (pick, entry)
                for pick, entry in zip(picks, entries, strict=True)
                if not entry.exists()
            ]
            if missing:
                print(f"routing {len(missing)} of {len(picks)} dates, {start} to {end}")
                # Together, as dates whose trains are the same are routed once.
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
    # Its dates' too, for as long as a run of other dates may want them.
    for entry in entries:
        used(entry)
    return manifest


def built_platforms() -> Path:
    """`build platforms`'s files, built into the cache rather than the package,
    for the tests to check the checked-in ones against."""
    # Every feed version it reads, by content, as `routed` keys them.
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
    """`build station-access`'s files, built into the cache rather than `data/`,
    for the tests to check the checked-in ones against."""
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
    """`build mbta-fixture`'s files, built into the cache rather than `raptor/`,
    for the tests to check the checked-in ones against."""
    # By its size and time, as `fetch_feed` checks it against its pinned hash.
    feed = fetch_feed().resolve()
    entry = key(modules("mta_od_data.mbta"), [feed], ())
    return cached(CACHE / "mbta-fixture" / entry, build_mbta_fixture)

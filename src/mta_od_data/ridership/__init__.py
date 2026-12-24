"""Average weekday ridership by station complex, station, station direction, route,
or line,
from `mta-od-data raptor assign-range`'s paths.

Every measure is a sum of the riders on paths.
So each path's riders are first averaged over the manifest's dates
(`load_path_riders`),
and the sums are taken over those averages.
There is one column for each way of counting riders:
as in the OD data, and scaled to 2019's counted entries (`scale-od`'s factors).
Both include fare evaders unless `--no-fare-evasion` is given.

- A place (complex, station, station direction, or platform) counts:
  - each ride that boards or alights there,
  - which of those boardings and alightings are transfers
    (all but the journey's first boarding and last alighting),
  - riders transferring there: each change from one ride to the next counts
    at the place where the rider gets off and the place where they get on,
    or only once if those are the same place,
  - and riders staying on a train that stops there.

  With `--route` but not `--by route`,
  two consecutive rides on `--route`'s routes that change at the same stop
  count as one ride.
  For example, an N to R change at 59 St is then neither a boarding nor an alighting.
- A route counts each journey that rides it once,
  however many of the journey's rides are on the route.
  Riders on a route with an express variant (5X, 6X, 7X, FX)
  count in the route's row, `5`,
  and again in the local row, `5L`, or the express row, `5X`.
- A line counts each journey that rides its track once.
  A ride is on a line's track
  if it goes between two stops that are next to each other on the line (`lines.json5`).
  `raptor` paths list every stop a ride stops at.
"""

from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Mapping, Sequence
from csv import DictReader
from pathlib import Path
from typing import Annotated, Any

import json5
from typer import BadParameter, Context, Option, Typer

from mta_od_data import DATA
from mta_od_data.analyze.common import COMBINED_COMPLEXES, Names, load_names
from mta_od_data.analyze.markdown import (
    collapsible_chart,
    details,
    table_row,
    table_rule,
    title_case,
)
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.bullets import with_bullets
from mta_od_data.invocation import produced_by
from mta_od_data.ridership.cache import cached_compute
from mta_od_data.ridership.charts import Chart, table_charts
from mta_od_data.ridership.compute import (
    CAR_FT,
    PLACES,
    By,
    Column,
    RouteService,
    base_route,
    load_train_lengths,
    period,
)
from mta_od_data.ridership.day_types import (
    DAY_TYPES,
    HIGHEST_OF,
    DayType,
    day_links,
    day_out,
    day_under,
    described,
)
from mta_od_data.ridership.trips import Train, highest_trains

app = Typer()

HERE = Path(__file__).parent
# By default, riders are also scaled to the entries counted in 2019
# (`scale-od --to-counts`), before the pandemic.
# There is no column scaled to the counts of the OD data's own year,
# because it barely differed from the unscaled one:
# the OD data's trips are within ~1% of 2025's counts systemwide,
# and within 2% at 80% of stations.
DEFAULT_SCALED_TO = 2019
DEFAULT_LINES = HERE / "lines.json5"
DIRECTION_LABELS = HERE / "direction_labels.json5"
# Each platform's area, from OpenStreetMap (`mta-od-data build platforms`).
PLATFORM_AREAS = HERE / "platform_areas.csv"
DEFAULT_STATIONS = DATA / "stations.csv"
DEFAULT_COMPLEXES = DATA / "complexes.csv"
# A "car" here is a fixed length of train,
# so that routes with different train lengths can be compared.
CAR_CHART_NOTE = f"*a car is {CAR_FT} ft of train"
CAR_NOTE = (
    f"\\* A car here means {CAR_FT} ft of train, "
    "about the length of one B Division car. "
    "This lets routes with different train lengths be compared. "
    "Train lengths are in `train_lengths.json5`."
)


def busiest(
    rows: Iterable[tuple[Any, ...]],
) -> dict[tuple[Any, ...], tuple[int, float]]:
    """Each key's busiest hour and that hour's riders,
    from `(*key, hour, riders)` rows.
    If hours tie, the earliest one."""
    by_key: defaultdict[tuple[Any, ...], dict[int, float]] = defaultdict(dict)
    for *key, hour, riders in sorted(rows, key=as_text):
        hours = by_key[tuple(key)]
        hours[hour] = hours.get(hour, 0.0) + riders

    def most(hour_riders: tuple[int, float]) -> tuple[int, int]:
        hour, riders = hour_riders
        return (round(riders), -hour)

    return {k: max(hours.items(), key=most) for k, hours in by_key.items()}


def peak_heads(cols: Sequence[Column]) -> list[str]:
    return ["Peak Hour", f"Riders in Peak Hour, {cols[0].label}"]


def peak_cells(
    peaks: dict[tuple[Any, ...], tuple[int, float]], key: tuple[Any, ...]
) -> list[str]:
    if key not in peaks:
        return ["", ""]
    hour, riders = peaks[key]
    return [clock(hour), fmt(riders)]


def clock(hour: int) -> str:
    """The clock time at which a service day's hour (4 to 27) starts."""
    return clock_time(hour * 3600)


def as_text(row: tuple[Any, ...]) -> tuple[str, ...]:
    return tuple(map(str, row))


def by_riders(row: tuple[Any, ...]) -> tuple[int, str]:
    """The sort key of a `(name, riders, ...)` row:
    busiest first, by the riders as shown (rounded)."""
    return (-round(row[1]), row[0])


def by_line_then_riders(row: tuple[Any, ...]) -> tuple[str, int, str]:
    """The sort key of a `(route, line, riders, ...)` row."""
    return (row[1], -round(row[2]), row[0])


def fmt(x: float | None, digits: int = 0) -> str:
    return f"{x or 0:,.{digits}f}"


# Short forms of compass directions,
# to be about as short as labels like `Uptown` or `Manhattan`.
COMPASS = {
    "Northbound": "NB",
    "Southbound": "SB",
    "Eastbound": "EB",
    "Westbound": "WB",
}


# A platform's routes include any route with at least this share of its trains,
# even if the MTA doesn't list the route at the station for daytime,
# like the M at 53 St, which is listed there only until December 2025.
# Occasional stray trains, and trains that run local only early and late,
# make up at most 10% of a platform's trains, and real service at least 21%.
UNLISTED = 0.15
SHUTTLES = frozenset({"GS", "FS", "H"})


def platform_labels(names: Names, rows: list[tuple[Any, ...]]) -> dict[str, str]:
    """A label for each platform, from `platform_routes`' `rows`:
    the station's name, then the routes at this platform (not the whole station).
    If it's the station's only platform, that's all, e.g. `1 Av (L)`.
    Otherwise the label also has the directions the routes go,
    e.g. `34 St-Penn Station, Uptown & Downtown [A]`,
    or `Queensboro Plaza, Outbound [7] & Astoria N,W`.
    In the latter form, a route alone is bracketed so it's drawn as a bullet.
    Express variants, e.g. `7X`, are only shown
    if they're needed to tell the station's platforms apart."""
    overrides = json5.loads(DIRECTION_LABELS.read_text(), allow_duplicate_keys=False)

    station: dict[str, str] = {}
    # For each platform, its routes in each direction, by the direction's label.
    ways: defaultdict[str, defaultdict[str, set[str]]] = defaultdict(
        lambda: defaultdict(set)
    )
    for platform, stop, d, routes, shares in rows:
        station.setdefault(platform, stop)
        override = overrides.get(stop, {})
        where = override.get(d, names.direction.get((stop, d), d))
        listed = names.routes.get(stop, frozenset())
        # Leave out routes that only a few rerouted trains run here.
        usual = [
            r
            for r, share in zip(routes, shares, strict=True)
            if share >= UNLISTED
            or base_route(r) in listed
            or (r in SHUTTLES and "S" in listed)
        ]
        for r in usual or routes:
            ways[platform][override[r][d] if r in override else where].add(r)

    def listing(routes: Iterable[str]) -> str:
        found = sorted(set(routes))
        return f"[{found[0]}]" if len(found) == 1 else ",".join(found)

    def alone(p: str, of: Callable[[str], str]) -> str:
        routes = sorted({of(r) for rs in ways[p].values() for r in rs})
        return f"{names.stop.get(station[p], station[p])} ({','.join(routes)})"

    def with_ways(p: str, of: Callable[[str], str]) -> str:
        # Group together the directions that have the same routes.
        wheres: defaultdict[str, list[str]] = defaultdict(list)
        # "Last Stop" isn't a direction that helps tell which platform this is.
        going = {w: rs for w, rs in ways[p].items() if w != "Last Stop"}
        if not going:
            return alone(p, of)
        for where, rs in going.items():
            wheres[listing(map(of, rs))].append(COMPASS.get(where, where))
        each = (f"{' & '.join(ws)} {rs}" for rs, ws in wheres.items())
        return f"{names.stop.get(station[p], station[p])}, {' & '.join(each)}"

    platforms: defaultdict[str, list[str]] = defaultdict(list)
    for p, stop in station.items():
        platforms[names.station.get(stop, stop)].append(p)
    labels: dict[str, str] = {}
    for ps in platforms.values():
        label = alone if len(ps) == 1 else with_ways
        tried = {p: label(p, base_route) for p in ps}
        if len(set(tried.values())) < len(ps):
            tried = {p: label(p, str) for p in ps}
        labels |= tried
    # If two platforms still have the same label, add the station's routes.
    count = Counter(labels.values())
    return {
        p: f"{label}, of {names.station.get(station[p], station[p])}"
        if count[label] > 1
        else label
        for p, label in labels.items()
    }


def place_table(
    by: By,
    with_route: bool,
    rows: list[tuple[Any, ...]],
    hours: list[tuple[Any, ...]],
    platforms: list[tuple[Any, ...]],
    loads: list[tuple[Any, ...]],
    changes: list[tuple[Any, ...]],
    cols: list[Column],
    names_: Names,
) -> list[str]:
    """`place_rows`' rows as a table.
    Each place's busiest hour comes from `hours`,
    `(stop, dir, platform, [route,] hour, riders on + off)` rows,
    and its riders changing trains from `change_rows`' `changes`.
    A platform also gets its area, its riders on and off per m²,
    and the most riders on it at once,
    which comes from `loads`, `(stop, dir, platform, minute, riders)` rows."""
    platform_names = platform_labels(names_, platforms) if by is By.PLATFORM else {}
    areas: dict[str, float] = load_platform_areas() if by is By.PLATFORM else {}
    fixed = fix_platform_areas(areas, platforms)

    def label(stop: str, d: str, platform: str) -> tuple[str, ...]:
        match by:
            case By.COMPLEX:
                c = names_.complex_of.get(stop, "")
                return (names_.complex.get(c, c),)
            case By.STATION:
                return (names_.station.get(stop, stop),)
            case By.STATION_DIRECTION:
                where = names_.direction.get((stop, d), d)
                return names_.station.get(stop, stop), where
            case By.PLATFORM:
                if platform:
                    return (platform_names.get(platform, platform),)
                # OSM's routes don't say which platform this stop uses,
                # so label it by its direction.
                where = names_.direction.get((stop, d), d)
                name = names_.station.get(stop, stop)
                return (f"{name}, {where}, platform unknown",)
        raise AssertionError(by)

    # Complexes sum their stations' rows.
    k = len(cols)
    merged: defaultdict[tuple[str, ...], list[float]] = defaultdict(
        lambda: [0.0] * (k + 5)
    )
    # The index in `merged` of riders changing trains,
    # just after transfers on and off.
    changing = k + 3

    def identity(stop: str, d: str, platform: str) -> tuple[str, ...]:
        """The ID of the place a row is at.
        No two places may have the same name."""
        match by:
            case By.COMPLEX:
                return (names_.complex_of.get(stop, ""),)
            case By.STATION:
                return (stop,)
            case By.STATION_DIRECTION:
                return (stop, d)
            case By.PLATFORM:
                return (platform,) if platform else (stop, d)
        raise AssertionError(by)

    def places(stop: str, d: str, platform: str) -> list[tuple[tuple[str, ...], ...]]:
        """Each `(label, identity)` that a row counts toward:
        its own place, and for a complex, any virtual complex it's part of."""
        own = (label(stop, d, platform), identity(stop, d, platform))
        if by is not By.COMPLEX:
            return [own]
        also = names_.combined_of.get(names_.complex_of.get(stop, ""), [])
        return [own, *(((names_.complex[c],), (c,)) for c in also)]

    named: dict[tuple[str, ...], tuple[str, ...]] = {}
    # Sort the rows so that floating-point sums over a complex's stations
    # are added in the same order every run.
    for row in sorted(rows, key=as_text):
        stop, d, platform, *rest = row
        grp = (rest.pop(0),) if with_route else ()
        for name, place in places(stop, d, platform):
            key = (*name, *grp)
            if named.setdefault(key, place) != place:
                raise ValueError(f"{named[key]} and {place} are both named {key}")
            for j, v in enumerate(rest):
                merged[key][j + (j >= changing)] += v or 0.0
    # Count each change once at each place (by identity)
    # where the rider gets off or gets on.
    # It counts only once if both are the same place,
    # or for a virtual complex that both places are part of.
    for *ends, riders in sorted(changes, key=as_text):
        touched: dict[tuple[str, ...], tuple[str, ...]] = {}
        for stop, d, platform, groups in (ends[:4], ends[4:]):
            if stop is None:
                continue
            for grp in [(g,) for g in groups] if with_route else [()]:
                for name, place in places(stop, d, platform):
                    touched[(*place, *grp)] = (*name, *grp)
        for key in touched.values():
            merged[key][changing] += riders
    peaks = busiest(
        (*name, *rest) for stop, d, p, *rest in hours for name, _ in places(stop, d, p)
    )
    most = {label(stop, d, p): (m, r) for stop, d, p, m, r in loads}
    head = [
        *(
            ["Station", "Direction"]
            if by is By.STATION_DIRECTION
            else [by.value.title()]
        ),
        *(["Route"] if with_route else []),
    ]
    lines = [
        table_row(
            *head,
            *(f"On + Off, {c.label}" for c in cols),
            f"On, {cols[0].label}",
            f"Off, {cols[0].label}",
            f"Transfers On + Off, {cols[0].label}",
            f"Riders Transferring, {cols[0].label}",
            f"Staying On, {cols[0].label}",
            "Peak Hour",
            f"On + Off in Peak Hour, {cols[0].label}",
            *(
                [
                    "Area (m²)",
                    f"On + Off per m², {cols[0].label}",
                    f"On + Off in Peak Hour per m², {cols[0].label}",
                ]
                if areas
                else []
            ),
            *(
                [
                    "Most On Platform At",
                    f"Most On Platform, {cols[0].label}",
                    f"Most On Platform per m², {cols[0].label}",
                ]
                if most
                else []
            ),
        ),
        table_rule(
            "l" * len(head)
            + "r" * (k + 5)
            + "lr"
            + "rrr" * bool(areas)
            + "lrr" * bool(most)
        ),
    ]

    # Sort by the rounded riders, as shown,
    # so that rows showing the same number always come out in the same order.
    def by_riders_shown(
        item: tuple[tuple[str, ...], list[float]],
    ) -> tuple[int, tuple[str, ...]]:
        key, vs = item
        return (-round(vs[0]), key)

    for key, vs in sorted(merged.items(), key=by_riders_shown):
        hour, riders = peaks.get(key, (None, 0.0))
        peak = (clock(hour), fmt(riders)) if hour is not None else ("", "")
        crowding: list[str] = []
        if areas:
            area = areas.get(named[key][0])
            mark = "†" if named[key][0] in fixed else ""
            crowding = (
                [fmt(area) + mark, fmt(vs[0] / area, 1), fmt(riders / area, 2)]
                if area
                else ["", "", ""]
            )
        on_platform: list[str] = []
        if most:
            at, n = most.get(key, (None, 0.0))
            area = areas.get(named[key][0])
            on_platform = (
                [clock_time(at * 60), fmt(n), fmt(n / area, 2) if area else ""]
                if at is not None
                else ["", "", ""]
            )
        lines.append(
            table_row(*key, *(fmt(v) for v in vs), *peak, *crowding, *on_platform)
        )
    if fixed:
        outlines = ", ".join(
            f"`{p}` (mapped as {fmt(own)} m²) uses the area of `{big}`"
            for p, (own, big) in sorted(fixed.items())
        )
        lines += [
            "",
            "† This platform's outline in OpenStreetMap is "
            f"under {PART_MAPPED:.0%} of the area of another platform at its station, "
            "so probably only part of it is mapped. "
            "The table uses the other platform's area instead: "
            f"{outlines}.",
        ]
    if by is By.COMPLEX:
        combined = "; ".join(
            f"{names_.complex['+'.join(ids)]} combines "
            + " and ".join(names_.complex[i] for i in ids)
            for ids in COMBINED_COMPLEXES
        )
        lines += [
            "",
            "Some rows combine complexes that riders can walk between "
            f"without paying another fare: {combined}. "
            "Each of those complexes also has its own row. "
            "In a combined row, a rider who stays on a train "
            "that stops at more than one of its complexes counts once at each.",
        ]
    return lines


# A platform with less than this share of its station's biggest platform's area
# is assumed to be only partly mapped.
PART_MAPPED = 0.25


def fix_platform_areas(
    areas: dict[str, float], platforms: list[tuple[Any, ...]]
) -> dict[str, tuple[float, str]]:
    """Fixes platforms in `areas` whose area is under `PART_MAPPED`
    of the biggest platform's at the same stop.
    Such an OpenStreetMap outline likely covers only part of the platform
    (Newkirk Plaza's southbound one covers 20 m of a 150 m platform),
    so it gets the biggest platform's area.
    `platforms` are `platform_routes`' `(platform, stop, dir, routes, shares)` rows.
    Returns, for each fixed platform,
    its original area and the platform whose area it now has."""
    at: defaultdict[str, set[str]] = defaultdict(set)
    for platform, stop, *_ in platforms:
        if platform in areas:
            at[stop].add(platform)
    fixed: dict[str, tuple[float, str]] = {}
    for ps in at.values():
        big = max(sorted(ps), key=areas.__getitem__)
        for p in sorted(ps):
            if areas[p] < PART_MAPPED * areas[big] and p not in fixed:
                fixed[p] = (areas[p], big)
    for p, (_, big) in fixed.items():
        areas[p] = areas[big]
    return fixed


def load_platform_areas() -> dict[str, float]:
    """Each platform's area in m², by its OSM element ID, e.g. `w426103243`."""
    with PLATFORM_AREAS.open() as f:
        return {r["platform"]: float(r["area_m2"]) for r in DictReader(f)}


def route_order(riders: dict[str, float]) -> list[str]:
    """Routes busiest first, with each route's variants right after it."""

    def order(g: str) -> tuple[int, str, bool, str]:
        base = base_route(g)
        return (-round(riders.get(base, 0.0)), base, g != base, g)

    return sorted(riders, key=order)


@app.command()
def ridership(
    ctx: Context,
    by: Annotated[
        list[By],
        Option(
            help=(
                "What to total riders by. Repeat to combine route with one of "
                "complex, station, station-direction, or line"
            )
        ),
    ],
    route: Annotated[
        list[str] | None,
        Option(
            help=(
                "Only count rides on these routes, named as in the `--by route` rows "
                "(repeatable), "
                "e.g. --route 1, or --route N --route R --route W for one group"
            )
        ),
    ] = None,
    unscaled: Annotated[
        bool,
        Option(help="Show unscaled riders, as in the OD data, in the first column"),
    ] = True,
    fare_evasion: Annotated[
        bool,
        Option(
            help=(
                "Also count fare evaders, dividing riders by 1 minus the evasion rate "
                "in each date's quarter, or in the year scaled to"
            )
        ),
    ] = True,
    lines: Annotated[
        Path, Option(help="File of named lines for --by line")
    ] = DEFAULT_LINES,
    top: Annotated[
        int,
        Option(
            help="With --by trip, how many of each route's most crowded trains to list"
        ),
    ] = 1,
    month: Annotated[
        str | None,
        Option(
            help=(
                "Only route the dates in this month, YYYY-MM, "
                "instead of all the reports' dates"
            )
        ),
    ] = None,
    each_day: Annotated[
        bool,
        Option(
            help="With --by trip, also write a report for each kind of day "
            "(weekdays, weekends, and each day of the week) "
            "in folders next to --markdown-out"
        ),
    ] = False,
    markdown_out: Annotated[
        Path | None, Option(help="Write the report to this file instead of stdout")
    ] = None,
) -> None:
    """Report average weekday ridership
    by station complex, station, station direction, platform, route, line, or trip,
    for the dates of `mta-od-data raptor assign-range`.
    """
    # Imported here, not at the top,
    # because `builds` imports `platforms`, which imports this package.
    from mta_od_data.builds import od_factors as fit_od_factors
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    route = route or []
    dims = set(by)
    if By.TRIP in dims and len(dims) > 1:
        raise BadParameter("trip can't be combined", param_hint="--by")
    places = dims & PLACES
    if By.TRIP not in dims and (
        len(dims) != len(by)
        or len(places) > 1
        or (places and By.LINE in dims)
        or (len(dims) > 1 and By.ROUTE not in dims)
    ):
        raise BadParameter(
            "give one of complex, station, station-direction, platform, route, "
            "or line, optionally combined with route",
            param_hint="--by",
        )
    if each_day and (By.TRIP not in dims or markdown_out is None):
        raise BadParameter(
            "needs --by trip and --markdown-out", param_hint="--each-day"
        )
    # Only after checking the arguments, as these can take minutes routing.
    od_factors = [fit_od_factors(DEFAULT_SCALED_TO, to_counts=True)]
    routing = "`mta-od-data raptor assign-range` works out which trains they take"
    manifest = routed(start=start, end=end, weekends=By.TRIP in dims)
    got = cached_compute(
        by,
        route,
        manifest,
        od_factors,
        unscaled,
        fare_evasion,
        lines,
        top,
        (DAY_TYPES if each_day else HIGHEST_OF) if By.TRIP in dims else (),
    )
    days, cols = got.days, got.cols
    if By.TRIP in dims:
        compared = {day: got.trains[day] for day in HIGHEST_OF}
        pages: dict[DayType | None, list[Train]] = {None: highest_trains(compared, top)}
        if each_day:
            pages = {**pages, **got.trains}
        for day, trains in pages.items():
            trip_page(
                ctx, route, manifest, fare_evasion, trains, day, each_day, markdown_out
            )
        return
    with_route = By.ROUTE in dims and len(dims) > 1

    if places:
        (place,) = places
        table = place_table(
            place,
            with_route,
            got.rows,
            got.hours,
            got.platforms,
            got.loads,
            got.changes,
            cols,
            load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES),
        )
        keys = (2 if place is By.STATION_DIRECTION else 1) + with_route
        what = place.value.replace("-", " ")
        first = cols[0].label
        specs = [
            Chart(
                "riders",
                f"Riders On and Off by {title_case(what)}",
                [f"On + Off, {c.label}" for c in cols],
                [c.label for c in cols],
                "Riders On and Off per Weekday",
            )
        ]
        if place is By.PLATFORM and not with_route:
            specs += [
                Chart(
                    "per-m2",
                    "Riders On and Off per m² of Platform",
                    [f"On + Off per m², {first}"],
                    [first],
                    "Riders On and Off per m² per Weekday",
                ),
                Chart(
                    "peak-per-m2",
                    "Riders On and Off in the Peak Hour per m² of Platform",
                    [f"On + Off in Peak Hour per m², {first}"],
                    [first],
                    "Riders On and Off per m² in the Peak Hour",
                    label=peak_hour_label,
                    align="rr",
                ),
                Chart(
                    "most-on-platform",
                    "Most Riders on the Platform at Once",
                    [f"Most On Platform, {first}"],
                    [first],
                    "Riders on the Platform",
                    label=most_on_label,
                    align="rr",
                ),
                Chart(
                    "most-on-platform-per-m2",
                    "Most Riders on the Platform at Once per m²",
                    [f"Most On Platform per m², {first}"],
                    [first],
                    "Riders on the Platform per m²",
                    label=most_on_label,
                    align="rr",
                ),
            ]
    elif By.LINE in dims:
        if with_route:
            peaks = busiest(got.hours)
            table = [
                table_row("Line", "Route", *(c.label for c in cols), *peak_heads(cols)),
                table_rule("ll" + "r" * len(cols) + "lr"),
            ]
            for g, name, *vs in sorted(got.rows, key=by_line_then_riders):
                if not route or g in route:
                    table.append(
                        table_row(
                            name,
                            g,
                            *(fmt(v) for v in vs),
                            *peak_cells(peaks, (name, g)),
                        )
                    )
            keys = 2
            specs = [riders_chart("Riders by Line and Route", cols)]
        else:
            peaks = busiest(got.hours)
            table = [
                table_row("Line", *(c.label for c in cols), *peak_heads(cols)),
                table_rule("l" + "r" * len(cols) + "lr"),
            ]
            for name, *vs in sorted(got.rows, key=by_riders):
                table.append(
                    table_row(name, *(fmt(v) for v in vs), *peak_cells(peaks, (name,)))
                )
            keys = 1
            specs = [riders_chart("Riders by Line", cols)]
    else:
        riders = {grp: vs for grp, *vs in got.rows}
        if route:
            riders = {g: vs for g, vs in riders.items() if g in route}
        peaks = busiest(got.hours)
        first = cols[0].label
        table = [
            table_row(
                "Route",
                *(c.label for c in cols),
                "Route-km",
                f"Per Route-km, {first}",
                "Trips",
                "Train-km",
                f"Per Train-km, {first}",
                f"Per Car\\*-km, {first}",
                *peak_heads(cols),
            ),
            table_rule("l" + "r" * (len(cols) + 6) + "lr"),
        ]
        for grp in route_order({g: vs[0] for g, vs in riders.items()}):
            s = got.service.get(grp, RouteService())
            vs = riders[grp]
            table.append(
                table_row(
                    grp,
                    *(fmt(v) for v in vs),
                    fmt(s.route_km, 1),
                    fmt(vs[0] / s.route_km if s.route_km else None),
                    fmt(s.trips),
                    fmt(s.train_km),
                    fmt(vs[0] / s.train_km if s.train_km else None, 1),
                    fmt(vs[0] / s.car_km if s.car_km else None, 2),
                    *peak_cells(peaks, (grp,)),
                )
            )

        table += ["", CAR_NOTE]
        keys = 1
        specs = [
            riders_chart("Riders by Route", cols),
            Chart(
                "per-route-km",
                "Riders per Route-km",
                [f"Per Route-km, {first}"],
                [first],
                "Riders per Route-km",
            ),
            Chart(
                "per-train-km",
                "Riders per Train-km",
                [f"Per Train-km, {first}"],
                [first],
                "Riders per Train-km",
            ),
            Chart(
                "per-car-km",
                "Riders per Car*-km",
                [f"Per Car\\*-km, {first}"],
                [first],
                "Riders per Car*-km",
                CAR_CHART_NOTE,
            ),
        ]

    charts = save_charts(
        markdown_out, table, keys, chart_subtitle(manifest, fare_evasion), specs
    )
    report = render(
        ctx, by, route, manifest, routing, days, cols, fare_evasion, table, charts
    )
    write(report, markdown_out)


def trip_page(
    ctx: Context,
    route: Sequence[str],
    manifest: Path,
    fare_evasion: bool,
    trains: Sequence[Train],
    day: DayType | None,
    each_day: bool,
    markdown_out: Path | None,
) -> None:
    """Writes the `--by trip` report for one kind of day,
    or if `day` is `None`, the one showing the highest of `HIGHEST_OF`'s days."""
    out = markdown_out and day_out(markdown_out, day)
    if out:
        out.parent.mkdir(exist_ok=True)
    label = period(manifest)
    table = trip_table(trains, load_names(DEFAULT_STATIONS, DEFAULT_COMPLEXES), label)
    table += ["", CAR_NOTE]
    evaders = " with fare evaders" if fare_evasion else ""
    subtitle, riders = described(
        [day] if day else HIGHEST_OF,
        read_manifest(manifest),
        evaders,
        "each route",
    )
    charts = save_charts(
        out,
        table,
        2,
        subtitle,
        [
            Chart(
                "peak-load",
                "Each Route's Most Crowded Train",
                [f"Peak Load, {label}"],
                ["Peak load"],
                "Riders on the Train",
                label=peak_label,
                align="rmlr",
            ),
            Chart(
                "peak-per-car",
                "Each Route's Most Crowded Train, per Car*",
                ["Peak per Car\\*"],
                ["Peak per car"],
                "Riders per Car*",
                CAR_CHART_NOTE,
                peak_label,
                "rmlr",
            ),
        ],
    )
    scope = f" on {', '.join(route)}" if route else ""
    on = f" on {title_case(day.several)}" if day else ""
    lines = [
        f"# Ridership by Trip{scope}{on}",
        "",
        *([day_links(day, out.name), ""] if each_day and out else []),
        "This report lists the most crowded trains of each route: "
        "those with the most riders on board at once.",
        riders,
        "A train's load is the number of riders on board between two stops, "
        "averaged over the days the train runs. "
        "It's counted as the same train on different dates "
        "if it has the same route, direction, first stop, "
        "departure time from that stop, and list of stops.",
        "A train is only listed if it is fullest on its route's usual track, "
        "between two stops that at least a tenth of the route's trains stop at. "
        "For example, an R to 96 St that is fullest on Second Av is left out, "
        "but an E to Jamaica-179 St that is fullest on Queens Blvd is listed.",
        "",
        "- Train: when the train leaves its first stop, and its first and last stops.",
        "- Peak Load: the riders on board where the train is fullest.",
        "- Peak Between: the two stops the train is between when it is fullest.",
        "- Leaving At: when it leaves the first of those two stops.",
        *([] if day else ["- Day: the kind of day with that highest average."]),
        "- Days Run: the number of days the train ran, "
        "among the days that are averaged.",
        "",
        f"Produced by `{produced_by(ctx)}`.",
        "",
        *table_and_charts(table, charts),
    ]
    write("\n".join(lines) + "\n", out)


def peak_label(row: Mapping[str, str]) -> dict[str, str]:
    """A chart label for a `trip_table` row: where and when its train is fullest,
    with the route between the two stations, like `Court Sq-23 St`, `F`, ...."""
    a, b = row["Peak Between"].split(" to ")
    return {
        "From": a,
        "Route": row["Route"],
        "To": b,
        "Leaving At": day_under(row["Leaving At"], row),
    }


def peak_hour_label(row: Mapping[str, str]) -> dict[str, str]:
    """A chart label for a `place_table` row: its platform and peak hour."""
    return {h: row[h] for h in ("Platform", "Peak Hour")}


def most_on_label(row: Mapping[str, str]) -> dict[str, str]:
    """A chart label for a `place_table` row:
    its platform and when the platform is fullest."""
    return {"Platform": row["Platform"], "Most At": row["Most On Platform At"]}


def riders_chart(title: str, cols: Sequence[Column]) -> Chart:
    names = [c.label for c in cols]
    return Chart("riders", title, names, names, "Riders per Weekday")


def chart_subtitle(manifest: Path, fare_evasion: bool) -> str:
    dates = sorted(row["date"] for row in read_manifest(manifest))
    evaders = " with fare evaders" if fare_evasion else ""
    return f"Average weekday{evaders}, {dates[0]} to {dates[-1]}"


def save_charts(
    markdown_out: Path | None,
    table: list[str],
    keys: int,
    subtitle: str,
    specs: Sequence[Chart],
) -> list[tuple[str, str]]:
    """Writes the `specs` charts of `table`
    next to `markdown_out`, as `<its name>-<slug>.svg`.
    Returns each chart's title and file name, for the report to show."""
    if markdown_out is None:
        return []
    shown = []
    for spec, svg in zip(
        specs, table_charts(table, keys, subtitle, specs).values(), strict=True
    ):
        file = markdown_out.with_name(f"{markdown_out.stem}-{spec.slug}.svg")
        file.write_text(svg)
        shown.append((spec.title, file.name))
    return shown


def write(report: str, markdown_out: Path | None) -> None:
    if markdown_out is None:
        print(report, end="")
    else:
        markdown_out.write_text(with_bullets(report))
        print(f"Wrote {markdown_out}")


def clock_time(secs: int) -> str:
    """Converts seconds on the service day's clock to a time of day, `H:MM AM`."""
    hour = secs // 3600 % 24
    return f"{(hour - 1) % 12 + 1}:{secs % 3600 // 60:02} {'AM' if hour < 12 else 'PM'}"


def trip_table(trains: Sequence[Train], names: Names, label: str) -> list[str]:
    def stop(s: str) -> str:
        return names.stop.get(s, s)

    lengths = load_train_lengths()
    day_column = any(t.day for t in trains)

    lines = [
        table_row(
            "Route",
            "Train",
            f"Peak Load, {label}",
            "Train Length (ft)",
            "Peak per Car\\*",
            "Peak Between",
            *(["Day"] if day_column else []),
            "Leaving At",
            "Days Run",
        ),
        table_rule("llrrrl" + "l" * day_column + "lr"),
    ]
    for t in trains:
        lines.append(
            table_row(
                t.route,
                f"{clock_time(t.first_departure)} {stop(t.first_stop)}"
                f" to {stop(t.last_stop)}",
                fmt(t.peak),
                fmt(lengths.get(t.route)),
                fmt(t.peak / lengths[t.route] * CAR_FT if t.route in lengths else None),
                f"{stop(t.peak_stop)} to {stop(t.peak_next)}",
                *([t.day.title] if t.day else []),
                clock_time(t.peak_departure),
                str(t.days),
            )
        )
    return lines


def render(
    ctx: Context,
    by: Iterable[By],
    route: Sequence[str],
    manifest: Path,
    routing: str,
    days: int,
    cols: Sequence[Column],
    fare_evasion: bool,
    table: list[str],
    charts: Sequence[tuple[str, str]] = (),
) -> str:
    dates = sorted(row["date"] for row in read_manifest(manifest))
    bys = " and ".join(b.value.replace("-", " ") for b in by)
    scope = f" on {', '.join(route)}" if route else ""
    evaders = ", including fare evaders" if fare_evasion else ""
    lines = [
        f"# Ridership by {title_case(bys)}{scope}",
        "",
        *counted(by),
        "",
        f"The figures are averages per weekday{evaders}, "
        f"over {days} weekdays from {dates[0]} to {dates[-1]}.",
        "The MTA's origin-destination (OD) data estimates "
        "how many riders travel between each pair of stations, "
        f"and {routing}.",
        *(
            f"The {c.label} column shows the riders in the OD data for these dates, "
            "without scaling."
            for c in cols
            if c.scaled_to is None
        ),
        *(
            f"The {c.label} column scales the OD data for these dates "
            f"to match the station entries counted in {c.scaled_to}."
            for c in cols
            if c.scaled_to is not None
        ),
        "",
        *column_notes(set(by), cols[0].label),
        *(
            [
                "",
                "Platforms are from OpenStreetMap's subway routes "
                "(© OpenStreetMap contributors, ODbL), "
                "by `mta-od-data build platforms`.",
            ]
            if By.PLATFORM in by
            else []
        ),
        "",
        f"Produced by `{produced_by(ctx)}`.",
        "",
        *table_and_charts(table, charts),
    ]
    return "\n".join(lines) + "\n"


def counted(by: Iterable[By]) -> list[str]:
    """The sentences saying what a report counts."""
    dims = set(by)
    crossed = By.ROUTE in dims and len(dims) > 1
    variants = (
        "A route with an express variant (5, 6, 7, or F) has three rows: "
        "for example, `5` counts all its riders, "
        "`5L` those on local trains, and `5X` those on express trains."
    )
    line = (
        "Line ridership is everyone on a train over any part of the line's track, "
        "including riders just passing through."
    )
    tracks = (
        "A line with express tracks also has separate rows "
        "for its `local` and `express` tracks."
    )
    if By.LINE in dims:
        if crossed:
            return [
                "This report splits each line's ridership by route.",
                line,
                "A rider's trip counts once for each line and route, "
                "even if it rides them more than once.",
                tracks,
                variants,
            ]
        return [
            "This report counts the ridership of each line, a stretch of track.",
            line,
            "A rider's trip counts once for each line, even if it rides it twice.",
            tracks,
        ]
    if dims == {By.ROUTE}:
        return [
            "This report counts the riders on each route.",
            "A rider's trip counts once for each route, even if it rides it twice.",
            variants,
            "The Staten Island Railway isn't included, "
            "as the OD data only covers the subway.",
        ]
    (place,) = dims & PLACES
    where = {
        By.COMPLEX: "at each station complex, "
        "a group of stations joined by free transfers",
        By.STATION: "at each station",
        By.STATION_DIRECTION: "at each station, separately for each direction",
        By.PLATFORM: "at each platform",
    }[place]
    each_route = ", split by route" if crossed else ""
    return [
        f"This report counts the riders getting on and off trains {where}{each_route}.",
        "It also counts riders changing trains there, "
        "and riders staying on trains that stop there.",
    ]


def column_notes(dims: set[By], first: str) -> list[str]:
    """What the columns that need explaining mean, as a Markdown list.
    `first` is the first riders column's label."""
    peak = f"by the {first} figures. It is labeled with the time it starts."
    if By.LINE in dims:
        return [
            f"- Peak Hour: the hour with the most riders joining the line, {peak} "
            "Riders join a line by getting on a train there, "
            "or by already being on board when the train enters the line's track.",
            "- Riders in Peak Hour: the riders who join in that hour.",
        ]
    if dims == {By.ROUTE}:
        return [
            "- Route-km: the length of track the route normally runs on weekdays. "
            "Track used by fewer than 10% of its weekday trips doesn't count, "
            "and track that local and express trains share counts once.",
            "- Trips: the trains run per weekday, counting both directions.",
            "- Train-km: the distance all those trips cover, rare ones included.",
            f"- Per Route-km, Per Train-km, and Per Car\\*-km: the {first} riders "
            "divided by Route-km, by Train-km, and by car-km. "
            "Car-km is Train-km times the number of cars in the train.",
            "- Peak Hour: the hour with the most riders getting on "
            f"the route's trains, {peak}",
            "- Riders in Peak Hour: the riders getting on in that hour.",
        ]
    notes = [
        "- On + Off: riders getting on or off trains. "
        "A rider changing trains counts both getting off and getting on.",
        "- Only On + Off is shown for every way of counting riders. "
        f"The other columns use the {first} riders.",
        "- Transfers On + Off: the part of On + Off that is transfers, "
        "meaning every time getting on except the first of a rider's trip, "
        "and every time getting off except the last.",
        "- Riders Transferring: riders changing from one train to another. "
        "Each change counts once, though it is both an off and an on. "
        "If a rider gets off in one place and walks to get on in another, "
        "the change counts in both.",
        "- Staying On: riders who stay on a train that stops there.",
        f"- Peak Hour: the hour with the most riders getting on or off, {peak}",
        "- On + Off in Peak Hour: the riders getting on or off in that hour.",
    ]
    if By.PLATFORM in dims:
        notes += [
            "- Area (m²): the area of the platform's outline in OpenStreetMap.",
            "- On + Off per m² and On + Off in Peak Hour per m²: "
            "riders getting on or off over the day, or in the peak hour, "
            "divided by the area. "
            "They show how busy a platform is for its size, "
            "not how many people stand on it at once.",
        ]
        if By.ROUTE not in dims:
            notes += [
                "- Most On Platform: the most riders on the platform at once "
                "on an average weekday. "
                "It counts those waiting to board, "
                "plus those who got off in the minute before.",
                "- Most On Platform At: the time when that happens.",
                "- Most On Platform per m²: Most On Platform divided by the area.",
            ]
    return notes


def table_and_charts(
    table: Sequence[str], charts: Sequence[tuple[str, str]]
) -> list[str]:
    return [
        # The table and each chart get their own heading, to link to,
        # and are collapsible because they're long.
        # A scrolling box wouldn't work,
        # as GitHub keeps `<details>` but removes the styles a box would need.
        "## Table",
        "",
        # Closed if there are charts, since those are easier to read.
        details(opened=not charts),
        "<summary>Table</summary>",
        "",
        *table,
        "",
        "</details>",
        *(["", "## Charts"] if charts else []),
        *(
            line
            for title, file in charts
            for line in (
                "",
                f"### {escaped(title)}",
                "",
                *collapsible_chart(escaped(title), file),
            )
        ),
    ]


def escaped(title: str) -> str:
    """A chart's title as Markdown text,
    with `*`s (from the car footnote) escaped."""
    return title.replace("*", r"\*")

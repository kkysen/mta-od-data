"""The `ridership` reports' rows, from `mta-od-data raptor assign-range`'s paths
and trips, before they're named and laid out as tables (`__init__.py`).

Everything here is what a report's numbers depend on, so `cache.py` keys its
cached rows on this module's source, and `trips.py`'s and `service.py`'s:
a report's wording, or its places' names, can change without recomputing them.
"""

from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import StrEnum
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

import json5
from typer import BadParameter

from mta_od_data._raptor import PathRiders
from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import (
    Counting,
    counting,
    filled,
    load_fare_evasion,
    load_path_riders,
    read_manifest,
)
from mta_od_data.gtfs import DEFAULT_GTFS_DIR
from mta_od_data.ridership.day_types import DayType
from mta_od_data.ridership.service import (
    Feed,
    Pattern,
    load_feed,
    route_length,
    segment_lengths,
)
from mta_od_data.ridership.trips import (
    DAY,
    Train,
    crowded_trains,
    hop_on,
    line_hours,
    load_trip_stops,
    place_hours,
    platform_loads,
    route_hours,
)

HERE = Path(__file__).parent

TRAIN_LENGTHS = HERE / "train_lengths.json5"
# Loads per this much train: a B Division car's length, most cars',
# so a load per car compares across trains of different cars.
CAR_FT = 60
# Each route's stops' physical platforms, from OpenStreetMap (`platforms.py`).
PLATFORMS = HERE / "platforms.csv"


def load_train_lengths(path: Path = TRAIN_LENGTHS) -> dict[str, int]:
    """Each GTFS route's train length, in feet."""
    lengths = json5.loads(path.read_text(), allow_duplicate_keys=False)
    return {route: int(feet) for route, feet in lengths.items()}


class By(StrEnum):
    COMPLEX = "complex"
    STATION = "station"
    STATION_DIRECTION = "station-direction"
    PLATFORM = "platform"
    ROUTE = "route"
    LINE = "line"
    TRIP = "trip"


PLACES = frozenset({By.COMPLEX, By.STATION, By.STATION_DIRECTION, By.PLATFORM})

# Express variants the feed lists as routes of their own, and their routes.
VARIANTS = {"5X": "5", "6X": "6", "7X": "7", "FX": "F"}

# Routes in the feed but not the OD data, which is subway only.
NOT_IN_OD = frozenset({"SI"})


def route_groups(route: str, routes: Iterable[str]) -> list[str]:
    """The `--by route` rows a GTFS route's rides count towards,
    of all `routes`' (a route has a local row only beside its express variant's)."""
    if route in NOT_IN_OD:
        return []
    if (base := VARIANTS.get(route)) is not None:
        return [base, route]
    if any(VARIANTS.get(r) == route for r in routes):
        return [route, f"{route}L"]
    return [route]


def base_route(group: str) -> str:
    """The route a `--by route` row is a variant of, or itself."""
    if group.endswith("L") and group[:-1] in VARIANTS.values():
        return group[:-1]
    return VARIANTS.get(group, group)


@dataclass(frozen=True, slots=True)
class Column:
    """One way of counting riders."""

    label: str
    # The year its OD data is scaled to the counted entries of, if scaled.
    scaled_to: int | None = None


def period(manifest: Path) -> str:
    """The manifest's dates as a column name, e.g. "Aug-Dec 2025"."""
    days = sorted(date.fromisoformat(row["date"]) for row in read_manifest(manifest))
    first, last = days[0], days[-1]
    if first.year != last.year:
        return f"{first:%b %Y}-{last:%b %Y}"
    if first.month != last.month:
        return f"{first:%b}-{last:%b %Y}"
    return f"{first:%b %Y}"


def columns(
    manifest: Path, od_factors: Sequence[Path], fare_evasion: bool, unscaled: bool
) -> list[tuple[Column, Counting]]:
    cols: list[tuple[Column, Counting]] = []
    if unscaled:
        cols.append((Column(period(manifest)), counting(None, fare_evasion)))
    for factors in od_factors:
        c = counting(factors, fare_evasion)
        assert c.scale is not None, "counting with factors scales"
        cols.append((Column(str(c.scale.year), c.scale.year), c))
    return cols


# What each temp table was last built from, so a process running several reports
# (the snapshot tests) builds each once.
built: dict[str, object] = {}
# The paths `load_paths` last read, and what from.
_loaded: dict[object, PathRiders] = {}


def load_paths(
    manifest: Path, od_factors: Sequence[Path], fare_evasion: bool, unscaled: bool
) -> tuple[list[Column], PathRiders]:
    """The reports' columns, and each path's riders by them, read once a process:
    every report but `--by trip` sums the same."""
    cols = columns(manifest, od_factors, fare_evasion, unscaled)
    key = (manifest, tuple(od_factors), fare_evasion, unscaled)
    if key not in _loaded:
        _loaded.clear()
        _loaded[key] = load_path_riders(manifest, [c for _, c in cols])
    return [col for col, _ in cols], _loaded[key]


def load_legs(riders: PathRiders) -> list[str]:
    """`riders`' paths' legs and rides as temp tables,
    a few hundred thousand rows from millions of paths:
    - `leg_stops`: each different `leg`'s `route`, or `walk`,
      and `stops`, its parent stops in order;
    - `boards` and `alights`: riders by each ride and the legs around it,
      as `PathRiders.write_rides` says, per column, as `r0`, `r1`, and so on;
    returns those names."""
    db = connection()
    names = [f"r{k}" for k in range(riders.columns)]
    if built.get("legs") is riders:
        return names
    built.pop("events", None)
    # Routes and stops as `ENUM`s, 1 or 2 bytes each, not their text.
    # Each lists its values in text order, so any order by them is the text's,
    # and casting a value not listed fails.
    for table in ["changes", "staying", "events", "leg_stops", "boards", "alights"]:
        db.execute(f"DROP TABLE IF EXISTS {table}")
    db.execute("DROP TYPE IF EXISTS route_id")
    db.execute("DROP TYPE IF EXISTS stop_id")
    with TemporaryDirectory() as tmp:
        legs, boards, alights = (
            Path(tmp) / f"{name}.parquet" for name in ["legs", "boards", "alights"]
        )
        riders.write_rides(legs, boards, alights)
        db.execute(
            "CREATE TYPE route_id AS ENUM ("
            f"SELECT DISTINCT route FROM read_parquet('{legs}') ORDER BY route)"
        )
        db.execute(
            "CREATE TYPE stop_id AS ENUM ("
            "SELECT DISTINCT unnest(string_split(stops, '>')) AS s "
            f"FROM read_parquet('{legs}') ORDER BY s)"
        )
        db.execute(
            f"""
            CREATE TEMP TABLE leg_stops AS
            SELECT leg, route::route_id AS route,
                string_split(stops, '>')::stop_id[] AS stops
            FROM read_parquet('{legs}')
            """
        )
        for table, file in [("boards", boards), ("alights", alights)]:
            db.execute(
                f"CREATE TEMP TABLE {table} AS SELECT * FROM read_parquet('{file}')"
            )
    built["legs"] = riders
    return names


def ride_routes(routes: Sequence[str]) -> tuple[list[str], dict[str, list[str]]]:
    """The GTFS routes of `leg_stops`' rides that `--route` keeps (all, if none),
    and each one's `--by route` rows."""
    every = [
        r
        for (r,) in connection()
        .execute("SELECT DISTINCT route FROM leg_stops WHERE route != 'walk'")
        .fetchall()
    ]
    groups = {r: gs for r in every if (gs := route_groups(r, every))}
    if routes:
        known = set().union(*groups.values())
        if unknown := sorted(set(routes) - known):
            raise BadParameter(
                f"no rides on {', '.join(unknown)}", param_hint="--route"
            )
        groups = {r: gs for r, gs in groups.items() if set(gs) & set(routes)}
    return sorted(groups), groups


def route_groups_table(groups: dict[str, list[str]]) -> None:
    connection().execute(
        "CREATE OR REPLACE TEMP TABLE route_groups AS "
        "SELECT unnest($routes) AS route, unnest($groups) AS grp",
        {
            "routes": [r for r, gs in groups.items() for _ in gs],
            "groups": [g for gs in groups.values() for g in gs],
        },
    )


def directions_table(manifest: Path) -> None:
    """Each route's consecutive stops' platform directions, from every date's feed,
    and their physical platforms (`platforms.csv`, `mta-od-data build platforms`'s),
    as a temp table `directions`: `route`, `a`, `b`, `da`, `db`, `pa`, `pb`.
    A ride's text lists no stop before its first or after its last,
    so each of `pa` and `pb` is the known platform
    most of the routed dates' trains stopping at `a` then `b` stop at,
    like the M through trains, not the ones ending there, at Delancey St-Essex St
    on a weekday."""
    if built.get("directions") == manifest:
        return
    directions: dict[tuple[str, str, str], tuple[str, str]] = {}
    # Trains on the routed dates at each (route, previous stop, stop, next stop),
    # each date's counted for the days it stands for, "" for no previous or next stop.
    trains: Counter[tuple[str, str, str, str]] = Counter()
    feeds: dict[str, Feed] = {}
    for row in read_manifest(manifest):
        name = Path(row["feed"]).name
        if name not in feeds:
            feeds[name] = load_feed(DEFAULT_GTFS_DIR / name)
        feed = feeds[name]
        directions |= feed.directions
        days = int(row["days"])
        for p, n in feed.patterns_on(date.fromisoformat(row["date"])).items():
            padded = ("", *p.stops, "")
            for key in zip(padded, padded[1:], padded[2:], strict=False):
                trains[p.route, *key] += n * days
    keys = list(directions)
    db = connection()
    db.execute(
        "CREATE OR REPLACE TEMP TABLE routed_trains AS "
        "SELECT unnest($route) AS route, unnest($prev) AS prev_stop, "
        "unnest($stop) AS stop, unnest($next) AS next_stop, unnest($n) AS n",
        {
            "route": [k[0] for k in trains],
            "prev": [k[1] for k in trains],
            "stop": [k[2] for k in trains],
            "next": [k[3] for k in trains],
            "n": list(trains.values()),
        },
    )
    db.execute(
        f"""
        CREATE OR REPLACE TEMP TABLE directions AS
        WITH platforms AS (
            SELECT p.route, p.prev_stop, p.stop, p.next_stop,
                coalesce(p.platform, '') AS platform, coalesce(t.n, 0) AS n
            FROM read_csv('{PLATFORMS}', all_varchar = true) p
            LEFT JOIN routed_trains t USING (route, prev_stop, stop, next_stop)
        )
        SELECT d.*,
            coalesce(p.stop_platform, '') AS pa, coalesce(n.next_platform, '') AS pb
        FROM (
            SELECT unnest($route) AS route, unnest($a) AS a, unnest($b) AS b,
                unnest($da) AS da, unnest($db) AS db
        ) d
        LEFT JOIN (
            SELECT route, stop AS a, next_stop AS b,
                first(platform ORDER BY platform = '', n DESC, platform)
                    AS stop_platform
            FROM platforms GROUP BY ALL
        ) p USING (route, a, b)
        LEFT JOIN (
            SELECT route, prev_stop AS a, stop AS b,
                first(platform ORDER BY platform = '', n DESC, platform)
                    AS next_platform
            FROM platforms GROUP BY ALL
        ) n USING (route, a, b)
        """,
        {
            "route": [k[0] for k in keys],
            "a": [k[1] for k in keys],
            "b": [k[2] for k in keys],
            "da": [directions[k][0] for k in keys],
            "db": [directions[k][1] for k in keys],
        },
    )
    built["directions"] = manifest


def build_events(routes: Sequence[str], names: list[str], merge: bool) -> None:
    """Rides' boardings and alightings on `routes` as a temp table `events`:
    riders per column by stop, platform direction, route,
    and whether it's a boarding and a transfer;
    and the first column's riders staying on at each stop between, as `staying`,
    by stop, platform direction, and route;
    and the first column's riders changing from one ride to the next, as `changes`,
    by where they get off and where they get on.
    With `merge`, consecutive rides on `routes` changing at a stop are one ride,
    staying on there.

    A ride lists only the stops its train stops at (an express skips the locals),
    so riders staying on are those on a train stopping there."""
    key = (built.get("legs"), tuple(routes), merge)
    if built.get("events") == key:
        return
    db = connection()
    # Directions and platforms as `ENUM`s, as `load_legs` does routes and stops.
    # Listed from `directions`, the only place they come from, and `''` for none.
    for table in ["changes", "staying", "events"]:
        db.execute(f"DROP TABLE IF EXISTS {table}")
    for name, a, b in [("dir_id", "da", "db"), ("platform_id", "pa", "pb")]:
        db.execute(f"DROP TYPE IF EXISTS {name}")
        db.execute(
            f"CREATE TYPE {name} AS ENUM ("
            f"SELECT v FROM (SELECT {a} FROM directions UNION SELECT {b} "
            "FROM directions UNION SELECT '') t(v) WHERE v IS NOT NULL ORDER BY v)"
        )
    # Each ride's boardings and alightings, on `routes` or not (`f`),
    # and whether it goes on from the one before (`cont_in`) or on to the next
    # (`cont_out`) as one ride: only if there's no walk between.
    db.execute(
        """
        CREATE OR REPLACE TEMP TABLE rides_on AS
        SELECT b.*, s.route, s.stops, s.route IN $routes AS f,
            $merge AND s.route IN $routes AND coalesce(p.route IN $routes, false)
                AND p.stops[-1] = s.stops[1] AS cont_in
        FROM boards b JOIN leg_stops s USING (leg)
        LEFT JOIN leg_stops p ON p.leg = b.before
        """,
        {"routes": list(routes), "merge": merge},
    )
    db.execute(
        """
        CREATE OR REPLACE TEMP TABLE rides_off AS
        SELECT a.*, s.route, s.stops, s.route IN $routes AS f,
            $merge AND s.route IN $routes AND coalesce(n.route IN $routes, false)
                AND n.stops[1] = s.stops[-1] AS cont_out
        FROM alights a JOIN leg_stops s USING (leg)
        LEFT JOIN leg_stops n ON n.leg = a.after
        """,
        {"routes": list(routes), "merge": merge},
    )
    sums = ", ".join(f"sum({n}) AS {n}" for n in names)
    db.execute(
        f"""
        CREATE OR REPLACE TEMP TABLE events AS
        SELECT stop, dir, platform, route, boarding, transfer, {sums}
        FROM (
            SELECT stops[1] AS stop, coalesce(d.da, '')::dir_id AS dir,
                coalesce(d.pa, '')::platform_id AS platform, w.route,
                {", ".join(names)}, true AS boarding, transfer
            FROM rides_on w
            LEFT JOIN directions d
                ON d.route = w.route AND d.a = stops[1] AND d.b = stops[2]
            WHERE f AND NOT cont_in
            UNION ALL
            SELECT stops[-1], coalesce(d.db, '')::dir_id,
                coalesce(d.pb, '')::platform_id, w.route,
                {", ".join(names)}, false, next_ride IS NOT NULL
            FROM rides_off w
            LEFT JOIN directions d
                ON d.route = w.route AND d.a = stops[-2] AND d.b = stops[-1]
            WHERE f AND NOT cont_out
        )
        GROUP BY ALL
        """
    )
    first = names[0]
    db.execute(
        f"""
        CREATE OR REPLACE TEMP TABLE staying AS
        WITH between AS (
            SELECT route, stops, unnest(range(2, len(stops))) AS j, riders
            FROM (
                SELECT leg, sum({first}) AS riders FROM rides_off WHERE f GROUP BY leg
            ) JOIN leg_stops USING (leg)
        )
        SELECT stops[j] AS stop, coalesce(d.da, '')::dir_id AS dir,
            coalesce(d.pa, '')::platform_id AS platform, b.route, sum(riders) AS riders
        FROM between b
        LEFT JOIN directions d
            ON d.route = b.route AND d.a = stops[j] AND d.b = stops[j + 1]
        GROUP BY ALL
        UNION ALL
        SELECT stops[-1], coalesce(d.db, '')::dir_id,
            coalesce(d.pb, '')::platform_id, w.route, sum({first})
        FROM rides_off w
        LEFT JOIN directions d
            ON d.route = w.route AND d.a = stops[-2] AND d.b = stops[-1]
        WHERE cont_out
        GROUP BY ALL
        """
    )
    # A change is getting off a ride, then on the journey's next ride,
    # past any walk between; not where `merge` makes the two one ride (`cont_out`).
    # Each side by stop, platform direction, platform, and route,
    # or all `NULL` where its ride isn't on `routes`.
    db.execute(
        f"""
        CREATE OR REPLACE TEMP TABLE changes AS
        WITH n AS (
            SELECT w.f, w.route, w.stops[-2] AS last_a, w.stops[-1] AS last_b,
                n.route IN $routes AS next_f, n.route AS next_route,
                n.stops[1] AS next_a, n.stops[2] AS next_b, {first}
            FROM rides_off w JOIN leg_stops n ON n.leg = w.next_ride
            WHERE NOT cont_out
        )
        SELECT
            if(f, last_b, NULL) AS off_stop,
            if(f, coalesce(d.db, ''), NULL)::dir_id AS off_dir,
            if(f, coalesce(d.pb, ''), NULL)::platform_id AS off_platform,
            if(f, n.route, NULL) AS off_route,
            if(next_f, next_a, NULL) AS on_stop,
            if(next_f, coalesce(e.da, ''), NULL)::dir_id AS on_dir,
            if(next_f, coalesce(e.pa, ''), NULL)::platform_id AS on_platform,
            if(next_f, next_route, NULL) AS on_route,
            sum({first}) AS riders
        FROM n
        LEFT JOIN directions d
            ON d.route = n.route AND d.a = n.last_a AND d.b = n.last_b
        LEFT JOIN directions e
            ON e.route = n.next_route AND e.a = n.next_a AND e.b = n.next_b
        WHERE f OR next_f
        GROUP BY ALL
        """,
        {"routes": list(routes)},
    )
    for table in ["rides_on", "rides_off"]:
        db.execute(f"DROP TABLE {table}")
    built["events"] = key


def place_rows(with_route: bool, names: list[str]) -> list[tuple[Any, ...]]:
    """`events` by stop, direction, platform (and route): riders on and off per column,
    then the first column's boardings, alightings, transfers on and off,
    and riders staying on."""
    grp = ", grp" if with_route else ""
    join_route = "JOIN route_groups USING (route)" if with_route else ""
    first = names[0]
    sums = ", ".join(f"sum({n})::DOUBLE AS {n}" for n in names)
    values = ", ".join(
        f"coalesce({v}, 0)" for v in [*names, "boarded", "alighted", "transfers"]
    )
    return (
        connection()
        .execute(
            f"""
            WITH e AS (
                SELECT stop, dir, platform{grp}, {sums},
                    sum({first}) FILTER (WHERE boarding)::DOUBLE AS boarded,
                    sum({first}) FILTER (WHERE NOT boarding)::DOUBLE AS alighted,
                    sum({first}) FILTER (WHERE transfer)::DOUBLE AS transfers
                FROM events {join_route}
                GROUP BY ALL
            ),
            s AS (
                SELECT stop, dir, platform{grp}, sum(riders)::DOUBLE AS staying
                FROM staying {join_route}
                GROUP BY ALL
            )
            -- Full, for stops riders only stay on at.
            SELECT stop, dir, platform{grp}, {values}, coalesce(staying, 0)
            FROM e FULL JOIN s USING (stop, dir, platform{grp})
            """
        )
        .fetchall()
    )


def change_rows(with_route: bool) -> list[tuple[Any, ...]]:
    """`changes` by where riders get off and where they get on:
    `(stop, dir, platform, groups)` for each, its stop `None` for a ride off `--route`,
    `groups` its route's `--by route` rows if `with_route` (else empty),
    then the first column's riders."""
    groups = "list(grp ORDER BY grp)" if with_route else "[]::VARCHAR[]"
    return (
        connection()
        .execute(
            f"""
            WITH g AS (SELECT route, {groups} AS grps FROM route_groups GROUP BY route)
            SELECT off_stop, off_dir, off_platform, coalesce(o.grps, []),
                on_stop, on_dir, on_platform, coalesce(n.grps, []),
                sum(riders)::DOUBLE
            FROM changes c
            LEFT JOIN g o ON o.route = c.off_route
            LEFT JOIN g n ON n.route = c.on_route
            GROUP BY ALL
            """
        )
        .fetchall()
    )


@dataclass(slots=True)
class RouteService:
    """A `--by route` row's average route km, trips, and train-km,
    and car-km: train-km times its trains' lengths in 60-ft cars' worth."""

    route_km: float = 0.0
    trips: float = 0.0
    train_km: float = 0.0
    car_km: float = 0.0


def route_service(
    manifest: Path, groups: dict[str, list[str]]
) -> dict[str, RouteService]:
    """Each `--by route` row's route km, trips, and train-km,
    from each date's feed, averaged as its riders are."""
    totals: defaultdict[str, RouteService] = defaultdict(RouteService)
    total_days = 0
    train_lengths = load_train_lengths()
    for row in read_manifest(manifest):
        feed = load_feed(DEFAULT_GTFS_DIR / Path(row["feed"]).name)
        days = int(row["days"])
        total_days += days
        patterns = feed.patterns_on(date.fromisoformat(row["date"]))
        lengths = segment_lengths(patterns)
        by_group: defaultdict[str, dict[Pattern, int]] = defaultdict(dict)
        for p, n in patterns.items():
            for g in groups.get(p.route, []):
                by_group[g][p] = n
        for g, ps in by_group.items():
            t = totals[g]
            t.route_km += route_length(ps, lengths) / 1000 * days
            t.trips += sum(ps.values()) * days
            t.train_km += sum(n * sum(p.lengths) for p, n in ps.items()) / 1000 * days
            t.car_km += (
                sum(
                    n * sum(p.lengths) * train_lengths.get(p.route, 0) / CAR_FT
                    for p, n in ps.items()
                )
                / 1000
                * days
            )
    return {
        g: RouteService(
            t.route_km / total_days,
            t.trips / total_days,
            t.train_km / total_days,
            t.car_km / total_days,
        )
        for g, t in totals.items()
    }


def by_label(riders: PathRiders, labels: str) -> list[tuple[Any, ...]]:
    """Riders by label, each journey once for each label any of its legs has,
    however many of them do: each label's columns, then its riders'.
    `labels` is a query of each `leg`'s: its number, then the label's columns."""
    numbers: dict[tuple[Any, ...], int] = {}
    of_legs = [
        (row[0], numbers.setdefault(row[1:], len(numbers)))
        for row in connection().execute(labels).fetchall()
    ]
    names = list(numbers)
    return [(*names[n], *sums) for n, sums in riders.by_label(of_legs)]


def route_rows(riders: PathRiders, with_line: bool) -> list[tuple[Any, ...]]:
    line = ", name" if with_line else ""
    return by_label(
        riders,
        f"""
        WITH {LEG_LINES if with_line else "x AS (SELECT 1)"}
        SELECT DISTINCT leg, grp{line}
        FROM leg_stops JOIN route_groups USING (route)
        {"JOIN leg_lines USING (leg)" if with_line else ""}
        """,
    )


# The lines each ride rides, by its `leg`:
# matched once for each different ride, however many paths take it.
LEG_LINES = f"""
    leg_lines AS (
        SELECT DISTINCT leg, name
        FROM (
            SELECT leg, route, unnest(stops[:-2]) AS a, unnest(stops[2:]) AS b
            FROM leg_stops
            WHERE route IN (SELECT route FROM route_groups)
        ) h
        JOIN line_hops USING (a, b)
        WHERE {hop_on("line_hops", "route")}
    )
"""


@dataclass(frozen=True, slots=True)
class Hop:
    """A line's track between two stops a train stops at one after the other,
    either way: on only `routes`' trains, if any, and never on `not_routes`'."""

    line: str
    a: str
    b: str
    routes: tuple[str, ...] = ()
    not_routes: tuple[str, ...] = ()


def pairs(seqs: Iterable[Sequence[str]]) -> list[tuple[str, str]]:
    return [(s[k], s[k + 1]) for s in seqs for k in range(len(s) - 1)]


def track_hops(name: str, tracks: Iterable[Any]) -> list[Hop]:
    """A trunk's `tracks`: each a list of stops, or `{routes, stops}`
    for track only `routes`' trains ride, where another line's stops share its IDs."""
    hops: list[Hop] = []
    for t in tracks:
        stops, routes = (t["stops"], tuple(t["routes"])) if "stops" in t else (t, ())
        hops += [Hop(name, a, b, routes) for a, b in pairs([stops])]
    return hops


def trunk_hops(name: str, trunk: dict[str, Any]) -> list[Hop]:
    """A `lines.json5` trunk's hops, as the trunk and,
    if it has `express` stops, its local and express tracks."""
    local = pairs(trunk.get("local", []))
    express = pairs(trunk.get("express", []))
    routes = tuple(trunk.get("express_routes", []))
    hops = track_hops(name, trunk.get("tracks", []))
    hops += [Hop(name, a, b) for a, b in dict.fromkeys(local + express)]
    if not express:
        return hops
    both = {frozenset(h) for h in local} & {frozenset(h) for h in express}
    if both and not routes:
        raise ValueError(f"{name}: no `express_routes` to tell {sorted(both)} apart")
    for a, b in dict.fromkeys(local):
        shared = frozenset((a, b)) in both
        hops.append(Hop(f"{name} local", a, b, not_routes=routes if shared else ()))
    for a, b in dict.fromkeys(express):
        shared = frozenset((a, b)) in both
        hops.append(Hop(f"{name} express", a, b, routes=routes if shared else ()))
    return hops


def load_lines(path: Path) -> list[Hop]:
    lines = json5.loads(path.read_text(), allow_duplicate_keys=False)
    hops = [h for name, trunk in lines.items() for h in trunk_hops(name, trunk)]
    seen = set()
    for h in hops:
        if (key := (h.line, frozenset((h.a, h.b)))) in seen:
            raise ValueError(f"{path}: {h.line} lists {h.a} to {h.b} twice")
        seen.add(key)
    return hops


def line_hops_table(hops: list[Hop]) -> None:
    """`hops` as a temp table `line_hops`, each both ways."""
    both = [*hops, *(Hop(h.line, h.b, h.a, h.routes, h.not_routes) for h in hops)]
    connection().execute(
        "CREATE OR REPLACE TEMP TABLE line_hops AS "
        "SELECT unnest($names) AS name, unnest($a) AS a, unnest($b) AS b, "
        "unnest($routes)::VARCHAR[] AS routes, "
        "unnest($not_routes)::VARCHAR[] AS not_routes",
        {
            "names": [h.line for h in both],
            "a": [h.a for h in both],
            "b": [h.b for h in both],
            "routes": [list(h.routes) for h in both],
            "not_routes": [list(h.not_routes) for h in both],
        },
    )


def line_rows(riders: PathRiders) -> list[tuple[Any, ...]]:
    return by_label(riders, f"WITH {LEG_LINES} SELECT leg, name FROM leg_lines")


def platform_routes() -> list[tuple[Any, ...]]:
    """Each platform's stop, direction, and routes (from `trip_stops`):
    those with a tenth of their trains at the station by day, from 6 AM to 9 PM,
    there, or all its routes if none are there by day,
    and each one's share of the platform's trains by day:
    `(platform, stop, dir, routes, shares)` rows."""
    return (
        connection()
        .execute(
            f"""
            WITH s AS (
                SELECT coalesce(leaving.pa, arriving.pb, '') AS platform,
                    stop_id AS stop, coalesce(leaving.da, arriving.db) AS dir,
                    route_id AS route,
                    count(*) FILTER (
                        departure % {DAY} BETWEEN 6 * 3600 AND 21 * 3600
                    ) AS by_day
                FROM trip_stops t
                LEFT JOIN directions leaving
                    ON leaving.route = t.route_id AND leaving.a = t.stop_id
                    AND leaving.b = t.next_stop
                LEFT JOIN directions arriving
                    ON arriving.route = t.route_id AND arriving.a = t.prev_stop
                    AND arriving.b = t.stop_id
                GROUP BY ALL
            ),
            -- A route is by day at a platform with a tenth of its trains there.
            r AS (
                SELECT *,
                    by_day > 0
                    AND by_day >= 0.1 * sum(by_day) OVER (PARTITION BY stop, route)
                        AS kept,
                    coalesce(
                        by_day / nullif(sum(by_day) OVER (PARTITION BY platform), 0),
                        0
                    )::DOUBLE AS share
                FROM s
            )
            SELECT platform, stop, dir,
                if(bool_or(kept), list(route ORDER BY route) FILTER (kept),
                    list(route ORDER BY route)),
                if(bool_or(kept), list(share ORDER BY route) FILTER (kept),
                    list(share ORDER BY route))
            FROM r
            WHERE platform != ''
            GROUP BY ALL
            ORDER BY ALL
            """
        )
        .fetchall()
    )


@dataclass(frozen=True, slots=True)
class Computed:
    """A report's rows, as `compute` returns them, for `__init__.py` to lay out."""

    days: int
    cols: list[Column] = field(default_factory=list)
    # A place's, route's, or line's riders, by what `place_rows`, `route_rows`,
    # or `line_rows` total them by.
    rows: list[tuple[Any, ...]] = field(default_factory=list)
    # Their riders by the hour, by `place_hours`, `route_hours`, or `line_hours`.
    hours: list[tuple[Any, ...]] = field(default_factory=list)
    # `--by platform`: `platform_routes`, and `platform_loads`.
    platforms: list[tuple[Any, ...]] = field(default_factory=list)
    loads: list[tuple[Any, ...]] = field(default_factory=list)
    # A place's riders changing trains, by `change_rows`.
    changes: list[tuple[Any, ...]] = field(default_factory=list)
    # `--by route`: each row's service.
    service: dict[str, RouteService] = field(default_factory=dict)
    # `--by trip`: each route's most crowded trains on each kind of day.
    trains: dict[DayType, list[Train]] = field(default_factory=dict)


def trip_routes(route: Sequence[str]) -> list[str]:
    """The GTFS routes of `trip_stops`' trains that `--route` keeps (all, if none)."""
    every = [
        r
        for (r,) in connection()
        .execute("SELECT DISTINCT route_id FROM trip_stops")
        .fetchall()
    ]
    groups = {r: gs for r in every if (gs := route_groups(r, every))}
    return sorted(r for r, gs in groups.items() if not route or set(gs) & set(route))


def compute(
    by: Sequence[By],
    route: Sequence[str],
    manifest: Path,
    od_factors: Sequence[Path],
    unscaled: bool,
    fare_evasion: bool,
    lines: Path,
    top: int,
    day_types: Sequence[DayType],
) -> Computed:
    """A report's rows: `ridership`'s, once its `--by` is checked."""
    dims = set(by)
    evasion = load_fare_evasion(None) if fare_evasion else None
    if By.TRIP in dims:
        dates = read_manifest(manifest)
        if evasion is not None:
            # Trains past midnight on the last date are on the next.
            last = max(date.fromisoformat(row["date"]) for row in dates)
            evasion = filled(evasion, last + timedelta(days=1))
        days = load_trip_stops(manifest, evasion).days
        return Computed(
            days,
            trains={
                day: crowded_trains(trip_routes(route), top, day.of(dates))
                for day in day_types
            },
        )
    cols, riders = load_paths(manifest, od_factors, fare_evasion, unscaled)
    names = load_legs(riders)
    kept, groups = ride_routes(route)
    route_groups_table(groups)
    with_route = By.ROUTE in dims and len(dims) > 1
    days = load_trip_stops(manifest, evasion).days
    if places := dims & PLACES:
        (place,) = places
        directions_table(manifest)
        build_events(kept, names, merge=bool(route) and not with_route)
        return Computed(
            days,
            cols,
            place_rows(with_route, names),
            place_hours(with_route, days),
            platform_routes() if place is By.PLATFORM else [],
            loads=platform_loads(manifest, evasion, days)
            if place is By.PLATFORM and not with_route
            else [],
            changes=change_rows(with_route),
        )
    if By.LINE in dims:
        line_hops_table(load_lines(lines))
        if with_route:
            return Computed(
                days,
                cols,
                route_rows(riders, with_line=True),
                line_hours(True, days),
            )
        return Computed(days, cols, line_rows(riders), line_hours(False, days))
    return Computed(
        days,
        cols,
        route_rows(riders, with_line=False),
        route_hours(days),
        service=route_service(manifest, groups),
    )

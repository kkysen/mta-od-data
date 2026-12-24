"""Riders on each train, from `mta-od-data raptor assign-range`'s per-date trips files.

Each date's file has every train's riders boarding and alighting at each of its stops,
and on board as it leaves, as routed (`raptor/raptor_design.md`).
Here each date is weighted by its `days`, as paths are.
To include fare evaders, riders are also scaled up
by the evasion rate in the quarter of the date the train runs on.
A train after midnight (24:00 or later on the service day's clock)
runs on the next date.

Trains on different dates are the same train if they have
the same route, direction, departure time from the first stop, and stops.
Trip IDs aren't compared, because they change between feed versions.
Stops are compared because planned work can reroute a train
that leaves at its usual time (like the F via 53 St instead of 63 St).
"""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import FareEvasion, read_manifest
from mta_od_data.ridership.day_types import Dates, DayType
from mta_od_data.ridership.peak_hours import SERVICE_DAY, no_minutes

# NYCT's GTFS: direction 0 is northbound, its stops' `N` platforms.
DIRECTIONS = {0: "N", 1: "S"}

DAY = 24 * 60 * 60
# The departure time (4:00 AM the next day) from which trains
# belong to the next date instead of this one.
LAST_DEPARTURE = DAY + 4 * 60 * 60

# What `trip_stops` was last loaded from,
# so that running several reports loads it only once.
_loaded: dict[str, object] = {}


@dataclass(frozen=True, slots=True)
class TripStops:
    """The number of days that the dates in `load_trip_stops`' table stand for,
    which its riders are averaged over."""

    days: int


def load_trip_stops(manifest: Path, evasion: FareEvasion | None) -> TripStops:
    """Loads the stops of every date's trains into a temp table `trip_stops`.
    Each row has its date `d`,
    its `w`eight (`days`, times 1 / (1 - rate) for fare evasion),
    the train's key (route, direction, first stop, departure there,
    and a number for its list of stops),
    its `dir` (`N` or `S`), and the columns of the trips file."""
    rows = read_manifest(manifest)
    days = sum(int(row["days"]) for row in rows)
    key = (
        manifest,
        None if evasion is None else (evasion.year, *evasion.rates.items()),
    )
    if _loaded.get("trip_stops") == key:
        return TripStops(days)

    def factor(day: date) -> float:
        return 1.0 if evasion is None else 1 / (1 - evasion.rate(day))

    parts = []
    for d, row in enumerate(rows):
        if not row.get("trips"):
            raise ValueError(
                f"{manifest}: no trips files; rerun `mta-od-data raptor assign-range`"
            )
        file = manifest.parent / Path(row["trips"]).name
        day = date.fromisoformat(row["date"])
        today, tomorrow = factor(day), factor(day + timedelta(days=1))
        parts.append(
            f"SELECT {d} AS d, {int(row['days'])} AS days, "
            f"{int(row['days'])} * if(departure < {DAY}, {today}, {tomorrow}) AS w, * "
            f"FROM read_parquet('{file}')"
        )
    directions = ", ".join(f"({k}, '{v}')" for k, v in DIRECTIONS.items())
    union = " UNION ALL ".join(parts)
    db = connection()
    # Store routes and stops as `ENUM`s of 1 or 2 bytes each, instead of as text,
    # as `load_legs` does.
    # These list the trains' routes and stops, which may differ from the paths'.
    # Each lists its values in text order, so sorting by it sorts like the text.
    db.execute("DROP TABLE IF EXISTS trip_stops")
    # `trip_id` too, although it's only used as a key, to count trains.
    # An `ENUM` is exact, unlike a hash,
    # and takes 2 bytes instead of 8, as there are fewer than 65536 IDs.
    for name, col in [
        ("trip_route_id", "route_id"),
        ("trip_stop_id", "stop_id"),
        ("trip_trip_id", "trip_id"),
    ]:
        db.execute(f"DROP TYPE IF EXISTS {name}")
        db.execute(
            f"CREATE TYPE {name} AS ENUM (SELECT DISTINCT {col} FROM ({union}) "
            f"WHERE {col} IS NOT NULL ORDER BY {col})"
        )
    db.execute(
        f"""
        CREATE OR REPLACE TEMP TABLE trip_stops AS
        -- A train's list of stops is only used as a key,
        -- so number each distinct list, in the lists' order.
        -- Putting the text of a trip's whole list on each of its rows took 3.9 GB.
        WITH trips AS (
            SELECT d, trip_id, day,
                list(stop_id::trip_stop_id ORDER BY stop_sequence) AS l
            FROM ({union})
            GROUP BY ALL
        ),
        numbered AS (
            SELECT d, trip_id, day, (dense_rank() OVER (ORDER BY l))::INTEGER AS stops
            FROM trips
        )
        SELECT s.* REPLACE (
                trip_id::trip_trip_id AS trip_id, route_id::trip_route_id AS route_id,
                stop_id::trip_stop_id AS stop_id
            ),
            dirs.dir,
            first_value(stop_id::trip_stop_id) OVER t AS first_stop,
            first_value(departure) OVER t AS first_departure,
            n.stops,
            lag(stop_id::trip_stop_id) OVER t AS prev_stop,
            lead(stop_id::trip_stop_id) OVER t AS next_stop
        FROM ({union}) s
        JOIN numbered n USING (d, trip_id, day)
        LEFT JOIN (VALUES {directions}) dirs(direction_id, dir) USING (direction_id)
        WINDOW t AS (PARTITION BY d, trip_id, day ORDER BY stop_sequence)
        """
    )
    _loaded["trip_stops"] = key
    return TripStops(days)


def platform_loads(
    manifest: Path, evasion: FareEvasion | None, days: int
) -> list[tuple[Any, ...]]:
    """The most riders on each platform at once on an average weekday,
    measured at the start of each minute.
    It counts those waiting to board
    (from `raptor assign-range`'s `platform-waits-<date>.parquet`),
    and those who got off in the minute before and are still leaving the platform.

    Returns `(stop, dir, platform, minute, riders)` rows:
    each platform's busiest minute, or the first of them if there's a tie.
    If OSM's routes don't say which platform a stop uses,
    its (`stop`, `dir`) is treated as a platform of its own.
    Otherwise `stop` and `dir` are any of the platform's."""
    parts = []
    for row in read_manifest(manifest):
        file = manifest.parent / f"platform-waits-{row['date']}.parquet"
        if not file.exists():
            raise ValueError(f"{file} missing; rerun `mta-od-data raptor assign-range`")
        day = date.fromisoformat(row["date"])
        today, tomorrow = (
            1.0 if evasion is None else 1 / (1 - evasion.rate(x))
            for x in (day, day + timedelta(days=1))
        )
        parts.append(
            f"SELECT {int(row['days'])} * "
            f"if(minute < {DAY // 60}, {today}, {tomorrow}) AS w, * "
            f"FROM read_parquet('{file}')"
        )
    directions = ", ".join(f"({k}, '{v}')" for k, v in DIRECTIONS.items())
    db = connection()
    # Store stops as the `ENUM` of `trip_stops`,
    # and directions and platforms as these `ENUM`s, all in text order,
    # so the keys of the ~3M per-minute groups are a few bytes instead of text.
    # Grouping by text spilled 1.2 GiB to disk.
    # These don't reuse `build_events`' `dir_id` and `platform_id`,
    # as it may not have run.
    db.execute("DROP TYPE IF EXISTS load_dir")
    db.execute(
        "CREATE TYPE load_dir AS ENUM ("
        + ", ".join(f"'{v}'" for v in sorted(DIRECTIONS.values()))
        + ")"
    )
    db.execute("DROP TYPE IF EXISTS load_platform")
    db.execute(
        "CREATE TYPE load_platform AS ENUM ("
        "SELECT v FROM (SELECT pa FROM directions UNION SELECT pb FROM directions "
        "UNION SELECT '') t(v) WHERE v IS NOT NULL ORDER BY v)"
    )
    return db.execute(
        f"""
            WITH waiting AS (
                SELECT stop_id::trip_stop_id AS stop_id, dirs.dir::load_dir AS dir,
                    coalesce(leaving.pa, '')::load_platform AS platform,
                    minute, sum(riders * w) AS riders
                FROM ({" UNION ALL ".join(parts)}) s
                LEFT JOIN (VALUES {directions}) dirs(direction_id, dir)
                    USING (direction_id)
                LEFT JOIN directions leaving
                    ON leaving.route = s.route_id AND leaving.a = s.stop_id
                    AND leaving.b = s.next_stop
                WHERE s.route_id IN (SELECT route FROM route_groups)
                GROUP BY ALL
            ),
            off AS (
                -- At the first start of a minute at or after the train arrives.
                SELECT stop_id, dir::load_dir AS dir,
                    coalesce(leaving.pa, arriving.pb, '')::load_platform AS platform,
                    (arrival + 59) // 60 AS minute,
                    sum(alightings * w) AS riders
                FROM trip_stops t
                LEFT JOIN directions leaving
                    ON leaving.route = t.route_id AND leaving.a = t.stop_id
                    AND leaving.b = t.next_stop
                LEFT JOIN directions arriving
                    ON arriving.route = t.route_id AND arriving.a = t.prev_stop
                    AND arriving.b = t.stop_id
                WHERE t.route_id IN (SELECT route FROM route_groups) AND alightings > 0
                GROUP BY ALL
            ),
            minutes AS (
                -- Use `NULL` rather than `''` for a known platform,
                -- as `''` isn't a valid stop or direction.
                SELECT platform, if(platform = '', stop_id, NULL) AS s,
                    if(platform = '', dir, NULL) AS d, minute,
                    min(stop_id) AS stop_id, min(dir) AS dir,
                    sum(riders) / {days} AS riders
                FROM (SELECT * FROM waiting UNION ALL SELECT * FROM off)
                GROUP BY platform, s, d, minute
            )
            SELECT stop_id, dir, platform, minute, riders
            FROM minutes
            QUALIFY row_number() OVER (
                PARTITION BY platform, s, d ORDER BY riders DESC, minute
            ) = 1
            """
    ).fetchall()


def by_minute(query: str) -> list[tuple[Any, ...]]:
    """`(*key, riders by minute)` rows, from a query for `*key, minute, riders`.
    Trains after the service day are left out, since they belong to the next date."""
    rows = (
        connection()
        .execute(
            f"""
            SELECT * EXCLUDE (minute, riders), list(minute), list(riders)
            FROM ({query})
            WHERE minute < {SERVICE_DAY.stop}
            GROUP BY ALL
            ORDER BY ALL
            """
        )
        .fetchall()
    )
    out = []
    for *key, minutes, riders in rows:
        each = no_minutes()
        each[minutes] = riders
        out.append((*key, each))
    return out


def place_minutes(with_route: bool, days: int) -> list[tuple[Any, ...]]:
    """Riders getting on and off `route_groups`' routes' trains at each stop,
    by stop, direction, platform (from `directions`), route (if `with_route`),
    and the minute the train leaves (or, at its last stop, arrives),
    as `(stop, dir, platform, [route,] riders by minute)` rows
    for an average weekday."""
    grp = ", grp" if with_route else ""
    join_route = "JOIN route_groups g ON g.route = t.route_id" if with_route else ""
    return by_minute(
        f"""
        SELECT stop_id, dir, coalesce(leaving.pa, arriving.pb, '') AS platform{grp},
            departure // 60 AS minute,
            (sum((boardings + alightings) * w) / {days})::DOUBLE AS riders
        FROM trip_stops t {join_route}
        LEFT JOIN directions leaving
            ON leaving.route = t.route_id AND leaving.a = t.stop_id
            AND leaving.b = t.next_stop
        LEFT JOIN directions arriving
            ON arriving.route = t.route_id AND arriving.a = t.prev_stop
            AND arriving.b = t.stop_id
        WHERE t.route_id IN (SELECT route FROM route_groups)
        GROUP BY ALL
        """
    )


def route_minutes(days: int) -> list[tuple[Any, ...]]:
    """Riders boarding the trains of each row in `route_groups`,
    by the minute they leave, as `(route, riders by minute)` rows."""
    return by_minute(
        f"""
        SELECT grp, departure // 60 AS minute,
            (sum(boardings * w) / {days})::DOUBLE AS riders
        FROM trip_stops JOIN route_groups ON route = route_id
        GROUP BY ALL
        """
    )


def hop_on(hop: str, route: str) -> str:
    """SQL testing whether `route`'s trains ride the track
    in the `line_hops` row `hop`."""
    return (
        f"(len({hop}.routes) = 0 OR list_contains({hop}.routes, {route})) "
        f"AND NOT list_contains({hop}.not_routes, {route})"
    )


def line_minutes(with_route: bool, days: int) -> list[tuple[Any, ...]]:
    """Riders joining each line's track (`line_hops`) on trains,
    by the minute they join, as `(line, [route,] riders by minute)` rows.

    At a stop where a train's next hop is on the line,
    riders who board there join the line.
    If the hop before wasn't on the line, everyone staying on joins it too."""
    grp = ", grp" if with_route else ""
    return by_minute(
        f"""
        WITH stops AS (
            SELECT DISTINCT route_id, coalesce(prev_stop, '') AS prev,
                stop_id, next_stop
            FROM trip_stops
            WHERE route_id IN (SELECT route FROM route_groups)
        ),
        -- Each stop's lines, matched once for all trains with the same
        -- previous and next stops there.
        stop_lines AS (
            SELECT route_id, prev, stop_id, next_stop, o.name,
                i.name IS NOT NULL AS on_in
            FROM stops t
            JOIN line_hops o
                ON o.a = t.stop_id AND o.b = t.next_stop
                AND {hop_on("o", "t.route_id")}
            LEFT JOIN line_hops i
                ON i.name = o.name AND i.a = t.prev AND i.b = t.stop_id
                AND {hop_on("i", "t.route_id")}
        ),
        s AS (
            SELECT name, route_id, departure, w, boardings, load, on_in
            FROM (
                SELECT *, coalesce(prev_stop, '') AS prev FROM trip_stops
            ) JOIN stop_lines USING (route_id, prev, stop_id, next_stop)
        )
        SELECT name{grp}, departure // 60 AS minute,
            (sum(if(on_in, boardings, load) * w) / {days})::DOUBLE AS riders
        FROM s {"JOIN route_groups ON route = route_id" if with_route else ""}
        GROUP BY ALL
        """
    )


@dataclass(frozen=True, slots=True)
class Train:
    """A train's load where it's fullest, averaged over the days it runs."""

    route: str
    first_stop: str
    first_departure: int
    last_stop: str
    peak: float
    # It's fullest after leaving `peak_stop` at `peak_departure`,
    # on the way to `peak_next`.
    peak_stop: str
    peak_next: str
    peak_departure: int
    days: int
    # The kind of day of this load,
    # if it was picked as the highest of several kinds of day.
    day: DayType | None = None


def highest_trains(by_day: Mapping[DayType, Sequence[Train]], top: int) -> list[Train]:
    """Each route's `top` trains among all of `by_day`'s,
    in the same order as `crowded_trains`."""
    by_route: defaultdict[str, list[Train]] = defaultdict(list)
    for day, trains in by_day.items():
        for t in trains:
            by_route[t.route].append(replace(t, day=day))
    # If two days tie, the first day's train comes first.
    most = [
        t
        for trains in by_route.values()
        for t in sorted(trains, key=lambda t: -round(t.peak))[:top]
    ]
    return sorted(most, key=lambda t: (-round(t.peak), t.route, t.first_departure))


def crowded_trains(routes: Sequence[str], top: int, over: Dates) -> list[Train]:
    """The `top` trains of each of `routes` on `over`'s dates
    by average peak load, busiest first.

    Only trains that are fullest on their route's usual line count:
    between two stations that at least a tenth of the route's trains stop at.
    So an R to 96 St that is fullest on Second Av doesn't count,
    but an E to Jamaica-179 St that is fullest on Queens Blvd does."""
    rows = (
        connection()
        .execute(
            """
            WITH stops_on AS (
                SELECT * FROM trip_stops
                -- Leave out the next date's trains,
                -- as that date can be another kind of day.
                WHERE list_contains($dates, d) AND first_departure < $last
            ),
            route_trains AS (
                SELECT route_id, sum(days) AS n
                FROM (SELECT DISTINCT route_id, d, trip_id, day, days FROM stops_on)
                GROUP BY ALL
            ),
            unusual AS (
                SELECT route_id, stop_id
                FROM (SELECT DISTINCT route_id, d, trip_id, day, days, stop_id
                    FROM stops_on)
                JOIN route_trains USING (route_id)
                GROUP BY route_id, stop_id
                HAVING sum(days) < any_value(n) / 10
            ),
            trains AS (
                -- The key's `stops` fixes each row's stop and next stop.
                -- `departure` is the earliest one.
                SELECT route_id, direction_id, first_stop, first_departure, stops,
                    stop_sequence, stop_id, next_stop, min(departure) AS departure,
                    sum(load * w) / sum(days) AS load, sum(days) AS days,
                    u.stop_id IS NOT NULL OR un.stop_id IS NOT NULL AS unusual
                FROM stops_on
                LEFT JOIN unusual u USING (route_id, stop_id)
                LEFT JOIN unusual un
                    ON un.route_id = stops_on.route_id
                    AND un.stop_id = stops_on.next_stop
                WHERE route_id IN (SELECT unnest($routes))
                GROUP BY ALL
            ),
            peaks AS (
                SELECT *,
                    max(load) OVER k AS peak,
                    last_value(stop_id) OVER (
                        k ORDER BY stop_sequence
                        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
                    ) AS last_stop
                FROM trains
                WINDOW k AS (
                    PARTITION BY
                        route_id, direction_id, first_stop, first_departure, stops
                )
                -- Keep the first stop with the train's greatest load,
                -- only if that stop and the next one are both usual.
                QUALIFY row_number() OVER (k ORDER BY load DESC, stop_sequence) = 1
                    AND NOT unusual
            )
            SELECT route_id, first_stop, first_departure, last_stop, peak,
                stop_id, coalesce(next_stop, ''), departure, days
            FROM peaks
            QUALIFY row_number() OVER (
                PARTITION BY route_id
                ORDER BY round(peak) DESC, first_departure, first_stop, stops
            ) <= $top
            ORDER BY round(peak) DESC, route_id, first_departure, stops
            """,
            {
                "routes": list(routes),
                "top": top,
                "dates": list(over.dates),
                "last": LAST_DEPARTURE,
            },
        )
        .fetchall()
    )
    return [Train(*row) for row in rows]

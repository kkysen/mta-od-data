"""Riders on each train, from `mta-od-data raptor assign-range`'s per-date trips files.

Each date's file has every train's riders boarding and alighting at each of its stops,
and on board as it leaves, as routed (`raptor/raptor_design.md`).
Here they're weighted by each date's `days`, as paths are,
and with fare evaders, by the evasion rate in the quarter of the date the train is on:
a train past midnight (24:00 or later on the service day's clock) is on the next date.

A train on one date is the same as one on another
with the same route, direction, departure from its first stop, and stops,
whatever its trip ID: IDs change between feed versions.
Its stops too, as planned work can reroute a train that leaves when it always does
(the F via 53 St, not 63 St).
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

# NYCT's GTFS: direction 0 is northbound, its stops' `N` platforms.
DIRECTIONS = {0: "N", 1: "S"}

DAY = 24 * 60 * 60
# When a date's own trains stop leaving, and the next date's start, at 4 AM.
LAST_DEPARTURE = DAY + 4 * 60 * 60

# What `trip_stops` was last loaded from, so a run of reports loads it once.
_loaded: dict[str, object] = {}


@dataclass(frozen=True, slots=True)
class TripStops:
    """`load_trip_stops`' table's dates' weekdays: what its riders average over."""

    days: int


def load_trip_stops(manifest: Path, evasion: FareEvasion | None) -> TripStops:
    """Every date's trains' stops as a temp table `trip_stops`:
    each row's date `d`, its `w`eight (`days`, times evasion's 1 / (1 - rate)),
    the train's key (route, direction, first stop, departure there,
    a number for its stops' list),
    its `dir` (`N` or `S`), and the trips file's columns."""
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
    # Routes and stops as `ENUM`s, 1 or 2 bytes each, not their text,
    # as `load_legs` does, but of the trains' own: they needn't be the paths'.
    # Each lists its values in text order, so any order by them is the text's.
    db.execute("DROP TABLE IF EXISTS trip_stops")
    # `trip_id` too, though only ever a key (to count trains): exact, unlike a hash,
    # and in 2 bytes, not 8, as there are fewer than 65536.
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
        -- A train's stops are only ever a key, so a number for each distinct list,
        -- in the lists' order: the text of a whole trip's stops,
        -- on each of its rows, was 3.9 GB.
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
    """Each platform's most riders on it at once, an average weekday's,
    at the start of a minute: those waiting to board
    (`raptor assign-range`'s `platform-waits-<date>.parquet`),
    and those who got off in the minute before, clearing it.
    `(stop, dir, platform, minute, riders)` rows, a platform's busiest minute,
    the first if more than one;
    a stop OSM's routes don't say the platform of is its own (`stop`, `dir`),
    and otherwise `stop` and `dir` are any of the platform's."""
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
    # Stops as `trip_stops`' `ENUM`, and directions and platforms as these,
    # in text order, so the ~3M per-minute groups' keys are a few bytes, not text:
    # grouped by text, they spilled 1.2 GiB.
    # Its own, not `build_events`' `dir_id`/`platform_id`: that may not have run.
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
                -- At the first minute's start from their train's arrival.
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
                -- `NULL`, not `''`, for a platform's own:
                -- `''` isn't a stop or direction.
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


def place_hours(with_route: bool, days: int) -> list[tuple[Any, ...]]:
    """Riders on and off each stop's trains (each of `route_groups`' routes'),
    by stop, direction, platform (from `directions`), (route,)
    and the hour the train is there:
    `(stop, dir, platform, [route,] hour, riders)` rows, an average weekday's."""
    grp = ", grp" if with_route else ""
    join_route = "JOIN route_groups g ON g.route = t.route_id" if with_route else ""
    return (
        connection()
        .execute(
            f"""
            SELECT stop_id, dir, coalesce(leaving.pa, arriving.pb, '') AS platform{grp},
                departure // 3600 AS hour, sum((boardings + alightings) * w) / {days}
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
        .fetchall()
    )


def route_hours(days: int) -> list[tuple[Any, ...]]:
    """Riders boarding each `route_groups` row's trains, by the hour they board:
    `(route, hour, riders)` rows."""
    return (
        connection()
        .execute(
            f"""
            SELECT grp, departure // 3600 AS hour, sum(boardings * w) / {days}
            FROM trip_stops JOIN route_groups ON route = route_id
            GROUP BY ALL
            """
        )
        .fetchall()
    )


def hop_on(hop: str, route: str) -> str:
    """SQL for whether `line_hops` row `hop` is track that `route`'s trains ride."""
    return (
        f"(len({hop}.routes) = 0 OR list_contains({hop}.routes, {route})) "
        f"AND NOT list_contains({hop}.not_routes, {route})"
    )


def line_hours(with_route: bool, days: int) -> list[tuple[Any, ...]]:
    """Riders joining each line's track (`line_hops`) on its trains,
    by the hour they join: `(line, [route,] hour, riders)` rows.

    At a stop whose next hop is on the line, riders join it by boarding there,
    and if the hop before isn't on the line, so do all those staying on."""
    grp = ", grp" if with_route else ""
    return (
        connection()
        .execute(
            f"""
            WITH stops AS (
                SELECT DISTINCT route_id, coalesce(prev_stop, '') AS prev,
                    stop_id, next_stop
                FROM trip_stops
                WHERE route_id IN (SELECT route FROM route_groups)
            ),
            -- Each stop's lines, matched once for every train stopping alike there.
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
            SELECT name{grp}, departure // 3600 AS hour,
                sum(if(on_in, boardings, load) * w) / {days}
            FROM s {"JOIN route_groups ON route = route_id" if with_route else ""}
            GROUP BY ALL
            """
        )
        .fetchall()
    )


@dataclass(frozen=True, slots=True)
class Train:
    """A train's average load at its busiest, over the days it runs."""

    route: str
    first_stop: str
    first_departure: int
    last_stop: str
    peak: float
    # Where its load peaks: leaving `peak_stop` for `peak_next`, at `peak_departure`.
    peak_stop: str
    peak_next: str
    peak_departure: int
    days: int
    # The kind of day it's on, if it's one of the highest of several's.
    day: DayType | None = None


def highest_trains(by_day: Mapping[DayType, Sequence[Train]], top: int) -> list[Train]:
    """Each route's `top` trains of `by_day`'s, in `crowded_trains`' order."""
    by_route: defaultdict[str, list[Train]] = defaultdict(list)
    for day, trains in by_day.items():
        for t in trains:
            by_route[t.route].append(replace(t, day=day))
    # Of two the same, the first day's.
    most = [
        t
        for trains in by_route.values()
        for t in sorted(trains, key=lambda t: -round(t.peak))[:top]
    ]
    return sorted(most, key=lambda t: (-round(t.peak), t.route, t.first_departure))


def crowded_trains(routes: Sequence[str], top: int, over: Dates) -> list[Train]:
    """Each of `routes`' `top` trains on `over`'s dates
    by their average peak load, busiest first,
    of those fullest on its usual line:
    between stations a tenth of its trains stop at,
    so not an R to 96 St fullest on Second Av,
    though an E to Jamaica-179 St fullest on Queens Blvd counts."""
    rows = (
        connection()
        .execute(
            """
            WITH stops_on AS (
                SELECT * FROM trip_stops
                -- Not the next date's trains, which can be another kind of day's.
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
                -- Its stop and next are its key's `stops`'; departures, the earliest.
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
                -- Where it peaks: its first stop with its greatest load,
                -- if it and the next are usual.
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

"""What `mta-od-data analyze junctions` computes,
and its result cached on disk (`mta_od_data.artifacts`),
apart from `junctions.py`, which lays it out,
so a report whose wording changes isn't recomputed.
"""

from calendar import monthrange
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import date
from functools import partial
from pathlib import Path

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import (
    Counting,
    FareEvasion,
    date_paths,
    filled,
    load_fare_evasion,
    load_path_riders,
    read_manifest,
)
from mta_od_data.artifacts import CACHE, cached_value, key, modules
from mta_od_data.extension import extensions


@dataclass(frozen=True, slots=True)
class Junction:
    name: str
    # Its tracks, each as the stops on either side of it, by GTFS stop ID.
    tracks: tuple[tuple[str, str], ...]


JUNCTIONS = [
    Junction(
        "36 St, Queens (E,F,M,R)",
        # Queens Plaza and 21 St-Queensbridge, to 36 St and Roosevelt Av.
        (("G21", "G20"), ("G21", "G14"), ("B04", "G20"), ("B04", "G14")),
    ),
    Junction(
        "DeKalb Av (B,D,N,Q)",
        # Canal St and Grand St, over the bridge, to DeKalb Av and Atlantic Av.
        (("Q01", "R30"), ("Q01", "R31"), ("D22", "R30"), ("D22", "R31")),
    ),
    Junction(
        "Nostrand Av (2,3,4,5)",
        # Franklin Av to President St, on the Nostrand Av Line, and to Nostrand Av
        # and, express, Crown Hts-Utica Av, on Eastern Pkwy.
        (("239", "241"), ("239", "248"), ("239", "250")),
    ),
]
# Riders on any of each, and on each alone.
ROUTES = [("B", "D", "N", "Q"), ("B",), ("D",), ("N",), ("Q",)]


def group_name(routes: Sequence[str]) -> str:
    return ", ".join([*routes[:-1], f"or {routes[-1]}"] if routes[1:] else routes)


@dataclass(slots=True)
class Riders:
    """Rider-days, paid and with evaders, of the dates added."""

    paid: float = 0.0
    all: float = 0.0


@dataclass(slots=True)
class Counted:
    """`groups`' riders over `days` weekdays."""

    days: int = 0
    groups: defaultdict[str, Riders] = field(
        default_factory=lambda: defaultdict(Riders)
    )

    def average(self, group: str) -> Riders:
        riders = self.groups[group]
        return Riders(riders.paid / self.days, riders.all / self.days)


# Each junction's and group of routes' legs, by number, of `load_legs`' `leg_stops`.
LEG_GROUPS = """
    WITH rides AS (
        SELECT leg, route::VARCHAR AS route, stops::VARCHAR[] AS stops
        FROM leg_stops WHERE route::VARCHAR != 'walk'
    ),
    steps AS (
        SELECT leg, unnest(stops[:-2]) AS a, unnest(stops[2:]) AS b FROM rides
    )
    SELECT leg, name FROM steps JOIN tracks USING (a, b)
    UNION
    SELECT leg, name FROM rides JOIN routes USING (route)
"""


def group_tables() -> None:
    """Each junction's tracks, both ways, and each group's routes, as temp tables."""
    db = connection()
    db.execute(
        "CREATE OR REPLACE TEMP TABLE tracks (name VARCHAR, a VARCHAR, b VARCHAR)"
    )
    db.executemany(
        "INSERT INTO tracks VALUES (?, ?, ?)",
        [
            (j.name, *ends)
            for j in JUNCTIONS
            for a, b in j.tracks
            for ends in ((a, b), (b, a))
        ],
    )
    db.execute("CREATE OR REPLACE TEMP TABLE routes (name VARCHAR, route VARCHAR)")
    db.executemany(
        "INSERT INTO routes VALUES (?, ?)",
        [(group_name(routes), route) for routes in ROUTES for route in routes],
    )


def _month_end(day: date) -> date:
    return day.replace(day=monthrange(day.year, day.month)[1])


def count_month(
    manifest: Path, rows: Sequence[dict[str, str]], evasion: FareEvasion
) -> Counted:
    """The riders of `rows`, one month's of `manifest`'s."""
    # Here, not at the top: `ridership` imports `analyze.common`, and so this package.
    from mta_od_data.ridership.compute import by_label, load_legs

    group_tables()
    riders = load_path_riders(manifest, [Counting(), Counting(evasion=evasion)], rows)
    load_legs(riders)
    # Each path once per group, however many of its legs are in it.
    groups = {
        name: Riders(paid * riders.days, every * riders.days)
        for name, paid, every in by_label(riders, LEG_GROUPS)
    }
    return Counted(riders.days, defaultdict(Riders, groups))


def count(manifest: Path) -> dict[str, Counted]:
    """`manifest`'s riders by month, `YYYY-MM`, each month's cached by itself,
    so a run of one month, or of another more, counts only what no run has."""
    by_month: defaultdict[str, list[dict[str, str]]] = defaultdict(list)
    for row in read_manifest(manifest):
        by_month[row["date"][:7]].append(row)
    code = modules("mta_od_data.analyze.junctions_compute", extensions())
    counted: dict[str, Counted] = {}
    for month, rows in by_month.items():
        evasion = filled(
            load_fare_evasion(None), _month_end(date.fromisoformat(f"{month}-01"))
        )
        # The files by size and time, not where they are:
        # each run of a date has hard links to the same ones (`routing.join_runs`).
        files = [
            (row["days"], *((st.st_size, st.st_mtime_ns) for st in stats))
            for row in rows
            for paths in [date_paths(manifest, row)]
            for stats in [(paths.riders.stat(), paths.texts.stat())]
        ]
        entry = key(code, [], (month, files, sorted(evasion.rates.items())))
        counted[month] = cached_value(
            CACHE / "junctions" / f"{entry}.pickle",
            partial(count_month, manifest, rows, evasion),
        )
    return counted

"""Which transfers out of the system would save riders the most time if they were free.

Compares two runs of `mta-od-data raptor assign-range` over the same dates:
one as today, where the only transfers out of the system
are the free ones `transfers.txt` has
(Lexington Av/59 St and 63 St, Junius St and Livonia Av),
and one with `--street-walks`, changing trains between any complexes on the streets,
out one entrance and in another, with no fare.

Each OD row's time saved is its mean journey as today
less each of its paths' with free transfers, by its riders on each path:
from entering at its origin to leaving the train at its destination.
A path's saving is split evenly between the transfers out of the system it makes,
grouped by the two complexes each joins, either way.
Paths making none can save or lose a little too,
as riders split between journeys by their cost (`raptor/assign.json5`),
and some can take a slower one when quicker ones are added;
those are counted, not attributed.

Every transfer is free at once, so two that serve the same riders split them,
and either alone would save more than its share here.

Each complex's riders changing trains there, today and with free transfers,
pair each ride with the journey's next one as `mta-od-data ridership` does,
by `ridership.compute.next_rides`,
and count each change once at each complex it gets off or on at (once if both).
"""

import sys
from collections import defaultdict
from csv import DictReader, DictWriter
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

from duckdb import DuckDBPyConnection
from typer import Context, Option, Typer

from mta_od_data.analyze.common import connection, load_names
from mta_od_data.analyze.markdown import table_row, table_rule
from mta_od_data.analyze.path_riders import DatePaths, date_paths, read_manifest
from mta_od_data.artifacts import CACHE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.downloads import complexes_csv, stations_csv
from mta_od_data.invocation import produced_by
from mta_od_data.ridership.compute import next_rides

app = Typer()


def street_transfers(d: DatePaths) -> Path:
    """The transfers `--street-walks` added on `d`'s date, beside its paths."""
    return d.paths.with_name(f"street-transfers-{d.day}.csv")


# Each OD row's riders and mean journey as today, in seconds.
_TODAY = """
    CREATE OR REPLACE TEMP TABLE today AS
    SELECT hour, origin, destination,
        sum(riders)::DOUBLE AS riders,
        sum(riders * (wait_s + in_vehicle_s + walk_s))::DOUBLE / sum(riders) AS secs
    FROM read_parquet($paths)
    WHERE origin <> destination
    GROUP BY ALL
"""

# Each path with free transfers' transfers out of the system, by station,
# and how many it makes.
_TRANSFERS = """
    CREATE OR REPLACE TEMP TABLE transfers AS
    WITH legs AS (
        SELECT path_id, unnest(string_split(path, ' | ')) AS leg
        FROM read_parquet($texts)
    ),
    walks AS (
        SELECT path_id,
            regexp_extract(leg, '^walk ([^>]+)>(.+)$', 1) AS a,
            regexp_extract(leg, '^walk ([^>]+)>(.+)$', 2) AS b
        FROM legs
        WHERE leg LIKE 'walk %'
    )
    SELECT path_id, a, b, count(*) OVER (PARTITION BY path_id) AS n
    FROM walks
    SEMI JOIN read_csv($added, all_varchar = true) x
        ON x.from_stop_id = walks.a AND x.to_stop_id = walks.b
"""

# Each path with free transfers' riders and their seconds saved, by OD row.
_FREE = """
    CREATE OR REPLACE TEMP TABLE free AS
    SELECT f.path_id, f.riders::DOUBLE AS riders,
        f.riders::DOUBLE * (t.secs - (f.wait_s + f.in_vehicle_s + f.walk_s)) AS saved
    FROM read_parquet($paths) f
    JOIN today t USING (hour, origin, destination)
"""

# Riders changing from each ride of a run's paths to the next,
# by the stop they get off at and the one they get on at,
# as `mta-od-data ridership` pairs them, by `next_rides`.
_CHANGES = f"""
    WITH legs AS (
        SELECT path_id AS path,
            unnest(string_split(path, ' | ')) AS leg,
            unnest(range(1, len(string_split(path, ' | ')) + 1)) AS i
        FROM read_parquet($texts)
    ),
    rides AS (
        SELECT path, i, split_part(leg, ' ', 1) AS route,
            string_split(split_part(leg, ' ', 2), '>') AS stops
        FROM legs
        WHERE split_part(leg, ' ', 1) != 'walk'
    ),
    n AS ({next_rides("rides", "path")}),
    riders AS (
        SELECT path_id AS path, sum(riders)::DOUBLE AS riders
        FROM read_parquet($paths)
        WHERE origin <> destination
        GROUP BY ALL
    )
    SELECT last_b, next_a, sum(riders)
    FROM n JOIN riders USING (path)
    WHERE next_route IS NOT NULL
    GROUP BY ALL
    -- In a set order, so each complex's floating-point sum is too.
    ORDER BY ALL
"""


@dataclass(slots=True)
class Pair:
    """Transfers between two complexes, either way, averaged over a day."""

    complexes: tuple[str, str]
    # Riders making it each way, by `complexes`' order.
    riders: list[float]
    # Rider-seconds saved, split among each path's transfers.
    saved: float = 0.0
    # The shortest walk between them, in seconds.
    walk: int | None = None

    @property
    def total_riders(self) -> float:
        return sum(self.riders)


@dataclass(slots=True)
class Totals:
    riders: float = 0.0
    with_transfers: float = 0.0
    saved_with: float = 0.0
    saved_without: float = 0.0


@dataclass(slots=True)
class Transferring:
    """Riders changing trains at a complex, averaged over a day,
    each change once at each complex it gets off or on at (once if both),
    as `mta-od-data ridership` counts them."""

    complex: str
    today: float = 0.0
    # With every walk between complexes free.
    free: float = 0.0

    @property
    def change(self) -> float:
        return self.free - self.today


@dataclass(slots=True)
class Compared:
    """`compare`'s result."""

    # By the two complexes, in order.
    pairs: dict[tuple[str, str], Pair]
    totals: Totals
    # By complex.
    transferring: dict[str, Transferring]
    # The weekdays averaged over.
    days: int


def _complex_of(stations: Path) -> dict[str, str]:
    with stations.open(newline="") as f:
        return {r["gtfs_stop_id"]: r["complex_id"] for r in DictReader(f)}


def _one(db: DuckDBPyConnection, query: str) -> tuple[float, float]:
    """`query`'s one row, of two numbers."""
    row = db.execute(query).fetchone()
    assert row is not None
    return float(row[0]), float(row[1])


def _transferring(
    db: DuckDBPyConnection, d: DatePaths, complex_of: dict[str, str]
) -> defaultdict[str, float]:
    """`d`'s riders changing trains at each complex,
    each change once at each complex it gets off or on at (once if both)."""
    by_complex: defaultdict[str, float] = defaultdict(float)
    params = {"texts": str(d.texts), "paths": str(d.paths)}
    for off, on, riders in db.execute(_CHANGES, params).fetchall():
        for c in {complex_of[off], complex_of[on]}:
            by_complex[c] += riders
    return by_complex


def compare(today: Path, free: Path, stations: Path) -> Compared:
    """Each pair of complexes' transfers out of the system,
    the totals, and each complex's riders changing trains, today and with them,
    averaged over the dates both manifests route, by their days,
    and how many days that is."""
    complex_of = _complex_of(stations)
    today_rows = {row["date"]: row for row in read_manifest(today)}
    free_rows = [row for row in read_manifest(free) if row["date"] in today_rows]
    if not free_rows:
        raise SystemExit(f"error: {today} and {free} route no date in common")
    days = sum(int(row["days"]) for row in free_rows)
    pairs: dict[tuple[str, str], Pair] = {}
    totals = Totals()
    transferring: dict[str, Transferring] = {}
    db = connection()
    for row in free_rows:
        weight = int(row["days"]) / days
        base = date_paths(today, today_rows[row["date"]])
        d = date_paths(free, row)
        for c, riders in _transferring(db, base, complex_of).items():
            transferring.setdefault(c, Transferring(c)).today += weight * riders
        for c, riders in _transferring(db, d, complex_of).items():
            transferring.setdefault(c, Transferring(c)).free += weight * riders
        added = street_transfers(d)
        db.execute(_TODAY, {"paths": str(base.paths)})
        db.execute(_TRANSFERS, {"texts": str(d.texts), "added": str(added)})
        db.execute(_FREE, {"paths": str(d.paths)})
        riders, saved = _one(db, "SELECT sum(riders), sum(saved) FROM free")
        with_riders, with_saved = _one(
            db,
            "SELECT coalesce(sum(riders), 0), coalesce(sum(saved), 0) FROM free "
            "SEMI JOIN transfers USING (path_id)",
        )
        totals.riders += weight * riders
        totals.with_transfers += weight * with_riders
        totals.saved_with += weight * with_saved
        totals.saved_without += weight * (saved - with_saved)
        by_stations = db.execute(
            """
            SELECT t.a, t.b, sum(f.riders), sum(f.saved / t.n)
            FROM free f JOIN transfers t USING (path_id)
            GROUP BY ALL
            """
        ).fetchall()
        for a, b, riders, saved in by_stations:
            ca, cb = complex_of[a], complex_of[b]
            key = (ca, cb) if ca < cb else (cb, ca)
            pair = pairs.setdefault(key, Pair(key, [0.0, 0.0]))
            pair.riders[0 if key[0] == ca else 1] += weight * riders
            pair.saved += weight * saved
        with added.open(newline="") as f:
            for r in DictReader(f):
                ca = complex_of[r["from_stop_id"]]
                cb = complex_of[r["to_stop_id"]]
                key = (ca, cb) if ca < cb else (cb, ca)
                if (pair := pairs.get(key)) is not None:
                    walk = int(r["walk"])
                    pair.walk = walk if pair.walk is None else min(pair.walk, walk)
    return Compared(pairs, totals, transferring, days)


def cached_compare(today: Path, free: Path, stations: Path) -> Compared:
    """`compare`'s result, from the cache if it's there for the same inputs:
    this module's source and what it imports, `stations` by content,
    and every file of both routing runs by size and modification time,
    as its DuckDB passes read every path of both.
    The `raptor` extension it imports, through `builds`, by its sources,
    and `ridership.compute`, whose `next_rides` pairs rides into changes."""
    # Here, not at the top, as in `free_transfers`.
    from mta_od_data.builds import EXTENSION, crate_sources

    entry = artifact_key(
        [*modules(__name__, {EXTENSION: crate_sources()}), stations],
        [*files(today.parent), *files(free.parent)],
        (),
    )
    return cached_value(
        CACHE / "free-transfers" / f"{entry}.pickle",
        lambda: compare(today, free, stations),
    )


def _duration(secs: float) -> str:
    """`secs` as `m:ss`, or `h:mm:ss` from an hour."""
    m, s = divmod(round(secs), 60)
    h, m = divmod(m, 60)
    return f"{h:,}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def _hours(secs: float) -> str:
    """A day's rider time, `secs`, as `h:mm`."""
    h, m = divmod(round(secs / 60), 60)
    return f"{h:,}:{m:02}"


def render_markdown(
    pairs: list[Pair],
    totals: Totals,
    transferring: list[Transferring],
    names: dict[str, str],
    top_n: int,
) -> str:
    saved = totals.saved_with + totals.saved_without
    lines = [
        "## Summary",
        "",
        table_row("Measure", "Value"),
        table_rule("lr"),
        table_row("Riders on an average weekday", f"{totals.riders:,.0f}"),
        table_row(
            "Riders making a free transfer out of the system",
            f"({totals.with_transfers / totals.riders:.1%}) "
            f"{totals.with_transfers:,.0f}",
        ),
        table_row("Rider time saved a day (h:mm)", _hours(saved)),
        table_row("By riders making a free transfer", _hours(totals.saved_with)),
        table_row(
            "By the rest, splitting differently (not attributed)",
            _hours(totals.saved_without),
        ),
        table_row(
            "Time saved per rider making one",
            _duration(totals.saved_with / totals.with_transfers),
        ),
        "",
        f"## The {min(top_n, len(pairs))} transfers saving the most",
        "",
        "Each way's riders are in the order the transfer names its complexes.",
        "",
        "| # | Transfer | Walk | Riders a day | Each way "
        "| Rider time saved a day (h:mm) | Time saved per rider |",
        table_rule("rlrrrrr"),
    ]
    for i, p in enumerate(pairs[:top_n], 1):
        a, b = (names.get(c, c) for c in p.complexes)
        lines.append(
            table_row(
                str(i),
                f"{a} ↔ {b}",
                "" if p.walk is None else _duration(p.walk),
                f"{p.total_riders:,.0f}",
                f"{p.riders[0]:,.0f} / {p.riders[1]:,.0f}",
                _hours(p.saved),
                _duration(p.saved / p.total_riders),
            )
        )
    lines += [
        "",
        f"## The {min(top_n, len(transferring))} complexes "
        "whose transfers change the most",
        "",
        "Riders changing trains at each complex, today and with free walks: "
        "each change from one ride to the next counted once "
        "at each complex it gets off or on at (once if both), "
        "as `mta-od-data ridership`'s Riders Transferring counts them, "
        "but of the riders above, as routed, without fare evaders, "
        "and by the MTA's complexes alone, not combined ones like Times Sq's.",
        "",
        "| # | Complex | Riders transferring today | With free walks | Change |",
        table_rule("rlrrr"),
    ]
    for i, t in enumerate(transferring[:top_n], 1):
        lines.append(
            table_row(
                str(i),
                names.get(t.complex, t.complex),
                f"{t.today:,.0f}",
                f"{t.free:,.0f}",
                f"{t.change:+,.0f}",
            )
        )
    return "\n".join(lines) + "\n"


CSV_FIELDS = [
    "complex_a",
    "complex_b",
    "name_a",
    "name_b",
    "walk_s",
    "riders",
    "riders_a_to_b",
    "riders_b_to_a",
    "rider_hours_saved",
]


@app.command()
def free_transfers(
    ctx: Context,
    top_n: Annotated[
        int, Option(help="Transfers, and complexes, to list in the report")
    ] = 50,
    csv_out: Annotated[Path | None, Option(help="Every transfer, as CSV")] = None,
    month: Annotated[
        str | None,
        Option(help="Route only this month's dates, YYYY-MM, not all the reports'"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """Which transfers out of the system would save riders the most time if free,
    and how much."""
    # Here, not at the top: `builds` imports `scale_od`,
    # which imports `analyze.common`, and so this package.
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    stations = stations_csv()
    compared = cached_compare(
        routed(start=start, end=end),
        routed(street_walks=True, start=start, end=end),
        stations,
    )
    pairs = sorted(compared.pairs.values(), key=lambda p: (-p.saved, p.complexes))
    transferring = sorted(
        compared.transferring.values(), key=lambda t: (-abs(t.change), t.complex)
    )
    names = load_names(stations, complexes_csv()).complex
    report = render_markdown(pairs, compared.totals, transferring, names, top_n)
    print(report)
    if csv_out:
        with csv_out.open("w", newline="") as f:
            out = DictWriter(f, CSV_FIELDS, lineterminator="\n")
            out.writeheader()
            for p in pairs:
                a, b = p.complexes
                out.writerow(
                    {
                        "complex_a": a,
                        "complex_b": b,
                        "name_a": names.get(a, a),
                        "name_b": names.get(b, b),
                        "walk_s": p.walk,
                        "riders": round(p.total_riders, 2),
                        "riders_a_to_b": round(p.riders[0], 2),
                        "riders_b_to_a": round(p.riders[1], 2),
                        "rider_hours_saved": round(p.saved / 3600, 2),
                    }
                )
        print(f"wrote {csv_out}", file=sys.stderr)
    if markdown_out:
        preamble = [
            "# Free transfers out of the system",
            "",
            "Which transfers out of the system would save riders the most time "
            "if they were free, on an average weekday "
            f"({compared.days} weekdays, as `assign-range` routes them): "
            "routed as today, where the only free ones are "
            "Lexington Av/59 St and 63 St's and Junius St and Livonia Av's, "
            "and with every walk between complexes on the streets free, "
            "out one entrance and in another, all at once.",
            "",
            "A path's time saved is its OD row's mean journey as today less its own, "
            "from entering to leaving the train, "
            "split evenly between the transfers out of the system it makes. "
            "Two transfers serving the same riders split them, "
            "so either alone would save more than its share here. "
            "Changes between a complex's stations take `transfers.txt`'s flat times, "
            "mostly 180s, until the MTA publishes pathways. "
            "See `free_transfers.py` for the rest.",
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        markdown_out.write_text("\n".join([*preamble, ""]) + report)
        print(f"wrote {markdown_out}", file=sys.stderr)

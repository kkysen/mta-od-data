"""Scale the OD data's weekdays by each station's change in entries between two years.

The OD data starts in 2023,
but the MTA's annual station ridership spreadsheet
has each station complex's counted average weekday entries back to 2019.
Each complex grows by the ratio of its counted entries in the target year
to those in the OD data's year, both from the spreadsheet.
So the OD data only supplies the pattern of who goes where, not a level to compare.
The spreadsheet and the OD data both count swipes and taps
(the OD data is scaled to each origin's swipes, not for fare evasion),
so neither includes fare evaders.
An OD slice is scaled by iterative proportional fitting (Fratar)
to its own trips from and to each complex, grown.
This keeps the slice's pattern, closures, and seasonality.
A station's daily exits are assumed to grow like its entries,
as the turnstile exit counts are incomplete (exits through emergency gates).
"""

import csv
from collections import defaultdict
from collections.abc import Iterable
from hashlib import sha256
from pathlib import Path
from typing import Annotated

from openpyxl import load_workbook
from typer import Option, Typer

from mta_od_data import DATA
from mta_od_data.analyze.common import connection
from mta_od_data.downloads import od_parquet, release_asset

app = Typer()

# The 2025 subway ridership data, from
# https://www.mta.info/agency/new-york-city-transit/ridership/2025:
# average weekday, weekend, and annual entries per station complex, 2019 to 2025,
# as https://www.mta.info/document/213556 had it on 2026-12-23.
# It's pinned, so the reports don't change if the MTA edits it.
SPREADSHEET = "mta_subway_ridership_2019_2025"
SPREADSHEET_SHA256 = "bd0afde852cf7f26337ba53af1e702be8c64ebe10df8e7f3e0491b9566b42fed"
# The release that holds every pinned version,
# each named by the spreadsheet's name and the first 8 hex of its sha256,
# and never overwritten.
SPREADSHEET_RELEASE = "station-ridership"
SPREADSHEET_ASSET = f"{SPREADSHEET}-{SPREADSHEET_SHA256[:8]}.xlsx"
DEFAULT_SPREADSHEET = DATA / f"{SPREADSHEET}.xlsx"
# The spreadsheet's station names, matched to complex IDs by hand.
# The spreadsheet's Times Sq row also counts 42 St-Bryant Pk/5 Av,
# which is a separate complex here.
# So that row maps to both, and both grow as the row does.
MAPPING = Path(__file__).parent / "station_ridership_complexes.csv"
# Fitting stops once every complex's trips from and to it
# are within `TOLERANCE` of its target,
# or after `MAX_ITERATIONS` if a slice can't fit exactly.
TOLERANCE = 1e-6
MAX_ITERATIONS = 30


def average_weekday_entries(spreadsheet: Path, year: int) -> dict[str, float]:
    """The average weekday entries in `year` of each station row of the spreadsheet,
    by the row's name."""
    workbook = load_workbook(spreadsheet, read_only=True)
    rows = list(workbook["Avg Weekday"].iter_rows(values_only=True))
    header = rows[1]
    column = header.index(year)
    entries: dict[str, float] = {}
    for row in rows[2:]:
        name, borough, value = row[0], row[2], row[column]
        # Borough subtotals and the systemwide total have no borough.
        if isinstance(name, str) and borough and isinstance(value, int | float):
            entries[name] = float(value)
    return entries


def station_complexes() -> dict[str, list[int]]:
    """The complexes that each station row of the spreadsheet covers."""
    complexes_of: dict[str, list[int]] = defaultdict(list)
    with MAPPING.open() as f:
        for row in csv.DictReader(f):
            complexes_of[row["station"]].append(int(row["complex_id"]))
    return complexes_of


def complex_growth(
    to: dict[str, float], since: dict[str, float]
) -> tuple[dict[int, float], float]:
    """Each complex's growth,
    which is its station row's `to` entries divided by its `since` entries.
    Also returns the systemwide growth, for complexes the spreadsheet doesn't have."""
    complexes_of = station_complexes()
    if missing := sorted(set(to) - set(complexes_of)):
        raise ValueError(f"{MAPPING}: no complex for {missing}")
    growth = {c: to[s] / since[s] for s in to for c in complexes_of[s]}
    return growth, sum(to.values()) / sum(since.values())


def od_entries(rows: Iterable[str]) -> dict[str, float]:
    """For each station row, the average weekday trips from its complexes
    in the `daily` table, averaged over the slices.
    This is the OD data's own count of the row's entries."""
    complexes_of = station_complexes()
    trips_from = dict(
        connection()
        .execute(
            """
            SELECT o, sum(v) / (SELECT count(DISTINCT (month, dow)) FROM daily)
            FROM daily GROUP BY o
            """
        )
        .fetchall()
    )
    return {s: sum(trips_from.get(c, 0.0) for c in complexes_of[s]) for s in rows}


@app.command()
def scale_od(
    year: Annotated[int, Option(help="The year whose station entries to scale to")],
    out: Annotated[
        Path,
        Option(
            help=(
                "Output Parquet of each slice's origin and destination factors, "
                "as a standalone fit"
            )
        ),
    ],
    od_year: Annotated[int, Option(help="The year of OD data to scale")] = 2025,
    to_counts: Annotated[
        bool,
        Option(
            help=(
                "Scale each complex from the OD data's own `--od-year` level "
                "to its counted `--year` entries, "
                "instead of by its counted growth since `--od-year`. "
                "The OD data runs about 1% under the counts, more in Manhattan"
            )
        ),
    ] = False,
) -> None:
    """Fit factors that scale the weekday OD slices of `--od-year`
    to the station entries of `--year`.
    Each OD row is scaled by the factors of its origin and destination in its slice.

    Each complex grows by the ratio of its counted `--year` entries
    to its counted `--od-year` entries.
    This is applied to the trips from and to it in each (month, weekday) slice,
    so each slice keeps its own closures and seasonality.

    With `--to-counts`, each complex instead grows
    from the OD data's own `--od-year` level to its counted `--year` entries.
    So `--year` can be `--od-year` itself, to level the OD data with the counts.

    \b
    Examples:
        mta-od-data scale-od --year 2019 \
            --out data/mta_od_scaled_to_2019.factors.parquet
        mta-od-data scale-od --year 2025 --to-counts \
            --out data/mta_od_2025_counted.factors.parquet
    """
    fit_factors(year, out, od_parquet(), od_year, fetch_spreadsheet(), to_counts)


def fetch_spreadsheet(spreadsheet: Path = DEFAULT_SPREADSHEET) -> Path:
    """The pinned station ridership spreadsheet, downloaded from the release if missing,
    and checked against its hash."""
    if not spreadsheet.exists():
        spreadsheet.parent.mkdir(parents=True, exist_ok=True)
        release_asset(SPREADSHEET_RELEASE, SPREADSHEET_ASSET, spreadsheet)
    digest = sha256(spreadsheet.read_bytes()).hexdigest()
    if digest != SPREADSHEET_SHA256:
        raise SystemExit(
            f"{spreadsheet}: sha256 {digest}, not the pinned {SPREADSHEET_SHA256}"
        )
    return spreadsheet


def fit_factors(
    year: int, out: Path, od: Path, od_year: int, spreadsheet: Path, to_counts: bool
) -> None:
    """Writes the factors of `scale-od` to `out`."""
    con = connection()
    con.execute(
        """
        CREATE OR REPLACE TEMP TABLE daily AS
        SELECT Month AS month, "Day of Week" AS dow,
               "Origin Station Complex ID" AS o, "Destination Station Complex ID" AS d,
               sum("Estimated Average Ridership")::DOUBLE AS v
        FROM read_parquet($od)
        WHERE Year = $od_year AND "Day of Week" NOT IN ('Saturday', 'Sunday')
        GROUP BY ALL
        """,
        {"od": str(od), "od_year": od_year},
    )
    to = average_weekday_entries(spreadsheet, year)
    since = (
        od_entries(to) if to_counts else average_weekday_entries(spreadsheet, od_year)
    )
    growth, systemwide = complex_growth(to, since)
    # The subway spreadsheet has no Staten Island Railway,
    # but the OD data has its two fare-controlled stations, St George and Tompkinsville,
    # so those grow by the systemwide growth.
    complexes = [c for (c,) in con.execute("SELECT DISTINCT o FROM daily").fetchall()]
    if missing := sorted(set(complexes) - set(growth)):
        print(
            f"no entries for complexes {missing}: "
            f"growing by the systemwide {systemwide:.3f}"
        )
        for c in missing:
            growth[c] = systemwide
    con.execute("CREATE OR REPLACE TEMP TABLE growth (c BIGINT, g DOUBLE)")
    con.executemany("INSERT INTO growth VALUES (?, ?)", list(growth.items()))
    # The targets are each slice's own trips from and to each complex, grown,
    # so a complex that's closed or busier in one slice stays that way after scaling.
    # Trips to are normalized to the same total as trips from,
    # so that a fit is possible.
    con.execute(
        """
        CREATE OR REPLACE TEMP TABLE row_target AS
        SELECT month, dow, o AS c, sum(v) * g AS t
        FROM daily JOIN growth ON growth.c = o GROUP BY month, dow, o, g;
        CREATE OR REPLACE TEMP TABLE col_target AS
        WITH raw AS (
            SELECT month, dow, d AS c, sum(v) * g AS t
            FROM daily JOIN growth ON growth.c = d GROUP BY month, dow, d, g
        )
        SELECT month, dow, c,
               t * (
                   SELECT sum(t) FROM row_target r
                   WHERE r.month = raw.month AND r.dow = raw.dow
               ) / sum(t) OVER (PARTITION BY month, dow) AS t
        FROM raw;
        """
    )

    # Fit each slice's row factors `a` and column factors `b`, alternating between them.
    con.execute(
        """
        CREATE OR REPLACE TEMP TABLE a AS
        SELECT DISTINCT month, dow, o, 1.0::DOUBLE AS f FROM daily;
        CREATE OR REPLACE TEMP TABLE b AS
        SELECT DISTINCT month, dow, d, 1.0::DOUBLE AS f FROM daily;
        """
    )
    # After `b` is fitted, the columns fit exactly.
    # This query measures how far off each row is, relatively and in riders,
    # over the trips in `{trips}`.
    row_errors = """
        SELECT s.month, s.dow, s.o, s.s, t.t, abs(s.s / t.t - 1) AS error
        FROM (
            SELECT month, dow, o, sum(v * a.f * b.f) AS s
            FROM {trips} JOIN a USING (month, dow, o) JOIN b USING (month, dow, d)
            GROUP BY ALL
        ) s JOIN row_target t ON t.month = s.month AND t.dow = s.dow AND t.c = s.o
    """
    # Slices are fitted independently, so each one stops once it fits,
    # and later iterations refit only the slices that are still off.
    con.execute("CREATE OR REPLACE TEMP TABLE fitting AS FROM daily")
    iterations = 0
    while iterations < MAX_ITERATIONS:
        iterations += 1
        con.execute(
            """
            CREATE OR REPLACE TEMP TABLE slices AS
            SELECT DISTINCT month, dow FROM fitting;
            DELETE FROM a WHERE (month, dow) IN (FROM slices);
            INSERT INTO a
            SELECT month, dow, o, t.t / sum(v * b.f) AS f
            FROM fitting JOIN b USING (month, dow, d)
            JOIN row_target t
                ON t.month = fitting.month AND t.dow = fitting.dow AND t.c = o
            GROUP BY month, dow, o, t.t;
            DELETE FROM b WHERE (month, dow) IN (FROM slices);
            INSERT INTO b
            SELECT month, dow, d, t.t / sum(v * a.f) AS f
            FROM fitting JOIN a USING (month, dow, o)
            JOIN col_target t
                ON t.month = fitting.month AND t.dow = fitting.dow AND t.c = d
            GROUP BY month, dow, d, t.t;
            """
        )
        con.execute(
            f"""
            CREATE OR REPLACE TEMP TABLE fitting AS
            FROM fitting SEMI JOIN (
                SELECT month, dow FROM ({row_errors.format(trips="fitting")})
                GROUP BY ALL HAVING max(error) >= {TOLERANCE}
            ) USING (month, dow)
            """
        )
        remaining: tuple[int] | None = con.execute(
            "SELECT count(*) FROM fitting"
        ).fetchone()
        assert remaining is not None, "aggregate query always returns one row"
        if remaining[0] == 0:
            break
    row_errors = row_errors.format(trips="daily")
    # The fit isn't always exact.
    # A complex that's almost cut off in a slice (e.g. by a service suspension)
    # can't always reach its target with the trips that are left.
    summary: tuple[float, float] | None = con.execute(
        f"SELECT sum(abs(s - t)) / sum(t), max(error) FROM ({row_errors})"
    ).fetchone()
    assert summary is not None, "aggregate query always returns one row"
    print(
        f"after {iterations} iterations: trips from complexes off target by "
        f"{summary[0]:.2e} of all trips, at most {summary[1]:.2e} of one complex's"
    )
    if summary[1] >= TOLERANCE:
        worst = con.execute(
            f"SELECT * FROM ({row_errors}) ORDER BY error DESC LIMIT 5"
        ).fetchall()
        print(f"worst (month, day, complex, trips from, target, error): {worst}")

    # A scaled OD row is the row times its origin's and destination's factors.
    # So these factors are all of the scaling,
    # and can scale anything split from OD rows,
    # as `analyze` does with `raptor`'s paths.
    con.execute(
        """
        COPY (
            SELECT $year::USMALLINT AS "Scaled To Year", month::UTINYINT AS "Month",
                   dow AS "Day of Week", c::USMALLINT AS "Station Complex ID",
                   a.f AS "Origin Factor", b.f AS "Destination Factor"
            FROM (SELECT month, dow, o AS c, f FROM a) a
            FULL JOIN (SELECT month, dow, d AS c, f FROM b) b USING (month, dow, c)
            ORDER BY ALL
        ) TO $out (
            FORMAT parquet, COMPRESSION zstd,
            KV_METADATA {scaled_to_year: $year, od_year: $od_year}
        )
        """,
        {"year": year, "od_year": od_year, "out": str(out)},
    )
    total: tuple[float] | None = con.execute(
        """
        SELECT avg(s) FROM (
            SELECT month, dow, sum(v * a.f * b.f) AS s
            FROM daily JOIN a USING (month, dow, o) JOIN b USING (month, dow, d)
            GROUP BY ALL
        )
        """
    ).fetchone()
    assert total is not None, "aggregate query always returns one row"
    print(
        f"wrote {out}: {total[0]:,.0f} riders in an average weekday slice "
        f"(systemwide growth {systemwide:.3f})"
    )

"""How long riders wait for trains, by `mta-od-data raptor assign-range`'s routing.

Each date's `wait-histogram-<date>.parquet`, beside its paths,
counts its riders by how long they wait, in 10 s bins, by the hour they enter.
Riders enter evenly over their hour,
so a journey's riders entering between two departures wait evenly over a range,
and the histogram is exact, not the per-path means `wait_s` gives,
which leave out how a path's riders' waits spread.

Two waits: the total, from entering until leaving the train at the destination,
less riding and walking (the paths' `wait_s`),
and the first platform's alone, from entering, less the walks to it,
until the first train leaves.
The total less the first is the transfers'.

Each date counts by its manifest's `days`, as an average day.
The OD data's riders as routed, with no OD scaling or fare evasion,
as `free-transfers` counts them.
"""

import sys
from collections import defaultdict
from csv import DictWriter
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.markdown import collapsible_tables, table_row, table_rule
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.invocation import produced_by

app = Typer()

# As `raptor/src/assign.rs`'s `WAIT_BIN` and `WAIT_SECS`:
# bins' width, and where the one open-ended bin of longer waits starts.
WAIT_BIN = 10
WAIT_SECS = 3 * 60 * 60

# The histograms' kinds, and what the report calls them.
KINDS = {
    "total": "Total wait (first platform and transfers)",
    "first_platform": "Wait on the first platform",
}


@dataclass(frozen=True, slots=True)
class Period:
    name: str
    # Service-day hours, 4 to 27: 24 to 27 are midnight to 4 am.
    hours: frozenset[int]


PERIODS = [
    Period("All day", frozenset(range(4, 28))),
    Period("AM peak (7 to 10 am)", frozenset(range(7, 10))),
    Period("PM peak (4 to 7 pm)", frozenset(range(16, 19))),
    Period("Overnight (midnight to 5 am)", frozenset([4, *range(24, 28)])),
]

PERCENTILES = (0.5, 0.75, 0.9, 0.95)


@dataclass(frozen=True, slots=True)
class Bin:
    """An average day's riders waiting from `start` seconds for `WAIT_BIN`,
    or from `WAIT_SECS` on if it's that, and their mean wait."""

    start: int
    riders: float
    mean: float


# `(kind, hour)`'s bins, by start.
type Histograms = dict[tuple[str, int], list[Bin]]


def histograms(manifest: Path) -> tuple[Histograms, int]:
    """An average day's histograms over `manifest`'s dates, each by its `days`,
    and how many days that is."""
    rows = read_manifest(manifest)
    days = sum(int(row["days"]) for row in rows)
    parts = []
    for row in rows:
        file = manifest.parent / f"wait-histogram-{row['date']}.parquet"
        if not file.exists():
            raise ValueError(f"{file} missing; rerun `mta-od-data raptor assign-range`")
        parts.append(
            f"SELECT {int(row['days']) / days} AS w, * FROM read_parquet('{file}')"
        )
    found = connection().execute(
        f"""
        SELECT kind, hour, bin_s, sum(w * riders) AS riders,
            sum(w * riders * mean_s) / sum(w * riders) AS mean_s
        FROM ({" UNION ALL ".join(parts)})
        GROUP BY ALL
        ORDER BY ALL
        """
    )
    out: Histograms = defaultdict(list)
    for kind, hour, start, riders, mean in found.fetchall():
        if start % WAIT_BIN or start > WAIT_SECS:
            raise ValueError(f"a {kind} bin from {start} s: not a {WAIT_BIN} s bin")
        out[str(kind), int(hour)].append(Bin(int(start), float(riders), float(mean)))
    return out, days


@dataclass(frozen=True, slots=True)
class Stats:
    riders: float
    mean: float
    # Each of `PERCENTILES`', `None` past `WAIT_SECS`.
    percentiles: list[float | None]


def merge(bins: list[Bin]) -> list[Bin]:
    """`bins` of several hours as one hour's, by start."""
    riders: dict[int, float] = defaultdict(float)
    secs: dict[int, float] = defaultdict(float)
    for b in bins:
        riders[b.start] += b.riders
        secs[b.start] += b.riders * b.mean
    return [Bin(s, riders[s], secs[s] / riders[s]) for s in sorted(riders)]


def stats(bins: list[Bin]) -> Stats:
    """`bins`' riders, mean wait, and percentiles,
    each read as riders spread evenly over its bin."""
    bins = merge(bins)
    riders = sum(b.riders for b in bins)
    mean = sum(b.riders * b.mean for b in bins) / riders
    percentiles: list[float | None] = []
    for p in PERCENTILES:
        target = p * riders
        below = 0.0
        found = None
        for b in bins:
            if below + b.riders >= target:
                if b.start < WAIT_SECS:
                    found = b.start + WAIT_BIN * (target - below) / b.riders
                break
            below += b.riders
        percentiles.append(found)
    return Stats(riders, mean, percentiles)


def _duration(secs: float | None) -> str:
    """`secs` as `m:ss`, or `h:mm:ss` from an hour."""
    if secs is None:
        h, m = divmod(WAIT_SECS // 60, 60)
        return f"over {h}:{m:02}:00"
    m, s = divmod(round(secs), 60)
    h, m = divmod(m, 60)
    return f"{h:,}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def render_markdown(found: Histograms) -> str:
    lines: list[str] = []
    for kind, title in KINDS.items():
        lines += [
            f"## {title}",
            "",
            "| Period | Riders a day | Mean | Median | P75 | P90 | P95 |",
            table_rule("lrrrrrr"),
        ]
        for period in PERIODS:
            bins = [
                b
                for (k, hour), hour_bins in found.items()
                if k == kind and hour in period.hours
                for b in hour_bins
            ]
            if not bins:
                continue
            s = stats(bins)
            lines.append(
                table_row(
                    period.name,
                    f"{s.riders:,.0f}",
                    _duration(s.mean),
                    *(_duration(p) for p in s.percentiles),
                )
            )
        lines.append("")
    return "\n".join(lines)


CSV_FIELDS = ["kind", "hour", "bin_s", "riders", "mean_s"]


@app.command()
def wait_times(
    ctx: Context,
    csv_out: Annotated[
        Path | None, Option(help="An average day's histograms, as CSV")
    ] = None,
    month: Annotated[
        str | None,
        Option(help="Route only this month's dates, YYYY-MM, not all the reports'"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """How long riders wait for trains, in all and on the first platform:
    mean and percentiles, all day, at the peaks, and overnight."""
    # Here, not at the top: `builds` imports `scale_od`,
    # which imports `analyze.common`, and so this package.
    from mta_od_data.builds import report_dates, routed

    start, end = report_dates(month)
    found, days = histograms(routed(start=start, end=end))
    report = render_markdown(found)
    print(report)
    if csv_out:
        with csv_out.open("w", newline="") as f:
            out = DictWriter(f, CSV_FIELDS, lineterminator="\n")
            out.writeheader()
            for (kind, hour), bins in sorted(found.items()):
                for b in bins:
                    out.writerow(
                        {
                            "kind": kind,
                            "hour": hour,
                            "bin_s": b.start,
                            "riders": round(b.riders, 4),
                            "mean_s": round(b.mean, 2),
                        }
                    )
        print(f"wrote {csv_out}", file=sys.stderr)
    if markdown_out:
        preamble = [
            "# Wait times",
            "",
            "How long riders wait for trains on an average weekday "
            f"({days} weekdays, as `assign-range` routes them), "
            "in all and on the first platform alone: "
            "from entering until leaving the train at the destination, "
            "less riding and walking, "
            "and from entering, less the walk to it, until the first train. "
            "Every rider's wait, not each path's mean, "
            "so the percentiles count how waits spread between departures. "
            "Hours are when riders enter.",
            "",
            "Riders are taken to enter evenly over their hour, "
            "not timing their arrival for a train. "
            "That overstates waits where trains are infrequent, "
            "overnight and on lines with long headways, "
            "since riders there time their arrival to the schedule.",
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        report = "\n".join([*preamble, ""]) + report
        markdown_out.write_text(collapsible_tables(report, opened=True))
        print(f"wrote {markdown_out}", file=sys.stderr)

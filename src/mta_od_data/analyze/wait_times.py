"""How long riders wait for trains, by `mta-od-data raptor assign-range`'s routing.

Each date has a `wait-histogram-<date>.parquet` file,
in the same folder as its paths,
which counts riders by how long they wait, in 10 s bins,
and by the hour they enter.
Riders are assumed to enter evenly over their hour,
so those on a journey who enter between two departures
have waits spread evenly over a range.
This makes the histogram exact.
The per-path mean waits in `wait_s` would hide
how waits vary among a path's riders.

There are two kinds of wait.
The total wait runs from entering until leaving the train at the destination,
minus time spent riding and walking (the paths' `wait_s`).
The first-platform wait runs from entering until the first train leaves,
minus the walk to the platform.
The total minus the first-platform wait is the time spent waiting at transfers.

Each date is weighted by its `days` in the manifest, to give an average day.
Riders are counted from the OD data as routed,
with no OD scaling or fare evasion, as `free-transfers` counts them.
"""

import sys
from collections import defaultdict
from csv import DictWriter
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.markdown import published, table_row, table_rule
from mta_od_data.analyze.path_riders import read_manifest
from mta_od_data.invocation import produced_by

app = Typer()

# These match `WAIT_BIN` and `WAIT_SECS` in `raptor/src/assign.rs`:
# the width of each bin, and the start of the open-ended bin for longer waits.
WAIT_BIN = 10
WAIT_SECS = 3 * 60 * 60

# The kinds of histogram and their names in the report.
KINDS = {
    "total": "Total Wait (First Platform and Transfers)",
    "first_platform": "Wait on the First Platform",
}


@dataclass(frozen=True, slots=True)
class Period:
    name: str
    # Service-day hours from 4 to 27, where 24 to 27 are midnight to 4 am.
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
    """An average day's riders in one bin, and their mean wait.
    The bin covers waits of `WAIT_BIN` seconds from `start`,
    or every wait from `WAIT_SECS` on if `start` is `WAIT_SECS`."""

    start: int
    riders: float
    mean: float


# The bins for each `(kind, hour)`, sorted by start.
type Histograms = dict[tuple[str, int], list[Bin]]


def histograms(manifest: Path) -> tuple[Histograms, int]:
    """An average day's histograms over `manifest`'s dates,
    each weighted by its `days`, and the total number of days."""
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
    # One per `PERCENTILES` entry, `None` if it's past `WAIT_SECS`.
    percentiles: list[float | None]


def merge(bins: list[Bin]) -> list[Bin]:
    """Combine the bins of several hours into one set, sorted by start."""
    riders: dict[int, float] = defaultdict(float)
    secs: dict[int, float] = defaultdict(float)
    for b in bins:
        riders[b.start] += b.riders
        secs[b.start] += b.riders * b.mean
    return [Bin(s, riders[s], secs[s] / riders[s]) for s in sorted(riders)]


def stats(bins: list[Bin]) -> Stats:
    """The riders, mean wait, and percentiles of `bins`.
    Percentiles assume riders are spread evenly within each bin."""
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
        Path | None, Option(help="Write an average day's histograms to this CSV file")
    ] = None,
    month: Annotated[
        str | None,
        Option(help="Route only this month (YYYY-MM), not all the reports' dates"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """How long riders wait for trains, in total and on the first platform:
    mean and percentiles, all day, at the peaks, and overnight."""
    # Imported here to avoid a cycle: `builds` imports `scale_od`,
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
            "# Wait Times",
            "",
            "How long riders wait for trains on an average weekday "
            f"({start} to {end}). Riders are assumed not to time their arrival, "
            "which overstates waits where trains are infrequent. "
            "[How to read this](#how-to-read-this).",
            "",
        ]
        how_to_read = [
            "## How to Read This",
            "",
            "- **Total wait**: time from entering until leaving the train at the "
            "destination, minus riding and walking.",
            "- **Wait on the first platform**: time from entering until the first "
            "train leaves, minus the walk to the platform.",
            "- **`Period`**: the hours when riders enter.",
            "- **`P75`**, **`P90`**, **`P95`**: the wait that 75%, 90%, or 95% of "
            "riders don't exceed.",
            "",
            f"Routed by `assign-range` over {days} weekdays. Percentiles use every "
            "rider's own wait, not each path's average, so they reflect how waits "
            "vary between departures.",
            "",
            "Riders are assumed to enter evenly over their hour. Where trains are "
            "infrequent (overnight and on lines with long headways), riders do "
            "time their arrival to the schedule.",
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        report = "\n".join([*preamble, report, *how_to_read])
        markdown_out.write_text(published(report, opened=True))
        print(f"wrote {markdown_out}", file=sys.stderr)

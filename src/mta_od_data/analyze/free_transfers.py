"""The report of `mta-od-data analyze free-transfers`:
which transfers that require leaving the system
would save riders the most time if they were free.

`free_transfers_compute.py` describes what it computes and how.
"""

import sys
from csv import DictWriter
from pathlib import Path
from typing import Annotated

from typer import Context, Option, Typer

from mta_od_data.analyze.common import load_names
from mta_od_data.analyze.free_transfers_compute import (
    Pair,
    Totals,
    Transferring,
    cached_compare,
)
from mta_od_data.analyze.markdown import published, table_row, table_rule
from mta_od_data.downloads import complexes_csv, stations_csv
from mta_od_data.invocation import produced_by

app = Typer()


def _duration(secs: float) -> str:
    """`secs` as `m:ss`, or `h:mm:ss` from an hour."""
    m, s = divmod(round(secs), 60)
    h, m = divmod(m, 60)
    return f"{h:,}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def _hours(secs: float) -> str:
    """`secs`, the total rider time over a day, as `h:mm`."""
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
            "Riders making a free transfer that requires leaving the system",
            f"({totals.with_transfers / totals.riders:.1%}) "
            f"{totals.with_transfers:,.0f}",
        ),
        table_row("Rider time saved a day (h:mm)", _hours(saved)),
        table_row("By riders making a free transfer", _hours(totals.saved_with)),
        table_row(
            "By other riders, who change paths (not attributed to a transfer)",
            _hours(totals.saved_without),
        ),
        table_row(
            "Time saved per rider making a free transfer",
            _duration(totals.saved_with / totals.with_transfers),
        ),
        "",
        f"## {min(top_n, len(pairs))} Transfers Saving the Most",
        "",
        "`Each way` counts riders in each direction: first from the complex "
        "named first under `Transfer` to the other, then the reverse.",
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
        f"## {min(top_n, len(transferring))} Complexes Where Transfers Change the Most",
        "",
        "How many riders change trains at each complex, today and with free "
        "walks. Each change from one train to the next counts once at the "
        "complex where the rider gets off and once at the complex where they "
        "get on, or only once if those are the same. Riders Transferring in "
        "`mta-od-data ridership` counts changes the same way. Unlike it, this "
        "table covers only the riders above, as routed, without fare evaders, "
        "and it uses only the MTA's station complexes, not combined ones like "
        "Times Sq's.",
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
        int, Option(help="How many transfers and complexes the report lists")
    ] = 50,
    csv_out: Annotated[Path | None, Option(help="Every transfer, as CSV")] = None,
    month: Annotated[
        str | None,
        Option(help="Route only this month (YYYY-MM), not all the reports' dates"),
    ] = None,
    markdown_out: Annotated[Path | None, Option(help="The report")] = None,
) -> None:
    """Which transfers that require leaving the system
    would save riders the most time if free, and how much."""
    # Imported here to avoid a cycle: `builds` imports `scale_od`,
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
            "# Free Transfers That Require Leaving the System",
            "",
            "This report shows which transfers that require leaving the system "
            "would save riders the most time if they were free, on an average "
            f"weekday ({compared.days} weekdays, routed by `assign-range`). "
            "It compares two routings. One is today's, where the only free "
            "transfers that require leaving the system are between Lexington "
            "Av/59 St and 63 St, and between Junius St and Livonia Av. The other "
            "makes every walk between station complexes on the streets free "
            "(out one entrance and in another), all at once.",
            "",
            "A path is one way of making a trip between an origin and a "
            "destination. The time a path saves is today's average journey time "
            "for that origin-destination (OD) row minus the path's own journey "
            "time, both from entering the system to leaving the train. That "
            "saving is split evenly between the transfers that require leaving "
            "the system that the path makes. Two transfers that serve the same "
            "riders split those riders, so either one alone would save more than "
            "its share here. Transfers between stations within a complex take "
            "the fixed times in `transfers.txt`, mostly 3:00, until the MTA "
            "publishes pathways. See `free_transfers_compute.py` for details.",
            "",
            f"Produced by `{produced_by(ctx)}`.",
            "",
        ]
        report = "\n".join([*preamble, ""]) + report
        markdown_out.write_text(published(report, opened=True))
        print(f"wrote {markdown_out}", file=sys.stderr)

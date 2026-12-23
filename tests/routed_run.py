"""A routing run's directory, faked, as `routing.route_range` writes it."""

from collections.abc import Sequence
from datetime import date
from pathlib import Path

from mta_od_data.routing import MANIFEST_FIELDS, write_rows

# What `raptor` writes for each date, but its paths' texts.
KINDS = ["paths", "path-riders", "trips", "platform-waits", "wait-histogram"]


def write_run(
    run: Path, dates: Sequence[tuple[date, int]], content: str = "routed"
) -> None:
    """Each of `dates`' files in `run`, and the days it stands for in the manifest.
    They share the first's texts, as dates whose trains are the same do."""
    texts = run / f"path-texts-{dates[0][0]}.parquet"
    texts.write_text(f"{content} texts")
    rows: list[dict[str, str]] = []
    for day, days in dates:
        for kind in KINDS:
            (run / f"{kind}-{day}.parquet").write_text(f"{content} {kind} {day}")
        rows.append(
            dict.fromkeys(MANIFEST_FIELDS, "")
            | {
                "date": str(day),
                "days": str(days),
                "paths": str(run / f"paths-{day}.parquet"),
                "path_texts": str(texts),
                "trips": str(run / f"trips-{day}.parquet"),
            }
        )
    write_rows(run, rows)

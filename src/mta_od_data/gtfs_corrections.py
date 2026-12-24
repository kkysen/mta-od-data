"""A GTFS feed version without the MTA's known mistakes (`gtfs_corrections.json5`).

A corrected copy, rather than a rule in `raptor`,
so only the dates on a version with a mistake are routed again for it.
"""

from csv import DictReader, DictWriter
from io import StringIO, TextIOWrapper
from itertools import pairwise
from pathlib import Path
from typing import TypedDict
from zipfile import ZIP_DEFLATED, ZipFile

import json5

CORRECTIONS = Path(__file__).with_suffix(".json5")
STOP_TIMES = "stop_times.txt"

type StopTime = tuple[str, str]
"""A trip and a stop's `stop_sequence` in it."""


class Passed(TypedDict):
    """A stop `route`'s trains from `after` to `before` don't make."""

    route: str
    after: str
    stop: str
    before: str


def mistakes(feed: Path, corrections: Path = CORRECTIONS) -> frozenset[StopTime]:
    """The stops in `feed` that its trains only pass."""
    passed: list[Passed] = json5.loads(
        corrections.read_text(), allow_duplicate_keys=False
    )["passed"]
    wrong = {(p["route"], p["after"], p["stop"], p["before"]) for p in passed}
    routes = {route for route, *_ in wrong}
    trips: dict[str, list[tuple[int, str, str]]] = {}
    with ZipFile(feed) as z:
        with z.open("trips.txt") as f:
            route_of = {
                r["trip_id"]: r["route_id"]
                for r in DictReader(TextIOWrapper(f, encoding="utf-8-sig"))
                if r.get("route_id") in routes
            }
        with z.open(STOP_TIMES) as f:
            for r in DictReader(TextIOWrapper(f, encoding="utf-8-sig")):
                if r["trip_id"] in route_of:
                    sequence = r["stop_sequence"]
                    trips.setdefault(r["trip_id"], []).append(
                        (int(sequence), sequence, r["stop_id"])
                    )
    found: set[StopTime] = set()
    for trip, stops in trips.items():
        stops.sort()
        for ((_, _, a), (_, sequence, b)), (_, (_, _, c)) in pairwise(pairwise(stops)):
            if (route_of[trip], a, b, c) in wrong:
                found.add((trip, sequence))
    return frozenset(found)


def write_corrected(feed: Path, out: Path, wrong: frozenset[StopTime]) -> None:
    """`feed` as `out`, without the stops in `wrong`."""
    with ZipFile(feed) as old, ZipFile(out, "w", ZIP_DEFLATED) as new:
        for name in old.namelist():
            if name != STOP_TIMES:
                new.writestr(name, old.read(name))
                continue
            with old.open(name) as f:
                rows = DictReader(TextIOWrapper(f, encoding="utf-8-sig"))
                text = StringIO()
                kept = DictWriter(text, rows.fieldnames or (), lineterminator="\n")
                kept.writeheader()
                kept.writerows(
                    r for r in rows if (r["trip_id"], r["stop_sequence"]) not in wrong
                )
            new.writestr(name, text.getvalue())

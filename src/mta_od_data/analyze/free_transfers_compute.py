"""What `mta-od-data analyze free-transfers` computes,
and its result cached on disk (`mta_od_data.artifacts`),
apart from `free_transfers.py`, which lays it out,
so a report whose wording changes isn't recomputed.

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
pair each ride with the journey's next one, past any walk,
as `mta-od-data ridership` does,
and count each change once at each complex it gets off or on at (once if both).
"""

import sys
from collections.abc import Iterator
from csv import DictReader
from dataclasses import dataclass
from pathlib import Path

from mta_od_data._raptor import compare_dates
from mta_od_data.analyze.path_riders import DatePaths, date_paths, read_manifest
from mta_od_data.artifacts import CACHE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.extension import extensions


def street_transfers(d: DatePaths) -> Path:
    """The transfers `--street-walks` added on `d`'s date, beside its paths."""
    return d.paths.with_name(f"street-transfers-{d.day}.csv")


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


def _added(transfers: Path) -> dict[tuple[str, str], int]:
    """The seconds each of `street_transfers`' takes, by the stations it joins,
    the shortest if there's more than one, between their platforms."""
    walks: dict[tuple[str, str], int] = {}
    with transfers.open(newline="") as f:
        for r in DictReader(f):
            key = (r["from_stop_id"], r["to_stop_id"])
            walks[key] = min(int(r["walk"]), walks.get(key, sys.maxsize))
    return walks


def compare(today: Path, free: Path, stations: Path) -> Compared:
    """Each pair of complexes' transfers out of the system,
    the totals, and each complex's riders changing trains, today and with them,
    averaged over the dates both manifests route, by their days,
    and how many days that is."""
    complex_of = _complex_of(stations)

    def joined(a: str, b: str) -> tuple[str, str]:
        ca, cb = complex_of[a], complex_of[b]
        return (ca, cb) if ca < cb else (cb, ca)

    today_rows = {row["date"]: row for row in read_manifest(today)}
    free_rows = [row for row in read_manifest(free) if row["date"] in today_rows]
    if not free_rows:
        raise SystemExit(f"error: {today} and {free} route no date in common")
    days = sum(int(row["days"]) for row in free_rows)
    pairs: dict[tuple[str, str], Pair] = {}
    totals = Totals()
    transferring: dict[str, Transferring] = {}

    def changing(changes: list[tuple[str, str, float]]) -> Iterator[tuple[str, float]]:
        """Each change once at each complex it gets off or on at (once if both)."""
        for off, on, riders in changes:
            for c in sorted({complex_of[off], complex_of[on]}):
                yield c, riders

    dates = [
        (date_paths(today, today_rows[row["date"]]), date_paths(free, row))
        for row in free_rows
    ]
    added = [_added(street_transfers(d)) for _, d in dates]
    compared = compare_dates(
        [
            ((base.paths, base.texts), (d.paths, d.texts), set(walks))
            for (base, d), walks in zip(dates, added, strict=True)
        ]
    )
    for row, date, walks in zip(free_rows, compared, added, strict=True):
        weight = int(row["days"]) / days
        for c, riders in changing(date.changes_today):
            transferring.setdefault(c, Transferring(c)).today += weight * riders
        for c, riders in changing(date.changes_free):
            transferring.setdefault(c, Transferring(c)).free += weight * riders
        totals.riders += weight * date.riders
        totals.with_transfers += weight * date.riders_with
        totals.saved_with += weight * date.saved_with
        totals.saved_without += weight * (date.saved - date.saved_with)
        for a, b, riders, saved in date.transfers:
            key = joined(a, b)
            pair = pairs.setdefault(key, Pair(key, [0.0, 0.0]))
            pair.riders[0 if key[0] == complex_of[a] else 1] += weight * riders
            pair.saved += weight * saved
        for (a, b), walk in walks.items():
            if (pair := pairs.get(joined(a, b))) is not None:
                pair.walk = walk if pair.walk is None else min(pair.walk, walk)
    return Compared(pairs, totals, transferring, days)


def cached_compare(today: Path, free: Path, stations: Path) -> Compared:
    """`compare`'s result, from the cache if it's there for the same inputs:
    this module's source and what it imports, `raptor` included, which compares them,
    `stations` by content,
    and every file of both routing runs by size and modification time.
    Not `builds`, which only makes those files:
    a change to it that matters rewrites them, and so changes the key."""
    entry = artifact_key(
        [*modules(__name__, extensions()), stations],
        [*files(today.parent), *files(free.parent)],
        (),
    )
    return cached_value(
        CACHE / "free-transfers" / f"{entry}.pickle",
        lambda: compare(today, free, stations),
    )

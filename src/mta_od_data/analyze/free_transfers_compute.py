"""What `mta-od-data analyze free-transfers` computes,
with the result cached on disk (`mta_od_data.artifacts`).
It's separate from `free_transfers.py`, which lays out the report,
so changing the report's wording doesn't recompute the result.

Compares two runs of `mta-od-data raptor assign-range` over the same dates:
one of today's service, where the only transfers that require leaving the system
are the free ones in `transfers.txt`
(Lexington Av/59 St and 63 St, and Junius St and Livonia Av),
and one with `--street-walks`, where riders can change trains
between any two complexes by walking on the streets,
out one entrance and in another, without paying a fare.

Each OD row's time saved is its mean journey time today
minus the journey time of each of its paths with free transfers,
weighted by the riders on each path.
Journeys run from entering at the origin to leaving the train at the destination.
A path's saving is split evenly between
the transfers that require leaving the system that it makes,
grouped by the two complexes each transfer joins, in either direction.
Paths with no such transfers can also gain or lose a little time,
because riders split between journeys by their cost (`raptor/assign.json5`),
and some can end up on a slower journey when quicker ones are added.
Their time is counted but not attributed to any transfer.

Every transfer is free at once,
so two transfers that serve the same riders split them,
and either one alone would save more than its share here.

To count the riders changing trains at each complex,
today and with free transfers,
each ride is paired with the journey's next ride, skipping any walk,
as `mta-od-data ridership` does.
Each change counts once at the complex where the rider gets off
and once where they get on, or only once if those are the same.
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
    """The file of transfers `--street-walks` added on `d`'s date,
    in the same folder as its paths."""
    return d.paths.with_name(f"street-transfers-{d.day}.csv")


@dataclass(slots=True)
class Pair:
    """Transfers between two complexes, in either direction, on an average day."""

    complexes: tuple[str, str]
    # Riders in each direction: from the first of `complexes`, then from the second.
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
    """Riders changing trains at a complex on an average day.
    Each change counts once at each complex where the rider gets off or on
    (once if they're the same), as in `mta-od-data ridership`."""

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

    # Keyed by the two complex IDs, sorted.
    pairs: dict[tuple[str, str], Pair]
    totals: Totals
    # Keyed by complex ID.
    transferring: dict[str, Transferring]
    # The weekdays averaged over.
    days: int


def _complex_of(stations: Path) -> dict[str, str]:
    with stations.open(newline="") as f:
        return {r["gtfs_stop_id"]: r["complex_id"] for r in DictReader(f)}


def _added(transfers: Path) -> dict[tuple[str, str], int]:
    """The walk time in seconds of each transfer in a `street_transfers` file,
    keyed by the two stations it joins.
    If there's more than one walk between their platforms, the shortest wins."""
    walks: dict[tuple[str, str], int] = {}
    with transfers.open(newline="") as f:
        for r in DictReader(f):
            key = (r["from_stop_id"], r["to_stop_id"])
            walks[key] = min(int(r["walk"]), walks.get(key, sys.maxsize))
    return walks


def compare(today: Path, free: Path, stations: Path) -> Compared:
    """The transfers that require leaving the system between each pair of complexes,
    the totals, and the riders changing trains at each complex,
    today and with those transfers free.
    These are averaged over the dates that both manifests route,
    each weighted by its `days`, and the result includes the number of days."""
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
        """Each change, once at each complex where the rider gets off or on
        (once if they're the same)."""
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
    """`compare`'s result, from the cache if the inputs haven't changed.
    The cache key covers this module's source and what it imports
    (including `raptor`, which does the comparison),
    the contents of `stations`,
    and the size and modification time of every file from both routing runs.
    It leaves out `builds`, which only creates those files:
    a change to `builds` that matters rewrites them, which changes the key."""
    entry = artifact_key(
        [*modules(__name__, extensions()), stations],
        [*files(today.parent), *files(free.parent)],
        (),
    )
    return cached_value(
        CACHE / "free-transfers" / f"{entry}.pickle",
        lambda: compare(today, free, stations),
    )

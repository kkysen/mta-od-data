"""How much each date's trains are used:
unlinked trips, passenger-miles, and train-miles.

An unlinked trip is one ride on one train,
so a journey with a transfer has two.
Passenger-miles are how far all the riders ride,
and train-miles how far all the trains run,
measured along the track in the date's GTFS feed (`service.py`).
The Staten Island Railway is left out,
since the National Transit Database counts it as a separate system.
"""

from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import filled, load_fare_evasion, read_manifest
from mta_od_data.artifacts import CACHE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.extension import extensions
from mta_od_data.ridership.peak_loads_compute import load_hops
from mta_od_data.ridership.service import load_feed, segment_lengths
from mta_od_data.ridership.trips import load_trip_stops

M_PER_MILE = 1609.344


@dataclass(frozen=True, slots=True)
class Use:
    """One routed date's totals over the `days` it stands for."""

    day: date
    days: int
    trips: float
    passenger_miles: float
    train_miles: float


def date_uses(manifest: Path, feeds: Path) -> list[Use]:
    """The use of each date in `manifest`, which was routed on the versions in `feeds`,
    including fare evaders."""
    rows = read_manifest(manifest)
    last = max(date.fromisoformat(row["date"]) for row in rows)
    # Trains running past midnight on the last date count on the next date.
    evasion = filled(load_fare_evasion(None), last + timedelta(days=1))

    def compute() -> list[Use]:
        load_trip_stops(manifest, evasion)
        load_hops()
        db = connection()
        trips: dict[int, float] = dict(
            db.execute(
                "SELECT d, sum(boardings * w) FROM trip_stops "
                "WHERE route_id != 'SI' GROUP BY d"
            ).fetchall()
        )
        hops: defaultdict[int, list[tuple[str, str, float, float]]] = defaultdict(list)
        for d, a, b, riders, trains in db.execute(
            "SELECT d, a, b, sum(riders), sum(trains) FROM hops "
            "GROUP BY ALL ORDER BY ALL"
        ).fetchall():
            hops[d].append((a, b, riders, trains))
        uses = []
        for d, row in enumerate(rows):
            day = date.fromisoformat(row["date"])
            feed = load_feed(feeds / Path(row["feed"]).name)
            # Trains after midnight run the next day's timetable,
            # which can go over other track, as when a closure starts.
            lengths = segment_lengths(
                feed.patterns_on(day + timedelta(days=1))
            ) | segment_lengths(feed.patterns_on(day))
            passenger_m = train_m = 0.0
            for a, b, riders, trains in hops[d]:
                length = lengths[frozenset((a, b))]
                passenger_m += riders * length
                train_m += trains * length
            uses.append(
                Use(
                    day,
                    int(row["days"]),
                    trips[d],
                    passenger_m / M_PER_MILE,
                    train_m / M_PER_MILE,
                )
            )
        return uses

    entry = artifact_key(
        [*modules(__name__, extensions()), *sorted(feeds.glob("*.zip"))],
        files(manifest.parent),
        (evasion.year, sorted(evasion.rates.items())),
    )
    return cached_value(CACHE / "usage" / f"{entry}.pickle", compute)

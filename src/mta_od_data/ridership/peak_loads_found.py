"""Everything that `mta-od-data peak-loads` computes for its report,
with the result cached on disk (`mta_od_data.artifacts`).
It's separate from `peak_loads.py`, which lays out the report,
so changing the report's wording or charts doesn't recompute the result.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, timedelta
from pathlib import Path

from mta_od_data.analyze.path_riders import filled, load_fare_evasion, read_manifest
from mta_od_data.artifacts import CACHE, cached_value, files, modules
from mta_od_data.artifacts import key as artifact_key
from mta_od_data.extension import extensions
from mta_od_data.ridership.average_loads import Average, averages, hop_rows
from mta_od_data.ridership.day_types import Dates, DayType
from mta_od_data.ridership.peak_loads_compute import (
    CONFIG,
    Config,
    Measure,
    PeakLoads,
    Tracks,
    load_config,
    load_hops,
    loads,
    train_rows,
)
from mta_od_data.ridership.trips import load_trip_stops


@dataclass(frozen=True, slots=True)
class Found:
    """A report page's data: for one kind of day,
    or the highest over several kinds."""

    peaks: Mapping[Measure, PeakLoads]
    routes: list[Average]
    lines: list[Average]


def found_on(day: DayType, over: Dates, tracks: Tracks, config: Config) -> Found:
    # Every weekend hour is compared with the off-peak guideline.
    config = replace(config, peak_periods=[]) if day.weekend else config
    return Found(
        loads(train_rows(over), tracks, config, over.days),
        *averages(hop_rows(over), tracks, config),
    )


def cached_found(
    manifest: Path,
    days: Sequence[DayType],
    lines: Path,
    end: date,
    fare_evasion: bool,
) -> dict[DayType, Found]:
    """What's found on each of `days`, from the cache if the inputs haven't changed.
    `end` is the last date routed, which chooses the cars each route runs.
    The key covers this module's source and what it imports,
    the contents of `lines` and `peak_loads.json5`, the fare evasion rates,
    and the size and modification time of every file from the routing run."""
    # Trains running past midnight on the last date count on the next date.
    evasion = (
        filled(load_fare_evasion(None), end + timedelta(days=1))
        if fare_evasion
        else None
    )
    rates = None if evasion is None else (evasion.year, sorted(evasion.rates.items()))

    def compute() -> dict[DayType, Found]:
        load_trip_stops(manifest, evasion)
        load_hops()
        config = load_config(on=end)
        tracks = Tracks(lines, config)
        dates = read_manifest(manifest)
        return {day: found_on(day, day.of(dates), tracks, config) for day in days}

    entry = artifact_key(
        [*modules(__name__, extensions()), CONFIG, lines],
        files(manifest.parent),
        (tuple(days), end, rates),
    )
    return cached_value(CACHE / "peak-loads" / f"{entry}.pickle", compute)

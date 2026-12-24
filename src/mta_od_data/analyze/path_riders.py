"""The riders on each path of one date from `mta-od-data raptor assign-range`,
counted as routed, as if the OD data had been scaled, or with fare evaders.

Riders choose among journeys using only the timetable and cost weights,
not how many other people are riding (there's no crowding).
So routing scaled OD data would split each OD row's riders the same way.
`mta-od-data scale-od` scales each OD row
by its origin's and destination's factors in its (month, weekday) slice,
so each path's riders can be scaled by the same factors,
without routing the scaled data at all.
Fare evaders work similarly.
The OD data, which is counted from swipes and taps, leaves them out,
so dividing each path's riders by 1 minus the evasion rate counts them too.
"""

from collections.abc import Sequence
from csv import DictReader
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from statistics import fmean
from typing import Annotated

from typer import Option

from mta_od_data import DATA
from mta_od_data._raptor import PathRiders
from mta_od_data.analyze.common import connection
from mta_od_data.prepare import fetch_csv


@dataclass(frozen=True, slots=True)
class DatePaths:
    """The date of one manifest row and its path files."""

    day: date
    # Broken down by hour, if routed that way (`hourly` in `routing.route_range`).
    paths: Path
    # Totals over the whole day, for adding up riders.
    riders: Path
    texts: Path


def date_paths(manifest: Path, row: dict[str, str]) -> DatePaths:
    """A manifest row's date and files.
    The files are looked up in the manifest's folder,
    whatever folder the manifest was written from
    (older manifests have paths relative to `raptor/`)."""
    return DatePaths(
        day=date.fromisoformat(row["date"]),
        paths=manifest.parent / f"paths-{row['date']}.parquet",
        riders=manifest.parent / f"path-riders-{row['date']}.parquet",
        texts=manifest.parent / Path(row["path_texts"]).name,
    )


type Slice = tuple[int, str]
"""An OD slice: (month, day of week)."""


def slice_of(d: date) -> Slice:
    return (d.month, f"{d:%A}")


type ScaleFactors = tuple[dict[int, float], dict[int, float]]
"""A slice's origin and destination factors, keyed by complex.
A complex without a factor had no trips from it (or to it) in that slice."""

type DayFactors = tuple[float, ScaleFactors | None]
"""The multipliers for a day's riders: one for fare evaders, one for scaling."""

type Factors = tuple[DayFactors, DayFactors]
"""The multipliers for a service day, before and after midnight."""


@dataclass(frozen=True, slots=True)
class OdScale:
    """The factors from `mta-od-data scale-od`:
    the year scaled to, and the factors for each slice (weekdays only)."""

    year: int
    slices: dict[Slice, ScaleFactors]


OdFactors = Annotated[
    Path | None,
    Option(
        help=(
            "Count riders as if the OD data had been scaled by these factors "
            "before routing. Make the factors "
            "with `mta-od-data scale-od`, "
            "e.g. data/mta_od_scaled_to_2019.factors.parquet"
        )
    ),
]


FareEvasionOption = Annotated[
    bool,
    Option(
        "--fare-evasion",
        help=(
            "Count fare evaders too, by dividing riders by 1 minus the evasion "
            "rate (from data.ny.gov) for each date's quarter. With scaled OD data, "
            "use the same quarter in the year scaled to."
        ),
    ),
]

# "MTA NYCT Subway Fare Evasion: Beginning 2018" has quarterly subway evasion rates,
# estimated from traffic checkers' surveys, as on https://metrics.mta.info.
FARE_EVASION_URL = (
    "https://data.ny.gov/resource/6kj3-ijvb.csv?$limit=1000&$order=time_period"
)
DEFAULT_FARE_EVASION = DATA / "fare_evasion.csv"


@dataclass(frozen=True, slots=True)
class FareEvasion:
    """The evasion rate for each (year, quarter).
    `year`, if set, is the year to take rates from, instead of each date's own."""

    rates: dict[tuple[int, int], float]
    year: int | None

    def rate(self, d: date) -> float:
        key = (self.year or d.year, (d.month - 1) // 3 + 1)
        if key not in self.rates:
            raise ValueError(f"no fare evasion rate for {key[0]} Q{key[1]}")
        return self.rates[key]


def fetch_fare_evasion(path: Path = DEFAULT_FARE_EVASION) -> Path:
    """The CSV of quarterly evasion rates, downloaded to `path` if it's missing."""
    if not path.exists():
        fetch_csv(FARE_EVASION_URL, path, force=False)
    return path


def load_fare_evasion(
    year: int | None, path: Path = DEFAULT_FARE_EVASION
) -> FareEvasion:
    fetch_fare_evasion(path)
    rates: dict[tuple[int, int], float] = {}
    with path.open() as f:
        for row in DictReader(f):
            # "2025-Q3"; a quarter not surveyed (2020-Q2) has no rate.
            y, q = row["time_period"].split("-Q")
            if row["fare_evasion"]:
                rates[int(y), int(q)] = float(row["fare_evasion"])
    return FareEvasion(rates=rates, year=year)


def filled(evasion: FareEvasion, through: date) -> FareEvasion:
    """`evasion`, with its latest rate copied into each later quarter
    through `through`'s, since rates are published after the OD data."""
    rates = dict(evasion.rates)
    year, quarter = latest = max(rates)
    end = (through.year, (through.month - 1) // 3 + 1)
    while (year, quarter) < end:
        year, quarter = (year, quarter + 1) if quarter < 4 else (year + 1, 1)
        rates[year, quarter] = rates[latest]
    return FareEvasion(rates=rates, year=evasion.year)


def average_evasion(evasion: FareEvasion, first: str, last: str) -> float:
    """The mean rate over the months from `first` to `last` (`YYYY-MM`).
    Each month uses its quarter's rate, or the latest published one."""
    start, end = (date.fromisoformat(f"{month}-01") for month in (first, last))
    rates = filled(evasion, end)
    months = range(start.year * 12 + start.month - 1, end.year * 12 + end.month)
    return fmean(rates.rate(date(m // 12, m % 12 + 1, 1)) for m in months)


@dataclass(frozen=True, slots=True)
class Counting:
    """How to count paths' riders: with or without OD scaling and fare evaders."""

    scale: OdScale | None = None
    evasion: FareEvasion | None = None


AS_ROUTED = Counting()


def counting(od_factors: Path | None, fare_evasion: bool) -> Counting:
    """The `Counting` chosen by a command's options."""
    scale = None if od_factors is None else load_factors(od_factors)
    return Counting(
        scale=scale,
        evasion=(
            load_fare_evasion(None if scale is None else scale.year)
            if fare_evasion
            else None
        ),
    )


def read_manifest(manifest: Path) -> list[dict[str, str]]:
    with manifest.open() as f:
        return list(DictReader(f))


def load_factors(path: Path) -> OdScale:
    """Load the factors written by `mta-od-data scale-od`."""
    rows = (
        connection()
        .execute(
            """
            SELECT "Scaled To Year", "Month", "Day of Week", "Station Complex ID",
                "Origin Factor", "Destination Factor"
            FROM read_parquet($path)
            """,
            {"path": str(path)},
        )
        .fetchall()
    )
    years = {year for year, *_ in rows}
    if len(years) != 1:
        raise ValueError(f"{path}: not scaled to one year: {sorted(years)}")
    slices: dict[Slice, ScaleFactors] = {}
    for _, month, dow, c, origin, destination in rows:
        origins, destinations = slices.setdefault((month, dow), ({}, {}))
        if origin is not None:
            origins[c] = origin
        if destination is not None:
            destinations[c] = destination
    return OdScale(year=years.pop(), slices=slices)


def factors(day: date, c: Counting) -> Factors:
    """The multipliers for `day`'s path riders, before and after midnight.
    A service day's hours 24 to 27 are hours 0 to 3 of the next date,
    so they use that date's OD slice and fare evasion rate."""
    next_day = day + timedelta(days=1)
    here, after = slice_of(day), slice_of(next_day)
    if c.scale is not None:
        if here not in c.scale.slices:
            raise ValueError(f"{day}: no OD factors for {here}")
        # Only weekdays are scaled, so Friday's late night
        # (Saturday's early hours) is scaled like Friday.
        after = after if after in c.scale.slices else here

    def on(d: date, s: Slice) -> DayFactors:
        # Paid riders are (1 - evasion rate) of all riders, so divide by that.
        evasion = 1.0 if c.evasion is None else 1 / (1 - c.evasion.rate(d))
        return evasion, None if c.scale is None else c.scale.slices[s]

    return on(day, here), on(next_day, after)


def load_path_riders(
    manifest: Path,
    ways: Sequence[Counting],
    rows: Sequence[dict[str, str]] | None = None,
) -> PathRiders:
    """Each path's average riders over `manifest`'s dates,
    each weighted by its `days`.
    If `rows` (a subset of the manifest's rows) is given, only those are used.
    The result has one column for each of `ways` of counting.

    Every ridership measure is a sum of path riders,
    so reading the dates' paths once is enough for any number of measures."""
    dates: list[tuple[Path, Path, int, list[Factors]]] = []
    for row in read_manifest(manifest) if rows is None else rows:
        d = date_paths(manifest, row)
        by_way = [factors(d.day, c) for c in ways]
        dates.append((d.riders, d.texts, int(row["days"]), by_way))
    return PathRiders.load(dates)

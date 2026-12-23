"""Each path's riders in one date of `mta-od-data raptor assign-range`'s paths,
as routed, as if the OD data had been scaled, or with fare evaders.

Riders choose among journeys by the timetable and cost weights alone,
not by how many others ride (there's no crowding),
so routing scaled OD data would split each OD row's riders the same way.
`mta-od-data scale-od` scales each OD row by its origin's and destination's factors
in its (month, weekday) slice, so each path's riders scale by them too,
and a scaled run needn't be routed at all.
Likewise fare evaders, missing from the OD data (counted from swipes and taps):
each path's riders over 1 less the evasion rate counts them too.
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
    """One manifest row's date and the files of its paths."""

    day: date
    # By hour, if routed with them (`routing.route_range`'s `hourly`).
    paths: Path
    # Over the day, for sums of them.
    riders: Path
    texts: Path


def date_paths(manifest: Path, row: dict[str, str]) -> DatePaths:
    """A manifest row's date and files,
    found beside the manifest, wherever it was written from
    (older manifests' paths are relative to `raptor/`)."""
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
"""A slice's origin and destination factors, by complex:
a complex with none in it had no trips from or to it there."""

type DayFactors = tuple[float, ScaleFactors | None]
"""What a day's riders are multiplied by: for fare evaders, and to scale them."""

type Factors = tuple[DayFactors, DayFactors]
"""A service day's, before midnight and after."""


@dataclass(frozen=True, slots=True)
class OdScale:
    """`mta-od-data scale-od`'s factors:
    the year scaled to, and each slice's scaled (weekdays only)."""

    year: int
    slices: dict[Slice, ScaleFactors]


OdFactors = Annotated[
    Path | None,
    Option(
        help=(
            "Count riders as if routed with OD data scaled by these factors, "
            "from `mta-od-data scale-od`, "
            "e.g. data/mta_od_scaled_to_2019.factors.parquet"
        )
    ),
]


FareEvasionOption = Annotated[
    bool,
    Option(
        "--fare-evasion",
        help=(
            "Count fare evaders too: riders over 1 less the evasion rate "
            "in each date's quarter, from data.ny.gov, "
            "or with scaled OD data, the same quarter's in the year scaled to"
        ),
    ),
]

# "MTA NYCT Subway Fare Evasion: Beginning 2018": quarterly subway evasion rates,
# estimated from traffic checkers' surveys, as on https://metrics.mta.info.
FARE_EVASION_URL = (
    "https://data.ny.gov/resource/6kj3-ijvb.csv?$limit=1000&$order=time_period"
)
DEFAULT_FARE_EVASION = DATA / "fare_evasion.csv"


@dataclass(frozen=True, slots=True)
class FareEvasion:
    """Each (year, quarter)'s evasion rate, and the year to take them from,
    if not each date's own."""

    rates: dict[tuple[int, int], float]
    year: int | None

    def rate(self, d: date) -> float:
        key = (self.year or d.year, (d.month - 1) // 3 + 1)
        if key not in self.rates:
            raise ValueError(f"no fare evasion rate for {key[0]} Q{key[1]}")
        return self.rates[key]


def fetch_fare_evasion(path: Path = DEFAULT_FARE_EVASION) -> Path:
    """The quarterly evasion rates' CSV, downloaded to `path` when missing."""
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
    """`evasion` with its latest rate in each quarter after it up to `through`'s,
    as the rates come out after the OD data does."""
    rates = dict(evasion.rates)
    year, quarter = latest = max(rates)
    end = (through.year, (through.month - 1) // 3 + 1)
    while (year, quarter) < end:
        year, quarter = (year, quarter + 1) if quarter < 4 else (year + 1, 1)
        rates[year, quarter] = rates[latest]
    return FareEvasion(rates=rates, year=evasion.year)


def average_evasion(evasion: FareEvasion, first: str, last: str) -> float:
    """The mean rate over the months from `first` to `last`, `YYYY-MM`,
    each at its quarter's, or the latest published."""
    start, end = (date.fromisoformat(f"{month}-01") for month in (first, last))
    rates = filled(evasion, end)
    months = range(start.year * 12 + start.month - 1, end.year * 12 + end.month)
    return fmean(rates.rate(date(m // 12, m % 12 + 1, 1)) for m in months)


@dataclass(frozen=True, slots=True)
class Counting:
    """How paths' riders are counted: OD data scaled or not, evaders or not."""

    scale: OdScale | None = None
    evasion: FareEvasion | None = None


AS_ROUTED = Counting()


def counting(od_factors: Path | None, fare_evasion: bool) -> Counting:
    """The commands' options' `Counting`."""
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
    """`mta-od-data scale-od`'s factors."""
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
    """What `day`'s paths' riders are multiplied by, before and after midnight:
    a service day's hours 24 to 27 are the next date's 0 to 3, in its own OD slice,
    and with its own fare evasion."""
    next_day = day + timedelta(days=1)
    here, after = slice_of(day), slice_of(next_day)
    if c.scale is not None:
        if here not in c.scale.slices:
            raise ValueError(f"{day}: no OD factors for {here}")
        # Scaling is weekdays only, so a Friday's late night,
        # Saturday's early hours, scales as Friday does.
        after = after if after in c.scale.slices else here

    def on(d: date, s: Slice) -> DayFactors:
        # Riders and evaders, over the paid riders that are 1 less the evasion rate.
        evasion = 1.0 if c.evasion is None else 1 / (1 - c.evasion.rate(d))
        return evasion, None if c.scale is None else c.scale.slices[s]

    return on(day, here), on(next_day, after)


def load_path_riders(
    manifest: Path,
    ways: Sequence[Counting],
    rows: Sequence[dict[str, str]] | None = None,
) -> PathRiders:
    """Each path's average riders over `manifest`'s dates, each weighted by its `days`,
    or over only those of `rows`, some of its rows,
    counted in each of `ways`, a column each.

    Every ridership measure is a sum of paths' riders,
    so one read of the dates' paths gives any number of measures."""
    dates: list[tuple[Path, Path, int, list[Factors]]] = []
    for row in read_manifest(manifest) if rows is None else rows:
        d = date_paths(manifest, row)
        by_way = [factors(d.day, c) for c in ways]
        dates.append((d.riders, d.texts, int(row["days"]), by_way))
    return PathRiders.load(dates)

"""RAPTOR journey assignment, from the `raptor` crate (`raptor/src/lib.rs`)."""

from collections.abc import Mapping, Sequence
from datetime import date
from os import PathLike
from pathlib import Path
from typing import final

type StrPath = str | PathLike[str]

# As `mta_od_data.analyze.path_riders`' own.
type ScaleFactors = tuple[Mapping[int, float], Mapping[int, float]]
type DayFactors = tuple[float, ScaleFactors | None]
type Factors = tuple[DayFactors, DayFactors]

DEFAULT_MAX_RIDES: int

@final
class Version:
    """A feed version zip, with its `calendar.txt` span."""

    @staticmethod
    def open(path: StrPath) -> Version: ...
    @property
    def path(self) -> Path: ...
    @property
    def start(self) -> date: ...
    @property
    def end(self) -> date: ...

@final
class AssignSummary:
    riders_in: float
    riders_assigned: float
    unassigned_no_stops: float
    unassigned_unreachable: float
    unassigned_no_departure: float
    paths: int
    path_texts: Path
    report: str

def load_versions(dir: StrPath) -> list[Version]: ...
def pick_weekdays(
    versions: list[Version], start: date, end: date, weekends: bool = False
) -> list[tuple[date, Version, int]]: ...
def assign_date(
    version: Version,
    date: date,
    od: StrPath,
    stations: StrPath,
    platforms: StrPath,
    config: StrPath,
    out: StrPath,
    zstd_level: int,
    streets: tuple[StrPath, StrPath] | None = None,
) -> AssignSummary: ...
def assign_dates(
    jobs: list[tuple[Version, date, StrPath]],
    od: StrPath,
    stations: StrPath,
    platforms: StrPath,
    config: StrPath,
    zstd_level: int,
    streets: tuple[StrPath, StrPath] | None = None,
    hourly: bool = True,
) -> list[AssignSummary]: ...

@final
class PathRiders:
    """The average riders on each path of a routing run's dates,
    counted in one way or more: a column each."""

    @staticmethod
    def load(
        dates: Sequence[tuple[StrPath, StrPath, int, Sequence[Factors]]],
    ) -> PathRiders:
        """Each date's path riders Parquet, its texts', the days it stands for,
        and what each column's riders are multiplied by."""
        ...

    @property
    def days(self) -> int: ...
    @property
    def columns(self) -> int: ...
    def write_rides(self, legs: StrPath, boards: StrPath, alights: StrPath) -> None: ...
    def by_label(
        self, labels: Sequence[tuple[int, int]]
    ) -> list[tuple[int, list[float]]]: ...

@final
class DateCompared:
    """A date routed as today and with `--street-walks`, compared."""

    riders: float
    saved: float
    riders_with: float
    saved_with: float
    transfers: list[tuple[str, str, float, float]]
    changes_today: list[tuple[str, str, float]]
    changes_free: list[tuple[str, str, float]]

def compare_dates(
    dates: Sequence[
        tuple[tuple[StrPath, StrPath], tuple[StrPath, StrPath], set[tuple[str, str]]]
    ],
) -> list[DateCompared]: ...
def feed_report(feed: StrPath) -> str: ...
def timetable_report(feed: StrPath, date: date) -> str: ...
def route_report(
    feed: StrPath,
    date: date,
    origins: list[str],
    destinations: list[str],
    depart: str,
    max_rides: int = ...,
) -> str: ...
def profile_report(
    feed: StrPath,
    date: date,
    origins: list[str],
    destinations: list[str],
    after: str,
    before: str,
    max_rides: int = ...,
) -> str: ...
def od_report(feed: StrPath, date: date, od: StrPath, stations: StrPath) -> str: ...

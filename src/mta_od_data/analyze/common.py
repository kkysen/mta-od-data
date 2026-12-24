import os
import pickle
from collections import defaultdict
from collections.abc import Collection, Hashable, Iterator, Sequence
from csv import DictReader
from dataclasses import dataclass, field, fields
from enum import StrEnum
from functools import cache
from hashlib import sha256
from io import StringIO
from math import asin, cos, radians, sin, sqrt
from operator import attrgetter
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar, Protocol, override

import duckdb
import json5

from mta_od_data import ROOT

if TYPE_CHECKING:
    from _typeshed import DataclassInstance


class DayType(StrEnum):
    WEEKDAY = "weekday"
    SATURDAY = "saturday"
    SUNDAY = "sunday"
    ALL = "all"


WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")

# DuckDB's spill directory. It is on disk, since `/tmp` here is tmpfs (RAM).
# It is in the repo's scratch folder rather than a cache,
# since spill files aren't results to keep.
SCRATCH = ROOT / ".scratch" / "duckdb"
# Saved results, keyed by their inputs.
CACHE = Path.home() / ".cache" / "mta-od-data"
DAY_TYPE_PRESETS: dict[DayType, tuple[str, ...] | None] = {
    DayType.WEEKDAY: WEEKDAYS,
    DayType.SATURDAY: ("Saturday",),
    DayType.SUNDAY: ("Sunday",),
    DayType.ALL: None,
}


# The routes serving a station, complex, corridor, or scenario.
# It is defined here rather than in `scenarios.py`,
# which imports this module, so that this module can use it.
type Routes = frozenset[str]


def abbreviate_name(name: str) -> str:
    """Shorter forms for station names that are unwieldy at full length,
    especially with a route list appended.
    A plain substring replacement,
    so it also shortens merged complex names containing the long form
    (e.g. "Chambers St/WTC/Park Place/Cortlandt St")."""
    abbreviations = (
        ("Atlantic Av-Barclays Ctr", "Atlantic Av"),
        ("Port Authority Bus Terminal", "PABT"),
        ("Park Place", "Park Pl"),
        ("-Medgar Evers College", ""),
        ("JFK Airport", "JFK"),
        ("-Lehman College", ""),
        ("-Museum of Natural History", ""),
        ("-Brooklyn Museum", ""),
        ("-Brooklyn College", ""),
        ("-Columbia University", "-Columbia"),
        ("Jamaica Center-Parsons/Archer", "Jamaica Center"),
        ("Cathedral Pkwy (110 St)", "110 St"),
        ("-Malcolm X Plaza", ""),
    )
    for long, short in abbreviations:
        name = name.replace(long, short)
    return name


@dataclass(slots=True, frozen=True)
class Coord:
    lat: float
    lon: float


@dataclass(slots=True, frozen=True, eq=False)
class HashByField[T: DataclassInstance]:
    """A wrapper that makes a dataclass hash and compare by its fields,
    whatever the class itself does.

    For `intern`, which has to find an equal existing object
    for types that compare by identity.
    The type is part of the key, so one pool can hold several types
    without objects with equal fields colliding.
    """

    value: T

    @property
    def key(self) -> tuple[type[T], tuple[Hashable, ...]]:
        value = self.value
        # Only fields with `f.compare`, like the dataclass's own `__eq__`.
        # Including an excluded field would separate
        # two values the type considers equal.
        return type(value), tuple(
            getattr(value, f.name) for f in fields(value) if f.compare
        )

    @override
    def __hash__(self) -> int:
        return hash(self.key)

    @override
    def __eq__(self, other: object) -> bool:
        return isinstance(other, HashByField) and self.key == other.key


def intern[T: DataclassInstance](pool: dict[HashByField[T], T], value: T) -> T:
    """`value`, or an equal object that was interned earlier.

    This is what allows `Complex` and `Station` to compare by identity.
    A run loads each file once, but nothing prevents a second load,
    and with `eq=False`, equal values must be the same object.

    Values are matched by their fields, not their ids.
    Ids are only unique within one station file,
    so matching by id would give a run using another station file
    the rows of whichever file was read first.

    Only loading interns. Objects constructed directly aren't interned.
    The tests construct a few, never two with equal values.
    """
    return pool.setdefault(HashByField(value), value)


class Place(Protocol):
    """Somewhere a `regions.Region` can be asked about.

    Both `Complex` and `Station` are places, and share nothing else.
    A region depends only on where a station is and its borough,
    which works the same for a whole complex or one line's stop in it.
    """

    @property
    def loc(self) -> Coord: ...
    @property
    def borough(self) -> str: ...
    @property
    def cbd(self) -> bool: ...


@cache
def display_station(name: str, routes: Routes) -> str:
    """A station's name with the routes serving it, `"DeKalb Av (B,Q,R)"`.

    `Complex` and `Station` both call this instead of sharing a base class,
    since they agree only on how a station is labelled.
    A complex's name and routes combine its stations'
    (`"62 St/New Utrecht Av (D,N,W)"` includes `"62 St (N,W)"`).
    """
    return f"{name} ({','.join(sorted(routes))})"


# `eq=False` makes these hash and compare by identity.
# `load_all` interns them, so a run has one object per complex,
# and two `Complex`es are the same complex exactly when they are one object.
# A generated `__eq__`/`__hash__` would read every field
# (including a `frozenset` of routes and a `Coord`),
# on a type used as a dict key hundreds of thousands of times a run.
@dataclass(slots=True, frozen=True, eq=False)
class Complex:
    """A station complex: everything a rider can reach without a
    MetroCard, which is what the OD data counts trips between.

    Its `name`, `routes`, and `loc` combine those of its `Station`s.
    With more than one station, they differ from each station's:
    the name lists them all, the routes are all their routes,
    and the location is a centroid that can be far from every station.
    """

    complex_id: int
    name: str
    routes: Routes
    # The complex's centroid, which is not any station's own point;
    # see `Station.loc` for when that difference matters.
    loc: Coord
    # "M"/"Bk"/"Bx"/"Q"/"SI", as given by the source data.
    borough: str
    # In Manhattan's Congestion Relief Zone; see `regions.cbd_region`.
    cbd: bool

    def display(self, routes: Routes | None = None) -> str:
        return display_station(self.name, self.routes if routes is None else routes)

    # Every `Complex` ever built, keyed by its field values,
    # so that equal ones are the same object, as `eq=False` above assumes.
    # Never emptied: it holds one entry per complex per distinct station file,
    # 445 for the real one.
    _interned: ClassVar[dict[HashByField[Complex], Complex]] = {}

    @classmethod
    def load(cls, row: dict[str, str]) -> Complex:
        complex = cls(
            complex_id=int(row["complex_id"]),
            name=abbreviate_name(row["stop_name"]),
            routes=frozenset(row["daytime_routes"].split()),
            loc=Coord(lat=float(row["latitude"]), lon=float(row["longitude"])),
            borough=row["borough"],
            cbd=row["cbd"] == "true",
        )
        return intern(cls._interned, complex)

    @classmethod
    def load_all(cls, path: Path) -> ComplexesById:
        """Every complex, at the index its id is.

        This is a `tuple` rather than a `dict`,
        because complex ids are small and dense: 445 of them below 637.
        The unused ids cost 1.5K of `MISSING_COMPLEX`,
        and a lookup is an index instead of a hash.
        A tuple stores its items inline, unlike a list:
        over a run's 356k lookups, it takes 6.5ms,
        against 8.0ms for a list and 11.3ms for a dict.

        Loading is also what interns them, one object per complex for
        the process's lifetime, so a `Station` can hold its own rather
        than an id to look up.
        """
        return _complexes_by_id(path, read_csv_text(path))


@cache
def connection() -> duckdb.DuckDBPyConnection:
    """The process's in-memory DuckDB, opened when first needed.

    It is shared rather than one per command,
    since `duckdb.connect()` takes 6ms
    and every `analyze` command needs exactly one.
    It needs no closing: it holds no file open,
    and the queries here read parquet files by name and leave nothing behind.

    Reusing it doesn't cache anything from the database.
    `parquet_metadata_cache` is off by default,
    and reusing a connection is no faster than opening one,
    since the extract is in the page cache
    and the time goes to decompressing and aggregating it.

    Capped, since by default DuckDB takes most of RAM and every core:
    uncapped work over the OD data has run this 15 GB WSL box out of memory
    and crashed it. Spills go to a disk-backed directory, not `/tmp` (tmpfs, RAM).
    """
    SCRATCH.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(
        config={
            "memory_limit": "3GB",
            "threads": 4,
            "temp_directory": str(SCRATCH),
        }
    )


# Each `cached_rows` query's rows, by `query_key`.
QUERIES = CACHE / "queries"


def query_key(query: str, params: Sequence[object], reads: Collection[Path]) -> str:
    """What a query's rows could depend on, hashed:
    its text and parameters, DuckDB's version,
    and each file it reads, by its size and modification time,
    as `fetch od` rewrites the extract at the same path."""
    h = sha256()
    h.update(duckdb.__version__.encode())
    h.update(query.encode())
    h.update(repr(list(params)).encode())
    for path in sorted(reads):
        st = path.stat()
        h.update(repr((str(path), st.st_size, st.st_mtime_ns)).encode())
    return h.hexdigest()


def cached_rows(
    query: str, params: Sequence[object], reads: Collection[Path]
) -> list[tuple[Any, ...]]:
    """`query`'s rows, from the on-disk cache if it ran before on the same `reads`,
    which must be every file it reads, so they're never served from other data.

    This is for the scans of the OD extract that start every `analyze` command.
    Each reads all 121M rows and returns a few hundred thousand.
    If the data hasn't changed, a run doesn't read it at all,
    whatever has changed in the Python that formats the rows."""
    file = QUERIES / f"{query_key(query, params, reads)}.pickle"
    if file.exists():
        with file.open("rb") as f:
            return pickle.load(f)
    rows = connection().execute(query, list(params)).fetchall()
    QUERIES.mkdir(parents=True, exist_ok=True)
    # To a temporary name, then renamed: an interrupted write leaves no cache behind.
    tmp = file.with_suffix(f".{os.getpid()}.tmp")
    with tmp.open("wb") as f:
        pickle.dump(rows, f)
    tmp.replace(file)
    return rows


def read_csv_text(path: Path) -> str:
    """A reference CSV's text, read with `newline=""` as the `csv` module needs.
    It handles line endings inside quoted fields itself,
    so they must not be translated first."""
    return path.read_text(newline="")


def read_csv_rows(text: str) -> Iterator[dict[str, str]]:
    return DictReader(StringIO(text, newline=""))


# Cached by the file's text rather than its path,
# so a file rewritten under the same name is read again.
# This is affordable because reading takes only 0.05ms
# of the 2.7ms it costs to load a complex file,
# and `stat` can't distinguish two writes in the same nanosecond.
# The extract is cached by `stat` instead,
# since reading its 351MB to check it isn't practical.
@cache
def _complexes_by_id(path: Path, text: str) -> ComplexesById:
    """`Complex.load_all`'s parse. It takes `path` as well as `text`
    so that each `MissingComplex` can name the file to refetch."""
    by_id: dict[int, Complex] = {
        (complex := Complex.load(row)).complex_id: complex
        for row in read_csv_rows(text)
    }
    return tuple(
        by_id.get(complex_id) or MissingComplex(complex_id, path)
        for complex_id in range(max(by_id) + 1)
    )


@cache
def _stations(text: str, complexes_by_id: ComplexesById) -> list[Station]:
    """`Station.load_all`'s parse.

    Every caller shares the list, so callers must not modify it.
    None has needed to, and the stations are frozen.
    """
    return [Station.load(row, complexes_by_id) for row in read_csv_rows(text)]


class MissingComplexError(Exception):
    """The extract names a complex the complex file doesn't have.

    Raised rather than exiting, like `ScenarioError`; every `analyze`
    command catches it and exits.
    """


class MissingComplex(Complex):
    """A placeholder for an id that no complex has,
    so that `ComplexesById` can be a tuple of `Complex`,
    not of `Complex | None`.

    With `None`, each of the ~20 places that look up a trusted id
    would have to check for it.
    With this, they can use the result as they did when this was a `dict`.

    Its `Complex` fields are never set.
    Reading one falls through to `__getattr__`,
    which raises an error naming the missing id and what to do about it.
    Nothing has to test for a missing complex:
    a run that never meets one pays nothing,
    and one that does gets the message when it reads a field.
    """

    # No `__slots__` here: a subclass of a `slots=True` dataclass
    # can't declare them.
    # The `__dict__` costs almost nothing for the few missing ids.
    def __init__(self, missing_id: int, complexes_path: Path) -> None:
        # `object.__setattr__` because `Complex` is frozen, and no
        # `super().__init__`: the whole point is that its fields stay
        # unset.
        object.__setattr__(self, "missing_id", missing_id)
        object.__setattr__(self, "complexes_path", complexes_path)

    def __getattr__(self, name: str) -> object:
        raise MissingComplexError(
            f"station complex {self.missing_id} not found in "
            f"{self.complexes_path}; refetch station reference data with "
            "`mta-od-data fetch od --force-stations`"
        )


# Complexes at the index of their id, a `MissingComplex` at every id
# without one; see `Complex.load_all`.
type ComplexesById = tuple[Complex, ...]


def complexes_of(complexes_by_id: ComplexesById) -> tuple[Complex, ...]:
    """The complexes themselves, without the holes."""
    return tuple(c for c in complexes_by_id if not isinstance(c, MissingComplex))


# Compared by identity, like `Complex`, and for the same reason:
# `Station.load_all` builds one object per row of the reference data,
# and nothing else constructs one.
# Hashing by fields would cost even more here,
# since it would also hash the station's `Complex`.
@dataclass(slots=True, frozen=True, eq=False)
class Station:
    """One line's stop, which the reference data calls a station:
    e.g. `62 St` on the Sea Beach line,
    part of the `62 St/New Utrecht Av` complex.

    The source has one row per (complex, line),
    covering both directions, and both express and local tracks
    (`59 St-Columbus Circle` on `8th Av - Fulton St`
    is one row reading `A C B D`).
    """

    # The complex this is part of, not just its id.
    # `Complex.load_all` interns them,
    # so this is the only object for that complex.
    complex: Complex
    # This stop's own name and routes.
    # They match the complex's only if it has a single station:
    # 86 of the 496 stations have a complex with more routes,
    # and 38 are named differently from their complex.
    name: str
    routes: Routes
    # This stop's own point, not the complex's centroid, which for a
    # merged complex (e.g. Times Sq-42 St/PABT) can sit well away from
    # any of its stations and throw off a nearest-station distance.
    loc: Coord
    # Physical line name, e.g. "4th Av".
    line: str
    # The source data's own per-station id, which runs along the line,
    # so sorting by it puts a line's stations in the order they're
    # passed.
    # Not `gtfs_stop_id`, which also identifies a station but doesn't
    # sort the same way (its prefixes are per-service, so the Brighton
    # line's stations interleave `D` and `R` ids).
    station_id: int

    @property
    def complex_id(self) -> int:
        return self.complex.complex_id

    # A station's `borough` and `cbd` are its complex's:
    # they agree for all 496 stations.
    @property
    def borough(self) -> str:
        return self.complex.borough

    @property
    def cbd(self) -> bool:
        return self.complex.cbd

    def display(self, routes: Routes | None = None) -> str:
        return display_station(self.name, self.routes if routes is None else routes)

    _interned: ClassVar[dict[HashByField[Station], Station]] = {}

    @classmethod
    def load(cls, row: dict[str, str], complexes_by_id: ComplexesById) -> Station:
        complex_id = int(row["complex_id"])
        if complex_id >= len(complexes_by_id):
            raise MissingComplexError(
                f"station {row['stop_name']!r} is in complex {complex_id}, "
                "which is past the last id the complex file has"
            )
        # A `MissingComplex` here is one the complex file lacks, which
        # says so itself the moment anything reads it.
        complex = complexes_by_id[complex_id]
        station = cls(
            complex=complex,
            name=abbreviate_name(row["stop_name"]),
            routes=frozenset(row["daytime_routes"].split()),
            loc=Coord(
                lat=float(row["gtfs_latitude"]), lon=float(row["gtfs_longitude"])
            ),
            line=row["line"],
            station_id=int(row["station_id"]),
        )
        # Its `complex` is interned too, so it keys by identity here.
        return intern(cls._interned, station)

    @classmethod
    def load_all(cls, path: Path, complexes_by_id: ComplexesById) -> list[Station]:
        """Every station in `path`, remembered by what the file says.

        Unlike for complexes, `path` isn't part of the cache key:
        a `Station` holds nothing that names its file,
        so two files with the same text give the same stations.
        """
        return _stations(read_csv_text(path), complexes_by_id)


@cache
def station_name(
    stations: tuple[Station, ...], complex_name: str, routes: Routes
) -> str:
    """`complex_name` narrowed to the stations `routes` actually stops at.

    A complex's name lists every station in it
    ("Chambers St/WTC/Park Pl/Cortlandt St").
    That makes the widest column in most reports,
    mostly with names unrelated to the row's routes.
    The R stops only at Cortlandt St there, so an `(R)` row says just that.

    The name is only narrowed if the routes stop at exactly one *named* station.
    With two names, the complex is the smallest thing that covers them
    (Times Sq-42 St and 42 St-Port Authority Bus Terminal, for A,C,N).
    Several stations sharing one name count as one
    (34 St-Herald Sq's 6 Av and Broadway stations).
    """
    names = {p.name for p in stations if p.routes & routes}
    return names.pop() if len(names) == 1 else complex_name


def haversine(c1: Coord, c2: Coord) -> float:
    """Great-circle metres between two points."""
    r = 6_371_000.0
    p1, p2 = radians(c1.lat), radians(c2.lat)
    dphi = radians(c2.lat - c1.lat)
    dlambda = radians(c2.lon - c1.lon)
    a = sin(dphi / 2) ** 2 + cos(p1) * cos(p2) * sin(dlambda / 2) ** 2
    return 2 * r * asin(sqrt(a))


# No `slots=True`: a slot named `distance`
# would silently replace the method of that name below.
# This costs nothing, since there is one of these per run.
# Slots matter for `ODPair` and `Walk`,
# of which a comparison builds hundreds of thousands.
#
# `eq=False` because comparing station tables is meaningless,
# and there is no cheap hash: a frozen dataclass's generated hash
# would raise on the `dict` anyway.
# `distance`'s cache doesn't include the table in its key,
# since it wraps a bound method.
@dataclass(frozen=True, eq=False)
class ComplexStations:
    """The `Station`s in each complex: what a complex reads as, and
    what a walk to or from it is measured between.

    Both uses narrow a complex to the stations a set of routes reaches.
    For naming, those stations give the name.
    For walking, the walk goes to whichever of them is nearest:
    a rider going to Times Sq on the N,Q,R
    uses its Broadway station for both.
    """

    by_complex: dict[Complex, tuple[Station, ...]]

    def __post_init__(self) -> None:
        # Each table caches its own distances,
        # by replacing the method below with a cached one.
        # `@cache` on the method itself would store entries on the *function*,
        # keyed by `self`, for the life of the process.
        # `object.__setattr__` is needed because the dataclass is frozen.
        object.__setattr__(self, "distance", cache(self.distance))

    def distance(self, station: Station, other: Station) -> float:
        """Metres between two stations, cached per table.

        The stations themselves are the cache key.
        That is cheap because they are interned and hash by identity.
        Hashing their fields would cost more than the `haversine` it saves.
        """
        return haversine(station.loc, other.loc)

    def name(self, complex: Complex, routes: Routes) -> str:
        return station_name(self.by_complex.get(complex, ()), complex.name, routes)

    def display(self, complex: Complex, routes: Routes) -> str:
        return f"{self.name(complex, routes)} ({','.join(sorted(routes))})"

    @classmethod
    def build(
        cls, stations: list[Station], complexes: Collection[Complex]
    ) -> ComplexStations:
        by_complex: defaultdict[Complex, list[Station]] = defaultdict(list)
        for station in stations:
            by_complex[station.complex].append(station)
        # All 445 real complexes have stations,
        # and walks are only measured between stations,
        # so a station file with a complex lacking them can't be used.
        # Falling back to the complex's centroid
        # would measure to a point where no rider stands.
        without = sorted(set(complexes) - set(by_complex), key=attrgetter("complex_id"))
        if without:
            # Name all of them (at most 445):
            # which complexes are missing is what's needed to fix the file.
            named = ", ".join(f"{c.name} ({c.complex_id})" for c in without)
            raise ValueError(
                f"{len(without)} complexes have no stations of their own "
                f"({named}): a walk is measured between stations, so there "
                "is nowhere to measure from"
            )
        return cls(by_complex={c: tuple(v) for c, v in by_complex.items()})


class DayFilterError(Exception):
    """A day filter that selects nothing.

    Raised rather than exiting, so `DayCoverage.query` stays usable as a
    library function; every `analyze` command catches it and exits."""


@dataclass(slots=True, frozen=True)
class DayCoverage:
    """How much of the extract a day filter selects.

    The extract has no dates: each row is already an average
    over one (year, month, day of week).
    So a "day" here is one such group,
    and the time span is a range of months, not dates.
    """

    n_days: int
    first_month: str
    last_month: str

    @classmethod
    def query(
        cls,
        parquet: Path,
        day_filter_sql: str,
        day_params: list[str],
    ) -> DayCoverage:
        """How much of `parquet` the filter selects, cached.

        Every command asks this first, of the same extract with the same filter,
        and the answer depends only on the file.
        So a process running several commands
        (the snapshot tests, or a script driving `app`)
        scans it once instead of once per command.
        """
        coverage = _day_coverage(
            extract_version(parquet), day_filter_sql, tuple(day_params)
        )
        if isinstance(coverage, DayFilterError):
            # Raise a new exception each time, with the cached one's arguments.
            # `raise coverage` would add this raise's frames
            # to the cached object's traceback,
            # so the next caller would see this caller's stack,
            # and the traceback would grow with every failed call.
            raise DayFilterError(*coverage.args)
        return coverage

    @staticmethod
    def format_month(year_month: int) -> str:
        year, month = divmod(year_month, 100)
        return f"{year}-{month:02d}"


# The extract's cache key. The path alone isn't enough,
# since `fetch od` can rewrite the same file with another month's data.
type ExtractVersion = tuple[Path, int, int]


def extract_version(parquet: Path) -> ExtractVersion:
    stat = parquet.stat()
    return parquet, stat.st_mtime_ns, stat.st_size


@cache
def _day_coverage(
    version: ExtractVersion,
    day_filter_sql: str,
    day_params: tuple[str, ...],
) -> DayCoverage | DayFilterError:
    """`DayCoverage.query`'s scan, keyed by what it reads.

    It doesn't use the caller's connection:
    nothing here depends on session state,
    and a shared result shouldn't depend on
    whichever connection first missed the cache.
    `cached_rows` also saves it on disk for later processes,
    and `@cache` saves this one from even hashing the query again.
    A filter matching nothing is cached too, as the error to raise.
    `@cache` stores nothing when a call raises,
    so raising here would rescan the extract on every repeat.
    `query` does the raising.
    """
    parquet, _mtime_ns, _size = version
    query = f"""
        SELECT COUNT(*), MIN(year_month), MAX(year_month)
        FROM (
            SELECT DISTINCT "Year" * 100 + "Month" AS year_month, "Day of Week"
            FROM read_parquet(?)
            WHERE {day_filter_sql}
        )
    """
    (result,) = cached_rows(query, [str(parquet), *day_params], [parquet])
    n_days, first, last = result
    if not n_days:
        # Check before anything divides by `n_days`.
        # Every command averages ridership over it,
        # and `MIN`/`MAX` over no rows are NULL,
        # so an empty filter would otherwise cause a division by zero
        # or a `None` month.
        selected = ", ".join(day_params) or "all days"
        return DayFilterError(
            f"no rows in {parquet} match the day filter ({selected}); "
            f"check --days against the extract's 'Day of Week' values, "
            f"which are full names like 'Monday'"
        )
    return DayCoverage(
        n_days=n_days,
        first_month=DayCoverage.format_month(first),
        last_month=DayCoverage.format_month(last),
    )


@dataclass(frozen=True, slots=True)
class Names:
    """Stations' and complexes' names, and stations' complexes and directions."""

    station: dict[str, str]
    complex_of: dict[str, str]
    complex: dict[str, str]
    direction: dict[tuple[str, str], str] = field(default_factory=dict)
    # Each station's name alone, without its routes.
    stop: dict[str, str] = field(default_factory=dict)
    # Its daytime routes, as the MTA lists them: every shuttle is `S`.
    routes: dict[str, frozenset[str]] = field(default_factory=dict)
    # Each complex's virtual complexes it's also part of, and their names.
    combined_of: dict[str, list[str]] = field(default_factory=dict)


# Some complexes that the MTA lists separately
# are connected by walks that need no extra fare.
# Each such group is also shown as one virtual complex.
# These are the passages that routing walks,
# like the 42 St Connection between Times Sq and 42 St-Bryant Pk/5 Av.
PASSAGES = ROOT / "raptor" / "passages.json5"
COMBINED_COMPLEXES = [
    tuple(str(c) for c in p["complexes"])
    for p in json5.loads(PASSAGES.read_text())["passages"]
]


def combined_name(names: Sequence[str]) -> str:
    """Complexes' names as one, each part named once:
    `Times Sq-42 St/PABT` and `42 St-Bryant Pk/5 Av`
    are `Times Sq-42 St/PABT/Bryant Pk/5 Av`."""
    seen: set[str] = set()
    out: list[str] = []
    for name in names:
        for station in name.split("/"):
            parts = [p for p in station.split("-") if p not in seen]
            seen.update(parts)
            if parts:
                out.append("-".join(parts))
    return "/".join(out)


def load_names(stations: Path, complexes: Path) -> Names:
    """Names as the `analyze` reports write them: `abbreviate_name`d,
    with their routes as `display_station` lists them, `DeKalb Av (B,Q,R)`."""
    with stations.open() as f:
        rows = list(DictReader(f))
    by_id = {
        str(c.complex_id): c
        for c in Complex.load_all(complexes)
        if not isinstance(c, MissingComplex)
    }
    complex_names = {i: c.display() for i, c in by_id.items()}
    combined_of: defaultdict[str, list[str]] = defaultdict(list)
    for ids in COMBINED_COMPLEXES:
        combined = "+".join(ids)
        members = [by_id[i] for i in ids]
        complex_names[combined] = display_station(
            combined_name([c.name for c in members]),
            frozenset().union(*(c.routes for c in members)),
        )
        for i in ids:
            combined_of[i].append(combined)
    return Names(
        station={
            r["gtfs_stop_id"]: display_station(
                abbreviate_name(r["stop_name"]), frozenset(r["daytime_routes"].split())
            )
            for r in rows
        },
        complex_of={r["gtfs_stop_id"]: r["complex_id"] for r in rows},
        stop={r["gtfs_stop_id"]: abbreviate_name(r["stop_name"]) for r in rows},
        routes={
            r["gtfs_stop_id"]: frozenset(r["daytime_routes"].split()) for r in rows
        },
        complex=complex_names,
        combined_of=dict(combined_of),
        direction={
            (r["gtfs_stop_id"], d): r[f"{label}_direction_label"]
            for r in rows
            for d, label in [("N", "north"), ("S", "south")]
        },
    )

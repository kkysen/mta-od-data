"""What a deinterlining scenario is, and how one is read off a file.

This has the route overrides and the station data they are matched to,
but no ridership.
What a scenario does to riders is in `deinterlining.py`,
which imports this module (and not the reverse).
See `deinterlining_design.md` for why per-station overrides
replace `one_seat_rides.py`'s corridor-A/corridor-B machinery.
"""

import itertools
import re
from collections import Counter, defaultdict
from collections.abc import Collection, Hashable
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Annotated, Any, TypeVar

import json5
from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    TypeAdapter,
    ValidationError,
)

from mta_od_data import ROOT
from mta_od_data.analyze.common import Complex, ComplexStations, Routes, Station

SCENARIOS_FILE = ROOT / "src" / "mta_od_data" / "analyze" / "scenarios.json5"


class ScenarioError(Exception):
    """Raised instead of exiting,
    so that everything except `deinterlining()` itself
    can be used as a library function."""


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") or "scenario"


@dataclass(slots=True, frozen=True)
class RouteDelta:
    add: Routes
    remove: Routes

    def __or__(self, other: RouteDelta) -> RouteDelta:
        return RouteDelta(add=self.add | other.add, remove=self.remove | other.remove)

    @property
    def conflict(self) -> Routes:
        """Routes this delta both adds and removes.

        `apply` removes before it adds, so a route in both is kept,
        and the delta silently means "add", whatever the author intended.
        Two deltas that disagree about a route can't sensibly be merged,
        so callers raise an error instead.
        This was `#5`: a plan combining two junctions
        that both move the same route at the same station.
        """
        return self.add & self.remove

    def apply(self, station: Station) -> Routes:
        return (station.routes - self.remove) | self.add


# A delta is keyed by a complex and the line the override named.
# See `Scenario.overrides` for why both are needed.
type OverrideKey = tuple[Complex, str]
type Overrides = dict[OverrideKey, RouteDelta]


def merge_override(overrides: Overrides, key: OverrideKey, delta: RouteDelta) -> Routes:
    """Merge `delta` into whatever `key` already holds.

    Returns the routes the two disagree about, empty when they agree.
    When they disagree, `overrides` is left unchanged,
    and the caller reports the conflict.
    Only `combine_scenarios` merges.
    Within one scenario, a station is named only once
    (`Scenario.load` raises otherwise), so there is nothing to merge.
    """
    existing = overrides.get(key)
    merged = delta if existing is None else existing | delta
    if not merged.conflict:
        overrides[key] = merged
    return merged.conflict


def check_unique[T: Hashable](values: list[T]) -> list[T]:
    """A list field's values, rejected if any repeats.

    Every list in a scenario file is really a set:
    the stations a group covers, the routes it moves,
    and the routes a scenario is about.
    A repeated value adds nothing,
    and usually means one of two mistakes:
    a station pasted twice while editing the list,
    or a second entry that was meant to be a different station
    and was never renamed.
    Neither would show in a report,
    since the list becomes a set before anything is computed.
    """
    # Listed in the file's order, which is where a reader will look.
    # A `Counter` is a `dict`, so it keeps that order.
    duplicates = [value for value, n in Counter(values).items() if n > 1]
    if duplicates:
        raise ValueError(f"duplicate entries: {duplicates}")
    return values


def check_sorted(values: list[str]) -> list[str]:
    """A list field's values, rejected unless already in order.

    A route list is also a set, so its order has no meaning.
    Requiring sorted order lets a reader compare two lists by eye
    to see whether they are the same set,
    such as two scenarios' `["B", "D", "N", "Q", "R"]`.
    """
    ordered = sorted(values)
    if values != ordered:
        raise ValueError(f"out of order: expected {ordered}")
    return values


# `uniqueItems` puts this rule in `scenarios.schema.json` too.
# The validator only runs on a real load,
# but an editor can use the schema to flag a repeat as it is typed.
# This is a plain assignment with an old-style `TypeVar`,
# unlike the `type UniqueList[T]` syntax of this file's other aliases,
# because pydantic gives a `type` alias one `$defs` entry
# shared by every field that uses it,
# and `scenario_schema.py` adds a different `enum` to each field.
T = TypeVar("T", bound=Hashable)

UniqueList = Annotated[
    list[T],
    AfterValidator(check_unique),
    Field(json_schema_extra={"uniqueItems": True}),
]


# Only used for routes.
# It is `str` rather than `T`, since sorting needs an order, not just equality.
# JSON Schema has no keyword for sorted lists,
# so unlike `uniqueItems`, only the validator checks this.
SortedUniqueList = Annotated[UniqueList[str], AfterValidator(check_sorted)]


class OverrideGroup(BaseModel):
    """`line` (e.g. "8th Av - Fulton St") is required,
    even where a station name is already unique.
    Some names are shared by several complexes (there are three "72 St"s),
    and `line` says which physical line a group is about
    without having to look in `stations.csv`."""

    model_config = ConfigDict(extra="forbid")

    line: str = Field(min_length=1)
    add: SortedUniqueList = Field(default_factory=list)
    remove: SortedUniqueList = Field(default_factory=list)
    stations: UniqueList[str] = Field(min_length=1)


class ScenarioEntry(BaseModel):
    """`routes` lists the routes this scenario is about
    (e.g. A,B,C,D for a Columbus Circle swap).
    Only these count towards a one-seat ride,
    and only stations they serve put a trip in scope.
    A comparison uses the routes of all the selected scenarios combined;
    see `ScenarioComparison`."""

    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1)
    description: str | None = None
    routes: SortedUniqueList = Field(min_length=1)
    overrides: list[OverrideGroup] = Field(default_factory=list)


# `min_length=1` rejects an empty category,
# which would silently add no options to `combine_scenarios`'s combinations.
# `scenarios.schema.json` is also generated from this;
# see `tests/test_scenarios_schema.py`.
SCENARIO_FILE_ADAPTER = TypeAdapter(
    dict[str, Annotated[list[ScenarioEntry], Field(min_length=1)]]
)


@dataclass(slots=True, frozen=True)
class StationIndex:
    # All the complexes a (station name, line) refers to.
    # If two complexes on one line share a name, there is no right choice,
    # so `resolve` raises instead of using whichever came last in the CSV.
    by_name_line: dict[tuple[str, str], frozenset[Complex]]
    known_routes: frozenset[str]
    # A scenario's overrides are declared per line and resolved to a
    # complex, so applying them needs the complex's stations.
    complex_stations: ComplexStations
    # The `station_id` of each (name, line), for `check_station_order`.
    # A few complexes have several rows with one name on one line.
    # The lowest id is used: the rows are adjacent in the source data,
    # so the choice can't change the order.
    station_id_by_name_line: dict[tuple[str, str], int]

    @classmethod
    def build(
        cls,
        complexes: Collection[Complex],
        stations: list[Station],
    ) -> StationIndex:
        by_name_line: defaultdict[tuple[str, str], set[Complex]] = defaultdict(set)
        station_ids: defaultdict[tuple[str, str], list[int]] = defaultdict(list)
        for station in stations:
            station_ids[station.name, station.line].append(station.station_id)
            # By complex, so a complex's several stations of one name
            # on one line (which is routine) count once.
            by_name_line[station.name, station.line].add(station.complex)
        return cls(
            by_name_line={key: frozenset(v) for key, v in by_name_line.items()},
            known_routes=frozenset(r for c in complexes for r in c.routes),
            complex_stations=ComplexStations.build(stations, complexes),
            station_id_by_name_line={key: min(ids) for key, ids in station_ids.items()},
        )

    def resolve(self, name: str, line: str, *, path: Path) -> Complex:
        stations = self.by_name_line.get((name, line), frozenset())
        if not stations:
            raise ScenarioError(
                f'scenario {path}: no station named "{name}" on line "{line}"'
            )
        if len(stations) > 1:
            ids = sorted(s.complex_id for s in stations)
            raise ScenarioError(
                f'scenario {path}: "{name}" on line "{line}" names '
                f"{len(stations)} station complexes ({ids}), so there is no "
                f"one station to override. Split the group so each names a "
                f"line only one of them is on"
            )
        return next(iter(stations))

    def routes_on_line(self, complex: Complex, line: str) -> Routes:
        """What the complex's stations *on this line* serve.

        This isn't all the complex's routes, which cover every line.
        A delta names a line and applies only to that line's stations.
        """
        return frozenset(
            route
            for station in self.complex_stations.by_complex.get(complex, ())
            if station.line == line
            for route in station.routes
        )

    def check_station_order(
        self, group: OverrideGroup, *, name: str, path: Path
    ) -> None:
        """A group's stations must run along its line, either way.

        `station_id` numbers run along a line,
        so stations listed in the order the line passes them
        are already in ascending or descending order.
        Any other order means a station is out of place.
        Both directions are allowed,
        since a group is usually listed outward from the junction it's about,
        and which direction that is depends on the junction.
        """
        ids = [
            self.station_id_by_name_line[station, group.line]
            for station in group.stations
        ]
        if ids in (sorted(ids), sorted(ids, reverse=True)):
            return
        ordered = [
            station for _, station in sorted(zip(ids, group.stations, strict=True))
        ]
        raise ScenarioError(
            f'scenario {path}: scenario "{name}" lists the stations of '
            f'line "{group.line}" in an order that isn\'t the order the '
            f"line passes them: expected {ordered} or its reverse, "
            f"got {group.stations}"
        )

    def check_routes(self, routes: Routes, *, name: str, path: Path) -> None:
        unknown = sorted(routes - self.known_routes)
        if unknown:
            raise ScenarioError(
                f'scenario {path}: scenario "{name}" lists unknown route(s) '
                f'{unknown} in "routes" (not in the station reference data)'
            )


@dataclass(slots=True, frozen=True)
class Scenario:
    """See `deinterlining_design.md` for why per-station overrides
    replace `one_seat_rides.py`'s corridor-A/corridor-B machinery
    instead of extending it."""

    name: str
    description: str
    category: str
    # The routes that everything below is limited to:
    # the entry's own `routes` when loaded,
    # and the whole comparison's once combined.
    # Empty on `CURRENT` until then.
    routes: Routes
    # Keyed by the complex *and the line the override named*, because a
    # complex can span lines: 62 St/New Utrecht Av is one complex whose
    # West End and Sea Beach stations a scenario moves separately, and
    # a delta keyed by the complex alone would apply to both.
    overrides: Overrides
    # A complex's routes are exactly the union of its stations' routes,
    # in the station data too,
    # so both of these are derived from `overrides`.
    effective_routes: dict[Complex, Routes]
    station_routes: dict[Station, Routes]

    def slug(self) -> str:
        return slugify(self.name)

    def routes_of(self, complex: Complex) -> Routes:
        """A complex's routes under this scenario."""
        return self.effective_routes.get(complex, complex.routes & self.routes)

    def routes_at(self, station: Station) -> Routes:
        """One station's routes under this scenario.

        This decides whether a rider can board a corridor *here*,
        rather than somewhere else in the same complex.
        `corridor_stations` measures walks to a station's own coordinates,
        and a complex can span 200m.
        """
        return self.station_routes.get(station, station.routes & self.routes)

    @staticmethod
    def resolve_routes(
        overrides: Overrides,
        complex_stations: ComplexStations,
        routes: Routes,
    ) -> tuple[dict[Complex, Routes], dict[Station, Routes]]:
        """`(complex -> routes, station -> routes)` for the overridden
        complexes; everything else falls back to its real routes."""
        effective: dict[Complex, Routes] = {}
        station_routes: dict[Station, Routes] = {}
        for complex in {c for c, _line in overrides}:
            union: Routes = frozenset()
            for station in complex_stations.by_complex.get(complex, ()):
                delta = overrides.get((complex, station.line))
                at = (delta.apply(station) if delta else station.routes) & routes
                station_routes[station] = at
                union |= at
            effective[complex] = union
        return effective, station_routes

    @classmethod
    def load(
        cls,
        entry: ScenarioEntry,
        category: str,
        path: Path,
        station_index: StationIndex,
    ) -> Scenario:
        routes = frozenset(entry.routes)
        station_index.check_routes(routes, name=entry.name, path=path)
        overrides: Overrides = {}
        for group in entry.overrides:
            add = frozenset(group.add)
            remove = frozenset(group.remove)
            outside = sorted((add | remove) - routes)
            if outside:
                raise ScenarioError(
                    f'scenario {path}: scenario "{entry.name}" adds/removes '
                    f"route(s) {outside} outside its own routes "
                    f"{sorted(routes)}: a scenario's routes must cover "
                    f"every route it moves"
                )
            delta = RouteDelta(add=add, remove=remove)
            if delta.conflict:
                raise ScenarioError(
                    f'scenario {path}: scenario "{entry.name}" both adds '
                    f"and removes route(s) {sorted(delta.conflict)} on line "
                    f'"{group.line}"'
                )
            for station_name in group.stations:
                station = station_index.resolve(station_name, group.line, path=path)
                # Removing a route a station doesn't serve is a no-op,
                # so it can't be caught by reading the numbers,
                # but it is never what an author meant:
                # either the station doesn't belong in the group,
                # or the route named is the wrong one.
                # The one that prompted this check was the first kind,
                # and it silently invented service:
                # `59 St (N,R)` listed under a `remove D` group
                # also had `add Q`, giving 959 riders a day
                # a one-seat Q that doesn't stop there.
                # Per line, not per complex: a complex can span lines
                # (62 St/New Utrecht Av is West End and Sea Beach both),
                # and a route the complex has elsewhere is still absent
                # from the stations this group names.
                on_line = station_index.routes_on_line(station, group.line)
                absent = sorted(remove - on_line)
                if absent:
                    raise ScenarioError(
                        f'scenario {path}: scenario "{entry.name}" removes '
                        f"route(s) {absent} from "
                        f'"{station_name}" on line "{group.line}", which '
                        f"only serves {sorted(on_line)}. Either the "
                        f"station doesn't belong in this group, or the "
                        f"wrong route is named"
                    )
                # One station, one delta, so two groups naming it are
                # an error even where they agree: the two say different
                # things about the same station, and merging them
                # picks a routing neither group is written to describe.
                # A `line` repeated across groups is still fine, since
                # a line's express and local stops legitimately move
                # different routes; it's the pair that must be unique.
                key = (station, group.line)
                if key in overrides:
                    raise ScenarioError(
                        f'scenario {path}: scenario "{entry.name}" has two '
                        f'override groups for "{station_name}" on line '
                        f'"{group.line}"'
                    )
                overrides[key] = delta
            # After the loop, so a name that doesn't resolve is reported
            # as the unknown station it is rather than as a `KeyError`
            # from the ordering lookup.
            station_index.check_station_order(group, name=entry.name, path=path)
        effective_routes, station_routes = cls.resolve_routes(
            overrides, station_index.complex_stations, routes
        )
        return cls(
            name=entry.name,
            description=entry.description or entry.name,
            category=category,
            routes=routes,
            overrides=overrides,
            effective_routes=effective_routes,
            station_routes=station_routes,
        )

    @classmethod
    def combine(
        cls,
        scenarios: list[Scenario],
        routes: Routes,
        complex_stations: ComplexStations,
    ) -> Scenario:
        """`routes` is every route in the whole comparison
        (`ScenarioComparison`),
        not just these scenarios' own.
        So even a single scenario isn't returned unchanged,
        since its `effective_routes` are limited to its own routes."""
        overrides: Overrides = {}
        # The scenario that last set each key,
        # so that a conflict can name both scenarios.
        source: dict[OverrideKey, str] = {}
        for scenario in scenarios:
            for key, delta in scenario.overrides.items():
                conflict = merge_override(overrides, key, delta)
                if conflict:
                    station, line = key
                    raise ScenarioError(
                        f'scenarios "{source[key]}" and "{scenario.name}" '
                        f"can't be combined: they disagree about route(s) "
                        f"{sorted(conflict)} at "
                        f'"{station.name}" on line "{line}". One adds what '
                        f"the other takes away, and `RouteDelta.apply` "
                        f"removes before it adds, so combining them would "
                        f"silently keep the route"
                    )
                source[key] = scenario.name
        effective_routes, station_routes = cls.resolve_routes(
            overrides, complex_stations, routes
        )
        # A category left unchanged adds nothing to the name.
        # "Current + A/C CPW Express" and "A/C CPW Express"
        # describe the same routing,
        # and the longer form would grow with every category selected.
        # If *every* category is unchanged, the name is just `Current`,
        # not "Current + Current".
        # This compares by identity, not by empty `overrides`:
        # a scenario file may declare a scenario that changes nothing,
        # and its name should still be printed.
        changed = [s for s in scenarios if s is not CURRENT]
        named = changed or [CURRENT]
        return cls(
            name=" + ".join(s.name for s in named),
            description=" + ".join(s.description for s in named),
            category=" + ".join(s.category for s in named),
            routes=routes,
            overrides=overrides,
            effective_routes=effective_routes,
            station_routes=station_routes,
        )


# Today's real routing, which scenario files don't need to declare.
# Its `routes` is empty, so it takes on the comparison's routes
# (see `ScenarioComparison`).
CURRENT = Scenario(
    name="Current",
    description="Current routes today",
    category="Current",
    routes=frozenset(),
    overrides={},
    effective_routes={},
    station_routes={},
)


@dataclass(slots=True, frozen=True)
class ScenarioCategory:
    name: str
    scenarios: list[Scenario]

    @classmethod
    def load(
        cls,
        name: str,
        entries: list[ScenarioEntry],
        path: Path,
        station_index: StationIndex,
    ) -> ScenarioCategory:
        return cls(
            name=name,
            scenarios=[
                Scenario.load(entry, name, path, station_index) for entry in entries
            ],
        )


def parse_json5(path: Path) -> Any:
    """Parses `path`, reusing the result while the file's text is the same.

    JSON5, not JSON:
    tolerates the trailing comma before a closing `}`/`]`
    that's easy to leave when hand-editing.
    `allow_duplicate_keys=False` because the default keeps the last
    of two same-named keys and drops the first without a word,
    which for a repeated category name is a whole category's
    scenarios silently missing from the report.
    """
    # The cache is keyed by the file's text, not its path,
    # so the file is always reread.
    # Reading it takes 0.01ms, and parsing it 27ms,
    # so the cache can't go stale for little cost.
    # A key of the path plus `stat` results (as used for the extract)
    # could miss a rewrite within the same nanosecond,
    # and the path alone would miss every rewrite.
    return parse_json5_text(path.read_text())


@cache
def parse_json5_text(text: str) -> Any:
    """The cached parse behind `parse_json5`.

    Every caller shares the result, so callers must not modify it.
    `ScenarioFile.load` passes it straight to pydantic,
    which builds its own models from it.
    """
    return json5.loads(text, allow_duplicate_keys=False)


@dataclass(slots=True, frozen=True)
class ScenarioFile:
    path: Path
    categories: list[ScenarioCategory]
    station_index: StationIndex

    @classmethod
    def load(cls, path: Path, station_index: StationIndex) -> ScenarioFile:
        try:
            data = parse_json5(path)
        except ValueError as e:
            raise ScenarioError(f"scenario file {path} isn't valid JSON: {e}") from e
        try:
            by_category = SCENARIO_FILE_ADAPTER.validate_python(data)
        except ValidationError as e:
            raise ScenarioError(
                f"scenario file {path} doesn't match the expected shape:\n{e}"
            ) from e
        categories = [
            ScenarioCategory.load(category, entries, path, station_index)
            for category, entries in by_category.items()
        ]
        cls.check_names(categories, path)
        return cls(path=path, categories=categories, station_index=station_index)

    @staticmethod
    def check_names(categories: list[ScenarioCategory], path: Path) -> None:
        """No two scenarios may share a name, or a slug.

        A scenario's name heads its report section,
        and its slug names its CSV file.
        Two scenarios sharing either would give
        two sections a reader can't tell apart,
        or one file silently overwriting the other.
        `slugify` drops punctuation, so "A/C CPW Express" and "A C CPW Express"
        are different names but both give `a_c_cpw_express.csv`.
        """
        by_slug: defaultdict[str, list[str]] = defaultdict(list)
        for category in categories:
            for scenario in category.scenarios:
                by_slug[scenario.slug()].append(
                    f'"{scenario.name}" in "{category.name}"'
                )
        collisions = {slug: names for slug, names in by_slug.items() if len(names) > 1}
        if collisions:
            listed = "; ".join(
                f"{slug}: {', '.join(names)}"
                for slug, names in sorted(collisions.items())
            )
            raise ScenarioError(
                f"scenario file {path} has scenarios that can't be told "
                f"apart ({listed}). A name heads a report section and names "
                f"that section's CSV, once punctuation is dropped"
            )

    def filter(self, categories: frozenset[str]) -> ScenarioFile:
        by_name = {c.name: c for c in self.categories}
        missing = categories - by_name.keys()
        if missing:
            available = ", ".join(sorted(by_name)) or "none"
            raise ScenarioError(
                f"unknown categories {sorted(missing)!r} in {self.path} "
                f"(available: {available})"
            )
        return ScenarioFile(
            path=self.path,
            categories=[c for c in self.categories if c.name in categories],
            station_index=self.station_index,
        )

    @property
    def routes(self) -> Routes:
        return frozenset(
            route
            for category in self.categories
            for scenario in category.scenarios
            for route in scenario.routes
        )

    def combine_scenarios(self, baseline: list[Scenario]) -> list[Scenario]:
        """`baseline` is one of the options for *every* category,
        not one extra combination added at the end:
        a category can be left unchanged.
        So two categories with two scenarios each
        give nine combinations, not four."""
        if not self.categories:
            return []
        routes = self.routes
        return [
            Scenario.combine(list(combo), routes, self.station_index.complex_stations)
            for combo in itertools.product(
                *([*baseline, *c.scenarios] for c in self.categories)
            )
        ]

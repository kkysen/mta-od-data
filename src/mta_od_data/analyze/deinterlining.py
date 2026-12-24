"""Systemwide deinterlining scenario comparator.

See `deinterlining_design.md` (next to this file) for the design this
implements,
and `ScenarioComparison` for what a single one covers.

Unlike `one_seat_rides.py`
(one latitude boundary, two named corridors converging into two named
trunks, origin-side reassignment only),
this classifies *every* origin/destination pair
with either end on one of the comparison's routes.
It treats both directions alike,
since a swap changes a trip the same way whichever way it runs.
It also reports the pairs with *both* ends on those routes separately,
since a junction's effect is hard to see in a total
that includes trips with only one end on them.
This module is independent of `one_seat_rides.py`,
and duplicates a couple of small helpers instead of importing them.
Reconcile them if the two ever merge.
"""

import csv
import sys
from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass, fields, is_dataclass
from enum import StrEnum
from functools import cache
from operator import attrgetter, itemgetter
from pathlib import Path
from typing import Annotated, Any

from typer import Context, Option, Typer

from mta_od_data.analyze.common import (
    DAY_TYPE_PRESETS,
    Complex,
    ComplexesById,
    ComplexStations,
    DayCoverage,
    DayFilterError,
    DayType,
    MissingComplexError,
    Station,
    cached_rows,
    complexes_of,
)
from mta_od_data.analyze.markdown import (
    collapsed,
    published,
    table_row,
    table_rule,
)
from mta_od_data.analyze.path_riders import average_evasion, load_fare_evasion
from mta_od_data.analyze.scenarios import (
    CURRENT,
    SCENARIOS_FILE,
    Routes,
    Scenario,
    ScenarioError,
    ScenarioFile,
    StationIndex,
)
from mta_od_data.downloads import complexes_csv, od_parquet, stations_csv
from mta_od_data.invocation import produced_by
from mta_od_data.prepare import DEFAULT_YEAR, OD_DATASETS
from mta_od_data.prepare import od_parquet as year_parquet

app = Typer()


@dataclass(slots=True, frozen=True)
class Junction:
    """Which trips on a category's routes go through its junction:
    those with one end past it, and the other not."""

    name: str
    # `borough` is the side of the junction that needs fewer exceptions,
    # and `excluding` lists the complexes in it that are on the other side.
    borough: str
    past: str
    excluding: frozenset[int]

    def is_past(self, complex: Complex) -> bool:
        return complex.borough == self.borough and (
            complex.complex_id not in self.excluding
        )

    def crossed_by(self, origin: Complex, destination: Complex) -> bool:
        return self.is_past(origin) != self.is_past(destination)


# Keyed by the scenario category the junction belongs to.
JUNCTIONS = {
    "DeKalb": Junction(
        name="DeKalb Av",
        borough="Bk",
        past="at DeKalb Av or beyond it in Brooklyn",
        # Borough Hall/Court St and Jay St-MetroTech, which the R reaches
        # from Manhattan before DeKalb Av.
        excluding=frozenset({620, 636}),
    ),
}


def suffixed_path(path: Path, suffix: str) -> Path:
    return path.with_name(f"{path.stem}_{suffix}{path.suffix}")


@dataclass(slots=True, frozen=True)
class Walk:
    """The shorter of the two walks that would turn a transfer trip into
    a one-seat ride; see `ScenarioWalks.shortest_walk`, which measures it."""

    # Within the comparison's `--close-threshold-m`.
    # Only meaningful for a pair that isn't already a one-seat ride.
    close: bool
    dist_m: float
    # The station the walk reaches, named under the scenario.
    station: str | None
    # Which end the walk is at.
    # Reversing the trip offers the same two walks,
    # but the shorter one is then at the other end.
    at_origin: bool


# A one-seat ride, where the ridden route stops at both ends
# and there is no walk to model.
NO_WALK = Walk(close=False, dist_m=0.0, station=None, at_origin=False)


@dataclass(slots=True, frozen=True)
class TripEnd:
    """One end of an `ODPair`--its origin or its destination--as one
    scenario names it."""

    id: int
    # Split rather than one display string, so a scenario comparison can
    # say what changed at an end (`8 Av (N->B)`) without taking the
    # string back apart, and so the CSV can be filtered on either.
    station: str
    routes: str

    @property
    def name(self) -> str:
        return f"{self.station} ({self.routes})"

    def label(self, other: TripEnd) -> str:
        """This end as the baseline names it,
        plus what the scenario changes about it.

        `8 Av (N)` today and `8 Av (B)` under the scenario reads `8 Av (N→B)`.
        A row in the changed-pairs table is about the change,
        and showing only today's routes
        would make a reader look up what the scenario does to that station.

        Left of the arrow are only the routes the station loses:
        `B,Q→N,Q` would repeat a `Q` that stays,
        which the right side already shows.
        Right of the arrow are all the routes it has afterward,
        since those are what a rider boards.
        If the station loses no route (it only gains one),
        the left side shows all the routes it had.

        Usually only the routes differ.
        Moving a route can also change the narrowed station name.
        Then there is no shared name to factor out,
        and both sides are named in full.
        """
        if (self.station, self.routes) == (other.station, other.routes):
            return self.name
        if self.station == other.station:
            kept = other.routes.split(",")
            lost = ",".join(r for r in self.routes.split(",") if r not in kept)
            return f"{self.station} ({lost or self.routes}→{other.routes})"
        return f"{self.name}→{other.name}"


@dataclass(slots=True, frozen=True)
class ODPair:
    origin: TripEnd
    destination: TripEnd
    riders: float
    # Both ends served by the comparison's routes.
    # The detailed tables are scoped to these
    # (see `comparison_table_markdown`);
    # the CSV keeps every row, with this column to filter on.
    both_ends: bool
    # Of those, through the comparison's junction, if it has one (see `JUNCTIONS`).
    through: bool
    one_seat: bool
    # `NO_WALK` when `one_seat`, there being no walk to model then.
    walk: Walk

    @property
    def ends(self) -> tuple[TripEnd, TripEnd]:
        return self.origin, self.destination

    @property
    def dist_label(self) -> str:
        """How far the walk is, empty where there is none to make."""
        return "" if self.one_seat else f"{self.walk.dist_m:.0f}m"

    @property
    def walk_label(self) -> str:
        """The station the walk reaches, and which end of the trip it is
        at, empty where there is none to make.

        This names the station at the far side of the walk,
        which is what a rider needs to know.
        It is tagged with the end of the trip (`origin` or `dest`)
        instead of an arrow,
        so it reads the same whichever direction the row is written in.
        """
        if self.one_seat:
            return ""
        end = "origin" if self.walk.at_origin else "dest"
        return f"{end}: {self.walk.station}"

    @property
    def outcome(self) -> Outcome:
        """What this scenario leaves the pair's riders with."""
        if self.one_seat:
            return Outcome.DIRECT
        return Outcome.CLOSE if self.walk.close else Outcome.FAR

    @classmethod
    def csv_fields(cls) -> list[str]:
        """The columns `csv_row` produces, in its order."""
        return [
            name
            for fld in fields(cls)
            for name in (
                [f"{fld.name}_{nested.name}" for nested in fields(fld.type)]
                if is_dataclass(fld.type)
                else [fld.name]
            )
        ]

    @property
    def csv_row(self) -> dict[str, Any]:
        """One flat row: a CSV column can't hold a nested `TripEnd` or
        `Walk`, so each one's fields are inlined under the field's own
        name as a prefix (`origin_id`, `walk_dist_m`).

        Without the prefix, flattening would lose information:
        `at_origin` means nothing next to an `origin_id` column,
        and a column named `station` doesn't say which end it is.
        """
        row: dict[str, Any] = {}
        for name, value in asdict(self).items():
            if isinstance(value, dict):
                row |= {f"{name}_{nested}": v for nested, v in value.items()}
            else:
                row[name] = value
        return row


class Outcome(StrEnum):
    """What a scenario leaves a rider with.

    There are three states, not two.
    Replacing a one-seat ride with a 200m walk
    and losing it outright
    lower the direct count equally,
    but are very different for a rider.
    So the comparison reports how riders move between states,
    not just one signed number.
    """

    DIRECT = "direct"
    CLOSE = "close"
    FAR = "far"

    @property
    def effective(self) -> bool:
        """Whether this counts as an effective one-seat ride."""
        return self is not Outcome.FAR


# One row of the OD extract, with its two complex ids replaced by complexes.
# The parquet file has only ids, and `resolve_pairs` looks them up,
# so later code never needs a map from id to complex.
type ODRow = tuple[Complex, Complex, float]


def resolve_pairs(
    rows: list[tuple[int, int, float]],
    complexes_by_id: ComplexesById,
    complexes_path: Path,
) -> list[ODRow]:
    """The extract's pairs with their ids looked up.

    This doesn't check that each complex is in the complex file.
    A missing id resolves to a `MissingComplex`,
    which raises as soon as a scenario reads one of its fields.
    An id past the last one in the file can't be indexed at all,
    so that `IndexError` is caught here and reported,
    instead of testing every pair for it.
    """
    try:
        return [
            (complexes_by_id[origin_id], complexes_by_id[dest_id], riders)
            for origin_id, dest_id, riders in rows
        ]
    except IndexError:
        past_end = next(
            complex_id
            for origin_id, dest_id, _ in rows
            for complex_id in (origin_id, dest_id)
            if complex_id >= len(complexes_by_id)
        )
        raise MissingComplexError(
            f"station complex {past_end} not found in "
            f"{complexes_path}; refetch station reference data with "
            "`mta-od-data fetch od --force-stations`"
        ) from None


@dataclass(slots=True, frozen=True, eq=False)
class Walks:
    """One run's station data, everything measuring a walk needs
    that a scenario doesn't supply.

    `for_scenario` combines it with a scenario,
    which says which stations serve which routes.
    Both are needed to measure a walk.

    `eq=False` so both these classes hash by identity, which their
    `@cache`d methods need: the fields are dicts and lists, and a
    field-by-field hash of a station table would be neither cheap nor
    possible.
    """

    stations: list[Station]
    complex_stations: ComplexStations
    close_threshold_m: float

    def for_scenario(self, scenario: Scenario) -> ScenarioWalks:
        return ScenarioWalks(walks=self, scenario=scenario)


@dataclass(slots=True, frozen=True, eq=False)
class ScenarioWalks:
    """How far a rider without a one-seat ride would have to walk under
    one scenario, and so whether the trip is still effectively one.

    There is one of these per scenario,
    because a scenario changes which stations serve a corridor.
    A lookup shared between scenarios
    would answer with today's routes for all of them.
    The caches below are also per scenario, since `self` is part of every key.
    """

    walks: Walks
    scenario: Scenario

    @property
    def complex_stations(self) -> ComplexStations:
        return self.walks.complex_stations

    @cache  # noqa: B019  (see `corridor_stations`)
    def routes_by_complex(self) -> dict[Complex, Routes]:
        """Every complex's routes under this scenario, worked out once.

        `Scenario.routes_of` is a dict lookup and a set intersection,
        and `classify` calls it twice per OD pair.
        For three scenarios over 250k pairs,
        that would be 780k calls for 445 distinct answers.
        """
        return {
            complex: self.scenario.routes_of(complex)
            for complex in self.complex_stations.by_complex
        }

    @cache  # noqa: B019  (see `corridor_stations`)
    def ends_by_complex(self) -> dict[Complex, TripEnd]:
        """How every complex is labelled under this scenario, worked out once.

        A complex's narrowed station name and route list
        don't change within a scenario,
        and `classify` needs them for both ends of every OD pair.
        That would be another 780k calls for 445 answers,
        each sorting and joining a set of routes.

        These are `TripEnd`s rather than two strings,
        since a row needs a `TripEnd`, and its `id` is the complex's.
        """
        return {
            complex: TripEnd(
                id=complex.complex_id,
                station=self.complex_stations.name(complex, routes),
                routes=",".join(sorted(routes)),
            )
            for complex, routes in self.routes_by_complex().items()
        }

    # B019: `cache` on a method stores its entries on the *function*,
    # with `self` as part of the key,
    # so every `ScenarioWalks` ever built stays in memory
    # with its measurements until the process ends.
    # That is fine for a command, which classifies each scenario once and exits.
    # A long-running caller comparing many scenarios
    # would grow this without limit, and should use its own cache.
    @cache  # noqa: B019
    def corridor_stations(self, corridor_routes: Routes) -> list[Station]:
        """The stations a rider could board this corridor at,
        under this scenario.

        These are stations, not complexes.
        The distance is measured to a station's own coordinates,
        and one complex can contain physically separate stations.
        Times Sq-42 St and 42 St-Port Authority Bus Terminal are 200m apart,
        so giving every station in a complex all of the complex's routes
        could understate a walk by that much.
        """
        return [
            station
            for station in self.walks.stations
            if self.scenario.routes_at(station) & corridor_routes
        ]

    @cache  # noqa: B019  (see `corridor_stations`)
    def corridor_points(self, complex: Complex) -> tuple[Station, ...]:
        """The stations in this complex to measure a rider's walk from.

        Only the stations that serve one of the comparison's routes.
        A rider walking to or from Times Sq for the N,Q,R
        is at its Broadway station.
        Including the 7 station, 386m away,
        would measure a walk they don't make.
        The row's label narrows the name the same way:
        `Times Sq-42 St (N,Q,R)`.

        If no station here serves a comparison route,
        all of the complex's stations are used.
        Such a complex is in a pair only because of the other end,
        and nothing more precise is known about where its riders are.
        """
        stations = self.complex_stations.by_complex[complex]
        on_corridor = tuple(
            station for station in stations if self.scenario.routes_at(station)
        )
        return on_corridor or stations

    @cache  # noqa: B019  (see `corridor_stations`)
    def min_dist_to_route(
        self, complex: Complex, route: str
    ) -> tuple[float, Station] | None:
        """The nearest station where this route stops, and the distance to it.

        `None` when the route stops nowhere under this scenario,
        e.g. a synthetic route no scenario uses yet,
        or a route that every scenario in the comparison removes.
        """
        candidates = self.corridor_stations(frozenset({route}))
        if not candidates:
            return None

        distance = self.complex_stations.distance
        # By distance alone: two stations exactly as far away would
        # otherwise be compared as `Station`s, which don't order.
        return min(
            (
                (distance(here, station), station)
                for here in self.corridor_points(complex)
                for station in candidates
            ),
            key=itemgetter(0),
        )

    @cache  # noqa: B019  (see `corridor_stations`)
    def min_dist_to_corridor(
        self, complex: Complex, corridor_routes: Routes
    ) -> tuple[float, Station] | None:
        """The nearest station a rider could board this corridor at.

        The nearest station on a set of routes
        is the closest of each route's own nearest station.
        So the search is cached per (station, route), a few thousand searches.
        Caching it per set of routes would search again
        for every combination of routes the scenarios put on a station.

        `None` when there is nothing to measure to:
        either `corridor_routes` is empty,
        because the station at the other end of the trip
        has none of the comparison's routes,
        or none of these routes stops anywhere.
        The caller decides what that means.
        """
        # Sorted, so which of two equally distant stations wins doesn't
        # depend on a `frozenset`'s iteration order.
        measured = [
            nearest
            for route in sorted(corridor_routes)
            if (nearest := self.min_dist_to_route(complex, route)) is not None
        ]
        return min(measured, key=itemgetter(0)) if measured else None

    def shortest_walk(
        self,
        origin: Complex,
        dest: Complex,
        origin_routes: Routes,
        dest_routes: Routes,
    ) -> Walk:
        """The shorter of the two walks that would turn this trip into a
        one-seat ride.

        A rider can do this in either of two ways:

        - walk at the destination end: ride a route from the origin
          to its station nearest the destination, and walk from there;
        - walk at the origin end: walk to the nearest station served
          by a route that reaches the destination, and ride that.

        Taking the shorter of the two makes the result symmetric:
        `A -> B` and `B -> A` offer the same two walks,
        so they must be classified the same way.
        """
        options = [
            (self.min_dist_to_corridor(dest, origin_routes), False),
            (self.min_dist_to_corridor(origin, dest_routes), True),
        ]
        measured = [
            (*best, at_origin) for best, at_origin in options if best is not None
        ]
        if not measured:
            # Neither end has one of the comparison's routes
            # *under this scenario*,
            # so no walk would make the trip a one-seat ride.
            # `NO_WALK` classifies it as `far`.
            #
            # This can happen, and isn't a scoping bug.
            # A pair is fetched if either end is in `scope_ids`,
            # which combines every scenario,
            # but routes are per scenario.
            # A scenario can remove every comparison route from a station,
            # and then a trip from there to a station off those routes
            # has nothing to measure at either end.
            return NO_WALK

        # Keyed on the distance alone: two equal walks would otherwise
        # be compared by the `Station` beside it, which doesn't order.
        dist_m, station, walk_at_origin = min(measured, key=itemgetter(0))
        return Walk(
            close=dist_m <= self.walks.close_threshold_m,
            dist_m=dist_m,
            station=self.ends_by_complex()[station.complex].name,
            at_origin=walk_at_origin,
        )

    def classify(
        self,
        *,
        pairs: list[ODRow],
        scope: frozenset[Complex],
        junction: Junction | None,
    ) -> ScenarioResult:
        rows: list[ODPair] = []
        routes_by_complex = self.routes_by_complex()
        ends_by_complex = self.ends_by_complex()
        for origin, dest, riders in pairs:
            effective_origin_routes = routes_by_complex[origin]
            effective_dest_routes = routes_by_complex[dest]
            one_seat = bool(effective_origin_routes & effective_dest_routes)

            walk = (
                NO_WALK
                if one_seat
                else self.shortest_walk(
                    origin,
                    dest,
                    effective_origin_routes,
                    effective_dest_routes,
                )
            )

            both_ends = origin in scope and dest in scope
            rows.append(
                ODPair(
                    origin=ends_by_complex[origin],
                    destination=ends_by_complex[dest],
                    riders=riders,
                    both_ends=both_ends,
                    through=both_ends
                    and junction is not None
                    and junction.crossed_by(origin, dest),
                    one_seat=one_seat,
                    walk=walk,
                )
            )

        result = ScenarioResult.of(self.scenario, rows)
        if not result.overall.total:
            raise ScenarioError(
                f"scenario {self.scenario.name!r}: no ridership among the fetched "
                f"origin/destination pairs, nothing to classify (check "
                f"the selected scenarios' routes and the day filter)"
            )
        return result


@dataclass(slots=True, frozen=True)
class RiderStats:
    """How many riders in a set of pairs get a one-seat or close one-seat ride.
    Used both for the whole comparison and for its both-ends subset."""

    total: float
    one_seat: float
    close: float

    @classmethod
    def of(cls, rows: Sequence[ODPair]) -> RiderStats:
        """Summed in row order.
        Every scenario classifies the same pairs in the same order,
        so two scenarios' totals differ only where their classifications do,
        and never because the floats were added in a different order."""
        return cls(
            total=sum(row.riders for row in rows),
            one_seat=sum(row.riders for row in rows if row.one_seat),
            # `NO_WALK.close` is false, so a one-seat ride,
            # which has no walk to be close, never lands in both.
            close=sum(row.riders for row in rows if row.walk.close),
        )

    @property
    def effective(self) -> float:
        return self.one_seat + self.close

    def pct(self, riders: float) -> float:
        # `Scenario.classify` raises before building a `ScenarioResult`
        # with no riders at all, but the both-ends subset of a category
        # whose routes share no station can legitimately be empty.
        if not self.total:
            return 0.0
        return 100 * riders / self.total

    def level(self, value: float) -> str:
        """One markdown cell: riders and their share of this total."""
        return f"{value:,.0f} ({self.pct(value):.1f}%)"

    def delta(self, value: float, base: float | None) -> str:
        """How `value` differs from `base`, empty where there is none.

        The change gets its own cell instead of following the level,
        so that each column holds one kind of number.
        Levels line up down the table,
        and the baseline row, which has no change, leaves a blank cell.
        """
        if base is None:
            return ""
        # The percentage of the change, not the change in percentage.
        # The two are equal, since every scenario classifies the same pairs
        # and so has the same total.
        change = value - base
        return f"{change:+,.0f} ({self.pct(change):+.1f}%)"

    def markdown_row(self, label: str, baseline: RiderStats | None = None) -> str:
        """`baseline` adds each column's change from it,
        so the reader doesn't have to subtract.
        It is `None` for the baseline's own row."""
        against: tuple[float | None, ...] = (
            (None, None, None)
            if baseline is None
            else (baseline.one_seat, baseline.close, baseline.effective)
        )
        return table_row(
            label,
            f"{self.total:,.0f}",
            *(
                cell
                for value, base in zip(
                    (self.one_seat, self.close, self.effective), against, strict=True
                )
                for cell in (self.level(value), self.delta(value, base))
            ),
        )

    def summary_line(self, label: str) -> str:
        return (
            f"  {label:<55} total={self.total:>9,.0f}  "
            f"direct={self.one_seat:>8,.0f} ({self.pct(self.one_seat):5.1f}%)  "
            f"close={self.close:>7,.0f}  "
            f"effective={self.effective:>8,.0f} ({self.pct(self.effective):5.1f}%)"
        )

    def print_lines(self, *, close_threshold_m: float) -> None:
        print(f"Total riders: {self.total:,.0f}")
        print(
            f"One-seat:              {self.one_seat:>12,.0f} "
            f"({self.pct(self.one_seat):5.1f}%)"
        )
        print(
            f"Close one-seat (within {close_threshold_m:.0f}m): "
            f"{self.close:>12,.0f} ({self.pct(self.close):5.1f}%)"
        )
        print(
            f"Effective one-seat:    {self.effective:>12,.0f} "
            f"({self.pct(self.effective):5.1f}%)"
        )


@dataclass(slots=True, frozen=True)
class TripEndStats:
    """One station as an origin or as a destination,
    summed over every trip with the other end at any station.
    Both cases have the same shape,
    since a pair's classification counts at both of its ends."""

    name: str
    stats: RiderStats

    @classmethod
    def by_station(
        cls, rows: list[ODPair], end: Callable[[ODPair], TripEnd]
    ) -> dict[int, TripEndStats]:
        """Every station `end` picks out, keyed by complex.

        The keys are in order of first appearance in `rows`,
        which decides the order of tied stations in the report
        (see the `ORDER BY` in the query that fetches the pairs).
        """
        by_station: defaultdict[int, list[ODPair]] = defaultdict(list)
        for row in rows:
            by_station[end(row).id].append(row)
        return {
            station_id: cls(
                # Use the same labels as the pair rows.
                # Listing every real route here
                # (`Times Sq-42 St/PABT (1,2,3,7,A,C,E,N,Q,R,S,W)`)
                # would name a station two ways in one report,
                # with routes no row is about.
                name=end(station_rows[0]).name,
                stats=RiderStats.of(station_rows),
            )
            for station_id, station_rows in by_station.items()
        }


@dataclass(slots=True, frozen=True)
class SymmetricPair:
    """Both directions of one station pair, as a single row.

    A swap changes a trip the same way whichever way it runs.
    Listing A->B and B->A separately
    would spend two of the top N rows on the same fact,
    and push another pair out of the table.

    Every classification here is symmetric--`one_seat` because a shared
    route is a shared route, `close`/`dist_m` because a rider can walk
    at either end (see `ScenarioWalks`)--so the two directions differ
    only in their rider counts, and `forward`'s classification stands
    for the pair.

    `forward` is the busier direction, so the arrow points the way most
    riders travel; `reverse` is `None` for a pair the data only has one
    way round, and for a trip that starts and ends at one complex.
    """

    forward: ODPair
    reverse: ODPair | None

    @property
    def riders(self) -> float:
        return self.forward.riders + (
            self.reverse.riders if self.reverse is not None else 0.0
        )

    @classmethod
    def group(cls, rows: list[ODPair]) -> list[SymmetricPair]:
        by_ends: defaultdict[frozenset[int], list[ODPair]] = defaultdict(list)
        for row in rows:
            by_ends[frozenset(e.id for e in row.ends)].append(row)

        pairs: list[SymmetricPair] = []
        for directions in by_ends.values():
            forward, *rest = sorted(directions, key=attrgetter("riders"), reverse=True)
            pairs.append(cls(forward=forward, reverse=rest[0] if rest else None))
        return pairs


@dataclass(slots=True, frozen=True, eq=False)
class ScenarioResult:
    scenario: Scenario
    overall: RiderStats
    # Pairs with both ends on the comparison's routes, a subset of `overall`.
    # These are the trips the routes could carry from start to finish.
    # Trips with only one end on the routes don't dilute a swap's effect here.
    both_ends: RiderStats
    # Those of `both_ends` through the comparison's junction, if it has one.
    through: RiderStats
    rows: list[ODPair]
    origin_stats: dict[int, TripEndStats]
    destination_stats: dict[int, TripEndStats]

    @classmethod
    def of(cls, scenario: Scenario, rows: list[ODPair]) -> ScenarioResult:
        """Every number in a result is computed from its rows.
        `classify` builds the rows and this counts them,
        instead of one pass keeping six running totals in step."""
        # Station totals use both-ends rows only, like the tables they feed.
        # A station off the comparison's routes has no one-seat riders,
        # so it would only add rows reading 0.0%.
        both_ends = [row for row in rows if row.both_ends]
        return cls(
            scenario=scenario,
            overall=RiderStats.of(rows),
            both_ends=RiderStats.of(both_ends),
            through=RiderStats.of([row for row in both_ends if row.through]),
            rows=rows,
            origin_stats=TripEndStats.by_station(both_ends, lambda row: row.origin),
            destination_stats=TripEndStats.by_station(
                both_ends, lambda row: row.destination
            ),
        )

    def write_csv(self, path: Path) -> None:
        with path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=ODPair.csv_fields())
            writer.writeheader()
            writer.writerows(r.csv_row for r in self.rows)
        print(f"\nWrote {len(self.rows):,} rows to {path}")

    def print_headline(self, *, close_threshold_m: float) -> None:
        print(f"\n=== Scenario: {self.scenario.name} ===")
        print("Both ends on the comparison's routes:")
        self.both_ends.print_lines(close_threshold_m=close_threshold_m)
        print("Either end on the comparison's routes:")
        self.overall.print_lines(close_threshold_m=close_threshold_m)

    def render_markdown(
        self,
        *,
        show_label: bool,
        close_threshold_m: float,
        top_n: int,
        csv_out: Path | None,
        transitions: Transitions | None = None,
    ) -> str:
        h2 = "###" if show_label else "##"
        t = self.both_ends
        lines: list[str] = [f"## {self.scenario.name}", ""] if show_label else []

        # Only without a comparison table above, which says all of this
        # for every scenario at once.
        if not show_label:
            lines += [
                f"{h2} Headline Numbers",
                "",
                f"- Total: {t.total:,.0f} riders",
                f"- One-seat: {t.pct(t.one_seat):.1f}% ({t.one_seat:,.0f})",
                f"- Close one-seat: {t.pct(t.close):.1f}% "
                f"({t.close:,.0f}), with a walk of "
                f"{close_threshold_m:.0f}m or less at one end",
                f"- Effective one-seat: {t.pct(t.effective):.1f}% ({t.effective:,.0f})",
                f"- Either end on the routes: {self.overall.total:,.0f} "
                f"riders, of which {self.overall.pct(self.overall.effective):.1f}% "
                f"have an effective one-seat ride",
                "",
            ]

        if transitions is not None:
            lines.append(
                transitions.markdown(
                    h2=h2, top_n=top_n, close_threshold_m=close_threshold_m
                )
            )

        lines += [f"{h2} Top {top_n} Origin/Destination Pairs", ""]
        pairs: list[str] = [
            "These pairs have both ends on the comparison's routes. Each row "
            "adds up the riders in both directions between two stations, and "
            "is written in the busier direction. The other columns are the "
            "same in both directions. `% Total` is the pair's share of all "
            "riders with both ends on these routes. `Type` is `1-seat` for a "
            "one-seat ride and `xfer` for a trip that needs a transfer. For a "
            "transfer, `Close?` says whether it is a close one-seat ride "
            "(`close`) or not (`far`), `Dist` is the length of the shorter "
            "walk, and `Walk` says whether that walk is at the origin or the "
            "destination and names the station at the other end of the walk.",
            "",
            "| # | Riders | % Total | Type | Close? | Dist | Walk | "
            "Origin ↔ Destination |",
            table_rule("rrrllrll"),
        ]

        both_ends_rows = [r for r in self.rows if r.both_ends]
        top_pairs = sorted(
            SymmetricPair.group(both_ends_rows), key=attrgetter("riders"), reverse=True
        )[:top_n]
        for i, pr in enumerate(top_pairs, 1):
            fwd = pr.forward
            pairs.append(
                table_row(
                    str(i),
                    f"{pr.riders:,.0f}",
                    f"{self.both_ends.pct(pr.riders):.2f}%",
                    "1-seat" if fwd.one_seat else "xfer",
                    "" if fwd.one_seat else ("close" if fwd.walk.close else "far"),
                    fwd.dist_label,
                    fwd.walk_label,
                    f"{fwd.origin.name} ↔ {fwd.destination.name}",
                )
            )
        pairs.append("")
        # Collapsed, since this is detail behind the sections above.
        # The heading stays outside, so the report's outline still lists it.
        lines += collapsed(f"Show {top_n} Rows", pairs)

        # There are separate origin and destination tables,
        # because they total different sets of trips.
        # A station's one-seat share as an origin
        # can differ from its share as a destination.
        for label, end, stats in (
            ("origin", "destinations", self.origin_stats),
            ("destination", "origins", self.destination_stats),
        ):
            lines += [
                f"{h2} Top {top_n} {label.capitalize()} Stations, "
                f"Summed across All {end.capitalize()}",
                "",
            ]
            section = [
                "These are riders with both ends on the comparison's routes. "
                "`1-Seat %` is the share of them with a one-seat ride, and "
                "`Effective %` the share with an effective one-seat ride.",
                "",
                f"| Riders | 1-Seat % | Effective % | {label.capitalize()} |",
                table_rule("rrrl"),
            ]
            top = sorted(stats.values(), key=attrgetter("stats.total"), reverse=True)
            for e in top[:top_n]:
                section.append(
                    table_row(
                        f"{e.stats.total:,.0f}",
                        f"{e.stats.pct(e.stats.one_seat):.1f}%",
                        f"{e.stats.pct(e.stats.effective):.1f}%",
                        e.name,
                    )
                )
            section.append("")
            lines += collapsed(f"Show {top_n} Rows", section)

        if csv_out:
            lines.append(
                f"_`{csv_out}` has the full data, not just the top {top_n}: "
                f"one row per direction for every origin/destination pair with "
                f"either end on the routes. The tables above use only the rows "
                f"where its `both_ends` column is true._"
            )
            lines.append("")
        return "\n".join(lines)


@dataclass(slots=True, frozen=True)
class Change:
    """One station pair whose outcome a scenario changes."""

    before: Outcome
    after: Outcome
    # Classified under the scenario, so its distance is the walk a rider
    # would face *after* the change.
    pair: SymmetricPair
    # `origin ↔ destination` as the baseline names them.
    label: str


# Every way an outcome can change, in the matrix's order:
# first the old outcome, then the new one.
TRANSITIONS = tuple(
    (before, after) for before in Outcome for after in Outcome if before is not after
)


@dataclass(slots=True, frozen=True)
class StationChanges:
    """What a scenario does at one station, over every changed pair with
    an end there.

    A changed pair counts at both of its ends,
    so these add up to twice the changed riders in the matrix.
    """

    # As the baseline names it, carrying what the scenario does to it,
    # like the ends of a changed pair (`Kings Hwy (B→N,Q)`).
    label: str
    riders: dict[tuple[Outcome, Outcome], float]

    @property
    def total(self) -> float:
        return sum(self.riders.values())

    @property
    def magnitude(self) -> float:
        """How much `net` is worth, whichever way it went.

        The table sorts on this.
        A station where 5,000 riders lose their one-seat ride
        matters as much as one where 5,000 gain it,
        but sorting by `net` would put one of them last.
        """
        return abs(self.net)

    @property
    def net(self) -> float:
        """Riders who gain an effective one-seat ride here, less those
        who lose one."""
        return sum(
            value if after.effective else -value
            for (before, after), value in self.riders.items()
            if before.effective is not after.effective
        )


@dataclass(slots=True, frozen=True)
class Transitions:
    """How riders' outcomes under one scenario compare with those under another.

    Both scenarios classify the same `pairs` list in the same order,
    so the two `rows` lists are positionally aligned
    and a transition is a zip, not a join.
    """

    baseline_name: str
    scenario_name: str
    riders: dict[tuple[Outcome, Outcome], float]
    # Every both-ends rider, what each cell is a share of.
    total: float
    # The pairs that moved, most riders first.
    changed: list[Change]
    # The stations they moved at, most riders first.
    stations: list[StationChanges]

    @classmethod
    def between(cls, baseline: ScenarioResult, result: ScenarioResult) -> Transitions:
        riders: defaultdict[tuple[Outcome, Outcome], float] = defaultdict(float)
        changed_rows: list[tuple[Outcome, Outcome, ODPair]] = []
        baseline_labels: dict[tuple[int, int], str] = {}
        end_labels: dict[int, str] = {}
        for before_pair, after_pair in zip(baseline.rows, result.rows, strict=True):
            assert [e.id for e in before_pair.ends] == [
                e.id for e in after_pair.ends
            ], "scenario rows are not aligned"
            if not before_pair.both_ends:
                continue
            before = before_pair.outcome
            after = after_pair.outcome
            riders[before, after] += after_pair.riders
            if before is not after:
                changed_rows.append((before, after, after_pair))
                for before_end, after_end in zip(
                    before_pair.ends, after_pair.ends, strict=True
                ):
                    end_labels[after_end.id] = before_end.label(after_end)
                baseline_labels[after_pair.origin.id, after_pair.destination.id] = (
                    " ↔ ".join(
                        before_end.label(after_end)
                        for before_end, after_end in zip(
                            before_pair.ends, after_pair.ends, strict=True
                        )
                    )
                )

        # Both directions are combined, as in the pair tables,
        # so rows in the two tables correspond one to one.
        by_transition: defaultdict[tuple[Outcome, Outcome], list[ODPair]] = defaultdict(
            list
        )
        for before, after, pair in changed_rows:
            by_transition[before, after].append(pair)
        changed = [
            Change(
                before=before,
                after=after,
                pair=symmetric,
                # Named as today's routes name it, which is how a reader
                # knows the pair. Labelling a `was direct` row
                # with only the scenario's routes
                # would claim a one-seat ride between two route sets
                # that share no route.
                # Each end also shows what the scenario changes (`8 Av (N->B)`).
                label=baseline_labels[
                    symmetric.forward.origin.id,
                    symmetric.forward.destination.id,
                ],
            )
            for (before, after), pairs in by_transition.items()
            for symmetric in SymmetricPair.group(pairs)
        ]

        changed.sort(key=attrgetter("pair.riders"), reverse=True)

        by_station: defaultdict[int, defaultdict[tuple[Outcome, Outcome], float]] = (
            defaultdict(lambda: defaultdict(float))
        )
        for change in changed:
            # A set, so a trip that starts and ends at one complex
            # counts there once rather than twice.
            for end_id in {end.id for end in change.pair.forward.ends}:
                by_station[end_id][change.before, change.after] += change.pair.riders
        stations = sorted(
            (
                StationChanges(label=end_labels[station_id], riders=dict(moved))
                for station_id, moved in by_station.items()
            ),
            # Sorted by the net effect, not by how many riders change.
            # A station whose riders only move between `direct` and `close`
            # keeps them all effective, so it has a net of zero.
            # Stations with equal nets are sorted by `total`.
            key=attrgetter("magnitude", "total"),
            reverse=True,
        )

        return cls(
            baseline_name=baseline.scenario.name,
            scenario_name=result.scenario.name,
            # A plain `dict`, so that reading a missing cell doesn't create it.
            riders=dict(riders),
            total=sum(riders.values()),
            changed=changed,
            stations=stations,
        )

    def cell(self, before: Outcome, after: Outcome) -> float:
        return self.riders.get((before, after), 0.0)

    def pct(self, riders: float) -> str:
        """A percentage of the same both-ends total the comparison table uses,
        so matrix cells and table columns can be compared."""
        if not self.total:
            return "0.0%"
        return f"{100 * riders / self.total:.1f}%"

    @property
    def gained(self) -> float:
        return sum(
            v
            for (before, after), v in self.riders.items()
            if not before.effective and after.effective
        )

    @property
    def lost(self) -> float:
        return sum(
            v
            for (before, after), v in self.riders.items()
            if before.effective and not after.effective
        )

    @property
    def net(self) -> float:
        return self.gained - self.lost

    def markdown(self, *, h2: str, top_n: int, close_threshold_m: float) -> str:
        order = list(Outcome)
        lines = [
            f"{h2} What Changed, against {self.baseline_name}",
            "",
            f"This table covers all {self.total:,.0f} riders with both ends "
            f"on the comparison's routes. Rows (**was**) are what "
            f"{self.baseline_name} gives them, and columns (**now**) what "
            f"{self.scenario_name} would. Each cell is a number of riders and "
            f"its share of that total. Riders on the diagonal keep the same "
            f"outcome, and the other cells are the whole effect of the swap. "
            f"`direct` is a one-seat ride, `close` is a close one-seat ride "
            f"(a walk of {close_threshold_m:.0f}m or less), and `far` is "
            f"neither. Below the table, `Gained` counts riders who go from "
            f"`far` to `direct` or `close`, `Lost` counts those who go the "
            f"other way, and `Net` is the difference.",
            "",
            # Each label says `was` or `now`, so no corner cell
            # has to name the two axes.
            # The changed-pairs table below uses the same two words.
            "| Riders | " + " | ".join(f"now {o}" for o in order) + " |",
            table_rule("l" + "r" * len(order)),
        ]
        for before in order:
            lines.append(
                table_row(
                    f"**was {before}**",
                    *(
                        f"{self.cell(before, after):,.0f} "
                        f"({self.pct(self.cell(before, after))})"
                        for after in order
                    ),
                )
            )
        # Gains and losses of an effective one-seat ride,
        # as the paragraph above the matrix explains.
        lines += [
            "",
            f"- Gained: {self.gained:,.0f} ({self.pct(self.gained)})",
            f"- Lost: {self.lost:,.0f} ({self.pct(self.lost)})",
            f"- Net: {self.net:+,.0f} ({self.pct(self.net)})",
            "",
        ]

        if self.changed:
            lines += [
                f"{h2} Biggest Changes, against {self.baseline_name}",
                "",
                f"These are the {top_n} station pairs with the most riders "
                f"among those whose outcome changes, with both directions "
                f"added together. Where a station's routes change, it shows "
                f"the routes it loses (or all its routes, if it loses none), "
                f"an arrow, and its routes under {self.scenario_name}. "
                f"Otherwise it shows its routes today. `Dist` and `Walk` "
                f"describe the walk under {self.scenario_name}, as in the "
                f"pairs table below.",
                "",
                "| # | Riders | Was | Now | Dist | Walk | Origin ↔ Destination |",
                table_rule("rrllrll"),
            ]
            for i, change in enumerate(self.changed[:top_n], 1):
                fwd = change.pair.forward
                lines.append(
                    table_row(
                        str(i),
                        f"{change.pair.riders:,.0f}",
                        str(change.before),
                        str(change.after),
                        fwd.dist_label,
                        fwd.walk_label,
                        change.label,
                    )
                )
            lines.append("")

        if self.stations:
            lines += [
                f"{h2} Biggest Changes by Station, against {self.baseline_name}",
                "",
                f"This table adds up all the changed pairs by station. A "
                f"pair counts at both of its ends, so across all stations "
                f"`Riders` comes to twice the riders who change outcome in the "
                f"matrix. `Net` is the riders here who gain an effective "
                f"one-seat ride minus those who lose one, counting both "
                f"directions. The top {top_n} stations are ranked by the size "
                f"of `Net`, whether it is a gain or a loss. Riders who only "
                f"move between `direct` and `close` still have an effective "
                f"one-seat ride, so they don't count toward `Net`.",
                "",
                "| # | Riders | Net | "
                + " | ".join(f"{before}→{after}" for before, after in TRANSITIONS)
                + " | Station |",
                table_rule("rr" + "r" * (1 + len(TRANSITIONS)) + "l"),
            ]
            for i, station in enumerate(self.stations[:top_n], 1):
                lines.append(
                    table_row(
                        str(i),
                        f"{station.total:,.0f}",
                        # Signed, except for zero, which a station gets
                        # if its riders only move between `direct` and `close`.
                        f"{station.net:+,.0f}" if station.net else "0",
                        *(
                            f"{moved:,.0f}" if (moved := station.riders.get(t)) else ""
                            for t in TRANSITIONS
                        ),
                        station.label,
                    )
                )
            lines.append("")
        return "\n".join(lines)


@dataclass(slots=True, frozen=True)
class ScenarioComparison:
    """The scenarios to compare, and the routes to compare them over.

    `routes` combines the routes of all the selected scenarios,
    and applies to every scenario alike.
    Scenarios classified over different routes aren't comparable:
    the station complexes in scope are combined either way,
    so a scenario with fewer routes would count the others' riders in its total
    without ever giving them a one-seat ride."""

    routes: Routes
    scenarios: list[Scenario]
    # The categories these scenarios were selected from, in file order.
    # The report's title uses them:
    # "F/M Swap" says which junction is being compared,
    # which the list of routes doesn't.
    categories: tuple[str, ...]

    @property
    def junction(self) -> Junction | None:
        """The one junction every scenario here is about, if there is one.
        With two categories, a trip through one junction
        isn't necessarily through the other."""
        if len(self.categories) != 1:
            return None
        return JUNCTIONS.get(self.categories[0])

    def classify(
        self,
        *,
        pairs: list[ODRow],
        scope: frozenset[Complex],
        walks: Walks,
    ) -> ScenarioComparisonResult:
        return ScenarioComparisonResult(
            comparison=self,
            results=[
                walks.for_scenario(scenario).classify(
                    pairs=pairs, scope=scope, junction=self.junction
                )
                for scenario in self.scenarios
            ],
        )


@dataclass(slots=True, frozen=True, eq=False)
class ScenarioComparisonResult:
    """Every scenario in a `ScenarioComparison`,
    classified over the same OD pairs.

    `eq=False` so this and its `ScenarioResult`s hash by identity,
    which `transitions`' cache keys on."""

    comparison: ScenarioComparison
    results: list[ScenarioResult]

    @property
    def baseline(self) -> ScenarioResult:
        """Today's routing, which every change is reported against.
        `combine_scenarios` puts `CURRENT` first in every category's
        options, so the all-unchanged combination is the first result."""
        baseline = self.results[0]
        # Checked by its overrides, not its name, which is only a label.
        # Overriding nothing is what makes a scenario today's routing.
        assert not baseline.scenario.overrides, (
            f"expected an unchanged baseline first, got "
            f"{baseline.scenario.name!r} with "
            f"{len(baseline.scenario.overrides)} station(s) overridden"
        )
        return baseline

    # Building a `Transitions` reads both scenarios' rows
    # and regroups the pairs that changed,
    # and both the printed summary and the markdown need it.
    # It is cached rather than passed from one to the other,
    # since neither uses the other's output.
    @cache  # noqa: B019  (see `ScenarioWalks.corridor_stations`)
    def transitions(self, result: ScenarioResult) -> Transitions | None:
        """`None` for the baseline itself, which cannot differ from
        itself."""
        if result is self.baseline:
            return None
        return Transitions.between(self.baseline, result)

    @property
    def labelled(self) -> bool:
        """Whether output has to say which scenario it describes.
        With only one scenario, it doesn't,
        and there is no comparison table to write."""
        return len(self.results) > 1

    def csv_paths(self, csv_out: Path | None) -> list[Path | None]:
        """One path per scenario, suffixed to keep them apart,
        except for a lone scenario, which keeps `csv_out` itself."""
        if csv_out is None:
            return [None] * len(self.results)
        if not self.labelled:
            return [csv_out]
        return [suffixed_path(csv_out, r.scenario.slug()) for r in self.results]

    def print_summary(self, *, close_threshold_m: float) -> None:
        if not self.labelled:
            for result in self.results:
                result.print_headline(close_threshold_m=close_threshold_m)
            return
        print(
            f"\n=== Scenario comparison, both ends on the comparison's "
            f"routes (close one-seat: within {close_threshold_m:.0f}m) ==="
        )
        for r in self.results:
            print(r.both_ends.summary_line(r.scenario.name))
        print("\n=== Either end on the comparison's routes ===")
        for r in self.results:
            print(r.overall.summary_line(r.scenario.name))
        print(f"\n=== Effective one-seat against {self.baseline.scenario.name} ===")
        for r in self.results:
            t = self.transitions(r)
            if t is None:
                continue
            print(
                f"  {r.scenario.name:<55} gained={t.gained:>8,.0f}  "
                f"lost={t.lost:>8,.0f}  net={t.net:>+9,.0f}"
            )

    def write_csvs(self, csv_out: Path) -> None:
        for path, result in zip(self.csv_paths(csv_out), self.results, strict=True):
            assert path is not None
            result.write_csv(path)

    def comparison_table_markdown(
        self, *, close_threshold_m: float, evasion: float
    ) -> str:
        routes = ",".join(sorted(self.comparison.routes))
        header = (
            "| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | "
            "Effective 1-Seat | Δ |\n" + table_rule("l" + "r" * 7)
        )

        # The both-ends table comes first,
        # and the detailed tables below cover the same riders.
        # These are the trips the routes could carry from start to finish.
        # A trip with only one end on them can never be a one-seat ride,
        # since that needs a shared route, which puts both ends in scope,
        # so such trips only lower the percentages.
        #
        # The two are sibling `###` tables,
        # since they answer different questions
        # and neither is a part of the other's answer.
        lines = [
            "## Scenario Comparison",
            "",
            f"`Both Ends on the Comparison's Routes` shows what each "
            f"scenario does for the riders it could give a one-seat ride. "
            f"`Either End on the Comparison's Routes` adds riders with only "
            f"one end on those routes, to show the effect against every trip "
            f"that uses them at either end. In each table, the total number "
            f"of riders is the same under every scenario. `Direct 1-Seat` "
            f"counts one-seat rides, `Close 1-Seat` counts close one-seat "
            f"rides (a walk of {close_threshold_m:.0f}m or less), and "
            f"`Effective 1-Seat` counts both. Each `Δ` is the change from "
            f"{self.baseline.scenario.name}.",
            "",
            "### Both Ends on the Comparison's Routes",
            "",
            f"This table covers the {self.results[0].both_ends.total:,.0f} "
            f"riders whose origin *and* destination are served by {routes}. "
            f"These are the trips these routes could carry from start to "
            f"finish, including the many that keep a one-seat ride under every "
            f"scenario. Apart from the `Either End` table, every table in this "
            f"report covers only these riders, or some of them.",
            "",
            header,
        ]
        for r in self.results:
            lines.append(
                r.both_ends.markdown_row(
                    r.scenario.name,
                    None if r is self.baseline else self.baseline.both_ends,
                )
            )

        if (junction := self.comparison.junction) is not None:
            lines += [
                "",
                f"### Through {junction.name}",
                "",
                f"This table covers the {self.baseline.through.total:,.0f} of "
                f"those riders with one end {junction.past} and the other not, "
                f"so their trips go through the junction. `Kept` is a "
                f"scenario's effective one-seat riders as a percentage of "
                f"{self.baseline.scenario.name}'s. It is a net figure: riders "
                f"who gain an effective one-seat ride offset riders who lose "
                f"one.",
                "",
                "| Scenario | Total Riders | Direct 1-Seat | Δ | Close 1-Seat | Δ | "
                "Effective 1-Seat | Δ | Kept |",
                table_rule("l" + "r" * 8),
            ]
            for r in self.results:
                row = r.through.markdown_row(
                    r.scenario.name,
                    None if r is self.baseline else self.baseline.through,
                )
                kept = (
                    ""
                    if r is self.baseline
                    else f"{r.through.effective / self.baseline.through.effective:.1%}"
                )
                lines.append(row + table_row(kept).removeprefix("|"))
            net = "; ".join(
                f"{r.scenario.name}, "
                f"{(r.through.effective - base) / (1 - evasion):+,.0f}"
                for base in [self.baseline.through.effective]
                for r in self.results
                if r is not self.baseline
            )
            lines += [
                "",
                "The OD data counts only riders who paid. Including fare "
                f"evaders, at {evasion:.1%} (the average of the MTA's fare "
                f"evasion rates over these months), the changes in effective "
                f"one-seat riders through {junction.name} are: {net}.",
            ]

        lines += [
            "",
            "### Either End on the Comparison's Routes",
            "",
            f"This table covers the {self.results[0].overall.total:,.0f} "
            f"riders with *either* end served by {routes}, including everyone "
            f"in the `Both Ends` table. The added riders need a transfer under "
            f"every scenario, because one end of their trip has none of these "
            f"routes. Some of them have a close one-seat ride, and that can "
            f"differ between scenarios. These riders lower every percentage, "
            f"so a junction's effect looks much smaller against this total.",
            "",
            header,
        ]
        for r in self.results:
            lines.append(
                r.overall.markdown_row(
                    r.scenario.name,
                    None if r is self.baseline else self.baseline.overall,
                )
            )
        lines.append("")
        return "\n".join(lines)

    def render_markdown(
        self,
        *,
        preamble: str,
        close_threshold_m: float,
        evasion: float,
        top_n: int,
        csv_out: Path | None,
    ) -> str:
        sections = [
            preamble,
            *(
                [
                    self.comparison_table_markdown(
                        close_threshold_m=close_threshold_m, evasion=evasion
                    )
                ]
                if self.labelled
                else []
            ),
            *(
                result.render_markdown(
                    show_label=self.labelled,
                    close_threshold_m=close_threshold_m,
                    top_n=top_n,
                    csv_out=path,
                    transitions=self.transitions(result),
                )
                for result, path in zip(
                    self.results, self.csv_paths(csv_out), strict=True
                )
            ),
        ]
        return "\n---\n\n".join(sections)


def resolve_scenarios(
    *,
    categories: list[str],
    scenario_file: Path,
    station_index: StationIndex,
) -> ScenarioComparison:
    """The comparison for a `--category` selection,
    `CURRENT` among every category's options
    (see `ScenarioFile.combine_scenarios`)."""
    try:
        file = ScenarioFile.load(scenario_file, station_index)
    except FileNotFoundError as e:
        raise ScenarioError(f"missing required scenario file {scenario_file}") from e

    if not categories:
        available = ", ".join(sorted(c.name for c in file.categories)) or "none"
        raise ScenarioError(
            f"no --category selected: the scenarios to compare, and the "
            f"routes to compare them over, both come from one (available "
            f"in {scenario_file}: {available})"
        )
    selected = file.filter(frozenset(categories))
    return ScenarioComparison(
        routes=selected.routes,
        scenarios=selected.combine_scenarios([CURRENT]),
        # From the file rather than from `categories`, so the order is
        # the file's and the spelling is the file's, whatever order the
        # `--category` flags were passed in.
        categories=tuple(c.name for c in selected.categories),
    )


@app.command()
def deinterlining(
    ctx: Context,
    categories: Annotated[
        list[str] | None,
        Option(
            "--category",
            help=(
                "Select a category in --scenario-file (e.g. a junction's "
                "proposed swap directions). Required: both the scenarios "
                "to compare and the routes to compare them over come from "
                "it, with today's routing always included. Repeatable: "
                "with two or more, every scenario in each selected "
                "category runs combined with one from every other, and "
                "leaving a category unchanged is one of its options, so "
                "two categories with two scenarios each run nine "
                "combinations."
            ),
        ),
    ] = None,
    scenario_file: Annotated[
        Path,
        Option(
            help=(
                "A JSON file containing {category: [{'name': str, "
                "'description': str, 'routes': [route, ...], 'overrides': "
                "[{'line': str, 'add': [route, ...], 'remove': [route, "
                "...], 'stations': [station_name, ...]}, ...]}, ...]}. "
                "Each override group applies the same add/remove to every "
                "station listed. 'routes' must include every route the "
                "scenario moves. Every group needs a 'line' (e.g. '8th Av - "
                "Fulton St'): it tells apart complexes that share a station "
                "name, and says which physical line the group applies to. "
                '--category selects by the top-level key. "Current" '
                "(today's real routing) is built in, so don't define it here. "
                "Trailing commas are allowed."
            ),
        ),
    ] = SCENARIOS_FILE,
    day_type: Annotated[DayType, Option()] = DayType.WEEKDAY,
    days: Annotated[
        str | None,
        Option(help="Comma-separated exact 'Day of Week' values, overrides --day-type"),
    ] = None,
    year: Annotated[
        int,
        Option(
            min=min(OD_DATASETS),
            max=max(OD_DATASETS),
            help="Which year's OD data to compare the scenarios on",
        ),
    ] = DEFAULT_YEAR,
    close_threshold_m: Annotated[float, Option()] = 300.0,
    csv_out: Annotated[
        Path | None,
        Option(
            help=(
                "Optional: write every classified OD pair here. When comparing "
                "more than one scenario, each gets its own file, with a suffix "
                "(e.g. `_current`, `_<scenario-file-stem>`)."
            )
        ),
    ] = None,
    markdown_out: Annotated[
        Path | None,
        Option(help="Optional: write a markdown report here"),
    ] = None,
    top_n: Annotated[
        int, Option(help="Row count for the markdown top-pairs/top-destinations tables")
    ] = 25,
) -> None:
    """Systemwide deinterlining scenario comparator.

    Classifies every origin/destination pair
    with either end on one of the selected scenarios' routes
    as a one-seat ride or a transfer,
    under today's routing and any number of route-override scenarios,
    all in one pass over the same OD pairs.

    Unlike `one-seat-rides`,
    there's no latitude boundary
    and the corridors aren't limited to the origin side:
    a scenario can also change which routes serve a *destination* station,
    e.g. in Columbus Circle's stopping-pattern swap.
    There's also no distinction between primary and non-primary routes:
    any route serving both ends counts, even a "slower" one.
    See `deinterlining_design.md` for why.

    \b
    Examples:
        # Columbus Circle: both proposed swap directions vs. today,
        # in one run (every scenario in the "Columbus" category)
        mta-od-data analyze deinterlining --category "Columbus" \\
            --markdown-out src/mta_od_data/analyze/deinterlining_columbus_circle.md

    \b
        # DeKalb and Columbus together, over both categories' routes:
        # every pairing of one swap direction from each,
        # plus each junction's own swaps with the other left as it is today
        mta-od-data analyze deinterlining --category "DeKalb" --category "Columbus"

    \b
        # A draft catalog not yet merged into scenarios.json5
        # (--scenario-file replaces the catalog rather than adding to it)
        mta-od-data analyze deinterlining \\
            --scenario-file scratch_scenarios.json5 --category "My Category"
    """
    categories = categories or []

    days_list = (
        [d.strip() for d in days.split(",")] if days else DAY_TYPE_PRESETS[day_type]
    )
    day_type_label = (
        "/".join(d.strip() for d in days.split(",")) if days else str(day_type)
    )
    complexes_path = complexes_csv()
    complexes_by_id = Complex.load_all(complexes_path)
    complexes = complexes_of(complexes_by_id)
    stations = Station.load_all(stations_csv(), complexes_by_id)
    station_index = StationIndex.build(complexes, stations)
    try:
        comparison = resolve_scenarios(
            categories=categories,
            scenario_file=scenario_file,
            station_index=station_index,
        )
    except ScenarioError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e
    scenarios = comparison.scenarios
    routes_set = comparison.routes
    for s in scenarios:
        print(f"Scenario: {s.name} ({len(s.overrides)} stations overridden)")
    print(f"Route universe: {sorted(routes_set)}")
    print(f"Day filter: {days_list if days_list else 'all days'} ({day_type_label})")

    # Systemwide, but not every station:
    # a station only matters
    # if some scenario gives it one of the comparison's routes.
    # A pair is in scope if either end is such a station,
    # since a swap changes a trip the same way in either direction.
    scope = frozenset(c for c in complexes if any(sc.routes_of(c) for sc in scenarios))
    print(
        f"Complexes in scope: {len(scope):,} of {len(complexes):,} "
        f"({len(stations):,} stations)"
    )

    day_params: list[str] = list(days_list) if days_list else []
    day_filter_sql = (
        "TRUE"
        if not days_list
        else '"Day of Week" IN (' + ", ".join("?" for _ in days_list) + ")"
    )
    scope_id_list = ", ".join(str(i) for i in sorted(c.complex_id for c in scope))
    scope_filter_sql = (
        f'("Origin Station Complex ID" IN ({scope_id_list})'
        f' OR "Destination Station Complex ID" IN ({scope_id_list}))'
    )

    parquet = od_parquet(year_parquet(year))
    try:
        coverage = DayCoverage.query(parquet, day_filter_sql, day_params)
    except DayFilterError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e
    n_distinct_days = coverage.n_days

    pairs_query = f"""
        SELECT "Origin Station Complex ID" AS origin_id,
               "Destination Station Complex ID" AS dest_id,
               SUM("Estimated Average Ridership") / {n_distinct_days} AS riders
        FROM read_parquet(?)
        WHERE {day_filter_sql} AND {scope_filter_sql}
        GROUP BY 1, 2
        -- Required: a bare GROUP BY returns rows in a different order
        -- from one run to the next, and the report depends on that order.
        -- Every top-N sort is stable, so tied rows stay in the order they
        -- arrived, and `SymmetricPair` picks its forward direction by rider
        -- count, so the order also decides it when the two are equal.
        -- Reports are committed and compared with a fresh run,
        -- so a visible tie would make the snapshot tests flaky.
        ORDER BY 1, 2
    """
    fetched: list[tuple[int, int, float]] = cached_rows(
        pairs_query, [str(parquet), *day_params], [parquet]
    )
    try:
        pairs = resolve_pairs(fetched, complexes_by_id, complexes_path)
    except ScenarioError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e
    print(
        f"\n{len(pairs):,} distinct origin/destination pairs, averaged over "
        f"{n_distinct_days} distinct days matching the day filter "
        f"({coverage.first_month} to {coverage.last_month})"
    )

    walks = Walks(
        stations=stations,
        complex_stations=station_index.complex_stations,
        close_threshold_m=close_threshold_m,
    )

    try:
        result = comparison.classify(
            pairs=pairs,
            scope=scope,
            walks=walks,
        )
    except ScenarioError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from e

    result.print_summary(close_threshold_m=close_threshold_m)
    if csv_out:
        result.write_csvs(csv_out)

    if markdown_out:
        invocation = produced_by(ctx)
        preamble = "\n".join(
            [
                "# Deinterlining Scenario Comparison: "
                f"{' + '.join(comparison.categories)}",
                "",
                f"Average {day_type_label} ridership ({n_distinct_days} distinct "
                f"days in the data, {coverage.first_month} to "
                f"{coverage.last_month}), for every origin/destination pair "
                f"with both ends served by {','.join(sorted(routes_set))} "
                f"under any scenario compared here. The comparison also gives "
                f"totals that include pairs with only one end on those routes.",
                "",
                f"A one-seat ride is a trip without a transfer: here, at least "
                f"one of {','.join(sorted(routes_set))} serves both the origin "
                f"and the destination station. A close one-seat ride is a trip "
                f"that needs a transfer, but would not with a walk of "
                f"{close_threshold_m:.0f}m or less (in a straight line) at one "
                f"end. The walk can be at the origin, to a station with a train "
                f"to the destination, or at the destination, from a station "
                f"that a train from the origin reaches. An effective one-seat "
                f"ride is either a one-seat ride or a close one.",
                "",
                f"Produced by `{invocation}`.",
                "",
            ]
        )
        report = result.render_markdown(
            preamble=preamble,
            close_threshold_m=close_threshold_m,
            evasion=average_evasion(
                load_fare_evasion(None), coverage.first_month, coverage.last_month
            ),
            top_n=top_n,
            csv_out=csv_out,
        )
        markdown_out.write_text(published(report, opened=True))
        print(f"\nWrote markdown report to {markdown_out}")

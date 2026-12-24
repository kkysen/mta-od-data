"""How full trains are over whole routes and lines, each in its peak hour,
for both the average train and the average rider.

Between each two consecutive stops, a train is as full
as its riders divided by its capacity, for as long as that trip takes.
The average train's fullness is the mean over the trains' minutes.
The average rider's is the mean over the riders' minutes.
A train twice as full has twice as many riders in that mean,
so the average rider's figure is never lower than the average train's,
and the more unevenly trains fill, the higher it is.
"""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, replace
from functools import cache

from mta_od_data.ridership.compute import base_route
from mta_od_data.ridership.day_types import Dates, DayType
from mta_od_data.ridership.peak_loads_compute import (
    QUARTERS,
    Capacity,
    Config,
    Hop,
    Tracks,
    hop_sums,
)

type HopRow = tuple[str, str, str, str, int, float, float, float, float]
"""A route, direction, stop, next stop, and quarter hour,
then, on an average day, the number of trains, their minutes, their riders' minutes,
and the sum over trains of minutes times riders squared."""


# A route is listed for a line only if it has
# at least this share of the line's train minutes.
# Less than that is mostly a few stray trains, such as the W's on 4 Av, at 1 to 3%.
OWN = 0.05


@dataclass(slots=True)
class Fullness:
    """Sums for averaging how full trains are of one kind of capacity."""

    # The sum of each train's share of capacity, weighted by its minutes,
    trains: float = 0.0
    # and the same weighted by its riders' minutes.
    riders: float = 0.0


@dataclass(slots=True)
class Sums:
    """Total train minutes and rider minutes, and how full the trains are."""

    minutes: float = 0.0
    rider_minutes: float = 0.0
    guideline: Fullness = field(default_factory=Fullness)
    aw2: Fullness = field(default_factory=Fullness)
    aw3: Fullness = field(default_factory=Fullness)

    def kinds(self) -> list[Fullness]:
        return [self.guideline, self.aw2, self.aw3]

    def add(
        self, minutes: float, rider_minutes: float, squares: float, train: Capacity
    ) -> None:
        """Adds trains that each hold `train`."""
        self.minutes += minutes
        self.rider_minutes += rider_minutes
        for kind, holds in zip(
            self.kinds(), [train.guideline, train.aw2, train.aw3], strict=True
        ):
            kind.trains += rider_minutes / holds
            kind.riders += squares / holds

    def update(self, other: Sums) -> None:
        self.minutes += other.minutes
        self.rider_minutes += other.rider_minutes
        for kind, more in zip(self.kinds(), other.kinds(), strict=True):
            kind.trains += more.trains
            kind.riders += more.riders

    def average_train(self, kind: Fullness) -> float:
        return kind.trains / self.minutes

    def average_rider(self, kind: Fullness) -> float:
        return kind.riders / self.rider_minutes if self.rider_minutes else 0.0


@dataclass(frozen=True, slots=True)
class Average:
    """A route's or line's trains in its peak hour:
    the hour in which riders spend the most time on them, in one direction."""

    of: str
    # The quarter hour it starts, from midnight.
    quarter: int
    # The sums in that direction,
    peak_direction: Sums
    # and in both directions in the same hour.
    both: Sums
    # Its routes, ordered by train minutes, the most first.
    routes: tuple[str, ...]
    # The kind of day, if this is the highest over several kinds.
    day: DayType | None = None


@dataclass(frozen=True, slots=True)
class Run:
    """A route's trains between two stops in one quarter hour,
    or one line's share of them."""

    route: str
    direction: str
    hop: Hop
    quarter: int
    minutes: float
    rider_minutes: float
    squares: float


def hop_rows(over: Dates) -> list[HopRow]:
    """The trains between each two stops, by the quarter hour they leave in,
    from `hops`."""
    return hop_sums(["trains", "minutes", "rider_minutes", "squares"], over)


def averages(
    rows: Sequence[HopRow], tracks: Tracks, config: Config
) -> tuple[list[Average], list[Average]]:
    """The averages for each route and for each line.
    A line's express tracks, local tracks, and other tracks
    (where it doesn't have both kinds) are separate."""
    trains: defaultdict[tuple[str, Hop, int], dict[str, float]] = defaultdict(dict)
    # Each route's and line's runs, by direction.
    routes: defaultdict[str, defaultdict[str, list[Run]]]
    routes = defaultdict(lambda: defaultdict(list))
    lines: defaultdict[str, defaultdict[str, list[Run]]]
    lines = defaultdict(lambda: defaultdict(list))
    for route, direction, a, b, quarter, n, *sums in rows:
        trains[direction, (a, b), quarter][route] = n
        routes[base_route(route)][direction].append(
            Run(route, direction, (a, b), quarter, *sums)
        )
        over = tracks.segments(route, (a, b))
        for s in over:
            # Use the line's own direction, since routes can disagree on a line.
            lines[s.track.line]["forward" if s.forward else "back"].append(
                Run(route, direction, (a, b), quarter, *(x / len(over) for x in sums))
            )

    # Cached because it's asked for once per quarter hour and line of a route.
    @cache
    def holds(route: str, direction: str, hop: Hop, start: int) -> Capacity:
        """What one of a route's trains holds in the hour from `start`,
        given how often trains on its schedule come."""
        if not config.at_peak(start):
            return config.train(route, None)
        schedule = config.schedule(route)
        together = sum(
            n
            for q in range(start, start + QUARTERS)
            for r, n in trains.get((direction, hop, q), {}).items()
            if config.schedule(r) == schedule
        )
        return config.train(route, 60 / together)

    # All lines, including ones with no trains, as some have none on weekends.
    named = {
        s.track.line for ways in tracks.ways.values() for w in ways for s in w.segments
    }

    def average(of: str, ways: Mapping[str, Sequence[Run]]) -> Average:
        by_quarter: defaultdict[tuple[int, str], float] = defaultdict(float)
        for way, runs in ways.items():
            for run in runs:
                by_quarter[run.quarter, way] += run.rider_minutes
        riders: defaultdict[tuple[int, str], float] = defaultdict(float)
        for (quarter, way), minutes in by_quarter.items():
            # Add the quarter hour to every hour that contains it.
            for k in range(QUARTERS):
                riders[quarter - k, way] += minutes
        start, peak_way = max(sorted(riders), key=lambda x: riders[x])
        peak, both = Sums(), Sums()
        on: defaultdict[str, float] = defaultdict(float)
        for way, runs in ways.items():
            for run in runs:
                if not start <= run.quarter < start + QUARTERS:
                    continue
                on[run.route] += run.minutes
                holding = holds(run.route, run.direction, run.hop, start)
                for to in (both, peak) if way == peak_way else (both,):
                    to.add(run.minutes, run.rider_minutes, run.squares, holding)
        most = sorted(on.items(), key=lambda x: (-x[1], x[0]))
        own = tuple(r for r, minutes in most if minutes >= OWN * sum(on.values()))
        return Average(of, start, peak, both, own)

    return (
        [average(of, ways) for of, ways in routes.items()],
        [
            average(f"{of}, other tracks" if f"{of} express" in named else of, ways)
            for of, ways in lines.items()
        ],
    )


def highest_averages(by_day: Mapping[DayType, Sequence[Average]]) -> list[Average]:
    """For each route or line, its `Average` from the kind of day in `by_day`
    when its average rider's train is fullest, relative to AW2, in its peak hour."""

    def full(x: Average) -> float:
        return x.peak_direction.average_rider(x.peak_direction.aw2)

    most: dict[str, Average] = {}
    for day, found in by_day.items():
        for x in found:
            if x.of not in most or full(x) > full(most[x.of]):
                most[x.of] = replace(x, day=day)
    return list(most.values())

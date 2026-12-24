"""How full trains are over whole routes and lines in each one's peak hour,
as the average train and the average rider have it.

Each train between each two stops it makes in a row is as full
as its riders are of its capacity, for as many minutes as that takes.
The average train's is the mean over those minutes,
and the average rider's the mean over the riders' own minutes:
a train twice as full has twice the riders to say so,
so theirs is never less, and is more the less evenly trains fill.
"""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, replace
from functools import cache

from mta_od_data.ridership.compute import base_route
from mta_od_data.ridership.day_types import DayType
from mta_od_data.ridership.peak_loads_compute import (
    QUARTERS,
    Capacity,
    Config,
    Dates,
    Hop,
    Tracks,
    hop_sums,
)

type HopRow = tuple[str, str, str, str, int, float, float, float, float]
"""A route, direction, stop, next stop, and quarter hour,
then an average day's trains, their minutes, their riders' minutes,
and the sum over trains of their minutes by their riders squared."""


# The least of a line's trains' minutes that are a route's for it to be one of its:
# fewer are mostly a few trains, as the W's few on 4 Av are 1 to 3%.
OWN = 0.05


@dataclass(slots=True)
class Fullness:
    """How full trains are of one kind of capacity, summed to average."""

    # Each train's share of its capacity, by its minutes,
    trains: float = 0.0
    # and by its riders' minutes.
    riders: float = 0.0


@dataclass(slots=True)
class Sums:
    """Trains' minutes, and their riders', and how full they are."""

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
        """Trains that hold `train` each."""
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
    the one its riders spend the most time on them in, in one direction."""

    of: str
    # The quarter hour it starts, from midnight.
    quarter: int
    # In that direction,
    peak_direction: Sums
    # and in both, in the same hour.
    both: Sums
    # Its routes, those with the most of its trains' minutes first.
    routes: tuple[str, ...]
    # The kind of day it's on, if it's the highest of several's.
    day: DayType | None = None


@dataclass(frozen=True, slots=True)
class Run:
    """A route's trains between two stops in a quarter hour,
    or a line's share of them."""

    route: str
    direction: str
    hop: Hop
    quarter: int
    minutes: float
    rider_minutes: float
    squares: float


def hop_rows(over: Dates) -> list[HopRow]:
    """The trains between each two stops in each quarter hour, by when they leave,
    from `hops`."""
    return hop_sums(["trains", "minutes", "rider_minutes", "squares"], over)


def averages(
    rows: Sequence[HopRow], tracks: Tracks, config: Config
) -> tuple[list[Average], list[Average]]:
    """Each route's and each line's, a line's express and local tracks apart
    from each other, and from its other tracks, where it has only the one kind."""
    trains: defaultdict[tuple[str, Hop, int], dict[str, float]] = defaultdict(dict)
    # By direction.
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
            # By its line's own direction, as routes' can differ on it.
            lines[s.track.line]["forward" if s.forward else "back"].append(
                Run(route, direction, (a, b), quarter, *(x / len(over) for x in sums))
            )

    # Each asked for again for each quarter hour, and by each line a route is on.
    @cache
    def holds(route: str, direction: str, hop: Hop, start: int) -> Capacity:
        """What one of a route's trains holds in the hour from `start`,
        for how often its schedule's come."""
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

    # Whether or not they have trains, as some have none on weekends.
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
            # In every hour it's in.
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
    """Each route's or line's of `by_day`'s on the kind of day
    that its riders spend the most time on its trains on in its peak hour."""
    most: dict[str, Average] = {}
    for day, found in by_day.items():
        for x in found:
            old = most.get(x.of)
            if (
                old is None
                or x.peak_direction.rider_minutes > old.peak_direction.rider_minutes
            ):
                most[x.of] = replace(x, day=day)
    return list(most.values())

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
from dataclasses import dataclass, field

from mta_od_data.analyze.common import connection
from mta_od_data.ridership.compute import base_route
from mta_od_data.ridership.peak_loads_compute import (
    QUARTERS,
    Capacity,
    Config,
    Hop,
    Tracks,
)

type HopRow = tuple[str, str, str, str, int, float, float, float, float]
"""A route, direction, stop, next stop, and quarter hour,
then an average weekday's trains, their minutes, their riders' minutes,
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


def hop_rows(days: int) -> list[HopRow]:
    """An average weekday's trains between each two stops in each quarter hour,
    from `trip_stops`, by when they leave."""
    return (
        connection()
        .execute(
            f"""
            WITH hops AS (
                SELECT route_id::VARCHAR AS route, dir::VARCHAR AS dir,
                    stop_id::VARCHAR AS a, next_stop::VARCHAR AS b, departure, days,
                    -- Riders on each of its days' trains, with evaders.
                    load * w / days AS riders,
                    (lead(arrival) OVER (
                        PARTITION BY d, trip_id, day ORDER BY stop_sequence
                    ) - departure) / 60 AS minutes
                FROM trip_stops
                WHERE route_id != 'SI'
            )
            SELECT route, dir, a, b, departure // 900 AS quarter,
                sum(days)::DOUBLE / {days},
                sum(days * minutes)::DOUBLE / {days},
                sum(days * minutes * riders)::DOUBLE / {days},
                sum(days * minutes * riders * riders)::DOUBLE / {days}
            FROM hops
            WHERE b IS NOT NULL
            GROUP BY ALL
            ORDER BY ALL
            """
        )
        .fetchall()
    )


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

    def holds(run: Run, start: int) -> Capacity:
        """What one of its trains holds in the hour from `start`,
        for how often its schedule's come."""
        if not config.at_peak(start):
            return config.train(run.route, None)
        schedule = config.schedule(run.route)
        together = sum(
            n
            for q in range(start, start + QUARTERS)
            for r, n in trains.get((run.direction, run.hop, q), {}).items()
            if config.schedule(r) == schedule
        )
        return config.train(run.route, 60 / together)

    def average(of: str, ways: Mapping[str, Sequence[Run]]) -> Average:
        riders: defaultdict[tuple[int, str], float] = defaultdict(float)
        for way, runs in ways.items():
            for run in runs:
                # In every hour it's in.
                for k in range(QUARTERS):
                    riders[run.quarter - k, way] += run.rider_minutes
        start, peak_way = max(sorted(riders), key=lambda x: riders[x])
        peak, both = Sums(), Sums()
        on: defaultdict[str, float] = defaultdict(float)
        for way, runs in ways.items():
            for run in runs:
                if not start <= run.quarter < start + QUARTERS:
                    continue
                on[run.route] += run.minutes
                for to in (both, peak) if way == peak_way else (both,):
                    to.add(
                        run.minutes, run.rider_minutes, run.squares, holds(run, start)
                    )
        most = sorted(on.items(), key=lambda x: (-x[1], x[0]))
        own = tuple(r for r, minutes in most if minutes >= OWN * sum(on.values()))
        return Average(of, start, peak, both, own)

    return (
        [average(of, ways) for of, ways in routes.items()],
        [
            average(f"{of}, other tracks" if f"{of} express" in lines else of, ways)
            for of, ways in lines.items()
        ],
    )

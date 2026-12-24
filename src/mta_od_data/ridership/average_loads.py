"""How full trains are over whole routes and lines in the peak periods,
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
from mta_od_data.ridership.peak_loads_compute import Capacity, Config, Hop, Tracks

type PeriodRow = tuple[str, str, str, str, int, float, float, float, float]
"""A route, direction, stop, next stop, and peak period's index,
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
    """A route's or line's trains in the peak periods."""

    of: str
    # In each period, only the direction with more riders,
    peak_direction: Sums
    # and in both.
    both: Sums
    # A line's routes, those with the most of its trains' minutes first.
    routes: tuple[str, ...] = ()


def period_rows(days: int, config: Config) -> list[PeriodRow]:
    """An average weekday's trains between each two stops in each peak period,
    from `trip_stops`, by when they leave."""
    periods = ", ".join(
        f"({i}, {start * 3600}, {end * 3600})"
        for i, (start, end) in enumerate(config.peak_periods)
    )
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
            SELECT route, dir, a, b, period, sum(days)::DOUBLE / {days},
                sum(days * minutes)::DOUBLE / {days},
                sum(days * minutes * riders)::DOUBLE / {days},
                sum(days * minutes * riders * riders)::DOUBLE / {days}
            FROM hops
            JOIN (VALUES {periods}) p(period, since, until)
                ON departure >= since AND departure < until
            WHERE b IS NOT NULL
            GROUP BY ALL
            ORDER BY ALL
            """
        )
        .fetchall()
    )


def train_capacity(
    config: Config, trains: Mapping[str, float], route: str, period: int
) -> Capacity:
    """What one of `route`'s trains holds, with `trains` of each route
    over the period, for how often its schedule's come."""
    start, end = config.peak_periods[period]
    hourly = {r: n / (end - start) for r, n in trains.items()}
    together = sum(
        n for r, n in hourly.items() if config.schedule(r) == config.schedule(route)
    )
    return config.train(route, 60 / together)


def averages(
    rows: Sequence[PeriodRow], tracks: Tracks, config: Config
) -> tuple[list[Average], list[Average]]:
    """Each route's and each line's, a line's express and local tracks apart
    from each other, and from its other tracks, where it has only the one kind."""
    trains: defaultdict[tuple[str, Hop, int], dict[str, float]] = defaultdict(dict)
    for route, direction, a, b, period, n, *_ in rows:
        trains[direction, (a, b), period][route] = n
    routes: defaultdict[str, defaultdict[tuple[int, str], Sums]]
    routes = defaultdict(lambda: defaultdict(Sums))
    lines: defaultdict[str, defaultdict[tuple[int, str], Sums]]
    lines = defaultdict(lambda: defaultdict(Sums))
    on: defaultdict[str, defaultdict[str, float]]
    on = defaultdict(lambda: defaultdict(float))
    for route, direction, a, b, period, _, *sums in rows:
        minutes, rider_minutes, squares = sums
        holds = train_capacity(config, trains[direction, (a, b), period], route, period)
        routes[base_route(route)][period, direction].add(
            minutes, rider_minutes, squares, holds
        )
        over = tracks.segments(route, (a, b))
        for s in over:
            # By its line's own direction, as routes' can differ on it.
            way = "forward" if s.forward else "back"
            share = 1 / len(over)
            on[s.track.line][route] += minutes * share
            lines[s.track.line][period, way].add(
                minutes * share, rider_minutes * share, squares * share, holds
            )

    def average(
        of: str, ways: Mapping[tuple[int, str], Sums], on: tuple[str, ...] = ()
    ) -> Average:
        peak, both = Sums(), Sums()
        for period in range(len(config.peak_periods)):
            sums = [s for (p, _), s in sorted(ways.items()) if p == period]
            if sums:
                peak.update(max(sums, key=lambda s: s.rider_minutes))
            for s in sums:
                both.update(s)
        return Average(of, peak, both, on)

    def own(line: str) -> tuple[str, ...]:
        least = OWN * sum(on[line].values())
        most = sorted(on[line].items(), key=lambda x: (-x[1], x[0]))
        return tuple(route for route, minutes in most if minutes >= least)

    return (
        [average(of, ways) for of, ways in routes.items()],
        [
            average(
                f"{of}, other tracks" if f"{of} express" in lines else of,
                ways,
                own(of),
            )
            for of, ways in lines.items()
        ],
    )

"""Pairing each ride with the journey's next one, to count changes.

Both `mta-od-data ridership` and `mta-od-data analyze free-transfers` use this,
so they count changes the same way.
It's its own module so the cache key of `free-transfers`,
on `free_transfers_compute.py`, doesn't cover all of `ridership/`.
"""


def next_rides(rides: str, keep: str) -> str:
    """A `SELECT` of each ride in `rides` with the journey's next ride, past any walk:
    a change is getting off the one, then on the other.
    `rides` has every path's rides but not its walks, by `path` and their order `i`,
    each with its `route` and `stops`.
    Each ride keeps `keep`, which can use the window `p`, each path's rides in order,
    and gets its last two stops, `last_a` and `last_b`, where riders get off,
    and the next ride's `next_route` and first two stops, `next_a` and `next_b`.
    After a journey's last ride, which makes no change, `next_route` is `NULL`.

    `mta-od-data analyze free-transfers` counts changes by this too."""
    return f"""
        SELECT {keep}, stops[-2] AS last_a, stops[-1] AS last_b,
            lead(route) OVER p AS next_route, lead(stops[1]) OVER p AS next_a,
            lead(stops[2]) OVER p AS next_b
        FROM {rides}
        WINDOW p AS (PARTITION BY path ORDER BY i)
    """

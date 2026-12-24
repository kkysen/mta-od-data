"""Finds peak hours: the 60 minutes with the most riders, starting at any minute.

If an hour could only start on the hour or quarter hour,
a train that leaves one stop just before the hour ends and the next stop just after
would count at the first stop but not the second,
which can move a peak to the wrong stop.
"""

from collections import defaultdict
from collections.abc import Iterable
from typing import Any

import numpy as np
from numpy.typing import NDArray

type Minutes = NDArray[np.float64]
"""An amount for each minute from midnight to the end of the service day."""

# The minutes of a service day, 4 AM to 4 AM.
# Routing a date continues past the end of its service day
# so its last riders can arrive, on trains that belong to the next date.
SERVICE_DAY = range(4 * 60, 28 * 60)
# The number of minutes in a peak hour.
HOUR = 60


def no_minutes() -> Minutes:
    return np.zeros(SERVICE_DAY.stop)


def by_hour(by_minute: Minutes) -> Minutes:
    """The total of the 60 minutes starting at each minute.
    Hours that would go past the end stop there."""
    before = np.concatenate([[0.0], np.cumsum(by_minute)])
    starts = np.arange(len(by_minute))
    return before[np.minimum(starts + HOUR, len(by_minute))] - before[starts]


def last_highest(amounts: Minutes) -> int:
    """The minute with the highest amount.
    Every hour with the same trains ties, so the last of them is used,
    which starts when its first train leaves.
    Amounts are rounded, so that rounding errors in adding them don't break ties."""
    rounded = np.round(amounts, 6)
    return int(np.flatnonzero(rounded == rounded.max())[-1])


def busiest(
    rows: Iterable[tuple[Any, ...]],
) -> dict[tuple[Any, ...], tuple[int, float]]:
    """The minute each key's peak hour starts, and that hour's riders,
    from `(*key, riders by minute)` rows.
    A key with no riders has no peak hour."""
    by_key: defaultdict[tuple[Any, ...], Minutes] = defaultdict(no_minutes)
    for *key, riders in rows:
        by_key[tuple(key)] += riders
    peaks = {}
    for key, riders in by_key.items():
        if riders.any():
            start = last_highest(by_hour(riders))
            peaks[key] = start, float(riders[start : start + HOUR].sum())
    return peaks

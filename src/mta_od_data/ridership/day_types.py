"""The kinds of day a report can be of: weekdays, weekends, or one day of the week."""

from calendar import day_name
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DayType:
    """A kind of day, that a report can average over."""

    # One of them, `weekday`, and several.
    name: str
    several: str
    # Its days of the week, as a routing run's manifest names them.
    days: frozenset[str]

    @property
    def slug(self) -> str:
        """Its reports' folder."""
        return self.name.split()[0].lower()

    @property
    def title(self) -> str:
        return self.slug.capitalize()

    @property
    def weekend(self) -> bool:
        """Whether it has none of the weekdays' rush hours."""
        return self.days <= SATURDAY.days | SUNDAY.days

    def count(self, n: int) -> str:
        return f"{n} {self.name if n == 1 else self.several}"


ONE_DAY = [DayType(day, f"{day}s", frozenset([day])) for day in day_name]
*_, SATURDAY, SUNDAY = ONE_DAY
WEEKDAY = DayType("weekday", "weekdays", frozenset(day_name[:5]))
WEEKEND = DayType("weekend day", "weekend days", frozenset(day_name[5:]))
# In the order a report links to them.
DAY_TYPES = [WEEKDAY, *ONE_DAY[:5], WEEKEND, SATURDAY, SUNDAY]
# Whose highest the main report has. Not each weekday's, as its average is steadier
# than the highest of five days', which would nearly always be one of theirs.
HIGHEST_OF = [WEEKDAY, SATURDAY, SUNDAY]


def listed(parts: Sequence[str]) -> str:
    """`a, b, and c`."""
    if len(parts) < 3:
        return " and ".join(parts)
    return f"{', '.join(parts[:-1])}, and {parts[-1]}"

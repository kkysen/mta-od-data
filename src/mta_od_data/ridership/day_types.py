"""The kinds of day a report can be of: weekdays, weekends, or one day of the week."""

from calendar import day_name
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Dates:
    """Some of a run's dates, by their rows in its manifest, to average over."""

    dates: tuple[int, ...]
    # How many days they stand for.
    days: int


@dataclass(frozen=True, slots=True)
class DayType:
    """A kind of day, that a report can average over."""

    # One of them, `weekday`, and several.
    name: str
    several: str
    # Its days of the week, as a routing run's manifest names them:
    # in order, not a set, for a cache's key to be the same each time.
    days: tuple[str, ...]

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
        return set(self.days) <= {*SATURDAY.days, *SUNDAY.days}

    def of(self, manifest: Sequence[Mapping[str, str]]) -> Dates:
        """Its dates in a run's `manifest`."""
        on = [
            (i, int(row["days"]))
            for i, row in enumerate(manifest)
            if row["day_of_week"] in self.days
        ]
        return Dates(tuple(i for i, _ in on), sum(n for _, n in on))

    def count(self, n: int) -> str:
        return f"{n} {self.name if n == 1 else self.several}"


ONE_DAY = [DayType(day, f"{day}s", (day,)) for day in day_name]
*_, SATURDAY, SUNDAY = ONE_DAY
WEEKDAY = DayType("weekday", "weekdays", tuple(day_name[:5]))
WEEKEND = DayType("weekend day", "weekend days", tuple(day_name[5:]))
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


def day_out(markdown_out: Path, day: DayType | None) -> Path:
    """Where a kind of day's report goes: in its folder beside the highest's."""
    if day is None:
        return markdown_out
    return markdown_out.parent / day.slug / markdown_out.name


def day_links(day: DayType | None, name: str) -> str:
    """Links between the reports of each kind of day, from `day`'s."""
    up = "" if day is None else "../"
    pages = [("Highest", None, f"{up}{name}")]
    pages += [(d.title, d, f"{up}{d.slug}/{name}") for d in DAY_TYPES]
    return " | ".join(
        f"**{title}**" if d == day else f"[{title}]({link})" for title, d, link in pages
    )


def described(
    of: Sequence[DayType],
    manifest: Sequence[Mapping[str, str]],
    evaders: str,
    each: str,
) -> tuple[str, str]:
    """What a report's charts and it say it's of: the average of one kind of day,
    or the highest of several's, that `each` of its rows is."""
    on = [day.of(manifest) for day in of]
    dates = sorted(manifest[i]["date"] for x in on for i in x.dates)
    one = len(dates) == 1
    span = dates[0] if one else f"{dates[0]} to {dates[-1]}"
    if len(of) == 1:
        subtitle = f"Average {of[0].name}"
        riders = f"{subtitle} riders{evaders}"
    else:
        average = "the highest of an average " + listed([f"{d.name}'s" for d in of])
        subtitle = f"{average[0].upper()}{average[1:]}"
        riders = f"Riders{evaders}, {each} {average}"
    days = listed([d.count(x.days) for d, x in zip(of, on, strict=True)])
    return (
        f"{subtitle}{evaders}, {span}",
        f"{riders}, over {days} {'as on' if one else 'from'} {span} "
        "(as `raptor assign-range` routes them).",
    )


def day_under(when: str, row: Mapping[str, str]) -> str:
    """`when`, for a chart, with its table `row`'s day below if it's not a weekday,
    as nearly all are."""
    day = row.get("Day", WEEKDAY.title)
    return when if day == WEEKDAY.title else f"{when} \n{day}"

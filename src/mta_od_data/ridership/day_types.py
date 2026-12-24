"""The kinds of day a report can cover: weekdays, weekends, or one day of the week."""

from calendar import day_name
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Dates:
    """Some of a run's dates to average over,
    identified by their rows in the run's manifest."""

    dates: tuple[int, ...]
    # How many days these dates stand for.
    days: int


@dataclass(frozen=True, slots=True)
class DayType:
    """A kind of day that a report can average over."""

    # The name of one such day, such as `weekday`, and its plural.
    name: str
    several: str
    # Its days of the week, named as in a routing run's manifest.
    # A tuple rather than a set, so a cache key is the same every time.
    days: tuple[str, ...]

    @property
    def slug(self) -> str:
        """The folder for its reports."""
        return self.name.split()[0].lower()

    @property
    def title(self) -> str:
        return self.slug.capitalize()

    @property
    def weekend(self) -> bool:
        """Whether it's on the weekend, which has no rush hours."""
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
# The main report shows the highest of these. It uses the average weekday,
# not each day Monday to Friday, because the average is steadier.
# The highest of five separate days would nearly always be one of the weekdays.
HIGHEST_OF = [WEEKDAY, SATURDAY, SUNDAY]


def listed(parts: Sequence[str]) -> str:
    """`a, b, and c`."""
    if len(parts) < 3:
        return " and ".join(parts)
    return f"{', '.join(parts[:-1])}, and {parts[-1]}"


def day_out(markdown_out: Path, day: DayType | None) -> Path:
    """The path of a kind of day's report:
    in its own folder next to the main report."""
    if day is None:
        return markdown_out
    return markdown_out.parent / day.slug / markdown_out.name


def day_links(day: DayType | None, name: str) -> str:
    """The links to the reports for each kind of day,
    as shown in `day`'s report."""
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
    """The charts' subtitle and the report's opening sentences,
    saying what the numbers are: the average of one kind of day,
    or for `each` row, the highest of the averages of several kinds."""
    on = [day.of(manifest) for day in of]
    dates = sorted(manifest[i]["date"] for x in on for i in x.dates)
    one = len(dates) == 1
    span = dates[0] if one else f"{dates[0]} to {dates[-1]}"
    days = listed([d.count(x.days) for d, x in zip(of, on, strict=True)])
    counted = ", including fare evaders," if evaders else ""
    over = f"{days}, all counted as {span}" if one else f"{days} from {span}"
    routed = "as `raptor assign-range` routes them"
    if len(of) == 1:
        subtitle = f"Average {of[0].name}"
        riders = (
            f"Riders{counted} are for an average {of[0].name}, "
            f"based on {over}, {routed}."
        )
    else:
        average = "the highest of an average " + listed([f"{d.name}'s" for d in of])
        subtitle = f"{average[0].upper()}{average[1:]}"
        names = listed([d.name for d in of])
        riders = (
            f"Riders{counted} are averaged over {over}, {routed}. "
            f"For {each}, the highest of its {names} averages is shown."
        )
    return (f"{subtitle}{evaders}, {span}", riders)


def day_under(when: str, row: Mapping[str, str]) -> str:
    """`when` for a chart, with the day from its table `row` below it,
    unless it's a weekday, as nearly all rows are."""
    day = row.get("Day", WEEKDAY.title)
    return when if day == WEEKDAY.title else f"{when} \n{day}"

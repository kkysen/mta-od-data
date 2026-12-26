"""Makes a copy of a GTFS feed with some routes' trains replaced by another feed's,
for a feed saved before a long closure was added to it (`gtfs_archived.json5`)."""

from collections.abc import Iterator, Mapping
from csv import DictReader, DictWriter
from datetime import date, timedelta
from io import TextIOWrapper
from pathlib import Path
from typing import TypedDict
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

CALENDAR = "calendar.txt"
CALENDAR_DATES = "calendar_dates.txt"
TRIPS = "trips.txt"
STOP_TIMES = "stop_times.txt"

type Row = Mapping[str, str]

# `from` is a keyword, so this can't be a class.
Replaced = TypedDict(
    "Replaced",
    {
        "routes": list[str],
        # The feed with the trains to use instead, by its name in the same file.
        "feed": str,
        # The first and last dates they run.
        "from": str,
        "to": str,
    },
)


def rows(feed: ZipFile, name: str) -> Iterator[dict[str, str]]:
    """The rows of a file in `feed`, which is empty if the feed doesn't have it."""
    if name in feed.namelist():
        with feed.open(name) as f:
            yield from DictReader(TextIOWrapper(f, encoding="utf-8-sig"))


def header(feed: ZipFile, name: str) -> list[str]:
    with feed.open(name) as f:
        return list(DictReader(TextIOWrapper(f, encoding="utf-8-sig")).fieldnames or ())


def write_replaced(feed: Path, other: Path, out: Path, replaced: Replaced) -> None:
    """Writes a copy of `feed` to `out`
    where the trains of `replaced`'s routes are `other`'s, between its dates.
    Before those dates, they're `feed`'s own regular ones.
    The copy covers nothing after those dates."""
    routes = set(replaced["routes"])
    first = date.fromisoformat(replaced["from"])
    before = f"{first - timedelta(days=1):%Y%m%d}"
    start = f"{first:%Y%m%d}"
    end = f"{date.fromisoformat(replaced['to']):%Y%m%d}"

    def renamed(name: str) -> str:
        # Both feeds can use the same IDs.
        return f"{other.stem}-{name}"

    with (
        ZipFile(feed) as old,
        ZipFile(other) as new,
        ZipFile(out, "w") as z,
    ):

        def member(name: str) -> ZipInfo:
            # It has a fixed date instead of now,
            # so a rebuilt copy is identical, and its dates aren't routed again.
            info = ZipInfo(name)
            info.compress_type = ZIP_DEFLATED
            return info

        def write(name: str, kept: Iterator[Row]) -> None:
            with (
                z.open(member(name), "w", force_zip64=True) as f,
                TextIOWrapper(f, encoding="utf-8", newline="") as text,
            ):
                to = DictWriter(text, header(old, name), lineterminator="\n")
                to.writeheader()
                to.writerows(kept)

        regular = {
            r["service_id"] for r in rows(old, CALENDAR) if r["start_date"] <= before
        }
        # The routes' own services, which have to stop before the others start.
        services: set[str] = set()
        others: set[str] = set()
        dropped: set[str] = set()
        for r in rows(old, TRIPS):
            service = r["service_id"]
            if r["route_id"] not in routes:
                others.add(service)
            elif service in regular:
                services.add(service)
            else:
                dropped.add(r["trip_id"])
        if both := services & others:
            raise ValueError(f"{feed}: {both} also run other routes' trains")
        added = {
            r["trip_id"]: r["service_id"]
            for r in rows(new, TRIPS)
            if r["route_id"] in routes
        }

        def calendar() -> Iterator[Row]:
            for r in rows(old, CALENDAR):
                last = before if r["service_id"] in services else end
                yield r | {"end_date": min(r["end_date"], last)}
            for r in rows(new, CALENDAR):
                if r["service_id"] in added.values():
                    yield r | {
                        "service_id": renamed(r["service_id"]),
                        "start_date": start,
                        "end_date": end,
                    }

        def exceptions() -> Iterator[Row]:
            for r in rows(old, CALENDAR_DATES):
                if r["date"] <= (before if r["service_id"] in services else end):
                    yield r

        def trips() -> Iterator[Row]:
            for r in rows(old, TRIPS):
                if r["trip_id"] not in dropped:
                    yield r
            for r in rows(new, TRIPS):
                if r["trip_id"] in added:
                    yield r | {
                        "trip_id": renamed(r["trip_id"]),
                        "service_id": renamed(r["service_id"]),
                    }

        def stop_times() -> Iterator[Row]:
            for r in rows(old, STOP_TIMES):
                if r["trip_id"] not in dropped:
                    yield r
            for r in rows(new, STOP_TIMES):
                if r["trip_id"] in added:
                    yield r | {"trip_id": renamed(r["trip_id"])}

        changed = {
            CALENDAR: calendar,
            CALENDAR_DATES: exceptions,
            TRIPS: trips,
            STOP_TIMES: stop_times,
        }
        for name in old.namelist():
            if name in changed:
                write(name, changed[name]())
            else:
                z.writestr(member(name), old.read(name))

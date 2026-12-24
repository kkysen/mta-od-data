"""The MBTA's GTFS, for testing RAPTOR's pathways transfers,
as it has `pathways.txt` and the MTA's doesn't yet.
This handles a pinned version of the feed,
and a small fixture cut from it for `cargo test`.

The pinned version is fetched from the `mbta-gtfs` release.
`fetch_from_mbta` downloads from the MBTA's server instead.
"""

import csv
import hashlib
import io
from collections.abc import Iterator
from datetime import date
from pathlib import Path
from typing import Annotated
from zipfile import ZipFile

from typer import Option, Typer

from mta_od_data import DATA, ROOT
from mta_od_data.downloads import release_asset
from mta_od_data.retry import retrieve

fetch_app = Typer()
build_app = Typer()

# "Fall 2026, 2026-10-27T19:47:13+00:00, version D", from 2026-10-20 to 2026-10-22,
# from https://cdn.mbta.com/archive/archived_feeds.txt.
URL = "https://cdn.mbtace.com/archive/20261020.zip"
SHA256 = "ccebf640bb8980f14602127946cfac6f06631ac11c89f773669fb82f59b82f77"
# The release that holds every pinned version,
# each named `<feed date>-<first 8 hex of its sha256>.zip`.
# Assets are never overwritten: a repin uploads a new one alongside the old ones.
RELEASE = "mbta-gtfs"
ASSET = f"20261020-{SHA256[:8]}.zip"
DEFAULT_FEED = DATA / "mbta-gtfs" / "20261020.zip"
DEFAULT_FIXTURE = ROOT / "raptor" / "tests" / "data" / "mbta-downtown"

# Park St, Downtown Crossing, Government Center, and North Station.
# Together they have an island platform, Green Line berths,
# a concourse between two stations,
# and commuter rail behind its own gates.
STATIONS = {"place-pktrm", "place-dwnxg", "place-gover", "place-north"}
DAY = date(2026, 10, 28)
# Only trips whose stops in the fixture are all between these times,
# on the service day's clock.
FROM, UNTIL = "07:00:00", "10:00:00"
# Light rail and subway.
ROUTE_TYPES = {"0", "1"}

README = f"""\
A subset of the MBTA's GTFS for `cargo test`, cut by `mta-od-data build mbta-fixture`.
It has the stations {", ".join(sorted(STATIONS))},
and the light rail and subway trips that stop at them from {FROM} to {UNTIL} on {DAY}.
Each trip includes only its stops at those stations.

From {URL}
(sha256 {SHA256}).
"""


def rows(feed: ZipFile, name: str) -> Iterator[dict[str, str]]:
    with feed.open(name) as f:
        yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig"))


def write(out: Path, name: str, fields: list[str], kept: list[dict[str, str]]) -> None:
    with (out / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(kept)
    print(f"wrote {out / name}: {len(kept)} rows")


def header(feed: ZipFile, name: str) -> list[str]:
    with feed.open(name) as f:
        return next(csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig")))


def services_on(feed: ZipFile, day: date) -> set[str]:
    weekday = f"{day:%A}".lower()
    ymd = f"{day:%Y%m%d}"
    services = {
        r["service_id"]
        for r in rows(feed, "calendar.txt")
        if r[weekday] == "1" and r["start_date"] <= ymd <= r["end_date"]
    }
    for r in rows(feed, "calendar_dates.txt"):
        if r["date"] == ymd:
            if r["exception_type"] == "1":
                services.add(r["service_id"])
            else:
                services.discard(r["service_id"])
    return services


def check(feed: Path) -> Path:
    digest = hashlib.sha256(feed.read_bytes()).hexdigest()
    if digest != SHA256:
        raise SystemExit(f"{feed}: sha256 {digest}, not the pinned {SHA256}")
    return feed


def fetch_from_mbta(feed: Path) -> Path:
    """Downloads the version at `URL` from the MBTA to `feed`,
    for code that checks the MBTA's own copy.
    The pinned copy is read from the release, not from here."""
    feed.parent.mkdir(parents=True, exist_ok=True)
    print(f"fetching {URL}")
    retrieve(URL, feed)
    return feed


def fetch_feed(feed: Path = DEFAULT_FEED) -> Path:
    """The pinned MBTA GTFS version, downloaded from the release if missing
    and checked against its hash."""
    if not feed.exists():
        feed.parent.mkdir(parents=True, exist_ok=True)
        release_asset(RELEASE, ASSET, feed)
    return check(feed)


@fetch_app.command("mbta")
def fetch_mbta() -> None:
    """Fetch the pinned MBTA GTFS version to `data/mbta-gtfs/`."""
    fetch_feed()


@build_app.command("mbta-fixture")
def build_mbta_fixture(
    fixture: Annotated[
        Path, Option(help="Directory for the `cargo test` subset")
    ] = DEFAULT_FIXTURE,
) -> None:
    """Cut the fixture for RAPTOR's pathways tests
    from the pinned MBTA GTFS version, fetching it if missing."""
    feed = fetch_feed()
    fixture.mkdir(parents=True, exist_ok=True)

    with ZipFile(feed) as z:
        stops = [
            r
            for r in rows(z, "stops.txt")
            if r["stop_id"] in STATIONS or r["parent_station"] in STATIONS
        ]
        stop_ids = {r["stop_id"] for r in stops}
        routes = {
            r["route_id"]
            for r in rows(z, "routes.txt")
            if r["route_type"] in ROUTE_TYPES
        }
        services = services_on(z, DAY)
        trips = {
            r["trip_id"]: r
            for r in rows(z, "trips.txt")
            if r["route_id"] in routes and r["service_id"] in services
        }
        stop_times: dict[str, list[dict[str, str]]] = {}
        for r in rows(z, "stop_times.txt"):
            if r["trip_id"] in trips and r["stop_id"] in stop_ids:
                stop_times.setdefault(r["trip_id"], []).append(r)
        # Times are zero-padded to `HH:MM:SS`, so they can be compared as text.
        kept = {
            t: sts
            for t, sts in stop_times.items()
            if len(sts) >= 2
            and all(FROM <= st["departure_time"].zfill(8) <= UNTIL for st in sts)
        }
        used = {trips[t]["service_id"] for t in kept}

        write(fixture, "stops.txt", header(z, "stops.txt"), stops)
        write(
            fixture,
            "trips.txt",
            header(z, "trips.txt"),
            [trips[t] for t in sorted(kept)],
        )
        write(
            fixture,
            "stop_times.txt",
            header(z, "stop_times.txt"),
            [st for t in sorted(kept) for st in kept[t]],
        )
        for name in ["calendar.txt", "calendar_dates.txt"]:
            write(
                fixture,
                name,
                header(z, name),
                [r for r in rows(z, name) if r["service_id"] in used],
            )
        for name in ["pathways.txt", "transfers.txt"]:
            write(
                fixture,
                name,
                header(z, name),
                [
                    r
                    for r in rows(z, name)
                    if r["from_stop_id"] in stop_ids and r["to_stop_id"] in stop_ids
                ],
            )
    (fixture / "README.md").write_text(README)

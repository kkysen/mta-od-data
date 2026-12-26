"""A feed saved before a closure was added to it gets the closure's trains
from another feed."""

from pathlib import Path
from zipfile import ZipFile

import pytest

from mta_od_data.gtfs_replaced import Replaced, rows, write_replaced

CLOSURE: Replaced = {
    "routes": ["A"],
    "feed": "new",
    "from": "2025-01-18",
    "to": "2025-05-18",
}
CALENDAR = "service_id,start_date,end_date\n"
DATES = "service_id,date,exception_type\n"
TRIPS = "route_id,trip_id,service_id\n"
STOP_TIMES = "trip_id,stop_id\n"


def write_feed(path: Path, files: dict[str, str]) -> None:
    with ZipFile(path, "w") as z:
        for name, text in files.items():
            z.writestr(name, text)


@pytest.fixture
def feeds(tmp_path: Path) -> tuple[Path, Path]:
    old, new = tmp_path / "old.zip", tmp_path / "new.zip"
    write_feed(
        old,
        {
            "stops.txt": "stop_id\nH11\n",
            "calendar.txt": CALENDAR + "a,20241216,20250606\n1,20241216,20250606\n",
            "calendar_dates.txt": DATES
            + "a,20250101,2\na,20250217,2\n1,20250217,2\n1,20250526,2\nL0,20250215,1\n",
            "trips.txt": TRIPS + "A,a1,a\nA,work,L0\n1,one,1\n1,late,L0\n",
            "stop_times.txt": STOP_TIMES + "a1,H11\nwork,H11\none,101\nlate,101\n",
        },
    )
    write_feed(
        new,
        {
            "calendar.txt": CALENDAR + "Weekday,20250323,20250518\n"
            "Sunday,20250323,20250518\n",
            "trips.txt": TRIPS + "A,a1,Weekday\n1,one,Weekday\n",
            "stop_times.txt": STOP_TIMES + "a1,H03\none,101\n",
        },
    )
    return old, new


def test_a_routes_trains_are_replaced_between_the_dates(
    feeds: tuple[Path, Path], tmp_path: Path
) -> None:
    out = tmp_path / "out.zip"
    write_replaced(*feeds, out, CLOSURE)
    with ZipFile(out) as z:

        def got(name: str) -> list[tuple[str, ...]]:
            return [tuple(r.values()) for r in rows(z, name)]

        assert got("stops.txt") == [("H11",)]
        assert got("calendar.txt") == [
            # The A's own trains stop the day before, and the other routes' don't.
            ("a", "20241216", "20250117"),
            ("1", "20241216", "20250518"),
            ("new-Weekday", "20250118", "20250518"),
        ]
        assert got("calendar_dates.txt") == [
            ("a", "20250101", "2"),
            ("1", "20250217", "2"),
            ("L0", "20250215", "1"),
        ]
        assert got("trips.txt") == [
            ("A", "a1", "a"),
            ("1", "one", "1"),
            ("1", "late", "L0"),
            ("A", "new-a1", "new-Weekday"),
        ]
        assert got("stop_times.txt") == [
            ("a1", "H11"),
            ("one", "101"),
            ("late", "101"),
            ("new-a1", "H03"),
        ]


def test_a_rebuilt_copy_is_identical(feeds: tuple[Path, Path], tmp_path: Path) -> None:
    first, second = tmp_path / "1.zip", tmp_path / "2.zip"
    write_replaced(*feeds, first, CLOSURE)
    write_replaced(*feeds, second, CLOSURE)
    assert first.read_bytes() == second.read_bytes()


def test_a_service_shared_with_another_route_is_an_error(
    feeds: tuple[Path, Path], tmp_path: Path
) -> None:
    shared: Replaced = {**CLOSURE, "routes": ["1"]}
    old, new = feeds
    write_feed(
        old,
        {
            "calendar.txt": CALENDAR + "all,20241216,20250606\n",
            "trips.txt": TRIPS + "A,a1,all\n1,one,all\n",
            "stop_times.txt": STOP_TIMES,
        },
    )
    with pytest.raises(ValueError, match="also run other routes' trains"):
        write_replaced(old, new, tmp_path / "out.zip", shared)

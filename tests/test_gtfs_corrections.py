"""A corrected copy of a feed leaves out stops
that the MTA's timetables include by mistake."""

from pathlib import Path
from zipfile import ZipFile

from mta_od_data.gtfs_corrections import mistakes, write_corrected

STOP_TIMES = """\
trip_id,stop_id,arrival_time,departure_time,stop_sequence
wrong,G14S,06:46:30,06:46:30,9
wrong,G20S,06:50:30,06:50:30,10
wrong,G21S,06:51:30,06:51:30,11
right,G14S,06:52:30,06:52:30,9
right,G21S,06:57:30,06:57:30,10
local,G19S,06:49:30,06:49:30,13
local,G20S,06:51:30,06:51:30,14
local,G21S,06:54:00,06:54:00,15
other,G14S,06:46:30,06:46:30,9
other,G20S,06:50:30,06:50:30,10
other,G21S,06:51:30,06:51:30,11
"""


def test_only_a_stop_a_train_passes_is_left_out(tmp_path: Path) -> None:
    feed, out = tmp_path / "feed.zip", tmp_path / "out.zip"
    with ZipFile(feed, "w") as z:
        trips = "route_id,trip_id\nF,wrong\nF,right\nF,local\nE,other\n"
        z.writestr("trips.txt", trips)
        z.writestr("stop_times.txt", STOP_TIMES)
    wrong = mistakes(feed)
    assert wrong == {("wrong", "10")}
    write_corrected(feed, out, wrong)
    with ZipFile(out) as z:
        assert z.read("trips.txt").decode() == trips
        assert z.read("stop_times.txt").decode() == STOP_TIMES.replace(
            "wrong,G20S,06:50:30,06:50:30,10\n", ""
        )
    assert not mistakes(out)

from pathlib import Path
from zipfile import ZipFile

from mta_od_data.analyze.common import Coord
from mta_od_data.ridership.segment_shapes import passing, segment_shapes, shapes_in

STOPS = "stop_id,stop_lat,stop_lon\n" + "".join(
    f"{stop}{way},40.7{i},-74\n" for i, stop in enumerate("123") for way in "NS"
)
SHAPES = "shape_id,shape_pt_sequence,shape_pt_lat,shape_pt_lon\n" + "".join(
    f"D,{i},40.7{lat},-74\n" for i, lat in enumerate(["0", "05", "1", "15", "2"])
)


def test_trains_without_a_shape_use_one_that_passes_their_stops(tmp_path: Path) -> None:
    feed = tmp_path / "feed.zip"
    with ZipFile(feed, "w") as z:
        z.writestr("stops.txt", STOPS)
        z.writestr("shapes.txt", SHAPES)
        # The D goes past 2, where only the B stops.
        z.writestr(
            "trips.txt", "route_id,trip_id,service_id,shape_id\nD,d,w,D\nB,b,w,\n"
        )
        z.writestr(
            "stop_times.txt",
            "trip_id,stop_id,stop_sequence\nd,1S,1\nd,3S,2\nb,3N,1\nb,2N,2\nb,1N,3\n",
        )
    lats = {ends: [c.lat for c in shape] for ends, shape in shapes_in(feed).items()}
    assert lats == {
        frozenset("13"): [40.70, 40.705, 40.71, 40.715, 40.72],
        frozenset("12"): [40.70, 40.705, 40.71],
        frozenset("23"): [40.71, 40.715, 40.72],
    }
    assert segment_shapes([feed]) == shapes_in(feed)


def test_no_shape_passes_the_stops() -> None:
    assert (
        passing([[Coord(40.7, -74), Coord(40.8, -74)]], Coord(41, -74), Coord(42, -74))
        == ()
    )

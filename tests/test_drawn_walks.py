"""Test walks derived from hand-read station drawings, on a small made-up station."""

import csv

import numpy as np
from shapely.geometry import box

from mta_od_data.drawn_walks import (
    DEFAULT_OUT,
    TABLES,
    Drawing,
    drawn_walks,
    fit_page,
    load,
    to_ground,
)
from mta_od_data.osm_walks import Platforms

# Two platforms 100 m long, 20 m apart, and a mezzanine 11 ft over them.
DRAWING: Drawing = {
    "station": "Test",
    "source": "",
    "platforms": {
        "south": {
            "way": "w1",
            "start": "west",
            "ft": 0,
            # The page is 2 px per metre, with north at the top.
            "page": [(0, 200), (200, 200)],
            "stairs": {"south_stairs": 0.25},
        },
        "north": {
            "way": "w2",
            "start": "east",
            "ft": 0,
            "page": [(200, 160), (0, 160)],
            "stairs": {"north_stairs": 0.75},
        },
    },
    "points": {
        "mezzanine_south": {"ft": 11, "page": (50, 200)},
        "mezzanine_north": {"ft": 11, "page": (50, 160)},
    },
    "floors": {"mezzanine": ["mezzanine_south", "mezzanine_north"]},
    "climbs": [
        {"between": ("south_stairs", "mezzanine_south"), "by": "stairs"},
        {"between": ("north_stairs", "mezzanine_north"), "by": "stairs"},
    ],
}


def platforms() -> Platforms:
    out = Platforms(set())
    out.outlines = {"w1": box(0, -2, 100, 2), "w2": box(0, 18, 100, 22)}
    return out


def test_up_across_and_down() -> None:
    walks = {(a, b): w for a, b, w in drawn_walks(DRAWING, platforms())}
    assert set(walks) == {("w1", "w2"), ("w2", "w1")}
    way = walks["w1", "w2"]
    # 11 ft is 3.35 m, which is 6.7 m along stairs at 30 degrees.
    # The walk also goes 20 m across.
    assert round(way.walk.metres, 1) == 20.0
    assert round(way.walk.stairs_up, 1) == round(way.walk.stairs_down, 1) == 6.7
    # The stairs are a quarter of the way from the west end,
    # whichever end the distance is given from.
    assert way.along is not None and walks["w2", "w1"].along is not None
    assert round(way.length or 0) == 100
    assert min(way.along, 100 - way.along) == 25


def test_a_page_fits_the_ground() -> None:
    page = np.array([(0, 0), (10, 0), (10, 20)])
    # The page turned a quarter turn left, at half a metre per px, and shifted.
    ground = np.array([(5, 5), (5, 10), (15, 10)])
    fit = fit_page(page, ground)
    assert np.allclose(to_ground(fit, (10, 20)), (15, 10))


def test_every_table_is_in_the_walks() -> None:
    with DEFAULT_OUT.open(newline="") as f:
        written = {(r["from_platform"], r["to_platform"]) for r in csv.DictReader(f)}
    for path in TABLES.glob("*.json5"):
        ways = {p["way"] for p in load(path)["platforms"].values()}
        # Each platform has a walk to some other platform and one from some other,
        # not necessarily every other:
        # 4 Av-9 St's R platforms are only joined by way of the F and G's.
        assert {a for a, b in written if b in ways} == ways
        assert {b for a, b in written if a in ways} == ways

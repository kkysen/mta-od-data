from datetime import date
from pathlib import Path
from typing import Any

import pytest
from routed_paths import write_riders, write_texts

from mta_od_data._raptor import PathRiders
from mta_od_data.analyze.common import connection
from mta_od_data.analyze.path_riders import AS_ROUTED, factors
from mta_od_data.ridership.compute import (
    Hop,
    base_route,
    build_events,
    built,
    line_hops_table,
    line_rows,
    load_legs,
    place_rows,
    ride_routes,
    route_groups,
    route_groups_table,
    route_rows,
    trunk_hops,
)

# `riders` has a single column.
NAMES = ["r0"]


def test_route_groups_split_variants_only_beside_them() -> None:
    routes = ["6", "6X", "5", "1"]
    assert route_groups("6", routes) == ["6", "6L"]
    assert route_groups("6X", routes) == ["6", "6X"]
    # No 5X ran, so no 5L either.
    assert route_groups("5", routes) == ["5"]
    assert route_groups("SI", routes) == []
    assert [base_route(g) for g in ["6L", "6X", "6", "L"]] == ["6", "6", "6", "L"]


@pytest.fixture
def riders(tmp_path: Path) -> PathRiders:
    """The average riders of some paths, with their legs loaded,
    as `ridership` reads them."""
    rows = [
        # A change between two routes at the same stop.
        ("N R01>R11 | R R11>R13", 1.0),
        # A walk between two stations of a complex.
        ("1 120>127 | walk 127>R16 | W R16>R15", 2.0),
        # Express variant, over a stretch of the line.
        ("6X 621>631", 4.0),
        ("Q Q05>Q04>Q03>B08>R14>R16", 8.0),
    ]
    by_path, texts = tmp_path / "path-riders.parquet", tmp_path / "texts.parquet"
    write_riders(by_path, [(0, 1, 2, i, r) for i, (_, r) in enumerate(rows)])
    write_texts(texts, [path for path, _ in rows])
    unscaled = factors(date(2025, 9, 16), AS_ROUTED)
    riders = PathRiders.load([(by_path, texts, 1, [unscaled])])
    built.clear()
    assert load_legs(riders) == NAMES
    connection().execute(
        "CREATE OR REPLACE TEMP TABLE directions AS "
        "SELECT * FROM (VALUES ('N', 'R01', 'R11', 'S', 'S', 'p1', 'p2'), "
        "('R', 'R11', 'R13', 'S', 'S', 'p2', 'p3')) t(route, a, b, da, db, pa, pb)"
    )
    built["directions"] = "test"
    return riders


def by_stop(rows: list[tuple[Any, ...]]) -> dict[tuple[Any, ...], tuple[Any, ...]]:
    """`place_rows`' rows, keyed by (stop, direction).
    Each key has one platform here."""
    return {tuple(r[:2]): tuple(r[-5:]) for r in rows}


def test_place_counts_boardings_alightings_and_transfers(riders: PathRiders) -> None:
    kept, groups = ride_routes([])
    route_groups_table(groups)
    build_events(kept, NAMES, merge=False)
    got = by_stop(place_rows(False, NAMES))
    # (riders on + off, on, off, transfers on + off, staying on)
    assert got[("R11", "S")] == (2.0, 1.0, 1.0, 2.0, 0.0)
    # At R11, riders get off the N and onto the R on the same platform.
    assert {r[2] for r in place_rows(False, NAMES) if r[0] == "R11"} == {"p2"}
    assert got[("R01", "S")] == (1.0, 1.0, 0.0, 0.0, 0.0)
    # No direction known for the walk's stations.
    assert got[("127", "")] == (2.0, 0.0, 2.0, 2.0, 0.0)
    assert got[("R16", "")] == (10.0, 2.0, 8.0, 2.0, 0.0)
    # At 72 St, riders on the Q only stay on, as at the other stops on the way.
    assert got[("Q03", "")] == (0.0, 0.0, 0.0, 0.0, 8.0)


def test_route_filter_merges_same_stop_changes(riders: PathRiders) -> None:
    kept, groups = ride_routes(["N", "R", "W"])
    route_groups_table(groups)
    build_events(kept, NAMES, merge=True)
    got = by_stop(place_rows(False, NAMES))
    # The N to R change at R11 is merged into one ride,
    # so riders there don't get off or on, but stay on.
    assert got[("R11", "S")] == (0.0, 0.0, 0.0, 0.0, 1.0)
    assert got[("R01", "S")] == (1.0, 1.0, 0.0, 0.0, 0.0)
    # Boarding the W after a walk still counts as a transfer.
    assert got[("R16", "")] == (2.0, 2.0, 0.0, 2.0, 0.0)


def test_routes_count_each_journey_once_per_row(riders: PathRiders) -> None:
    kept, groups = ride_routes([])
    route_groups_table(groups)
    got = dict(route_rows(riders, with_line=False))
    assert got["6"] == 4.0
    assert got["6X"] == 4.0
    assert got["N"] == 1.0
    assert got["W"] == 2.0


def test_lines_count_rides_between_consecutive_stops_on_them(
    riders: PathRiders,
) -> None:
    kept, groups = ride_routes([])
    route_groups_table(groups)
    stops = ["R14", "B08", "Q03", "Q04", "Q05"]
    line_hops_table(trunk_hops("SAS Phase 1", {"tracks": [stops]}))
    assert dict(line_rows(riders)) == {"SAS Phase 1": 8.0}


def test_trunks_tell_their_tracks_apart() -> None:
    trunk = {
        "tracks": [{"routes": ["E"], "stops": ["G05", "G06"]}],
        "local": [["A27", "A28", "A30"]],
        "express": [["A27", "A28"]],
        "express_routes": ["A"],
    }
    assert trunk_hops("8 Av", trunk) == [
        Hop("8 Av", "G05", "G06", ("E",)),
        Hop("8 Av", "A27", "A28"),
        Hop("8 Av", "A28", "A30"),
        Hop("8 Av local", "A27", "A28", not_routes=("A",)),
        Hop("8 Av local", "A28", "A30"),
        Hop("8 Av express", "A27", "A28", routes=("A",)),
    ]

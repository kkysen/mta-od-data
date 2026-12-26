from datetime import date
from math import isclose

from mta_od_data.ridership.intensity_compute import Passed, Passing
from mta_od_data.ridership.ntd import Costs, load_ntd
from mta_od_data.ridership.operating_cost import Use, divided, summed, total, uses

AB, BC = map(frozenset, ("AB", "BC"))
COSTS: Costs = {
    "vehicle_operations": 100,
    "vehicle_maintenance": 200,
    "facility_maintenance": 300,
    "general_administration": 60,
}


def test_each_cost_is_divided_by_what_drives_it() -> None:
    used = {"1": Use(1, 1, 1, 1, 1, 1), "2": Use(1, 1, 1, 3, 1, 2)}
    one, two = divided(COSTS, used).values()
    assert (one.running, two.running) == (25, 75)
    assert (one.maintaining, two.maintaining) == (100, 100)
    assert (one.facilities, two.facilities) == (100, 200)
    # In proportion to the rest: 225 and 375 of 600.
    assert (one.administration, two.administration) == (22.5, 37.5)
    assert isclose(summed([one, two]).total, total(COSTS))


def test_routes_share_a_track_by_their_trains() -> None:
    day = date(2025, 9, 3)
    run = Passed(
        {day: 1},
        {
            "1": {AB: Passing(10, 3), BC: Passing(10, 3)},
            "2": {AB: Passing(20, 1)},
        },
        {},
        {},
        {"Line": {AB: {"1": 3, "2": 1}, BC: {"1": 3}}},
        {"1": {day: 5}, "2": {day: 6}},
        {"1": 7, "2": 8},
        {AB: 4.0, BC: 1.0},
    )
    used = uses(run, {"1": 500, "2": 600})
    # Three quarters of the 4 miles that they share, and the mile that they don't.
    assert used["1"] == Use(5, 50, 15, 7, 7500, 4)
    assert used["2"] == Use(6, 80, 4, 8, 2400, 1)


def test_costs_are_for_years_with_other_numbers() -> None:
    ntd = load_ntd()
    assert ntd["costs"].keys() <= ntd["annual"].keys()
    # The NTD's total.
    assert total(ntd["costs"]["2025"]) == 6676814205

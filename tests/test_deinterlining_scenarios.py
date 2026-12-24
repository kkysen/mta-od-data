"""The checked-in `scenarios.json5` must still load.
It's edited by hand, and without this test
a typo in a station name, line, or route
would only show up when `mta-od-data analyze deinterlining` resolves it.
"""

import json
from collections.abc import Mapping
from pathlib import Path

import pytest

from mta_od_data import DATA
from mta_od_data.analyze.common import (
    Complex,
    ComplexesById,
    Coord,
    Station,
    complexes_of,
)
from mta_od_data.analyze.deinterlining import NO_WALK, Outcome, Walks, resolve_scenarios
from mta_od_data.analyze.scenarios import (
    SCENARIOS_FILE,
    ScenarioError,
    ScenarioFile,
    StationIndex,
)

COMPLEXES = DATA / "complexes.csv"
STATIONS = DATA / "stations.csv"


@pytest.fixture(scope="module")
def complexes_by_id() -> ComplexesById:
    return Complex.load_all(COMPLEXES)


@pytest.fixture(scope="module")
def stations(complexes_by_id: ComplexesById) -> list[Station]:
    return Station.load_all(STATIONS, complexes_by_id)


@pytest.fixture(scope="module")
def station_index(
    complexes_by_id: ComplexesById, stations: list[Station]
) -> StationIndex:
    return StationIndex.build(complexes_of(complexes_by_id), stations)


@pytest.fixture(scope="module")
def scenario_file(station_index: StationIndex) -> ScenarioFile:
    return ScenarioFile.load(SCENARIOS_FILE, station_index)


def test_scenarios_file_loads(scenario_file: ScenarioFile) -> None:
    assert scenario_file.categories, f"{SCENARIOS_FILE} has no categories"
    for category in scenario_file.categories:
        assert category.scenarios, f'category "{category.name}" has no scenarios'


def test_every_category_resolves(
    scenario_file: ScenarioFile, station_index: StationIndex
) -> None:
    """`--category` selects one category on its own,
    so each category has to give both a set of routes and something to compare."""
    for category in scenario_file.categories:
        comparison = resolve_scenarios(
            categories=[category.name],
            scenario_file=SCENARIOS_FILE,
            station_index=station_index,
        )
        assert comparison.routes, f'category "{category.name}" resolves to no routes'
        assert len(comparison.scenarios) > 1, (
            f'category "{category.name}" has nothing to compare against CURRENT'
        )


CONFLICT_ROUTES = ["B", "D", "N", "Q", "R"]
# A real complex on a real line, so that the tests fail on the conflict
# and not on a name that doesn't resolve.
CONFLICT_STATION = {"line": "Broadway - Brighton", "stations": ["Kings Hwy"]}


def write_scenarios(tmp_path: Path, categories: Mapping[str, object]) -> Path:
    path = tmp_path / "scenarios.json5"
    path.write_text(json.dumps(categories))
    return path


def test_a_group_cannot_add_and_remove_the_same_route(
    tmp_path: Path, station_index: StationIndex
) -> None:
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Self-contradicting",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [{"add": ["B"], "remove": ["B"], **CONFLICT_STATION}],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match="both adds and removes"):
        ScenarioFile.load(path, station_index)


def test_a_repeated_station_is_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """A list in a scenario file stands for a set,
    so a repeated entry adds nothing, and can't be seen in a report.
    It's either a pasting mistake,
    or a copied entry that was never renamed to the station it was added for."""
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Repeated station",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [
                        {
                            "line": "Broadway - Brighton",
                            "add": ["N"],
                            "remove": ["B"],
                            "stations": ["Kings Hwy", "Kings Hwy"],
                        }
                    ],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match=r"duplicate entries: \['Kings Hwy'\]"):
        ScenarioFile.load(path, station_index)


def test_a_repeated_route_is_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Repeated route",
                    "routes": [*CONFLICT_ROUTES, "B"],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match=r"duplicate entries: \['B'\]"):
        ScenarioFile.load(path, station_index)


def test_an_unsorted_route_list_is_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """Duplicates are checked first, and reported as duplicates.
    A repeated entry is also out of order,
    and `['B']` says more about it than the sorted list
    that the order check would print."""
    path = write_scenarios(
        tmp_path,
        {"X": [{"name": "Unsorted", "routes": ["D", "B", "N", "Q", "R"]}]},
    )
    with pytest.raises(ScenarioError, match=r"out of order: expected"):
        ScenarioFile.load(path, station_index)


def test_stations_out_of_line_order_are_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """Reversed order is fine,
    since the end a group is listed from depends on the junction it's about.
    Shuffled order is not."""
    stations = ["7 Av", "Prospect Park", "Church Av", "Newkirk Plaza"]
    reversed_group = {
        "line": "Broadway - Brighton",
        "add": ["N"],
        "remove": ["B"],
        "stations": stations[::-1],
    }
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Reversed",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [reversed_group],
                }
            ]
        },
    )
    ScenarioFile.load(path, station_index)

    shuffled = [*stations[2:], *stations[:2]]
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Shuffled",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [{**reversed_group, "stations": shuffled}],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match="the order the line passes them"):
        ScenarioFile.load(path, station_index)


def test_two_groups_cannot_name_one_station_on_one_line(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """This is an error even if the two groups agree.
    A station takes only one change of routes,
    and merging two groups would give a routing that neither one describes."""
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Twice-overridden",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [
                        {"add": ["N"], "remove": ["B"], **CONFLICT_STATION},
                        {"add": ["D"], "remove": ["Q"], **CONFLICT_STATION},
                    ],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match="two override groups"):
        ScenarioFile.load(path, station_index)


def test_a_repeated_category_is_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """The file is written as text, not with `write_scenarios`,
    since a Python dict can't hold a duplicate key.
    By default, JSON5 silently keeps the last one,
    which would leave a whole category's scenarios out of the report."""
    path = tmp_path / "scenarios.json5"
    entry = f'{{"name": "S", "routes": {json.dumps(CONFLICT_ROUTES)}}}'
    path.write_text(f'{{"X": [{entry}], "X": [{entry}]}}')
    with pytest.raises(ScenarioError, match="Duplicate key"):
        ScenarioFile.load(path, station_index)


def test_scenarios_that_slug_alike_are_rejected(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """These two names would share one CSV file:
    `slugify` drops the punctuation that tells them apart,
    so the second run would overwrite the first."""
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {"name": "A/C CPW Express", "routes": CONFLICT_ROUTES},
                {"name": "A C CPW Express", "routes": CONFLICT_ROUTES},
            ]
        },
    )
    with pytest.raises(ScenarioError, match="can't be told apart"):
        ScenarioFile.load(path, station_index)


def test_a_name_two_complexes_share_on_one_line_is_ambiguous(tmp_path: Path) -> None:
    """Then there's no way to know which complex an override means.
    The index used to pick whichever station row came last.

    The data here is made up, because today's reference data has no such pair.
    The failure would arrive silently with a new station file,
    as a scenario applying to the wrong complex.
    """

    def complex(complex_id: int) -> Complex:
        return Complex(
            complex_id=complex_id,
            name="72 St",
            routes=frozenset({"B"}),
            loc=Coord(lat=0.0, lon=0.0),
            borough="M",
            cbd=False,
        )

    def station(complex: Complex) -> Station:
        return Station(
            complex=complex,
            name="72 St",
            routes=frozenset({"B"}),
            loc=Coord(lat=0.0, lon=0.0),
            line="Central Park West",
            station_id=complex.complex_id,
        )

    complexes = [complex(1), complex(2)]
    stations = [station(c) for c in complexes]
    index = StationIndex.build(complexes, stations)
    with pytest.raises(ScenarioError, match="names 2 station complexes"):
        index.resolve("72 St", "Central Park West", path=tmp_path / "scenarios.json5")


def test_removing_a_route_the_line_does_not_serve_is_an_error(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """The check is per line, not per complex.

    62 St/New Utrecht Av is one complex on two lines:
    `D` stops at its West End station, and `N` at its Sea Beach station.
    Removing `D` from the Sea Beach station does nothing,
    but it passed when the check looked at the whole complex,
    which serves both.
    """
    path = write_scenarios(
        tmp_path,
        {
            "X": [
                {
                    "name": "Wrong line",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [
                        {
                            "line": "Sea Beach",
                            "remove": ["D"],
                            "stations": ["New Utrecht Av"],
                        },
                    ],
                }
            ]
        },
    )
    with pytest.raises(ScenarioError, match="only serves"):
        ScenarioFile.load(path, station_index)


def test_two_categories_cannot_disagree_about_a_route(
    tmp_path: Path, station_index: StationIndex
) -> None:
    """`RouteDelta.apply` removes before it adds,
    so if one category adds a route and another removes it,
    the route would silently stay.
    Combining them raises an error instead."""
    path = write_scenarios(
        tmp_path,
        {
            "Adds": [
                {
                    "name": "Adds B",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [{"add": ["B"], "remove": [], **CONFLICT_STATION}],
                }
            ],
            "Removes": [
                {
                    "name": "Removes B",
                    "routes": CONFLICT_ROUTES,
                    "overrides": [{"add": [], "remove": ["B"], **CONFLICT_STATION}],
                }
            ],
        },
    )
    # Either alone is fine; only the combination is ambiguous.
    for category in ("Adds", "Removes"):
        resolve_scenarios(
            categories=[category], scenario_file=path, station_index=station_index
        )
    with pytest.raises(ScenarioError, match="disagree about route"):
        resolve_scenarios(
            categories=["Adds", "Removes"],
            scenario_file=path,
            station_index=station_index,
        )


# This removes every route Kings Hwy has on the Brighton line,
# leaving it with none.
# A plan can legitimately take away a station's service,
# so the comparison has to classify trips to it instead of crashing.
STRANDING_SCENARIOS = {
    "Strip": [
        {
            "name": "No B/Q at Kings Hwy",
            "routes": ["B", "Q"],
            "overrides": [
                {
                    "line": "Broadway - Brighton",
                    "remove": ["B", "Q"],
                    "stations": ["Kings Hwy"],
                },
            ],
        },
    ],
}


def test_a_stranded_pair_is_far_not_a_crash(
    tmp_path: Path,
    station_index: StationIndex,
    complexes_by_id: ComplexesById,
    stations: list[Station],
) -> None:
    """A trip between two stations that have none of the comparison's routes
    in the scenario.
    No walk at either end makes it a one-seat ride, which is what `far` means."""
    path = write_scenarios(tmp_path, STRANDING_SCENARIOS)
    comparison = resolve_scenarios(
        categories=["Strip"], scenario_file=path, station_index=station_index
    )
    # The scenario strands the origin,
    # and the destination isn't on the B or Q to begin with.
    # The origin is in scope only because today's routing serves it.
    origin = station_index.resolve("Kings Hwy", "Broadway - Brighton", path=path)
    dest = station_index.resolve("Astoria-Ditmars Blvd", "Astoria", path=path)
    # Scope the run as `deinterlining()` does:
    # every complex that some scenario gives one of the comparison's routes.
    scope = frozenset(
        complex
        for complex in complexes_of(complexes_by_id)
        if any(s.routes_of(complex) for s in comparison.scenarios)
    )
    assert origin in scope, "the origin should be in scope today"

    result = comparison.classify(
        pairs=[(origin, dest, 100.0)],
        scope=scope,
        walks=Walks(
            stations=stations,
            complex_stations=station_index.complex_stations,
            close_threshold_m=300.0,
        ),
    )
    stranded = result.results[-1].rows[0]
    assert stranded.outcome is Outcome.FAR
    assert stranded.walk == NO_WALK

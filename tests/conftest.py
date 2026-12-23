"""Options of `pytest`'s for this project."""

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--regenerate",
        action="store_true",
        help="write the reports out of date (`test_analyze_snapshots.py`), "
        "rather than failing on them",
    )


@pytest.fixture
def regenerate(pytestconfig: pytest.Config) -> bool:
    return bool(pytestconfig.getoption("--regenerate"))

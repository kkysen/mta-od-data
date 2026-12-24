"""`DayCoverage.query` caches its answer for each extract, and only for that extract.

The answer depends on the extract file, and a command asks for it
before reading anything else,
so several commands in one process share one scan of the file.
That makes the cache key the thing to test:
a file whose contents change under the same name has to be scanned again.
"""

from pathlib import Path

import duckdb
import pytest

from mta_od_data.analyze import common
from mta_od_data.analyze.common import DayCoverage, DayFilterError, _day_coverage

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
WEEKDAY_FILTER = '"Day of Week" IN (?, ?, ?, ?, ?)'


def write_extract(path: Path, rows: list[tuple[int, int, str]]) -> Path:
    """A parquet with just the columns a coverage query reads."""
    values = ", ".join(f"({year}, {month}, '{day}')" for year, month, day in rows)
    duckdb.connect().execute(
        f"""
        COPY (
            SELECT * FROM (VALUES {values})
            AS t("Year", "Month", "Day of Week")
        ) TO '{path}' (FORMAT PARQUET)
        """
    )
    return path


@pytest.fixture(autouse=True)
def own_query_cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Cache each test's scans next to its extracts, not in the real cache.
    Its throwaway files would only fill the real cache
    with entries that are never read again."""
    monkeypatch.setattr(common, "QUERIES", tmp_path / "queries")


@pytest.fixture
def extract(tmp_path: Path) -> Path:
    return write_extract(
        tmp_path / "extract.parquet",
        [(2025, 1, day) for day in [*WEEKDAYS, "Saturday"]],
    )


def test_coverage_counts_month_and_day_groups(extract: Path) -> None:
    coverage = DayCoverage.query(extract, WEEKDAY_FILTER, WEEKDAYS)
    assert coverage == DayCoverage(
        n_days=5, first_month="2025-01", last_month="2025-01"
    )


def test_the_same_extract_and_filter_is_queried_once(extract: Path) -> None:
    # Check identity, not equality:
    # two scans of a 351MB file would also give equal `DayCoverage`s,
    # and the cache is there to avoid the second scan.
    assert DayCoverage.query(extract, WEEKDAY_FILTER, WEEKDAYS) is DayCoverage.query(
        extract, WEEKDAY_FILTER, WEEKDAYS
    )


def test_a_rewritten_extract_is_queried_again(extract: Path) -> None:
    """`fetch od` writes a new extract to the same path.
    A cache keyed on the path alone would keep returning the old answer."""
    before = DayCoverage.query(extract, WEEKDAY_FILTER, WEEKDAYS)
    write_extract(extract, [(2026, m, "Monday") for m in (1, 2, 3)])
    after = DayCoverage.query(extract, WEEKDAY_FILTER, WEEKDAYS)
    assert (before.n_days, before.last_month) == (5, "2025-01")
    assert (after.n_days, after.last_month) == (3, "2026-03")


def test_a_filter_matching_nothing_says_so(extract: Path) -> None:
    """The error is raised on every call, from a single scan.
    A filter that matches nothing is still an answer about the extract,
    and without caching it,
    asking twice would read the whole file again to learn nothing."""
    raised = []
    for _ in range(2):
        with pytest.raises(DayFilterError, match="Sunday") as caught:
            DayCoverage.query(extract, '"Day of Week" IN (?)', ["Sunday"])
        raised.append(caught.value)
    first, second = raised
    assert _day_coverage.cache_info().hits >= 1, "the second call read the file again"
    # Each call raises a new error with the same message.
    # Raising one instance twice would give the second caller
    # the first call's traceback.
    assert first is not second
    assert first.args == second.args

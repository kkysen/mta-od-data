"""Reports' tables and charts are each in a `<details>` of their own."""

import re

import pytest

from mta_od_data import ROOT
from mta_od_data.analyze.markdown import collapsible_tables

TABLE = "| A |\n| --- |\n| 1 |"


def wrapped(opening: str) -> str:
    return f"{opening}\n<summary>The table</summary>\n\n{TABLE}\n\n</details>"


@pytest.mark.parametrize(
    ("opened", "opening"), [(True, "<details open>"), (False, "<details>")]
)
def test_each_table_is_collapsible(opened: bool, opening: str) -> None:
    report = f"# Title\n\n{TABLE}\n\nBetween.\n\n{TABLE}"
    table = wrapped(opening)
    assert (
        collapsible_tables(report, opened=opened)
        == f"# Title\n\n{table}\n\nBetween.\n\n{table}"
    )


def test_a_table_already_collapsible_is_left_alone() -> None:
    report = f"{wrapped('<details>')}\n"
    assert collapsible_tables(report, opened=True) == report


def test_every_committed_table_and_chart_is_collapsible() -> None:
    reports = [ROOT / "README.md", *(ROOT / "src").rglob("*.md")]
    for path in reports:
        text = path.read_text()
        assert collapsible_tables(text, opened=True) == text, path
        outside = re.sub(r"<details.*?</details>", "", text, flags=re.DOTALL)
        assert "\n![" not in outside, path

"""Reports' tables and charts are collapsible, and their routes are bullets."""

import re

import pytest

from mta_od_data import ROOT
from mta_od_data.analyze.markdown import (
    collapsible_section,
    collapsible_tables,
    title_case,
)
from mta_od_data.bullets import BULLETS, HERE, URL, pieces, with_bullets
from mta_od_data.bullets.__main__ import svg

TABLE = "| A |\n| --- |\n| 1 |"


def wrapped(opening: str) -> str:
    return f"{opening}\n<summary>Table</summary>\n\n{TABLE}\n\n</details>"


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


def test_every_committed_route_is_a_bullet() -> None:
    reports = [ROOT / "README.md", ROOT / "raptor" / "README.md"]
    reports += (ROOT / "src").rglob("*.md")
    for path in reports:
        # Design docs write routes the way the code does, so skip them.
        if not path.stem.endswith("_design"):
            assert with_bullets(path.read_text()) == path.read_text(), path


def said(report: str) -> str:
    """`report` as it reads when copied as plain text, with each bullet in `<>`."""
    return re.sub(rf"!\[([^]]*)\]\({URL}/\w+\.svg\)", r"<\1>", with_bullets(report))


@pytest.mark.parametrize(
    ("text", "copied"),
    [
        ("served by B,D,N,Q,R: the", "served by <B> <D> <N> <Q> <R>: the"),
        ("the B, D, N, or Q.", "the <B> <D> <N> <Q>."),
        ("36 St (N/R) and 5 Av (6X)", "36 St (<N> <R>) and 5 Av (<6X>)"),
        ("4 Av (Q→B,D)", "4 Av (<Q>→<B> <D>)"),
        ("| 34 St, Uptown & Downtown [A] |", "| 34 St, Uptown & Downtown <A> |"),
        ("| Outbound [7] & Astoria N,W |", "| Outbound <7> & Astoria <N> <W> |"),
        ("F 63 St, like [R], at", "<F> 63 St, like <R>, at"),
        ("| Route | # |\n| 7 | 7 |", "| Route | # |\n| <7> | 7 |"),
        ("| Route |\n| FS |", "| Route |\n| <S (Franklin Av)> |"),
        ("| Day | B |", "| Day | <B> |"),
        ("| 15 [E] 9.3 [6X] |", "| 15 <E> 9.3 <6X> |"),
        # Not routes: numbers, times, names, code, and links.
        ("A 7 Av/6 Av trip, 6,307 at 4:07", "A 7 Av/6 Av trip, 6,307 at 4:07"),
        ("`--routes B,D` [A,C](x.md)", "`--routes B,D` [A,C](x.md)"),
        ("R143, R160, and R179", "R143, R160, and R179"),
    ],
)
def test_routes_are_bullets(text: str, copied: str) -> None:
    assert said(text) == copied


def test_every_bullet_is_drawn() -> None:
    assert {p.stem for p in HERE.glob("*.svg")} == set(BULLETS)
    for route, bullet in BULLETS.items():
        assert (HERE / f"{route}.svg").read_text() == svg(bullet)


def test_a_labels_bullets_have_no_separators() -> None:
    label = pieces("Times Sq-42 St (1,2), Uptown")
    assert label == ["Times Sq-42 St", BULLETS["1"], BULLETS["2"], "Uptown"]
    assert pieces("4 Av: R") == ["4 Av:", BULLETS["R"]]
    assert pieces("15 [E] 9.3 [F]") == ["15", BULLETS["E"], "9.3", BULLETS["F"]]
    assert pieces("GS") == [BULLETS["GS"]]
    assert pieces("8:15 AM to 9:15 AM") == ["8:15 AM to 9:15 AM"]


def test_a_titles_major_words_are_capitalized() -> None:
    assert title_case("line and route") == "Line and Route"
    assert (
        title_case("6 Av express/Broadway express") == "6 Av Express/Broadway Express"
    )
    assert title_case("Zone (below 60th St)") == "Zone (Below 60th St)"
    assert title_case("the 7 at 61 St-Woodside") == "The 7 at 61 St-Woodside"


def test_a_section_opens_from_its_heading() -> None:
    lines = collapsible_section("By Route", TABLE, opened=False)
    text = "\n".join(lines)
    assert text.startswith("<details>\n<summary><h2>By Route</h2></summary>\n\n")
    # The table inside the section is still collapsible on its own.
    assert collapsible_tables(TABLE, opened=False) in text
    assert text.count("<details>") == text.count("</details>") == 2

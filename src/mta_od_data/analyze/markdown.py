"""Markdown table syntax, kept apart from what the tables say.

Deliberately not `tabulate` or another table library:
they pad every cell to its column's width,
and a committed report repadded because one number gained a digit
is a diff the size of the table for a change the size of a digit.
See `table_rule` for the rest of that argument.
"""

import re

from mta_od_data.bullets import with_bullets


def table_rule(alignments: str) -> str:
    """A markdown table's header rule, `l`/`r` per column.

    Right-aligned numeric columns so a reader can compare magnitudes
    down a column at a glance.
    Alignment markers only, not padding:
    a rendered table lines up either way,
    while padding the source to the widest cell
    means one number gaining a digit repads its whole column
    and every row of a committed report shows as changed.
    """
    cells = {"l": " --- ", "r": " ---: "}
    return "|" + "|".join(cells[a] for a in alignments) + "|"


def table_row(*cells: str) -> str:
    """One markdown table row, `| |` for an empty cell.

    Not `|  |`: a cell padded on both sides of nothing
    is trailing whitespace, which markdown linters flag.
    """
    return "|" + "|".join(f" {cell} " if cell else " " for cell in cells) + "|"


# Words a title has in lowercase, unless they're its first.
MINOR_WORDS = frozenset(
    [
        "a",
        "an",
        "and",
        "as",
        "at",
        "but",
        "by",
        "for",
        "in",
        "of",
        "on",
        "or",
        "the",
        "to",
    ]
)


def title_case(text: str) -> str:
    """`text` with its major words capitalized, as a page's title has them,
    for one made from names that aren't: `6 Av express` as `6 Av Express`."""
    return re.sub(
        r"(?<![\w'-])[a-z]+",
        lambda m: (
            m[0] if m.start() and m[0] in MINOR_WORDS else m[0][0].upper() + m[0][1:]
        ),
        text,
    )


def published(report: str, *, opened: bool) -> str:
    """`report` as it's committed: its tables collapsible, and its routes bullets."""
    return with_bullets(collapsible_tables(report, opened=opened))


def collapsible_tables(report: str, *, opened: bool) -> str:
    """`report` with each table not already in a `<details>` in one of its own,
    `opened` or not to begin with.

    Over the whole report just before it's written, not at each table,
    so no table can be left out.
    A report with charts has its tables closed, as the charts are easier to read;
    one without has them open, as they're all it has to show.
    """
    out: list[str] = []
    depth = 0
    in_table = False
    # And a last line that's no table's, to end one at the report's end.
    for line in [*report.split("\n"), None]:
        row = line is not None and line.startswith("|") and depth == 0
        if row and not in_table:
            out += [details(opened=opened), "<summary>Table</summary>", ""]
        elif in_table and not row:
            out += ["", "</details>"]
        in_table = row
        if line is None:
            break
        depth += line.startswith("<details") - line.startswith("</details")
        out.append(line)
    return "\n".join(out)


def collapsible_chart(title: str, file: str, summary: str = "Chart") -> list[str]:
    """A chart, open to begin with, under its `summary`:
    one of its own if another chart is under the same heading."""
    return [
        details(opened=True),
        f"<summary>{summary}</summary>",
        "",
        f"![{title}]({file})",
        "",
        "</details>",
    ]


def collapsible_section(title: str, body: str, *, opened: bool) -> list[str]:
    """A section a reader opens by clicking its heading, its own tables collapsible.

    The heading is HTML, as Markdown's isn't one inside a `<summary>`."""
    return [
        details(opened=opened),
        f"<summary><h2>{title}</h2></summary>",
        "",
        collapsible_tables(body, opened=opened),
        "",
        "</details>",
    ]


def details(*, opened: bool) -> str:
    return "<details open>" if opened else "<details>"


def collapsed(summary: str, body: list[str]) -> list[str]:
    """A section a reader opens by clicking its `summary`.

    Markdown has no such thing, so this is the HTML both GitHub and most
    viewers render for it. The blank lines are what makes the markdown
    inside it markdown: without them a table renders as its own source.
    """
    return ["<details>", f"<summary>{summary}</summary>", "", *body, "</details>", ""]

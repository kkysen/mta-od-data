"""Markdown table syntax, kept separate from the tables' contents.

This deliberately doesn't use `tabulate` or another table library.
They pad every cell to its column's width,
so when one number in a committed report gains a digit,
the whole table is repadded and shows up in the diff.
See `table_rule`.
"""

import re

from mta_od_data.bullets import with_bullets


def table_rule(alignments: str) -> str:
    """A markdown table's header rule, with one `l` or `r` per column.

    Numeric columns are right-aligned so a reader can compare magnitudes
    down a column at a glance.
    The rule has only alignment markers, with no padding:
    a rendered table lines up either way,
    while padding the source to the widest cell
    means one number gaining a digit repads its whole column
    and every row of a committed report shows as changed.
    """
    cells = {"l": " --- ", "r": " ---: "}
    return "|" + "|".join(cells[a] for a in alignments) + "|"


def table_row(*cells: str) -> str:
    """One markdown table row, `| |` for an empty cell.

    An empty cell isn't written as `|  |`,
    because padding on both sides of nothing is trailing whitespace,
    which markdown linters flag.
    """
    return "|" + "|".join(f" {cell} " if cell else " " for cell in cells) + "|"


# Words that stay lowercase in a title unless they're its first word.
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
    """`text` with its major words capitalized, as in a page title.
    This is for titles made from names that aren't capitalized that way,
    so `6 Av express` becomes `6 Av Express`."""
    return re.sub(
        r"(?<![\w'-])[a-z]+",
        lambda m: (
            m[0] if m.start() and m[0] in MINOR_WORDS else m[0][0].upper() + m[0][1:]
        ),
        text,
    )


def published(report: str, *, opened: bool) -> str:
    """`report` in the form that's committed:
    its tables collapsible and its route names shown as bullets."""
    return with_bullets(collapsible_tables(report, opened=opened))


def collapsible_tables(report: str, *, opened: bool) -> str:
    """`report` with each table that isn't already inside a `<details>`
    wrapped in its own `<details>`, which starts open if `opened`.

    This runs over the whole report just before it's written,
    instead of at each table, so no table can be missed.
    A report with charts starts with its tables closed,
    since the charts are easier to read.
    A report without charts starts with its tables open,
    since the tables are all it has to show.
    """
    out: list[str] = []
    depth = 0
    in_table = False
    # The extra `None` line closes a table that ends the report.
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


def collapsible_chart(
    title: str, file: str, summary: str = "Chart", *, opened: bool = True
) -> list[str]:
    """A chart, open to begin with unless `opened` is false, under its `summary`.
    Give it a distinct `summary` if another chart is under the same heading."""
    return [
        details(opened=opened),
        f"<summary>{summary}</summary>",
        "",
        f"![{title}]({file})",
        "",
        "</details>",
    ]


def collapsible_section(title: str, body: str, *, opened: bool) -> list[str]:
    """A section that a reader opens by clicking its heading.
    Its tables are also collapsible.

    The heading is written in HTML,
    because Markdown heading syntax doesn't work inside a `<summary>`."""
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
    """A section that a reader opens by clicking its `summary`.

    Markdown has no syntax for this,
    so this uses the HTML that GitHub and most viewers render.
    The blank lines make the markdown inside render as markdown.
    Without them, a table shows up as raw source.
    """
    return ["<details>", f"<summary>{summary}</summary>", "", *body, "</details>", ""]

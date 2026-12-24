"""Subway routes as their bullets, in the reports and their charts.

The reports' code writes routes as text (`B,D,N,Q`), as commands take them
and CSVs have them; `with_bullets` makes them bullets in a finished report,
and `pieces` does in a chart's label.

GitHub strips the styles that could draw a bullet out of Markdown,
so there each is an image, `<route>.svg` here, with its route as its alt text,
which is what's copied as text. `python -m mta_od_data.bullets` draws them.
"""

import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
# From the repository's root, as GitHub takes it, so it's the same in any folder.
URL = "/src/mta_od_data/bullets"


@dataclass(frozen=True, slots=True)
class Bullet:
    """How a route's bullet is drawn, and what it says."""

    route: str
    letter: str
    color: str
    text_color: str
    # A smaller letter, raised, telling apart those that share a letter.
    raised: str = ""
    # What it's copied and read as.
    alt: str = ""

    @property
    def express(self) -> bool:
        """Whether it's a diamond, not a circle."""
        return self.route in {"6X", "7X", "FX"}

    def markdown(self) -> str:
        return f"![{self.alt or self.route}]({URL}/{self.route}.svg)"

    def shapes(self, x: float, y: float, size: float) -> str:
        """Its SVG elements, `size` across from its top left corner."""
        r = size / 2
        cx, cy = x + r, y + r
        if self.express:
            points = f"{cx:.1f},{y:.1f} {x + size:.1f},{cy:.1f} "
            points += f"{cx:.1f},{y + size:.1f} {x:.1f},{cy:.1f}"
            shape = f'<polygon points="{points}" fill="{self.color}"/>'
        else:
            shape = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            shape += f'fill="{self.color}"/>'
        # Smaller in a diamond, which has less room, and for more than one letter.
        font = size * (0.42 if len(self.letter) > 1 else 0.6 if self.express else 0.7)
        left = cx - (size * 0.12 if self.raised else 0)

        def letters(s: str, x: float, baseline: float, font: float) -> str:
            # In its style, as a chart's own styles would win over attributes.
            return (
                f'<text x="{x:.1f}" y="{baseline:.1f}" text-anchor="middle" '
                f'style="font:700 {font:.1f}px Helvetica,Arial,sans-serif;'
                f'fill:{self.text_color}">{s}</text>'
            )

        out = shape + letters(self.letter, left, cy + font * 0.36, font)
        if self.raised:
            out += letters(self.raised, cx + size * 0.24, cy, size * 0.42)
        return out


def bullets() -> Iterator[Bullet]:
    """The colors are `route_color` and `route_text_color` in the MTA's GTFS
    `routes.txt`. It has every shuttle as an `S`; the raised letters are as in
    https://github.com/louh/mta-subway-bullets, and an `L` the same way
    for only the local trains of a route with express ones."""
    for routes, color, text_color in (
        ("1 2 3", "#d82233", "#ffffff"),
        ("4 5 6 6X", "#009952", "#ffffff"),
        ("7 7X", "#9a38a1", "#ffffff"),
        ("A C E", "#0062cf", "#ffffff"),
        ("B D F FX M", "#eb6800", "#ffffff"),
        ("G", "#799534", "#ffffff"),
        ("J Z", "#8e5c33", "#ffffff"),
        ("L S", "#7c858c", "#ffffff"),
        ("N Q R W", "#f6bc26", "#000000"),
        ("SIR", "#08179c", "#ffffff"),
    ):
        for route in routes.split():
            letter = route.removesuffix("X")
            yield Bullet(route, letter, color, text_color)
            if route != letter:
                local = f"{letter}L"
                yield Bullet(local, letter, color, text_color, "L", f"{letter} local")
    gray = ("S", "#7c858c", "#ffffff")
    yield Bullet("GS", *gray, alt="S (42 St)")
    yield Bullet("FS", *gray, raised="F", alt="S (Franklin Av)")
    yield Bullet("H", *gray, raised="R", alt="S (Rockaway Park)")


BULLETS = {b.route: b for b in bullets()}

ROUTE = f"(?:{'|'.join(sorted(BULLETS, key=len, reverse=True))})"
SEPARATOR = r"(?:, (?:and |or )?|,|/| and )"
SEVERAL = rf"{ROUTE}(?:{SEPARATOR}{ROUTE})+"
# One route alone is only one where nothing else could be, as `7` can be a number:
ROUTES = re.compile(
    "|".join(
        [
            # `B,D,N,Q`, `N/Q`, or `B, D, N, or Q`,
            rf"(?<![\w.:-]){SEVERAL}(?![\w%-]|[.:]\d)",
            # `(L)`, or a change, `(Q→B,D)`,
            rf"(?<=\(){ROUTE}(?=\)|→)|(?<=→){ROUTE}(?=\))",
            # a platform's own, `14 St (E,J,Z), E` or `36 St (N,R), Uptown R`,
            rf"(?<=\), ){ROUTE}(?= \||$)|(?<=town ){ROUTE}(?= \||$)",
            # a line's, `4 Av: R`, in a chart,
            rf"(?<=: ){ROUTE}$",
            # the scenario, as no station is on an `F 63 St`,
            r"(?<!\w)F(?= 63 St)",
            # and in brackets, `[R]`, where the text says it is.
            rf"\[{ROUTE}\](?![(\[])",
        ]
    )
)
ONE = re.compile(rf"(?<!\w){ROUTE}(?!\w)")
ONLY = re.compile(rf"{ROUTE}(?:{SEPARATOR}{ROUTE})*")

# Columns whose cells are routes, so one alone is too.
COLUMNS = {"Route", "Routes", "On"}
# What's left as it is: code, links and images, and HTML.
LITERAL = re.compile(r"(```.*?```|`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]*>)", re.DOTALL)


def pieces(text: str) -> list[str | Bullet]:
    """`text`, a chart's label, split into text and bullets,
    with none of the separators between bullets, nor the parentheses around them,
    as they stand apart from the text already."""
    if ONLY.fullmatch(text):
        return [BULLETS[r] for r in ONE.findall(text)]
    out: list[str | Bullet] = []
    done = 0
    for m in ROUTES.finditer(text):
        before = text[done : m.start()].rstrip("( ")
        out.append(before.lstrip("), ") if done else before)
        out += [BULLETS[r] for r in ONE.findall(m[0])]
        done = m.end()
    out.append(text[done:].lstrip("), ") if done else text)
    return [p for p in out if p]


def markdown(routes: str) -> str:
    """Each of `routes`' bullets, a space apart, so they're copied as `6X 6`."""
    return " ".join(BULLETS[r].markdown() for r in ONE.findall(routes))


def with_bullets(report: str) -> str:
    """A Markdown `report` with its routes as their bullets."""
    lines: list[str] = []
    columns: set[int] = set()
    in_table = False
    for line in report.split("\n"):
        row = line.startswith("|")
        if row:
            cells = line.split("|")
            if not in_table:
                columns = {i for i, c in enumerate(cells) if c.strip() in COLUMNS}
            for i, cell in enumerate(cells):
                # A header that's only a route is its column's.
                if (i in columns or not in_table) and ONLY.fullmatch(cell.strip()):
                    cells[i] = f" {markdown(cell)} "
            line = "|".join(cells)
        in_table = row
        lines.append(line)
    # Every other one is text.
    parts = LITERAL.split("\n".join(lines))
    parts[::2] = [ROUTES.sub(lambda m: markdown(m[0]), p) for p in parts[::2]]
    return "".join(parts)

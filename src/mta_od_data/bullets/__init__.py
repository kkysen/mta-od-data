"""Shows subway routes as their bullets, in the reports and their charts.

The reports' code writes routes as text (`B,D,N,Q`),
as commands take them and CSVs have them.
`with_bullets` turns them into bullets in a finished report,
and `pieces` does the same in a chart's label.

GitHub strips the styles that could draw a bullet out of Markdown,
so there each bullet is an image, `<route>.svg` in this directory.
Its alt text is the route, which is what you get when you copy it as text.
`python -m mta_od_data.bullets` draws the images.
"""

import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
# A path from the repository's root, which GitHub accepts,
# so the same URL works from any folder.
URL = "/src/mta_od_data/bullets"


@dataclass(frozen=True, slots=True)
class Bullet:
    """How a route's bullet is drawn, and what it says."""

    route: str
    letter: str
    color: str
    text_color: str
    # A smaller, raised letter that tells apart bullets with the same letter.
    raised: str = ""
    # The text it's copied and read aloud as.
    alt: str = ""

    @property
    def express(self) -> bool:
        """Whether it's a diamond, not a circle."""
        return self.route in {"6X", "7X", "FX"}

    def markdown(self) -> str:
        return f"![{self.alt or self.route}]({URL}/{self.route}.svg)"

    def shapes(self, x: float, y: float, size: float) -> str:
        """The bullet's SVG elements,
        `size` across, with its top left corner at (`x`, `y`)."""
        r = size / 2
        cx, cy = x + r, y + r
        if self.express:
            points = f"{cx:.1f},{y:.1f} {x + size:.1f},{cy:.1f} "
            points += f"{cx:.1f},{y + size:.1f} {x:.1f},{cy:.1f}"
            shape = f'<polygon points="{points}" fill="{self.color}"/>'
        else:
            shape = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            shape += f'fill="{self.color}"/>'
        # A smaller font in a diamond, which has less room,
        # and for more than one letter.
        font = size * (0.42 if len(self.letter) > 1 else 0.6 if self.express else 0.7)
        left = cx - (size * 0.12 if self.raised else 0)

        def letters(s: str, x: float, baseline: float, font: float) -> str:
            # The font is set in `style`,
            # as a chart's own styles would override attributes.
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
    `routes.txt`, which has every shuttle as an `S`.
    The raised letters that tell the shuttles apart are as in
    https://github.com/louh/mta-subway-bullets.
    A raised `L`, in the same style,
    marks only the local trains of a route that also has express trains."""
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
# A lone route is only matched where it can't be anything else,
# since `7` can be a number:
ROUTES = re.compile(
    "|".join(
        [
            # a list, like `B,D,N,Q`, `N/Q`, or `B, D, N, or Q`,
            rf"(?<![\w.:-]){SEVERAL}(?![\w%-]|[.:]\d)",
            # in parentheses, `(L)`, or in a change, `(Q→B,D)`,
            rf"(?<=\(){ROUTE}(?=\)|→)|(?<=→){ROUTE}(?=\))",
            # after a line's name in a chart, `4 Av: R`,
            rf"(?<=: ){ROUTE}$",
            # in the scenario `F 63 St`, as no station is on a street of that name,
            r"(?<!\w)F(?= 63 St)",
            # and in brackets, `[R]`, which the text uses to mark a route.
            rf"\[{ROUTE}\](?![(\[])",
        ]
    )
)
ONE = re.compile(rf"(?<!\w){ROUTE}(?!\w)")
ONLY = re.compile(rf"{ROUTE}(?:{SEPARATOR}{ROUTE})*")

# Columns whose cells are routes, so a lone route in them counts too.
COLUMNS = {"Route", "Routes", "On"}
# Left unchanged: code, links, images, and HTML.
LITERAL = re.compile(r"(```.*?```|`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]*>)", re.DOTALL)


def pieces(text: str) -> list[str | Bullet]:
    """Splits `text`, a chart's label, into text and bullets.
    The separators between bullets and the parentheses around them are dropped,
    as bullets already stand apart from the text."""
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
    """The bullet of each of `routes`, separated by spaces,
    so they're copied as `6X 6`."""
    return " ".join(BULLETS[r].markdown() for r in ONE.findall(routes))


def with_bullets(report: str) -> str:
    """The Markdown `report` with its routes shown as bullets."""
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
                # A header that's only a route names the route its column is about.
                if (i in columns or not in_table) and ONLY.fullmatch(cell.strip()):
                    cells[i] = f" {markdown(cell)} "
            line = "|".join(cells)
        in_table = row
        lines.append(line)
    # Every other one is text.
    parts = LITERAL.split("\n".join(lines))
    parts[::2] = [ROUTES.sub(lambda m: markdown(m[0]), p) for p in parts[::2]]
    return "".join(parts)

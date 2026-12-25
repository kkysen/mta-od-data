"""SVG bar charts of the `ridership` reports' tables:
each chart ranks the rows by one measure, as horizontal bars,
with one series per column it shows.

Each chart is drawn from its report's table,
so every bar is labelled with exactly the numbers in its row.
Each is a standalone SVG with its own light and dark colors,
so it looks the same in a Markdown report on GitHub as opened on its own.
"""

import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from html import escape
from math import ceil, floor, log10

from mta_od_data.bullets import Bullet, coord, letter_classes, pieces

# Categorical colors (blue, orange, aqua, violet): light, then dark.
# The first two, and the last three, are validated together for both modes
# (`dataviz` skill's `validate_palette.js`).
SERIES = [
    ("#2a78d6", "#3987e5"),
    ("#eb6834", "#d95926"),
    ("#00b894", "#00a888"),
    ("#6a4ce2", "#9887ef"),
]

WIDTH = 760
# The minimum width of a chart's bars.
# Long labels make the chart wider instead of the bars narrower,
# although GitHub then shrinks a wide chart, text and all, to fit its page.
MIN_PLOT_W = 360
FONT = 12
TITLE_FONT = 15
# The height of each line in a label.
LINE_H = 16
# The widest a station's name can be on one line in `stacked`.
LINE_W = 110
# Character widths as a fraction of the font size, each rounded up.
# They're DejaVu Sans's, the widest of the fonts the charts may be shown in.
WIDTHS = {
    c: width
    for width, chars in {
        0.3: "'IJijl",
        0.35: " ,./:;\\|",
        0.4: "()-[]ft",
        0.45: "!r²",
        0.5: '"*_`',
        0.55: "?csz",
        0.6: "FLkvxy",
        0.65: "$0123456789EPSTYabdeghnopqu{}",
        0.7: "ABCKRVXZ",
        0.75: "NU",
        0.8: "&DGHOQ",
        0.85: "#+<=>^w~",
        0.9: "M",
        1.0: "%@Wm",
    }.items()
    for c in chars
}
# How much wider bold is.
BOLD = 1.15
# `COLUMN_GAP` is between a label's columns.
# `PLOT_GAP` is added before the plot,
# for the first tick's number, which is centered on the plot's edge.
COLUMN_GAP = 12
PLOT_GAP = 6
# Between text and a bullet.
SPACE = 4
# The size of a route bullet, and the space around each.
BULLET = 15
BULLET_GAP = 1
BULLET_CLASSES = letter_classes(BULLET)
# Extra space before a train count between bullets,
# so it's grouped with the bullet after it.
COUNT_GAP = 7
BAR_H = 12
BAR_GAP = 2
ROW_GAP = 8
PAD = 16
TITLE_H = 48
# `HEAD_H` is the space above the bars for the axis title, tick numbers,
# and label headings.
# `AXIS_H` is the space below for the axis title and tick numbers.
HEAD_H = 40
AXIS_H = 42
LEGEND_H = 24

STYLE = """
svg { --bg:#fcfcfb; --ink:#0b0b0b; --ink2:#52514e; --grid:#e4e3df; %(light)s }
@media (prefers-color-scheme: dark) {
  svg { --bg:#1a1a19; --ink:#f0efec; --ink2:#c3c2b7; --grid:#3a3936; %(dark)s }
}
text {
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  font-size: %(font)spx;
  fill: var(--ink2);
}
.title { font-size: %(title)spx; font-weight: 600; fill: var(--ink); }
.label { fill: var(--ink); }
.head { font-weight: 600; }
.grid { stroke: var(--grid); stroke-width: 1; }
%(series)s
%(bullets)s
"""


@dataclass(frozen=True, slots=True)
class Bar:
    """A row's bars: each series' value, and the value's text as the table shows it."""

    # The columns of its label, aligned with those of other rows.
    # Each can have more than one line.
    label: Sequence[str]
    values: Sequence[float | None]
    texts: Sequence[str]


@dataclass(frozen=True, slots=True)
class Chart:
    """A chart of a table's rows.
    Each of `columns` is a series, named in the legend by `series`.
    Rows are ranked by the first."""

    slug: str
    title: str
    columns: Sequence[str]
    series: Sequence[str]
    # The x axis title, saying what the values are.
    axis: str
    note: str = ""
    # Returns a row's label columns, keyed by their headings,
    # given the row's cells keyed by the table's headings.
    # If not set, the label is the row's first `keys` cells.
    # `align` has each label column's alignment: `l`eft, `m`iddle, or `r`ight.
    # If empty, they're all right-aligned.
    label: Callable[[Mapping[str, str]], Mapping[str, str]] | None = None
    align: str = ""
    # Maps a series' column to the column whose share is shown after its value.
    shares: Mapping[str, str] = field(default_factory=dict)
    # Each series' color in `SERIES`,
    # so a series can have the same color across charts.
    colors: Sequence[int] = (0, 1)


def stacked(stations: str) -> str:
    """Splits stations, like `Queensboro Plaza / Queens Plaza`, onto a line each.
    A name too long for one line is split onto two,
    where that makes the longer half shortest.
    It's split after a hyphen or slash if both halves then fit,
    like `Lexington Av/` and `53 St`.
    Otherwise it can also be split after a space.
    `one_line` uses that trailing character to tell a split name from two stations."""

    def lines(name: str) -> list[str]:
        if text_width(name) <= LINE_W:
            return [name]

        def split(at: str) -> list[tuple[str, str]]:
            return [
                (name[: i + 1], name[i + 1 :]) for i, c in enumerate(name) if c in at
            ]

        def width(halves: tuple[str, str]) -> float:
            return max(text_width(half.rstrip()) for half in halves)

        fit = [halves for halves in split("-/") if width(halves) <= LINE_W]
        return list(min(fit or split("-/ "), key=width, default=(name,)))

    return "\n".join(x for name in stations.split(" / ") for x in lines(name))


def one_line(part: str) -> str:
    """A label column as it was before `stacked` split it into lines."""
    whole = re.sub(r"(?<=[-/ ])\n", "", part)
    return " / ".join(filter(None, whole.split("\n")))


def cells(row: str) -> list[str]:
    """The cells of a `table_row`."""
    return [c.strip() for c in row.strip()[1:-1].split("|")]


def number(text: str) -> float | None:
    """The number in a cell like `1,234` or `56%`."""
    return float(text.replace(",", "").removesuffix("%")) if text else None


def first_value(bar: Bar) -> float:
    return bar.values[0] or 0.0


def table_charts(
    table: Sequence[str], keys: int, subtitle: str, charts: Sequence[Chart]
) -> dict[str, str]:
    """Draws each of `charts` from a report's `table`,
    returning the SVGs by slug.
    Rows are ranked, and by default labelled by their first `keys` cells."""
    head = cells(table[0])
    rows = [cells(r) for r in table[2:] if r.startswith("|")]

    def first_cells(row: Mapping[str, str]) -> Mapping[str, str]:
        return {h: row[h] for h in head[:keys]}

    out: dict[str, str] = {}
    for c in charts:
        idx = [head.index(col) for col in c.columns]
        shares = {head.index(k): head.index(v) for k, v in c.shares.items()}
        labelled = [
            (r, (c.label or first_cells)(dict(zip(head, r, strict=True))))
            for r in rows
            if r[idx[0]]
        ]
        bars: list[Bar] = [
            Bar(
                list(names.values()),
                [number(r[i]) for i in idx],
                [f"{r[i]} ({r[shares[i]]})" if i in shares else r[i] for i in idx],
            )
            for r, names in labelled
        ]
        bars.sort(key=first_value, reverse=True)
        sub = f"{subtitle}; {c.note}" if c.note else subtitle
        heads = list(labelled[0][1])
        out[c.slug] = bar_chart(
            c.title,
            sub,
            c.series,
            bars,
            heads,
            c.axis,
            c.align or "r" * len(heads),
            c.colors,
        )
    return out


def nice_ticks(top: float) -> list[float]:
    """About 5 round-numbered ticks, from 0 to at least `top`."""
    if top <= 0:
        return [0.0, 1.0]
    raw = top / 5
    mag = 10 ** floor(log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    return [i * step for i in range(ceil(top / step) + 1)]


def tick_label(tick: float) -> str:
    """`1,200,000` or `0.3`.
    `g` alone has only 6 digits, so it would write a million as `1e+06`."""
    return f"{tick:,.12g}"


def style() -> str:
    return STYLE % {
        "light": "".join(f"--s{i}:{c[0]};" for i, c in enumerate(SERIES)),
        "dark": "".join(f"--s{i}:{c[1]};" for i, c in enumerate(SERIES)),
        "font": FONT,
        "title": TITLE_FONT,
        "series": "\n".join(
            f".s{i} {{ fill: var(--s{i}); }}" for i in range(len(SERIES))
        ),
        "bullets": "\n".join(f".{c} {{ {s} }}" for s, c in BULLET_CLASSES.items()),
    }


def bar_path(x: float, y: float, w: float, h: float, r: float = 4) -> str:
    """A bar starting at the baseline `x`, rounded at its far end."""
    r = round(min(r, w, h / 2), 1)
    left, radius = coord(x), coord(r)
    corner = f"a{radius},{radius} 0 0 1"
    return (
        f"M{left},{coord(y)}h{coord(w - r)}{corner} {radius},{radius}"
        f"v{coord(h - 2 * r)}{corner} -{radius},{radius}H{left}z"
    )


def text(x: float, y: float, s: str, attrs: str = "") -> str:
    return f'<text x="{coord(x)}" y="{coord(y)}"{attrs}>{escape(s)}</text>'


def anchored(anchor: str) -> str:
    """The attribute for where text is relative to its `x`,
    or nothing for `start`, the default."""
    return "" if anchor == "start" else f' text-anchor="{anchor}"'


def piece_widths(found: Sequence[str | Bullet]) -> list[float]:
    return [
        piece_width(p) + (COUNT_GAP if i and isinstance(p, str) and is_count(p) else 0)
        for i, p in enumerate(found)
    ]


def text_width(s: str, size: float = FONT) -> float:
    return sum(WIDTHS.get(c, 1.0) for c in s) * size


def is_count(piece: str) -> bool:
    return piece.lstrip("<").replace(".", "").isdigit()


def piece_width(piece: str | Bullet) -> float:
    if isinstance(piece, Bullet):
        return BULLET + BULLET_GAP
    # Plus a space on the side next to a bullet.
    return text_width(piece) + SPACE


def label_width(part: str) -> float:
    return max(line_width(line.rstrip()) for line in part.split("\n"))


def line_width(part: str) -> float:
    found = pieces(part)
    if len(found) == 1 and isinstance(found[0], str):
        return text_width(part)
    return sum(piece_widths(found))


def label(x: float, y: float, part: str, anchor: str) -> list[str]:
    """A line of a label column, vertically centered at `y`,
    with its routes drawn as bullets."""
    found = pieces(part)
    if len(found) == 1 and isinstance(found[0], str):
        return [text(x, y + 4, part, f' class="label"{anchored(anchor)}')]
    widths = piece_widths(found)
    width = sum(widths)
    # Draw from the right end, which right-aligned columns are lined up by.
    x += {"start": width, "middle": width / 2, "end": 0}[anchor]
    right = x
    out = []
    for piece, w in zip(reversed(found), reversed(widths), strict=True):
        if isinstance(piece, Bullet):
            left = x - BULLET - BULLET_GAP / 2
            out.append(piece.shapes(left, y - BULLET / 2, BULLET, BULLET_CLASSES))
        else:
            # Leave a space before the bullet that follows, unless at the label's end.
            end = x if x == right else x - SPACE
            attrs = ' class="label" text-anchor="end"'
            out.append(text(end, y + 4, piece, attrs))
        x -= w
    return out


def label_columns(
    heads: Sequence[str], labels: Sequence[Sequence[str]], align: str
) -> tuple[list[tuple[float, str]], float]:
    """Where and how each label column's text is anchored,
    and the x where the next thing can start.

    A left-aligned column followed by a right-aligned one share their space.
    It's as wide as the widest row's two cells together,
    which can be less than the sum of each column's widest cell."""
    # Each row's widths. The headings come first, and are bold.
    rows = [
        [text_width(h) * BOLD for h in heads],
        *([label_width(part) for part in row] for row in labels),
    ]
    anchors: list[tuple[float, str]] = []
    x: float = PAD
    j = 0
    while j < len(align):
        if align[j : j + 2] == "lr":
            w = max(r[j] + COLUMN_GAP + r[j + 1] for r in rows)
            anchors += [(x, "start"), (x + w, "end")]
            j += 2
        else:
            w = max(r[j] for r in rows)
            anchors.append(
                {"l": (x, "start"), "m": (x + w / 2, "middle")}.get(
                    align[j], (x + w, "end")
                )
            )
            j += 1
        x += w + COLUMN_GAP
    return anchors, x


def bar_chart(
    title: str,
    subtitle: str,
    series: Sequence[str],
    bars: Sequence[Bar],
    heads: Sequence[str],
    axis: str,
    align: str,
    colors: Sequence[int] = (0, 1),
) -> str:
    """A chart of horizontal bars: a row for each of `bars`, in order,
    with a bar for each of `series`, labelled with its text.
    `heads` are the headings of the label columns.
    The `axis` title and ticks are both above and below,
    as many charts are taller than a screen."""
    n = len(series)
    # Where each label column's text is anchored, and where the columns end.
    anchors, x = label_columns(heads, [b.label for b in bars], align)
    plot_x = x + PLOT_GAP
    vmax = max((v for b in bars for v in b.values if v is not None), default=0)
    ticks = nice_ticks(vmax)
    # How far past the last tick the bars' texts, or half its number, reach.
    past = max(
        text_width(f"{tick_label(ticks[-1])}%") / 2,
        *(
            4 + text_width(t) - (1 - v / ticks[-1]) * MIN_PLOT_W
            for b in bars
            for v, t in zip(b.values, b.texts, strict=True)
            if v is not None
        ),
    )
    width = max(
        WIDTH,
        plot_x + MIN_PLOT_W + past + PAD,
        text_width(title, TITLE_FONT) * BOLD + 2 * PAD,
        text_width(subtitle) + 2 * PAD,
    )
    plot_w = width - plot_x - PAD - past
    bars_h = n * BAR_H + (n - 1) * BAR_GAP
    # Each row is as tall as its bars, or its label if it has several lines.
    lines = [max(part.count("\n") + 1 for part in b.label) for b in bars]
    row_hs = [max(bars_h, k * LINE_H if k > 1 else 0) for k in lines]
    top = PAD + TITLE_H + (LEGEND_H if n > 1 else 0) + HEAD_H
    bottom = top + sum(h + ROW_GAP for h in row_hs)
    height = bottom + AXIS_H + PAD
    unit = "%" if all(t.endswith("%") for b in bars for t in b.texts) else ""
    scale = plot_w / ticks[-1]

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" '
        f'height="{height:.0f}" viewBox="0 0 {width:.0f} {height:.0f}" '
        f'role="img" aria-label="{escape(title)}">',
        f"<style>{style()}</style>",
        '<rect width="100%" height="100%" fill="var(--bg)"/>',
        text(PAD, PAD + 15, title, ' class="title"'),
        text(PAD, PAD + 35, subtitle),
    ]
    x = PAD
    for i, s in enumerate(series if n > 1 else []):
        y = PAD + TITLE_H
        out.append(
            f'<rect class="s{colors[i]}" x="{coord(x)}" y="{coord(y)}" '
            'width="12" height="12" rx="2"/>'
        )
        out.append(text(x + 18, y + 10, s))
        x += 18 + text_width(s) + 20
    for (ax, anchor), h in zip(anchors, heads, strict=True):
        out.append(text(ax, top - 10, h, f' class="head"{anchored(anchor)}'))
    for y in (top - 26, bottom + 34):
        middle = plot_x + plot_w / 2
        out.append(text(middle, y, axis, ' class="head" text-anchor="middle"'))
    for t in ticks:
        x = plot_x + t * scale
        out.append(
            f'<line class="grid" x1="{coord(x)}" x2="{coord(x)}" '
            f'y1="{coord(top - 4)}" y2="{coord(bottom)}"/>'
        )
        for y in (top - 10, bottom + 16):
            out.append(text(x, y, f"{tick_label(t)}{unit}", ' text-anchor="middle"'))
    y0 = top + ROW_GAP / 2
    for b, row_h in zip(bars, row_hs, strict=True):
        for (ax, anchor), part in zip(anchors, b.label, strict=True):
            several = part.split("\n")
            y = y0 + row_h / 2 - (len(several) - 1) / 2 * LINE_H
            for i, line in enumerate(several):
                out += label(ax, y + i * LINE_H, line.rstrip(), anchor)
        for i, v in enumerate(b.values):
            if v is None:
                continue
            y = y0 + (row_h - bars_h) / 2 + i * (BAR_H + BAR_GAP)
            w = max(v * scale, 1)
            out.append(
                f'<path class="s{colors[i]}" d="{bar_path(plot_x, y, w, BAR_H)}"/>'
            )
            out.append(text(plot_x + w + 4, y + BAR_H - 2, b.texts[i]))
        y0 += row_h + ROW_GAP
    out.append("</svg>")
    return "\n".join(out) + "\n"

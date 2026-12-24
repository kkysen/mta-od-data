"""Draws each route's bullet, `<route>.svg`, for the Markdown reports."""

from mta_od_data.bullets import BULLETS, HERE, Bullet

# GitHub shows an image at its own size,
# so this is the height of a line of its text.
SIZE = 18


def svg(bullet: Bullet) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" '
        f'viewBox="0 0 {SIZE} {SIZE}" role="img" '
        f'aria-label="{bullet.alt or bullet.route}">'
        f"{bullet.shapes(0, 0, SIZE)}</svg>\n"
    )


def main() -> None:
    for route, bullet in BULLETS.items():
        (HERE / f"{route}.svg").write_text(svg(bullet))


if __name__ == "__main__":
    main()

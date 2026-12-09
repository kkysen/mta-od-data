"""`mta-od-data repin`: check each pinned upstream source and move its pin
when upstream has moved on, for `.github/workflows/data-freshness.yml`.

A package of its own, so the sources' modules, which the cache keys hash,
don't change when only how they're checked does.
"""

from typer import Typer

from mta_od_data.repin import mbta, osm

app = Typer(help="Move a pin to what upstream publishes now, if it's moved on.")
app.add_typer(mbta.app)
app.add_typer(osm.app)

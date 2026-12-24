"""`mta-od-data repin` checks each pinned upstream source
and updates its pin when upstream has changed,
for `.github/workflows/data-freshness.yml`.

It's a package of its own, so that changing only how the sources are checked
doesn't change the sources' own modules, which the cache keys hash.
"""

from typer import Typer

from mta_od_data.repin import mbta, osm

app = Typer(help="Update a pin to what upstream publishes now, if it has changed.")
app.add_typer(mbta.app)
app.add_typer(osm.app)

from typer import Typer

from mta_od_data import (
    access,
    analyze,
    drawn_walks,
    gtfs,
    lidar,
    lidar_model,
    mbta,
    osm_walks,
    platform_plans,
    platforms,
    prepare,
    raptor,
    repin,
    ridership,
    scale_od,
)
from mta_od_data.invocation import InvocationGroup
from mta_od_data.ridership import intensity, ntd, operating_cost, peak_loads

fetch_app = Typer(help="Download the data into `data/`.")
fetch_app.add_typer(prepare.app)
fetch_app.add_typer(gtfs.app)
fetch_app.add_typer(mbta.fetch_app)

build_app = Typer(help="Rebuild the checked-in files, to review and commit.")
build_app.add_typer(platforms.app)
build_app.add_typer(access.app)
build_app.add_typer(mbta.build_app)

app = Typer(cls=InvocationGroup)
app.add_typer(fetch_app, name="fetch")
app.add_typer(build_app, name="build")
app.add_typer(repin.app, name="repin")
app.add_typer(lidar.app)
app.add_typer(lidar_model.app)
app.add_typer(osm_walks.app)
app.add_typer(drawn_walks.app)
app.add_typer(platform_plans.app)
app.add_typer(scale_od.app)
app.add_typer(ridership.app)
app.add_typer(peak_loads.app)
app.add_typer(intensity.app)
app.add_typer(ntd.app)
app.add_typer(operating_cost.app)
app.add_typer(raptor.app, name="raptor")
app.add_typer(analyze.app, name="analyze")

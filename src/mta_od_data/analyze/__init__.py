from typer import Typer

from mta_od_data.analyze import (
    deinterlining,
    free_transfers,
    junctions,
    one_seat_rides,
    regional_flow,
    wait_times,
)

app = Typer()
app.add_typer(one_seat_rides.app)
app.add_typer(regional_flow.app)
app.add_typer(deinterlining.app)
app.add_typer(free_transfers.app)
app.add_typer(wait_times.app)
app.add_typer(junctions.app)

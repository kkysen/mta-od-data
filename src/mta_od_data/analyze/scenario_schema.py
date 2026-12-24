"""The JSON Schema an editor validates a scenario file against.

The schema is only used by editors. Nothing here runs during an analysis,
and `ScenarioFile.load` checks every value again
against the station data it is given.
"""

import json
from pathlib import Path
from typing import Any

from mta_od_data import DATA, ROOT
from mta_od_data.analyze.common import Complex, Station, complexes_of
from mta_od_data.analyze.scenarios import SCENARIO_FILE_ADAPTER

SCENARIOS_SCHEMA_FILE = (
    ROOT / "src" / "mta_od_data" / "analyze" / "scenarios.schema.json"
)


def generate_scenario_schema(
    *,
    complexes_path: Path = DATA / "complexes.csv",
    stations_path: Path = DATA / "stations.csv",
) -> str:
    """The JSON Schema for a scenario file.
    It includes the real line, station, and route names as `enum`s,
    so that an editor can autocomplete them and flag typos.

    The `enum`s are only a snapshot for editing.
    A real load checks the values
    against the complexes and stations it reads then,
    which may differ from these defaults.

    Regenerate `scenarios.schema.json` with:

        uv run python -c "from mta_od_data.analyze.scenario_schema import \\
            SCENARIOS_SCHEMA_FILE, generate_scenario_schema; \\
            SCENARIOS_SCHEMA_FILE.write_text(generate_scenario_schema())"
    """
    complexes_by_id = Complex.load_all(complexes_path)
    stations = Station.load_all(stations_path, complexes_by_id)
    known_lines = sorted({s.line for s in stations if s.line})
    # Platform names, not a complex's merged name (e.g. "62 St/New
    # Utrecht Av"): that's what a `stations` entry resolves against.
    known_stations = sorted({s.name for s in stations})
    complexes = complexes_of(complexes_by_id)
    known_routes = sorted({r for c in complexes for r in c.routes})

    schema: dict[str, Any] = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Deinterlining scenario file",
        "description": (
            "A JSON object mapping each category name to its deinterlining "
            "scenarios, for `mta-od-data analyze deinterlining` "
            "(--scenario-file, scenarios.json5 by default). See "
            "OverrideGroup/ScenarioEntry in scenarios.py for the models "
            "this is generated from."
        ),
        **SCENARIO_FILE_ADAPTER.json_schema(),
    }
    override_group = schema["$defs"]["OverrideGroup"]
    override_group["properties"]["line"]["enum"] = known_lines
    override_group["properties"]["stations"]["items"]["enum"] = known_stations
    override_group["properties"]["add"]["items"]["enum"] = known_routes
    override_group["properties"]["remove"]["items"]["enum"] = known_routes
    scenario_entry = schema["$defs"]["ScenarioEntry"]
    scenario_entry["properties"]["routes"]["items"]["enum"] = known_routes
    return json.dumps(schema, indent=2) + "\n"

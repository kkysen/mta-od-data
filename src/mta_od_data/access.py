"""
How long it takes to get between the street and the platforms
through each station entrance.
Routing uses these times when riders change between stations by walking on the streets.
The time, in `secs`, covers climbing or riding the station's depth or height
and passing through the fare gates.

`raptor` adds the walk along the platform, at the speeds in `raptor/assign.json5`.
On the way in, there is no walk,
because riders board right where the stairs reach the platform.
On the way out, the walk is the average distance to the stairs
from where riders are along the train,
with some riders picking a car near the stairs and the rest riding anywhere (`cars`),
the same as for changing trains on a platform.

`platform_ft` estimates where the stairs reach the platform:
it is the straight-line distance from the entrance
to the station's GTFS coordinate, which is taken as the middle of the platform,
except where it's known (`STAIRS_FT`).
If that distance is more than half the platform's length,
the stairs are taken to reach the platform at its end,
and the rest of the distance is a corridor walked both ways.

The platform's length is the length of the edge
where a stop's trains stop, on the platform as OpenStreetMap outlines it.
Each direction has its own length, because an island's two edges differ where it curves.
The edge is measured along its curve.
A platform that OSM maps in pieces, such as Morris Park's, is measured as a whole.
`platform_edges.csv` lists each GTFS stop's edge length by direction and platform.
Each entrance's `length_ft` is the station's longest edge,
for stops whose platform isn't known.
Where OSM outlines none of the station's platforms,
the length is that of a full-length train:
600 ft in the B Division, 510 ft in the A Division (IRT),
and 300 ft on the Staten Island Railway, whose trains are half as long.

The depth comes from the first of these sources that has it:

1. Depths published, counted, or added up from the lifts' notes (`DEPTHS`),
   for the few stations where the MTA's heights are blank
   or cover only part of the depth.
2. The heights of the MTA's elevators and escalators.
   If they cover only one part of the depth,
   the other part is counted as one level (`ONE_PART_FT`).
3. The level OpenStreetMap puts the station's platforms on,
   converted to feet using the MTA's heights at stations that have both.
4. The station's type of structure.

This code was moved from `subway-sheds`.
It works as it did there, except for that project's planned stations,
and it has since gained the walk along the platform.

Every input is pinned.
OSM's platforms and their levels (`platform_levels`)
are read from the subway map (`platforms.subway_map`)
cut from Geofabrik's New York extract (`platforms.DEFAULT_EXTRACT`),
and `platforms.csv` matches the platforms to each station's stops.
The MTA's entrances, elevators, and escalators
are read from the copies checked in to `data/`.
"""

import re
from collections import Counter, defaultdict
from csv import DictReader, DictWriter
from dataclasses import dataclass
from functools import cached_property
from itertools import pairwise
from math import atan2, cos, hypot, isnan, nan, pi, radians
from pathlib import Path
from statistics import median
from typing import Annotated

import numpy as np
from osmium import FileProcessor
from osmium.filter import KeyFilter, TagFilter
from osmium.osm import NODE, RELATION, WAY, Node, Relation, Way
from shapely import (
    LineString,
    MultiPolygon,
    Point,
    Polygon,
    get_coordinates,
    unary_union,
)
from shapely.ops import nearest_points, substring
from typer import Option, Typer

from mta_od_data import DATA
from mta_od_data.downloads import entrances_csv as fetch_entrances
from mta_od_data.downloads import lifts_csv as fetch_lifts
from mta_od_data.downloads import stations_csv as fetch_stations
from mta_od_data.osm_cuts import TRACKS, is_platform
from mta_od_data.platforms import DEFAULT_OUT as DEFAULT_PLATFORMS
from mta_od_data.platforms import (
    Relations,
    subway_map,
)
from mta_od_data.prepare import (
    DEFAULT_ENTRANCES_CSV,
    DEFAULT_LIFTS_CSV,
    DEFAULT_STATIONS_CSV,
)

app = Typer()

# The city's bounds, as `(south, west, north, east)`.
# Only platform levels inside them are read.
CITY = (40.49, -74.27, 40.92, -73.68)

# The table routing reads.
# It's committed, so changes by the MTA or OSM don't change routing
# until the table is rebuilt and reviewed.
TABLE = DATA / "station_access.csv"
# Each stop's edge length, by direction and platform,
# in a file next to the table, which `raptor` also reads.
EDGES = TABLE.with_name("platform_edges.csv")
EDGE_COLUMNS = ["stop", "platform", "length_ft"]
COLUMNS = [
    "station",
    "complex",
    "name",
    "lat",
    "lon",
    "kind",
    "depth_ft",
    "depth_source",
    "platform_ft",
    "length_ft",
    "length_source",
    "secs",
]

# On stairs, riders climb or descend about 1 ft a second, averaging up and down.
# This comes from Fruin's walking speeds on stairs,
# about 0.5 to 0.6 m/s along the slope of stairs with 7 in risers.
STAIRS_FT_PER_S = 1.0
# Escalators run at 100 ft a minute, which US code allows and NYC's use,
# with riders standing.
# On a 30 degree incline, half of that speed is vertical.
ESCALATOR_FT_PER_S = 100 / 60 / 2
# An elevator trip is a half-minute wait (as if one came every minute),
# the doors, and the ride.
ELEVATOR_WAIT_S = 30
ELEVATOR_DOORS_S = 10
ELEVATOR_FT_PER_S = 2.0
# The time through the fare gates and over to the stairs, counted once going in or out.
GATES_S = 15
# Below this depth, no one takes the stairs:
# riders use the station's escalators or elevators instead.
DEEP_FT = 60
# Long walks inside a station (`WALKS`) use the same speed as walks on the street.
WALK_FT_PER_S = 3 * 5280 / 3600
# The platform length where OSM outlines none of the station's platforms
# is the length of a full-length train:
# ten 60 ft cars in the B Division, or ten 51 ft cars in the A Division (IRT).
# The Staten Island Railway's trains are half as long as a B Division train.
B_DIVISION_FT = 600
A_DIVISION_FT = 510
SIR_FT = 300
# The farthest a track can be from a platform's outline and still be beside it,
# in metres.
# A train's side is about 1.6 m from the middle of its track,
# and the extra allows for OSM's tracks and outlines being a little off.
BESIDE_M = 6.0
# A platform corner still counts as part of the track edge
# if it is at most this much farther from the track than the nearest corner,
# in metres, since OSM sometimes draws the edge a little crooked.
EDGE_M = 2.0
# How far the track is followed past the platform's ends, in metres.
PAST_M = 50.0
# How far a track is extended straight past where OSM's track ends,
# such as at a terminal's bumpers, in metres.
RUN_ON_M = 100.0
# The sharpest a track can turn at one node, in degrees.
# A sharper turn means another track crosses it, or a way doubles back.
MAX_TURN_DEG = 30.0

# Depths to the platform, in feet, as published, counted, or added up,
# for stations where the MTA's heights are blank or cover only part of the depth.
DEPTHS = {
    # https://en.wikipedia.org/wiki/72nd_Street_station_(Second_Avenue_Subway),
    # https://subwaynut.com/second_ave_subway/72_street/index.php
    "Q03": (99.0, "about 99 ft: Wikipedia, subwaynut"),
    # The upper level, toward Manhattan, is about 140 ft deep,
    # and the lower level, toward Queens, about 155 ft:
    # https://en.wikipedia.org/wiki/Lexington_Avenue%E2%80%9363rd_Street_station
    "B08": (148.0, "140 and 155 ft levels: Wikipedia"),
    # https://en.wikipedia.org/wiki/190th_Street_station,
    # https://untappedcities.com/deepest-highest-subway-stations-nyc
    "A05": (140.0, "about 140 ft: Wikipedia, Untapped Cities"),
    # 125 St (A,B,C,D): the MTA's heights only cover the mezzanine down.
    "A15": (24.5, "46 steps down, counted"),
    # 96 St (1,2,3), measured from its headhouse, which is slightly above the street.
    # OSM puts the platform 2 levels down, or 30 ft.
    "120": (18.0, "35 steps down, counted"),
    # The rest add up the MTA's heights along the way down or up,
    # where the tallest lift doesn't start at the street, serves another platform,
    # or doesn't meet the next lift.
    # Each lift's own notes say which floors it joins.
    # Where a part has no height, it's assumed to be one level of 10.8 ft (3.3 m),
    # and the source says so.
    # The tables in `station_drawings/` explain the ones at the larger stations.
    #
    # Atlantic Av: the tallest lift at the 2/3/4/5
    # goes down from it to the passage below.
    "235": (10.8, "a level assumed"),
    "D24": (43.2, "EL305, EL307, and a level assumed"),
    # Borough Hall: EL317 to the mezzanine,
    # then ES303 to the Brooklyn-bound platform, 46.4 ft down,
    # and half as far to the Manhattan-bound one, 31.9 ft down.
    "232": (39.2, "EL317 and ES303"),
    # Court St: EL317, then ES305 to the lower mezzanine, then a level.
    "R28": (50.2, "EL317, ES305, and a level assumed"),
    # Jay St: ES317 to the mezzanine all the lines share, then ES356 to the R.
    "R29": (46.9, "ES317 and ES356"),
    "A41": (33.9, "ES317, and half of ES356"),
    # Fulton St: the 4/5 is one level down, ES364 joins it to the concourse,
    # and ES367 joins the William St mezzanine to the one level with the concourse.
    "418": (10.8, "a level assumed"),
    "A38": (41.8, "ES364, and a level assumed twice"),
    "229": (24.6, "ES364, ES367, and a level assumed twice"),
    # The Jamaica-bound platform is level with the concourse,
    # and the other a level higher.
    "M22": (25.6, "ES364, and a level assumed"),
    # 34 St-Herald Sq: both lines are below one mezzanine, 15.75 ft down.
    "R17": (25.9, "EL209, EL211, and the depth of the B/D/F/M"),
    # 34 St-Penn Station: EL225 goes straight to the uptown C/E's platform,
    # and the other lifts go between the platforms and the concourse below them.
    "A28": (16.6, "EL225"),
    # EL618 goes down to the concourse, and EL216 back up from it to the platform.
    "128": (27.2, "EL618 less EL216"),
    # 59 St: the N/R/W is 33 ft down.
    # The 6 is 19 ft above it (ES215), and the 4/5 is 50 ft below the 6 (ES211).
    "629": (39.0, "ES211 and ES215: the 6 at 14 ft and the 4/5 at 64 ft"),
    # Grand Central: ES255 to the main mezzanine, then a level to the 4/5/6,
    # or ES208 and ES207 to the 7. EL244 to the 7 instead makes 69.3 ft.
    "631": (28.8, "ES255 and a level assumed"),
    "723": (69.5, "ES255, ES208, and ES207"),
    # Jackson Hts: EL420 goes up from the street to the 7,
    # and EL421 down to the E/F/M/R.
    "710": (39.1, "EL420"),
    "G14": (19.3, "EL421"),
    # 149 St: EL100 goes to a mezzanine under the 4,
    # and EL102 goes from the 2/5 to the 4.
    "415": (29.9, "OSM level -2"),
    "222": (58.2, "EL101 and OSM level -2"),
    # 161 St: EL131 goes to the mezzanine,
    # then EL134 goes down to the B/D, and EL132 up to the 4.
    "D11": (26.2, "EL131 and EL134"),
    "414": (22.6, "EL131 and EL132"),
    # South Ferry: ES369 to the upper mezzanine, then ES371 to the 1,
    # or ES311 or ES351 and a level to the R/W.
    "142": (46.3, "ES369 and ES371"),
    "R27": (52.3, "ES369, ES311, and a level assumed"),
    # WTC Cortlandt: EL736 goes straight to the downtown platform,
    # and the other lifts go up to the platforms from the mezzanine below them.
    "138": (20.6, "EL736"),
    # Bowling Green: ES345 to the uptown mezzanine, ES336 to the lower one,
    # and ES340 back up to the platform.
    "420": (17.0, "ES345 and ES336, less ES340"),
    # W 4 St: EL333 to the mezzanine, a level to the A/C/E, then EL334 to the B/D/F/M.
    "A32": (24.9, "EL333 and a level assumed"),
    "D20": (49.5, "EL333, EL334, and a level assumed"),
    # Broadway-Lafayette St: ES300 goes down from the uptown 6.
    "D21": (38.6, "ES300 and OSM level -1"),
    # 168 St (1): a level to the A/C's mezzanine, EL111 to the hall, then a level.
    "112": (100.1, "EL111, and a level assumed twice"),
    # 14 St (F,M): the L crosses 38.8 ft down, too close under OSM's level -2
    # at the usual height of a level.
    "D19": (21.6, "a level assumed twice"),
    # High St: ES321 joins the two mezzanines.
    "A40": (61.6, "ES321, and a level assumed twice"),
    # Roosevelt Island: ES411, ES414, and ES417, one after another.
    "B06": (88.0, "ES411, ES414, and ES417"),
    # 86 St (Q): ES276 to the lower mezzanine, then ES273 to the platform.
    "Q04": (93.4, "ES276 and ES273"),
    # 181 St (A): EL117 to the lower mezzanine, then EL517.
    "A06": (117.1, "EL117 and EL517"),
    # The E is above the J/Z at both of these.
    # Jamaica Center: ES439, then ES447 to the E, or ES445 to the J/Z.
    "G05": (45.5, "ES439, ES445, and ES447: the E at 37 ft and the J/Z at 54 ft"),
    # Sutphin Blvd: a level to the mezzanine, ES434 to the E, then ES436 to the J/Z.
    "G06": (30.9, "ES434, ES436, and a level assumed: the E at 22 ft, J/Z at 40"),
    # 5 Av/53 St: the platforms are stacked.
    # ES239 goes from the lower one to the mezzanine.
    "F12": (53.4, "ES239 and a level assumed: the platforms at 48 and 59 ft"),
    # Broadway Junction: the A/C's escalators go up from the street to the J/Z and L.
    "A51": (15.0, "OSM level -1"),
    "J27": (33.2, "ES330, less a level assumed"),
    "L22": (44.0, "ES330"),
}

# Stations where the elevator and escalator heights cover only one part of the depth,
# either street to mezzanine or mezzanine to platform.
# The value is that part's height in feet, and the other part is counted as one level.
# `LIFT_FIXES` blanks these lifts' heights so they aren't taken as the whole depth.
# For 125 St (A,B,C,D), this method gives 26 ft, against 24.5 ft counted.
ONE_PART_FT = {
    # Mezzanine to platform at 14 St (A,C,E): EL222 and EL223, 9'-6" and 9'-2.5".
    "A31": 9.5,
    # Westchester Sq: EL514.
    "604": 14.8,
    # 7 Av (B,D,E) lower platform: ES237 and ES238.
    "D14": 24.0,
    # East Broadway: ES329, 29' 8.75".
    # OSM has 4 levels, and one of them is the closed mezzanine in between.
    "F16": 29.7,
    # Street to mezzanine at Greenpoint Av: EL763, 16' 11".
    "G26": 16.9,
    # Mezzanine to platform at Times Sq (N,Q,R,W): EL230.
    "R16": 16.4,
    # 14 St-Union Sq: EL220 (N,Q,R,W), EL217 (4,5,6), and EL218 (L).
    "R20": 10.2,
    "635": 12.5,
    "L03": 26.3,
    # Passage to platform at Livonia Av: EL772.
    "L26": 17.2,
    # Lexington Av/53 St: ES244.
    "F11": 57.8,
    # Park Place: ES301.
    "228": 30.0,
    # Times Sq (7): ES218.
    "725": 39.0,
    # 181 St (1): EL107, from the mezzanine to the bridge over the platforms.
    "111": 103.4,
    # Street to mezzanine at Brighton Beach (ES346), West Farms Sq (ES106),
    # and 61 St-Woodside (ES448).
    "D40": 14.0,
    "214": 20.0,
    "712": 35.0,
}


@dataclass(frozen=True, slots=True)
class Walk:
    """An entrance with a level walk inside the station before the climb."""

    feet: float
    climb_ft: float
    note: str


# Complexes that riders can transfer between without leaving the system,
# though the MTA lists them as separate.
# Each is mapped to the complex it's joined to.
# 42 St-Bryant Pk and 5 Av are joined to Times Sq-42 St by a passage.
JOINED_COMPLEXES = {"609": "611"}

# Entrances the MTA lists under the wrong station, by station and coordinates.
# The MTA lists an entrance at 78 St under 86 St (R),
# but it is 870 m from 86 St's platforms and 80 m from 77 St's.
WRONG_ENTRANCES = {("R44", 40.6302302, -74.0254577)}

# Corrections, by equipment code, to fields in the MTA's elevator and escalator data
# that are wrong or give a misleading station depth.
LIFT_FIXES = {
    # Smith-9 Sts' escalators connect the street and the intermediate mezzanine,
    # according to their own notes, but are listed as not reaching the street.
    "ES313": {"street_access": "YES"},
    "ES314": {"street_access": "YES"},
    "ES348": {"street_access": "YES"},
    # This elevator at 14 St (1,2,3) runs from the corner of 7 Av,
    # according to its own notes, and is listed the same way.
    "EL615": {"street_access": "YES"},
    # This elevator at 57 St-7 Av also starts at the street, by its notes,
    # and this one at 57 St (M) goes from the mezzanine to the platform.
    "EL604": {"street_access": "YES"},
    "EL621": {"street_access": "NO"},
    # Flatbush Av's elevator is listed as rising 51' 4" from the street to the platform,
    # which is one level down in OSM.
    "EL319": {"elevator_rise": ""},
    # This elevator at Beach 67 St is listed as rising 100 ft between 2 landings,
    # but the station is elevated and OSM puts it at level 2.
    "EL480": {"elevator_rise": ""},
    # These only go from the mezzanine to the platform,
    # at stations where no height from the street to the mezzanine is given,
    # so they don't cover the whole depth.
    # They are at Beach 67 St (the other one), 14 St (F,M), Court Sq (G), 14 St (A,C,E),
    # Westchester Sq, 7 Av (B,D,E), East Broadway, and 125 St (A,B,C,D).
    "EL481": {"elevator_rise": ""},
    "EL613": {"elevator_rise": ""},
    "EL614": {"elevator_rise": ""},
    "EL469": {"elevator_rise": ""},
    "EL143": {"elevator_rise": ""},
    "EL144": {"elevator_rise": ""},
    "EL222": {"elevator_rise": ""},
    "EL223": {"elevator_rise": ""},
    "EL514": {"elevator_rise": ""},
    "ES237": {"escalator_rise": ""},
    "ES238": {"escalator_rise": ""},
    "ES329": {"escalator_rise": ""},
    # This one at Greenpoint Av only goes from the street to the mezzanine.
    "EL763": {"elevator_rise": ""},
}

# Entrances reached by a long walk inside the station,
# by the MTA's entrance coordinates.
WALKS = {
    # 191 St's Broadway entrance leads along OSM's "Tunnel Street" footway, 280 m,
    # to the elevators under St Nicholas Ave.
    # In NYC's 2017 LiDAR ground model,
    # the top of the elevators is at 66.8 m and the entrance is at 23.7 m.
    # The elevators descend 173 ft, so the platform is about 32 ft below the entrance.
    (40.856413, -73.932605): Walk(280 / 0.3048, 32, "Broadway tunnel, 280 m"),
}

# How far from the middle of the platforms an entrance's stairs reach them, in feet,
# where that is known, by the MTA's entrance coordinates.
STAIRS_FT = {
    # 96 St's headhouse, by either door:
    # a rider puts its two stairs down to each platform
    # about 1 and 3 cars (of 51 ft) from the north end, so 2 on average.
    (40.7940752, -73.9722294): 168.0,
    (40.7943215, -73.9720456): 168.0,
}

# The depth or height assumed for each type of structure
# when no other source gives one.
STRUCTURE_FT = {
    "Subway": 25,
    "Elevated": 30,
    "Viaduct": 30,
    "Embankment": 15,
    "Open Cut": 20,
    "At Grade": 0,
}


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(DictReader(f))


def feet(text: str) -> float:
    """A height the MTA gives as `172’9”`, `103'-5in`, or `15824 mm (51'-11in)`,
    in feet."""
    if m := re.search(r"([\d,]+)\s*mm", text):
        return int(m[1].replace(",", "")) / 304.8
    m = re.match(r"\s*(\d+)\s*(?:'|’|ft)?\s*-?\s*(\d+)?", text)
    if not m:
        return nan
    return int(m[1]) + int(m[2] or 0) / 12


def _max(values: list[float]) -> float:
    """The largest value in `values` that isn't NaN, or NaN if there is none."""
    values = [v for v in values if not isnan(v)]
    return max(values) if values else nan


@dataclass(frozen=True, slots=True)
class Lift:
    rise: float
    street: bool


@dataclass(frozen=True, slots=True)
class LiftDepths:
    """A station's depth or height, from its elevators' and escalators' heights."""

    elevator_ft: float
    escalator_ft: float
    has_escalators: bool


def _chain(lifts: list[Lift]) -> float:
    """
    The height covered by a station's elevators, or by its escalators.

    Lifts may run side by side, so this is at least the tallest one.
    They may also run one after another,
    from the street and then on to the platform, as the escalators at Hudson Yards do,
    so it is also at least the tallest from the street
    plus the tallest that doesn't reach the street.
    """
    tallest = _max([lift.rise for lift in lifts])
    if isnan(tallest):
        return nan
    top = _max([lift.rise for lift in lifts if lift.street])
    rest = _max([lift.rise for lift in lifts if not lift.street])
    return max(tallest, (0 if isnan(top) else top) + (0 if isnan(rest) else rest))


def lift_depths(lifts: list[dict[str, str]]) -> dict[str, LiftDepths]:
    """Each station's `LiftDepths`, by MTA station ID."""
    by_station: dict[str, tuple[list[Lift], list[Lift]]] = {}
    for listed in lifts:
        row = listed | LIFT_FIXES.get(listed["equipment_code"], {})
        rise = row["elevator_rise"] or row["escalator_rise"]
        lift = Lift(feet(rise) if rise else nan, row["street_access"] == "YES")
        elevators, escalators = by_station.setdefault(
            row["station_mrn"].lstrip("0"), ([], [])
        )
        match row["elevator_or_escalator"]:
            case "Elevator":
                elevators.append(lift)
            case "Escalator":
                escalators.append(lift)
    return {
        station: LiftDepths(
            elevator_ft=_chain(elevators) if elevators else nan,
            escalator_ft=_chain(escalators) if escalators else nan,
            has_escalators=bool(escalators),
        )
        for station, (elevators, escalators) in by_station.items()
    }


def platform_levels(osm: Path) -> list[tuple[float, float, str]]:
    """The `(lat, lon)` of the middle and the `level` tag
    of every platform in the city that OSM gives a `level`.

    A platform is tagged `railway=platform`,
    or both `public_transport=platform` and `subway=yes` (`osm_cuts.is_platform`).
    It can be a node, a way, or a multipolygon relation of ways.
    It is in the city if any of its nodes is.
    Its middle is the middle of the box around its nodes,
    which is what the Overpass API's `out center` gives.
    The subway map (`platforms.subway_map`) is read three times:
    once for the platforms, once for the nodes of their relations' ways,
    and once for the nodes' locations.
    """
    south, west, north, east = CITY
    found: list[tuple[list[int], str]] = []
    relations: list[tuple[list[int], list[int], str]] = []
    for o in FileProcessor(osm, NODE | WAY | RELATION).with_filter(KeyFilter("level")):
        if not is_platform(o.tags):
            continue
        level = o.tags["level"]
        if isinstance(o, Node):
            found.append(([o.id], level))
        elif isinstance(o, Way):
            found.append(([n.ref for n in o.nodes], level))
        elif isinstance(o, Relation):
            ways = [m.ref for m in o.members if m.type == "w"]
            nodes = [m.ref for m in o.members if m.type == "n"]
            relations.append((ways, nodes, level))
    wanted_ways = {w for ways, _, _ in relations for w in ways}
    member_ways = {
        w.id: [n.ref for n in w.nodes]
        for w in FileProcessor(osm, WAY)
        if isinstance(w, Way) and w.id in wanted_ways
    }
    found += [
        ([n for w in ways for n in member_ways.get(w, [])] + nodes, level)
        for ways, nodes, level in relations
    ]
    wanted_nodes = {n for nodes, _ in found for n in nodes}
    at = {
        n.id: (n.location.lat, n.location.lon)
        for n in FileProcessor(osm, NODE)
        if isinstance(n, Node) and n.id in wanted_nodes
    }
    out = []
    for nodes, level in found:
        points = [at[n] for n in nodes if n in at]
        if points and any(
            south <= lat <= north and west <= lon <= east for lat, lon in points
        ):
            lats = [lat for lat, _ in points]
            lons = [lon for _, lon in points]
            out.append(
                ((min(lats) + max(lats)) / 2, (min(lons) + max(lons)) / 2, level)
            )
    return out


def osm_levels(
    stations: list[dict[str, str]], osm: list[tuple[float, float, str]]
) -> list[float]:
    """For each station, the level of the nearest OSM platform within 150 m,
    or NaN if there is none.
    The platforms in `osm` come from `platform_levels`."""
    platforms = []
    for lat, lon, tag in osm:
        try:
            level = float(tag.split(";")[0])
        except ValueError:
            continue
        platforms.append((lat, lon, level))

    def nearest(lat: float, lon: float) -> float:
        best = (150.0, nan)
        for plat, plon, level in platforms:
            dy = (plat - lat) * 111_111
            dx = (plon - lon) * 111_111 * cos(radians(lat))
            best = min(best, (hypot(dx, dy), level))
        return best[1]

    return [
        nearest(float(s["gtfs_latitude"]), float(s["gtfs_longitude"])) for s in stations
    ]


def platform_ft(station: dict[str, str], lat: float, lon: float) -> float:
    """The straight-line distance in feet from an entrance at `lat`, `lon`
    to the station's GTFS coordinate, taken as the middle of its platforms."""
    slat = float(station["gtfs_latitude"])
    slon = float(station["gtfs_longitude"])
    dy = (lat - slat) * 111_111
    dx = (lon - slon) * 111_111 * cos(radians(slat))
    return hypot(dx, dy) * 3.28084


class _PlatformWays(Relations):
    """Collects three things from OSM:

    - Every outlined platform's nodes, by its way's ID,
      and its name and level, which tell its pieces apart from other platforms.
    - The tracks, as the nodes each track node is joined to.
    - The NYC Subway's route relations,
      whose stops are nodes on the tracks where trains stop.
    """

    def __init__(self) -> None:
        super().__init__()
        self.nodes: dict[str, list[int]] = {}
        self.named: dict[str, tuple[str, str]] = {}
        self.joined: dict[int, set[int]] = defaultdict(set)

    def way(self, w: Way) -> None:
        railway = w.tags.get("railway")
        if railway == "platform":
            way = f"w{w.id}"
            self.nodes[way] = [n.ref for n in w.nodes]
            self.named[way] = (w.tags.get("name") or "", w.tags.get("level") or "")
        elif railway in TRACKS:
            nodes = [n.ref for n in w.nodes]
            for a, b in pairwise(nodes):
                self.joined[a].add(b)
                self.joined[b].add(a)

    @cached_property
    def by_node(self) -> dict[int, set[str]]:
        """For each node, the platforms whose outlines include it."""
        by_node: dict[int, set[str]] = defaultdict(set)
        for w, nodes in self.nodes.items():
            for n in nodes:
                by_node[n].add(w)
        return by_node

    def pieces(self, way: str) -> set[str]:
        """The way and the platform's other pieces, which share nodes with it.

        OSM splits some platforms where they change from tunnel to embankment to bridge,
        such as at Morris Park,
        so the way that `platforms.csv` matches is only part of the platform.
        """
        found = {way}
        todo = [way]
        while todo:
            for n in self.nodes[todo.pop()]:
                for w in self.by_node[n] - found:
                    if self.named[w] == self.named[way]:
                        found.add(w)
                        todo.append(w)
        return found


@dataclass(frozen=True, slots=True)
class Tracks:
    """Track nodes, positioned in metres east and north of a platform,
    and the nodes each one is joined to by a track."""

    at: dict[int, tuple[float, float]]
    joined: dict[int, set[int]]


@dataclass(frozen=True, slots=True)
class TrackEdge:
    """One edge of a platform where trains stop:
    its length in metres, and the track beside it as OSM maps it."""

    metres: float
    track: LineString


def track_edges(outline: Polygon | MultiPolygon, tracks: Tracks) -> list[TrackEdge]:
    """A platform's edges where trains stop, each measured along its track.

    A side platform has one such edge, and an island has two,
    which differ in length where the platform curves.
    A platform with no track beside it has none.

    Each track beside the platform is followed past both of the platform's ends,
    and the platform's edge is measured along the track.
    A track on the far side of another,
    such as an express track beyond a side platform's local track,
    doesn't count as beside the platform.
    Only the two ends of an edge come from the outline, and the track gives the shape.
    So a jagged or notched outline measures the same as a smooth one,
    and a platform that OSM outlines with just a few corners
    is still measured along the curve of its track.
    """
    besides = sorted(
        (d, a, b)
        for a in tracks.at
        for b in tracks.joined.get(a, set())
        if a < b
        and b in tracks.at
        # A distance of 0 means the track runs under or over the platform,
        # not beside it.
        and 0
        < (d := LineString([tracks.at[a], tracks.at[b]]).distance(outline))
        <= BESIDE_M
    )
    lines: list[LineString] = []
    for d, a, b in besides:
        middle = LineString([tracks.at[a], tracks.at[b]]).interpolate(
            0.5, normalized=True
        )
        # Follow each track only once, starting from its segment nearest the platform.
        if all(line.distance(middle) > 1 for line in lines):
            lines.append(_follow(tracks, (a, b), outline, d))
    # The tracks as OSM maps them, without the straight extensions at their ends.
    mapped = [LineString(line.coords[1:-1]) for line in lines]

    def beyond(line: LineString, across: LineString) -> bool:
        """Whether another track is between `line` and the platform.

        Parallel tracks are at least about 3.5 m apart, center to center,
        so a track closer than half of that is one joining `line` at a switch."""
        return any(
            other is not line
            and across.intersects(track)
            and across.intersection(track).distance(Point(across.coords[0])) > 1.75
            for other, track in zip(lines, mapped, strict=True)
        )

    return [
        TrackEdge(edge[0], track)
        for line, track in zip(lines, mapped, strict=True)
        if (edge := _edge(outline, line)) and not beyond(line, edge[1])
    ]


def _turn(
    a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]
) -> float:
    """The angle a track coming from `a` turns at `b` to head to `c`,
    in radians, positive for a left turn."""
    t = atan2(c[1] - b[1], c[0] - b[0]) - atan2(b[1] - a[1], b[0] - a[0])
    return (t + pi) % (2 * pi) - pi


def _follow(
    tracks: Tracks, start: tuple[int, int], outline: Polygon | MultiPolygon, d: float
) -> LineString:
    """The track through the segment `start`, which is `d` from the platform,
    followed past both of the platform's ends,
    then extended straight past where it stops.

    Where the track forks alongside the platform,
    this takes the branch that stays about as far from the platform.
    Beyond the platform, it takes the straighter branch.
    """
    at = tracks.at

    def apart(a: int, b: int) -> float:
        return (
            LineString([at[a], at[b]])
            .interpolate(0.5, normalized=True)
            .distance(outline)
        )

    def onward(path: list[int]) -> None:
        while Point(at[path[-1]]).distance(outline) <= PAST_M:
            prev, here = path[-2], path[-1]
            ahead = [
                n
                for n in tracks.joined.get(here, set())
                if n in at
                and n not in path
                and abs(_turn(at[prev], at[here], at[n])) < radians(MAX_TURN_DEG)
            ]
            if not ahead:
                return
            beside = [n for n in ahead if apart(here, n) <= d + EDGE_M]
            path.append(
                min(beside, key=lambda n: abs(apart(here, n) - d))
                if beside
                else min(ahead, key=lambda n: abs(_turn(at[prev], at[here], at[n])))
            )

    path = list(start)
    onward(path)
    path.reverse()
    onward(path)
    points = [at[n] for n in path]

    def run_on(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float]:
        k = RUN_ON_M / hypot(b[0] - a[0], b[1] - a[1])
        return (b[0] + (b[0] - a[0]) * k, b[1] + (b[1] - a[1]) * k)

    return LineString(
        [run_on(points[1], points[0]), *points, run_on(points[-2], points[-1])]
    )


def _edge(
    outline: Polygon | MultiPolygon, track: LineString
) -> tuple[float, LineString] | None:
    """The length in metres of the platform's edge along `track`,
    and a line from the middle of that stretch of track across to the platform,
    or `None` if the edge would be shorter than 1 m along the track.

    A corner of the outline belongs to the edge
    if a straight line from it to the track doesn't cross the platform,
    or if it is within `EDGE_M` as close to the track as the closest corner.
    The edge runs between the two such corners farthest apart along the track.
    Its length is the length of track between them, adjusted for curves:
    for each radian the track turns toward the platform,
    subtract the edge's distance from the track,
    and for each radian it turns away, add it.
    """
    corners = [Point(c) for c in get_coordinates(outline)]
    apart = [track.distance(c) for c in corners]
    nearest = min(apart)

    def faces(c: Point) -> bool:
        foot = track.interpolate(track.project(c))
        return LineString([c, foot]).intersection(outline).length < 0.05

    edge = [
        (track.project(c), d)
        for c, d in zip(corners, apart, strict=True)
        if d <= nearest + EDGE_M or faces(c)
    ]
    start = min(s for s, _ in edge)
    end = max(s for s, _ in edge)
    if end - start < 1:
        return None
    bends = [
        (float(x), float(y)) for x, y in get_coordinates(substring(track, start, end))
    ]
    # Drop repeated points, which have no turning angle.
    bends = bends[:1] + [b for a, b in pairwise(bends) if b != a]
    turns = sum(
        _turn(a, b, c) for a, b, c in zip(bends, bends[1:], bends[2:], strict=False)
    )
    # Find which side of the track the platform is on, at the middle of the edge.
    middle = track.interpolate((start + end) / 2)
    ahead = track.interpolate((start + end) / 2 + 1)
    _, toward = nearest_points(middle, outline)
    left = (ahead.x - middle.x) * (toward.y - middle.y) > (ahead.y - middle.y) * (
        toward.x - middle.x
    )
    offset = median(d for _, d in edge)
    return (
        end - start - (1 if left else -1) * offset * turns,
        LineString([middle, toward]),
    )


@dataclass(frozen=True, slots=True)
class OsmLengths:
    """OSM's platform lengths, in feet.

    `longest`: by GTFS stop ID,
    each station's longest edge where trains stop, and that platform's way,
    for stops whose platform isn't known.
    `edges`: by GTFS stop with direction, such as `127N`, and platform way,
    the length of the edge where that direction's trains stop.
    """

    longest: dict[str, tuple[float, str]]
    edges: dict[tuple[str, str], float]


def osm_lengths(
    osm: Path,
    platforms: Path = DEFAULT_PLATFORMS,
    stations: Path = DEFAULT_STATIONS_CSV,
) -> OsmLengths:
    """The length of each edge of every platform that OSM outlines.

    `track_edges` measures each edge along its curve.
    Where OSM maps no track beside a platform,
    its length is instead measured in a straight line,
    along the longest side of its outline.
    A platform that OSM splits into pieces is measured as a whole.

    Each stop in `platforms.csv` is matched to a platform edge
    using the OSM route relation for its route, going the same direction:
    it is the edge beside the track that holds the relation's stop at that platform.
    A stop's trains may stop at both edges of an island,
    such as locals and expresses at an island between their tracks.
    Then the edge used by the most trains counts.
    If no relation's stop is on either edge, the platform's longest edge counts.

    The subway map (`platforms.subway_map`) is read twice:
    once for the tracks, platforms, and route relations,
    and once for their nodes' locations.
    """
    # Imported here because `lidar` reads this module's table.
    from mta_od_data.lidar import PlatformAxis, as_polygon, ground_outline

    rows = [r for r in _rows(platforms) if r["platform"].startswith("w")]
    coords = {
        s["gtfs_stop_id"]: (float(s["gtfs_longitude"]), float(s["gtfs_latitude"]))
        for s in _rows(stations)
    }
    outlined = _PlatformWays()
    ways = TagFilter(*(("railway", r) for r in ("platform", *TRACKS)))
    ways.enable_for(WAY)
    relations = TagFilter(("route", "subway"))
    relations.enable_for(RELATION)
    outlined.apply_file(str(osm), filters=[ways, relations])
    pieces = {
        w: outlined.pieces(w)
        for w in {r["platform"] for r in rows}
        if w in outlined.nodes
    }
    # From the route relations, collect each route's stops at each platform:
    # the stop node on the track, and the stop nodes before and after it.
    stops_at: dict[tuple[str, str], list[_RelationStop]] = defaultdict(list)
    for route, members in outlined.relations:
        listed = _relation_stops(members)
        for i, (node, platform) in enumerate(listed):
            stops_at[route, platform].append(
                _RelationStop(
                    node,
                    listed[i - 1][0] if i > 0 else node,
                    listed[i + 1][0] if i + 1 < len(listed) else node,
                )
            )
    wanted = (
        {n for ps in pieces.values() for p in ps for n in outlined.nodes[p]}
        | set(outlined.joined)
        | {
            n
            for ss in stops_at.values()
            for s in ss
            for n in (s.node, s.before, s.after)
        }
    )
    located = {
        n.id: (n.location.lon, n.location.lat)
        for n in FileProcessor(osm, NODE)
        if isinstance(n, Node) and n.id in wanted
    }
    track_nodes = [n for n in outlined.joined if n in located]
    track_at = np.array([located[n] for n in track_nodes]).reshape(-1, 2)

    def outline(way: str) -> list[tuple[float, float]] | None:
        nodes = outlined.nodes[way]
        at = [located[n] for n in nodes if n in located]
        # Keep only closed outlines with all their nodes, not ways mapped as lines.
        return at if len(at) == len(nodes) > 3 and nodes[0] == nodes[-1] else None

    def tracks(origin: tuple[float, float]) -> Tracks:
        """The tracks within about 600 m of `origin`,
        in the same metres from it that `ground_outline` uses for platforms."""
        near = np.flatnonzero(
            (np.abs(track_at[:, 0] - origin[0]) < 0.008)
            & (np.abs(track_at[:, 1] - origin[1]) < 0.006)
        )
        xy = _metres(track_at[near], origin)
        return Tracks(
            {
                track_nodes[i]: (float(x), float(y))
                for i, (x, y) in zip(near, xy, strict=True)
            },
            outlined.joined,
        )

    # Each platform's edges, and the origin their coordinates are measured from.
    measured: dict[str, tuple[list[TrackEdge], tuple[float, float]]] = {}
    for way, ps in pieces.items():
        outlines = [o for p in sorted(ps) if (o := outline(p))]
        if outline(way) and outlines:
            origin = outlines[0][0]
            whole = unary_union([ground_outline(o, origin) for o in outlines])
            assert isinstance(whole, Polygon | MultiPolygon), whole.geom_type
            # With no track beside it, measure straight,
            # along the longest side of the hull around its pieces.
            edges = track_edges(whole, tracks(origin)) or [
                TrackEdge(
                    PlatformAxis.of(as_polygon(whole.convex_hull)).length, LineString()
                )
            ]
            measured[way] = (edges, origin)

    def edge(r: dict[str, str]) -> int | None:
        """The index of the platform edge where the stop in row `r`
        of `platforms.csv` is, or `None` if no relation's stop is on any edge."""
        edges, origin = measured[r["platform"]]
        here = coords.get(r["stop"])
        before = coords.get(r["prev_stop"], here)
        after = coords.get(r["next_stop"], here)
        if len(edges) == 1 or here is None or before is None or after is None:
            return 0
        going = _metres(np.array([after]), before)[0]
        for s in stops_at.get((r["route"], r["platform"]), []):
            if not {s.node, s.before, s.after} <= located.keys():
                continue
            travel = _metres(np.array([located[s.after]]), located[s.before])[0]
            if travel @ going <= 0:
                continue
            node = Point(_metres(np.array([located[s.node]]), origin)[0])
            apart, i = min((e.track.distance(node), i) for i, e in enumerate(edges))
            # Within 1 m means the stop is on this edge's track.
            if apart < 1:
                return i
        return None

    trains: dict[tuple[str, str], Counter[int]] = defaultdict(Counter)
    for r in rows:
        if r["platform"] in measured and (i := edge(r)) is not None:
            trains[r["stop"] + r["direction"], r["platform"]][i] += int(r["trains"])
    feet: dict[tuple[str, str], float] = {}
    longest: dict[str, tuple[float, str]] = {}
    for r in rows:
        if r["platform"] not in measured:
            continue
        edges, _ = measured[r["platform"]]
        key = (r["stop"] + r["direction"], r["platform"])
        most = trains[key].most_common(1)
        ft = max(e.metres for e in edges) / 0.3048
        feet[key] = edges[most[0][0]].metres / 0.3048 if most else ft
        longest[r["stop"]] = max(longest.get(r["stop"], (0.0, "")), (ft, r["platform"]))
    return OsmLengths(longest, feet)


@dataclass(frozen=True, slots=True)
class _RelationStop:
    """A route relation's stop at a platform, as a node on the track,
    with the stop nodes before and after it.
    At either end of the route, the missing neighbor is the stop itself."""

    node: int
    before: int
    after: int


def _relation_stops(members: list[tuple[str, int, str]]) -> list[tuple[int, str]]:
    """A route relation's stop nodes, each paired with the platform listed after it,
    the same way `platforms.build_platforms` pairs them."""
    out = []
    stop = None
    for kind, ref, role in members:
        if role.startswith("stop"):
            stop = ref if kind == "n" else None
        elif role.startswith("platform") and stop is not None:
            out.append((stop, f"{kind}{ref}"))
            stop = None
    return out


def _metres(points: np.ndarray, origin: tuple[float, float]) -> np.ndarray:
    """`(lon, lat)` points converted to metres east and north of `origin`,
    the same way `ground_outline` converts a platform."""
    lon0, lat0 = origin
    return np.stack(
        [
            (points[:, 0] - lon0) * 111_320 * cos(radians(lat0)),
            (points[:, 1] - lat0) * 110_540,
        ],
        1,
    )


def platform_length(
    station: dict[str, str], osm: dict[str, tuple[float, str]]
) -> tuple[float, str]:
    """The station's platform length in feet, and its source.
    This is the length in `osm` (from `osm_lengths`) if the stop is there,
    or else the length of a full-length train in its division."""
    if station["gtfs_stop_id"] in osm:
        ft, way = osm[station["gtfs_stop_id"]]
        return ft, f"OSM {way}"
    match station["division"]:
        case "IRT":
            return A_DIVISION_FT, "A Division train"
        case "SIR":
            # SIR's route relations aren't the NYC Subway's,
            # so `platforms.csv` has no SIR platforms.
            return SIR_FT, "SIR train"
        case _:
            return B_DIVISION_FT, "B Division train"


def entrance_secs(
    kind: str, depth_ft: float, has_escalators: bool, walk: Walk | None
) -> float:
    """Seconds through an entrance of `kind`, between the street
    and where the stairs reach the platform.
    For an entrance with a long `walk` inside the station,
    it's the time to the middle of the platform."""
    if walk is not None:
        return walk.feet / WALK_FT_PER_S + walk.climb_ft / STAIRS_FT_PER_S + GATES_S
    return _climb_secs(kind, depth_ft, has_escalators)


def _climb_secs(kind: str, depth_ft: float, has_escalators: bool) -> float:
    if "Elevator" in kind or (depth_ft > DEEP_FT and not has_escalators):
        return (
            ELEVATOR_WAIT_S + ELEVATOR_DOORS_S + depth_ft / ELEVATOR_FT_PER_S + GATES_S
        )
    if "Escalator" in kind or depth_ft > DEEP_FT:
        return depth_ft / ESCALATOR_FT_PER_S + GATES_S
    return depth_ft / STAIRS_FT_PER_S + GATES_S


@dataclass(frozen=True, slots=True)
class Depth:
    """A station's depth or height, and its source."""

    station: dict[str, str]
    ft: float
    source: str
    has_escalators: bool


def depths(
    stations: list[dict[str, str]],
    lifts: dict[str, LiftDepths],
    osm: list[tuple[float, float, str]],
) -> dict[str, Depth]:
    """Each station's `Depth`, by GTFS stop ID."""
    levels = osm_levels(stations, osm)
    none = LiftDepths(nan, nan, has_escalators=False)
    by_lifts = [lifts.get(s["station_id"], none) for s in stations]
    mta_ft = [_max([d.elevator_ft, d.escalator_ft]) for d in by_lifts]
    # The height of one level in feet: the median ratio of the MTA's heights
    # to OSM's levels, over the stations that have both.
    ft_per_level = median(
        ft / abs(level)
        for ft, level in zip(mta_ft, levels, strict=True)
        if not isnan(ft) and not isnan(level) and level != 0
    )

    def depth(
        station: dict[str, str], mta_ft: float, level: float
    ) -> tuple[float, str]:
        if station["gtfs_stop_id"] in DEPTHS:
            return DEPTHS[station["gtfs_stop_id"]]
        if station["gtfs_stop_id"] in ONE_PART_FT:
            ft = ONE_PART_FT[station["gtfs_stop_id"]] + ft_per_level
            return ft, "MTA elevators and escalators, and a level"
        if not isnan(mta_ft):
            return mta_ft, "MTA elevators and escalators"
        if not isnan(level) and level != 0:
            return abs(level) * ft_per_level, f"OSM level {level:g}"
        return STRUCTURE_FT.get(
            station["structure"], 25
        ), f"structure {station['structure']}"

    out = {}
    for station, d, ft, level in zip(stations, by_lifts, mta_ft, levels, strict=True):
        depth_ft, source = depth(station, ft, level)
        out.setdefault(
            station["gtfs_stop_id"],
            Depth(station, float(depth_ft), source, d.has_escalators),
        )
    return out


def build(
    stations_csv: Path = DEFAULT_STATIONS_CSV,
    entrances_csv: Path = DEFAULT_ENTRANCES_CSV,
    lifts_csv: Path = DEFAULT_LIFTS_CSV,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """Two tables of rows:

    - Each entrance's time between the street and its station's platforms,
      not including the walk along the platform.
    - For each stop and direction, the length of each platform edge
      where its trains stop.
    """
    entrances = _rows(entrances_csv)
    lifts = lift_depths(_rows(lifts_csv))
    osm = subway_map()
    by_id = depths(_rows(stations_csv), lifts, platform_levels(osm))
    lengths = osm_lengths(osm, stations=stations_csv)

    def row(gtfs_id: str, lat: float, lon: float, kind: str) -> dict[str, object]:
        depth = by_id[gtfs_id]
        complex_id = depth.station["complex_id"]
        walk = WALKS.get((lat, lon))
        along = (
            0.0
            if walk
            else STAIRS_FT.get((lat, lon), platform_ft(depth.station, lat, lon))
        )
        # The length is left blank for a long walk inside the station,
        # which is timed to the middle of the platform.
        length = None if walk else platform_length(depth.station, lengths.longest)
        return {
            "station": gtfs_id,
            "complex": JOINED_COMPLEXES.get(complex_id, complex_id),
            "name": depth.station["stop_name"],
            "lat": lat,
            "lon": lon,
            "kind": kind,
            "depth_ft": round(depth.ft, 1),
            "depth_source": walk.note if walk else depth.source,
            "platform_ft": round(along),
            "length_ft": "" if length is None else round(length[0]),
            "length_source": "" if length is None else length[1],
            "secs": round(entrance_secs(kind, depth.ft, depth.has_escalators, walk)),
        }

    rows = [
        row(
            gtfs_id,
            float(e["entrance_latitude"]),
            float(e["entrance_longitude"]),
            e["entrance_type"],
        )
        for e in entrances
        if "YES" in (e["entry_allowed"], e["exit_allowed"])
        # An entrance shared by several stations of a complex lists all of them.
        for gtfs_id in e["gtfs_stop_id"].split("; ")
        if (
            gtfs_id,
            float(e["entrance_latitude"]),
            float(e["entrance_longitude"]),
        )
        not in WRONG_ENTRANCES
    ]
    rows = _drop_misattributed(rows)
    # For stations with no entrances in the MTA's list,
    # add one at the station's own coordinates.
    listed = {r["station"] for r in rows}
    rows += [
        row(
            gtfs_id,
            float(d.station["gtfs_latitude"]),
            float(d.station["gtfs_longitude"]),
            "Station",
        )
        for gtfs_id, d in by_id.items()
        if gtfs_id not in listed
    ]
    edges: list[dict[str, object]] = [
        {"stop": stop, "platform": way, "length_ft": round(ft)}
        for (stop, way), ft in sorted(lengths.edges.items())
    ]
    return rows, edges


STREET = "Easement - Street"


def _drop_misattributed(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """`rows` without the street entrances that the MTA lists
    under stations that aren't connected to each other.

    The MTA lists some entrances under stations in different complexes.
    Sometimes a station house or passage really does join them, as at Fulton St.
    But it also lists one street entrance on Broadway under both 50 St stations
    (the 1 on Broadway and the C and E on 8 Av),
    and one near William St under both Wall St stations and Broad St.
    Routing then transferred between these stations through the shared entrance
    in barely more time than it takes to go in and out.

    Stations count as connected if they are in the same complex
    or share a station house or passage.
    A street entrance listed under stations that aren't all connected
    is dropped from all of them,
    because there is no way to tell which one it belongs to.
    """
    complexes: dict[tuple[object, object], set[object]] = {}
    joining: dict[tuple[object, object], set[object]] = {}
    for r in rows:
        place = (r["lat"], r["lon"])
        complexes.setdefault(place, set()).add(r["complex"])
        if r["kind"] != STREET:
            joining.setdefault(place, set()).add(r["complex"])
    connected = {
        frozenset((a, b))
        for joined in joining.values()
        for a in joined
        for b in joined
        if a != b
    }
    unconnected = {
        place
        for place, listed in complexes.items()
        if any(
            frozenset((a, b)) not in connected
            for a in listed
            for b in listed
            if str(a) < str(b)
        )
    }
    return [
        r
        for r in rows
        if not (r["kind"] == STREET and (r["lat"], r["lon"]) in unconnected)
    ]


@app.command("station-access")
def build_station_access(
    out: Annotated[
        Path, Option(help="Where to write each entrance's time to the platforms")
    ] = TABLE,
    edges_out: Annotated[
        Path, Option(help="Where to write each stop's platform edge lengths")
    ] = EDGES,
) -> None:
    """
    Rebuild `data/station_access.csv`,
    with each station entrance's time to the platforms,
    and `data/platform_edges.csv`, with each stop's platform edge lengths.

    They are built from the MTA data checked in to `data/`
    and the pinned OSM extract.
    Review and commit the results.
    """
    rows, edges = build(fetch_stations(), fetch_entrances(), fetch_lifts())
    for path, columns, table in [
        (out, COLUMNS, rows),
        (edges_out, EDGE_COLUMNS, edges),
    ]:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as f:
            writer = DictWriter(f, columns, lineterminator="\n")
            writer.writeheader()
            writer.writerows(table)
    print(
        f"{len(rows)} entrances of {len({r['station'] for r in rows})} stations,"
        f" and {len(edges)} stops' platform edges"
    )

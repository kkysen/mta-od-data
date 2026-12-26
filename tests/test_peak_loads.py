from dataclasses import replace
from datetime import date
from itertools import pairwise

import pytest

from mta_od_data.analyze.common import Names
from mta_od_data.bullets import BULLETS
from mta_od_data.ridership import DEFAULT_LINES
from mta_od_data.ridership.charts import (
    BULLET_CLASSES,
    COLUMN_GAP,
    PAD,
    Chart,
    bar_path,
    label_columns,
    label_width,
    one_line,
    stacked,
    table_charts,
    tick_label,
)
from mta_od_data.ridership.day_types import (
    DAY_TYPES,
    SATURDAY,
    WEEKDAY,
    day_links,
    described,
    listed,
)
from mta_od_data.ridership.peak_loads import (
    Layout,
    day_hour,
    highlights,
    hourly,
    interstation_charts_link,
    matched,
    period_links,
    section_body,
    short_hour,
    short_line,
)
from mta_od_data.ridership.peak_loads_compute import (
    Config,
    Measure,
    PeakLoads,
    Track,
    Tracks,
    TrainRow,
    highest_loads,
    load_config,
    loads,
    with_few,
)


@pytest.fixture(scope="module")
def config() -> Config:
    return load_config(on=date(2025, 9, 30))


@pytest.fixture(scope="module")
def tracks(config: Config) -> Tracks:
    return Tracks(DEFAULT_LINES, config)


def over(tracks: Tracks, route: str, a: str, b: str) -> list[tuple[str, str, str]]:
    return [(s.track.line, s.a, s.b) for s in tracks.segments(route, (a, b))]


def test_a_cars_loads(config: Config) -> None:
    # The fleet plan's guideline loads are the AW2 loads,
    # which allow 3 square feet per standee. AW3 allows 2.
    a = config.cars["A Division"].capacity(4)
    assert (a.guideline, a.aw2, a.aw3) == (110, 110, 40 + 70 * 1.5)
    # Fewer seats leave more room to stand, but the same guideline.
    assert config.cars["R211"].capacity(4).aw3 == 30 + 115 * 1.5


def test_the_guideline_falls_with_trains_less_often(config: Config) -> None:
    b = config.cars["R143, R160, or R179"]
    assert [b.capacity(h).guideline for h in [2, 4, 5, 6, 7.5, 10, 20]] == [
        *(145, 145, 135, 125, 115, 115, 115)
    ]
    assert b.capacity(4.5).guideline == pytest.approx(140)
    assert b.capacity(None).guideline == 55


def test_routes_on_one_schedule_share_its_headway(config: Config) -> None:
    # At 8 AM, 8 N and 8 W trains an hour make a train every 3.75 minutes,
    # not every 7.5.
    both = config.capacity({"N": 8, "W": 8}, 8 * 60)
    assert both.guideline == both.aw2 == 16 * 8 * 175
    alone = config.capacity({"N": 8}, 8 * 60)
    assert alone.guideline == 8 * 8 * 145
    # Express trains count as their route's trains.
    assert config.capacity({"7": 8, "7X": 8}, 8 * 60).guideline == 16 * 11 * 110
    # Noon is off-peak however often trains come.
    assert config.capacity({"N": 16}, 12 * 60).guideline == 16 * 8 * 90


def test_a_routes_trains_by_how_many_there_are(config: Config) -> None:
    # The C's 19 trains: 9 with 8 R179 cars, and 10 with 10 R211 cars.
    c = config.capacity({"C": 19}, 8 * 60)
    assert c.aw2 == pytest.approx((9 * 8 + 10 * 10) * 145)


def test_trains_as_they_were_on_a_date(config: Config) -> None:
    # The Rockaway Park shuttle's R211s, with fewer seats, came in June 2026.
    before = config.capacity({"H": 1}, 8 * 60)
    after = load_config(on=date(2026, 10, 1)).capacity({"H": 1}, 8 * 60)
    assert before.aw2 == after.aw2
    assert after.aw3 > before.aw3
    # The D's 29 trains were all R68s until R211s came in July 2026.
    before = config.capacity({"D": 29}, 8 * 60)
    after = load_config(on=date(2026, 10, 31)).capacity({"D": 29}, 8 * 60)
    assert before.aw2 == pytest.approx(29 * 8 * 175)
    assert after.aw2 == pytest.approx(19 * 8 * 175 + 10 * 10 * 145)


def test_express_and_local_trains_are_on_their_own_tracks(tracks: Tracks) -> None:
    assert over(tracks, "2", "127", "128") == [("Broadway-7 Av express", "127", "128")]
    assert over(tracks, "1", "127", "128") == [("Broadway-7 Av local", "127", "128")]
    assert over(tracks, "1", "128", "127") == [("Broadway-7 Av local", "128", "127")]
    # Express trains pass 161 St-Yankee Stadium, which has no express platform.
    assert over(tracks, "D", "D07", "D13") == [("Concourse express", "D07", "D13")]


def test_skipping_a_station_goes_over_both_sides_of_it(tracks: Tracks) -> None:
    assert over(tracks, "J", "J27", "J29") == [
        ("Jamaica local", "J27", "J28"),
        ("Jamaica local", "J28", "J29"),
    ]
    # The same when the skipped station is on another line.
    assert over(tracks, "4", "621", "415") == [
        ("Lexington Av", "621", "416"),
        ("Jerome Av local", "416", "415"),
    ]


def test_tunnels_and_bridges_shared_from_different_stops(tracks: Tracks) -> None:
    assert tracks.segments("R", ("G21", "R11")) == tracks.segments("N", ("R09", "R11"))
    assert tracks.segments("N", ("R31", "Q01")) == tracks.segments("Q", ("R30", "Q01"))
    assert tracks.segments("Q", ("R30", "Q01")) != tracks.segments("B", ("R30", "D22"))


def test_a_lines_stretch_is_not_a_track_of_its_own(tracks: Tracks) -> None:
    (s,) = tracks.segments("F", ("F01", "F02"))
    assert s.track.line == "Queens Blvd local"


def test_stops_two_lines_share_the_ids_of_are_apart(tracks: Tracks) -> None:
    (e,), (j,) = (tracks.segments(r, ("G05", "G06")) for r in "EJ")
    assert (e.track.line, j.track.line) == ("Queens Blvd", "Jamaica")


def test_every_hop_is_the_same_track_back(tracks: Tracks) -> None:
    for (a, b), ways in tracks.ways.items():
        for way, back in zip(ways, tracks.ways[b, a], strict=True):
            assert [s.back() for s in reversed(way.segments)] == list(back.segments)
            assert all(x.b == y.a for x, y in pairwise(way.segments))


def test_areas_are_inside_each_other(config: Config) -> None:
    manhattan, core, midtown = config.areas.values()
    assert midtown < core < manhattan


def test_the_peak_hour_is_the_60_minutes_with_the_most_riders(
    tracks: Tracks, config: Config
) -> None:
    # The L into Manhattan, 7:30 to 9:15 AM,
    # with 5 trains and a load every 15 minutes.
    riders = [100.0, 900.0, 1000.0, 1000.0, 1100.0, 800.0, 100.0]
    rows: list[TrainRow] = [
        ("L", "N", "L08", "L06", 450 + 15 * i, r, 5.0) for i, r in enumerate(riders)
    ]
    # Fewer riders farther on, and in the other direction.
    rows += [("L", "N", "L06", "L05", m, r / 2, n) for *_, m, r, n in rows]
    rows += [("L", "S", "L06", "L08", 480, 50.0, 1.0)]
    got = loads(rows, tracks, config, 1)[Measure.RIDERS]

    north = next(x for x in got.routes if x.a == ("L08",))
    assert (north.b, north.peak.start) == (("L06",), 7 * 60 + 45)
    assert (north.peak.riders, north.peak.trains) == (4000, 20)
    assert north.peak.routes == (("L", 20),)
    assert north.peak.capacity.aw2 == 20 * 8 * 145
    # The same load is its track's, and counts as entering Manhattan,
    # but not Midtown.
    assert north.peak in [x.peak for x in got.tracks]
    # Every interstation has a load, not only each track's highest.
    assert {(x.a, x.b): x.peak.riders for x in got.interstations} == {
        (("L08",), ("L06",)): 4000,
        (("L06",), ("L05",)): 2000,
        (("L06",), ("L08",)): 50,
    }
    into = {x.name: x for x in got.areas if x.entering}
    assert into["Manhattan"].total == north.peak
    assert [x.a for x in into["Manhattan"].tracks] == [("L08",)]
    assert "Midtown (34 St to 60 St)" not in into
    assert got.off_lines == 0


def test_the_peak_hour_can_start_at_any_minute(tracks: Tracks, config: Config) -> None:
    # An L leaves Bedford Av every 5 minutes, 7:31 to 8:26 AM and then at 8:29,
    # and takes 3 minutes to 1 Av, where a few more riders get on than off.
    leaving = [*range(7 * 60 + 31, 8 * 60 + 30, 5), 8 * 60 + 29]
    rows: list[TrainRow] = [("L", "N", "L08", "L06", m, 1000.0, 1.0) for m in leaving]
    rows += [("L", "N", "L06", "L05", m + 3, 1010.0, 1.0) for m in leaving]
    (route,) = loads(rows, tracks, config, 1)[Measure.RIDERS].routes
    # From 7:30 to 8:30, the last train has left Bedford Av but not 1 Av,
    # but every train leaves 1 Av in the hour from 7:34.
    assert (route.a, route.b) == (("L06",), ("L05",))
    assert (route.peak.start, route.peak.trains) == (7 * 60 + 34, 13)


def test_a_hop_on_no_line_is_counted_as_off_them(
    tracks: Tracks, config: Config
) -> None:
    rows: list[TrainRow] = [
        ("7", "N", "726", "701", 8 * 60, 10.0, 2.0),
        # A train before 4 AM, which is counted on the date before.
        ("7", "N", "726", "701", 3 * 60, 0.0, 2.0),
    ]
    got = loads(rows, tracks, config, 1)[Measure.RIDERS]
    assert (got.off_lines, got.trips) == (2, 2)
    # It still leaves Manhattan.
    out = next(x for x in got.areas if x.name == "Manhattan" and not x.entering)
    assert [x.peak.riders for x in out.tracks] == [10]


def test_a_charts_bars_have_their_shares_beside_them() -> None:
    table = ["| Route | Riders | % | Room |", "| --- | --- | --- | --- |"]
    chart = Chart(
        "x", "X", ["Riders", "Room"], ["Riders", "Room"], "Riders", shares={"Room": "%"}
    )
    svg = table_charts([*table, "| L | 1,500 | 75% | 2,000 |"], 1, "", [chart])["x"]
    assert ">1,500</text>" in svg
    assert ">2,000 (75%)</text>" in svg


def test_an_axis_number_is_written_out() -> None:
    ticks = (0.0, 3 * 0.1, 2.5, 200_000.0, 1_200_000.0)
    assert [tick_label(t) for t in ticks] == ["0", "0.3", "2.5", "200,000", "1,200,000"]


def test_a_bars_path_has_no_needless_digits() -> None:
    long = bar_path(100, 20, 50, 12)
    assert long == "M100,20h46a4,4 0 0 1 4,4v4a4,4 0 0 1 -4,4H100z"
    # A short bar's corners are smaller, and rounded like everything else.
    short = bar_path(100.04, 20, 2.2091382124999996, 12)
    assert short == "M100,20h0a2.2,2.2 0 0 1 2.2,2.2v7.6a2.2,2.2 0 0 1 -2.2,2.2H100z"


def test_a_charts_bullets_share_their_styles() -> None:
    table = ["| Route | Riders |", "| --- | --- |", *(f"| {r} | 1 |" for r in "LNE")]
    chart = Chart("x", "X", ["Riders"], ["Riders"], "Riders")
    svg = table_charts(table, 1, "", [chart])["x"]
    assert "style=" not in svg
    white, black = (
        f'class="{BULLET_CLASSES[BULLETS[r].letter_style(10.5)]}"' for r in "LN"
    )
    assert (svg.count(white), svg.count(black)) == (2, 1)


def test_a_routes_trains_an_hour_are_whole_unless_they_arent() -> None:
    assert [hourly(n) for n in (20.0, 9.3, 14.96, 0.02)] == ["20", "9.3", "15", "<0.1"]


def test_a_chart_of_shares_is_ranked_by_the_first() -> None:
    table = ["| Route | % | AW3 |", "| --- | --- | --- |"]
    table += ["| L | 74% | 60% |", "| E | 103% | 50% |"]
    chart = Chart("x", "X", ["%", "AW3"], ["%", "AW3"], "% Full", colors=(2, 1))
    svg = table_charts(table, 1, "", [chart])["x"]
    assert svg.index(">103%</text>") < svg.index(">74%</text>")
    # The axis is in %, and the colors are the ones it's given.
    assert ">100%</text>" in svg
    assert 'class="s2"' in svg
    assert 'class="s0"' not in svg


def test_a_charts_labels_and_axis_have_headings() -> None:
    table = ["| Line | Route | Riders |", "| --- | --- | --- |"]
    table += ["| Canarsie | L | 1,500 |"]
    chart = Chart("x", "X", ["Riders"], ["Riders"], "Riders per Weekday")
    svg = table_charts(table, 2, "", [chart])["x"]
    assert ">Line</text>" in svg
    assert ">Route</text>" in svg
    # The heading and the axis numbers appear both above and below the bars.
    assert svg.count(">Riders per Weekday</text>") == 2
    assert svg.count(">1,000</text>") == 2
    # A `label` function's headings are used instead of the table's column names.
    named = replace(chart, label=lambda row: {"Where": row["Line"]})
    svg = table_charts(table, 2, "", [named])["x"]
    assert ">Where</text>" in svg
    assert ">Line</text>" not in svg


def test_a_charts_stations_are_stacked() -> None:
    both = "Queensboro Plaza / Queens Plaza"
    assert stacked(both) == "Queensboro \nPlaza\nQueens Plaza"
    # A long name is split in two, and a short one isn't.
    long = "Sutphin Blvd-Archer Av-JFK"
    assert stacked(long) == "Sutphin Blvd-\nArcher Av-JFK"
    # It splits at a hyphen or slash rather than a space,
    # even if the two lines come out less even.
    assert stacked("Lexington Av/53 St") == "Lexington Av/\n53 St"
    assert stacked("138 St-Grand Concourse") == "138 St-\nGrand Concourse"
    assert stacked("Court Sq-23 St") == "Court Sq-23 St"
    assert [one_line(stacked(x)) for x in (both, long)] == [both, long]


def test_a_charts_hours_say_am_or_pm_once() -> None:
    assert short_hour("8:15 AM to 9:15 AM") == "8:15 to 9:15 AM"
    past_noon = "11:30 AM to 12:30 PM"
    assert short_hour(past_noon) == "11:30 AM to \n12:30 PM"
    assert one_line(short_hour(past_noon)) == past_noon


def test_a_charts_routes_are_beside_their_own_stations() -> None:
    dekalb, atlantic, canal = "DeKalb Av", "Atlantic Av", "Canal St"
    assert matched(
        [
            (atlantic, "10 [N]", canal),
            (dekalb, "9 [Q]", canal),
            (atlantic, "1 [W]", canal),
        ]
    ) == ("Atlantic Av\n\nDeKalb Av", "10 [N]\n1 [W]\n9 [Q]", canal)
    # With one route, its trains are listed once, centered,
    # even if a station's name takes two lines.
    assert matched([("1 Av", "9 [L]", "Jackson Hts-Roosevelt Av")]) == (
        "1 Av",
        "9 [L]",
        "Jackson Hts-\nRoosevelt Av",
    )
    # A name on two lines leaves room for both lines in the other columns.
    assert matched(
        [("Jackson Hts-Roosevelt Av", "8 [F]", "21 St"), ("36 St", "7 [M]", "21 St")]
    ) == ("Jackson Hts-\nRoosevelt Av\n36 St", "8 [F]\n\n7 [M]", "21 St")


def test_a_tracks_routes_have_the_stations_they_stop_at(
    tracks: Tracks, config: Config
) -> None:
    # Over the Manhattan Bridge: the N runs to Atlantic Av, and the Q to DeKalb Av.
    rows: list[TrainRow] = [
        ("N", "S", "Q01", "R31", 8 * 60, 100.0, 5.0),
        ("Q", "S", "Q01", "R30", 8 * 60, 50.0, 4.0),
    ]
    got = loads(rows, tracks, config, 1)[Measure.RIDERS]
    [bridge] = [
        x for x in got.tracks if isinstance(x.of, Track) and "Bridge" in x.of.line
    ]
    assert dict(zip([r for r, _ in bridge.peak.routes], bridge.hops, strict=True)) == {
        "N": ("Q01", "R31"),
        "Q": ("Q01", "R30"),
    }


def test_a_charts_lines_have_express_or_local_below() -> None:
    assert short_line("8 Av express") == "8 Av \nexpress"
    assert one_line(short_line("8 Av express")) == "8 Av express"
    assert short_line("Flushing: 61 St-Woodside to 34 St-Hudson Yards") == "Flushing"


def test_a_charts_columns_share_their_space() -> None:
    long, short = "White Plains Rd", "8 Av"
    rows = [[long, short], [short, long]]
    ((left, _), (right, _)), end = label_columns(["", ""], rows, "lr")
    # Each row has one long name and one short name,
    # so the columns don't need room for two long names.
    assert left == PAD
    assert right - left == label_width(long) + COLUMN_GAP + label_width(short)
    assert end == right + COLUMN_GAP


def test_the_highest_load_is_on_its_own_day(tracks: Tracks, config: Config) -> None:
    # A weekday has more riders from Bedford Av to 1 Av,
    # and a Saturday has more from 1 Av on to 3 Av.
    def on(first: float, second: float) -> PeakLoads:
        rows: list[TrainRow] = [
            ("L", "N", "L06", "L05", 8 * 60, second, 2.0),
            ("L", "N", "L08", "L06", 8 * 60, first, 2.0),
        ]
        return loads(rows, tracks, config, 1)[Measure.RIDERS]

    got = highest_loads({WEEKDAY: on(300, 100), SATURDAY: on(50, 200)}, Measure.RIDERS)
    assert {(x.a, x.b): (x.peak.day, x.peak.riders) for x in got.interstations} == {
        (("L08",), ("L06",)): (WEEKDAY, 300),
        (("L06",), ("L05",)): (SATURDAY, 200),
    }
    # A route and a track have one highest load in each direction.
    assert [(x.a, x.peak.day) for x in got.routes] == [(("L08",), WEEKDAY)]
    assert [(x.a, x.peak.day) for x in got.tracks] == [(("L08",), WEEKDAY)]
    into = next(x for x in got.areas if x.name == "Manhattan" and x.entering)
    assert (into.total.day, into.total.riders) == (WEEKDAY, 300)


def test_a_charts_hour_has_its_day_only_on_a_weekend() -> None:
    hour = {"Peak Hour": "8:00 AM to 9:00 AM"}
    assert day_hour(hour) == day_hour(hour | {"Day": "Weekday"}) == "8:00 to 9:00 AM"
    assert one_line(day_hour(hour | {"Day": "Sunday"})) == "8:00 to 9:00 AM Sunday"


def test_every_kind_of_day_links_to_the_others() -> None:
    assert [d.slug for d in DAY_TYPES] == [
        *("weekday", "monday", "tuesday", "wednesday", "thursday", "friday"),
        *("weekend", "saturday", "sunday"),
    ]
    assert day_links(None, "x.md").startswith(
        "**Highest** | [Weekday](weekday/x.md) | [Monday](monday/x.md)"
    )
    saturday = day_links(SATURDAY, "x.md")
    assert "[Highest](../x.md)" in saturday
    assert "**Saturday** | [Sunday](../sunday/x.md)" in saturday


def test_each_period_links_to_the_others() -> None:
    assert period_links(None, None, "x.md") == (
        "**Aug-Dec 2025** | [Sep 2025](2025-09/x.md) | [Oct 2026](2026-10/x.md)"
    )
    # A kind of day's report links to the same kind of day, if there is one.
    assert period_links("2026-10", SATURDAY, "x.md") == (
        "[Aug-Dec 2025](../../saturday/x.md) | [Sep 2025](../../2025-09/x.md) "
        "| **Oct 2026**"
    )
    # A month that isn't committed has no others to link to.
    assert period_links("2026-01", None, "x.md") is None


def test_a_section_without_charts_has_its_note_first() -> None:
    table = ["| Track |", "| --- |", "| 4 Av |"]
    note = interstation_charts_link("x.md")
    assert "(../x.md#by-interstation)" in note
    body = section_body({Measure.RIDERS: table}, {}, note, opened=False)
    assert body == "\n".join([note, "", *table])
    assert section_body({Measure.RIDERS: table}, {}, opened=False) == "\n".join(table)


def test_a_list_in_words() -> None:
    assert [listed("abc"[:n]) for n in (1, 2, 3)] == ["a", "a and b", "a, b, and c"]


def test_a_report_says_which_days_its_of() -> None:
    manifest = [
        {"date": "2026-10-16", "day_of_week": "Friday", "days": "5"},
        {"date": "2026-10-17", "day_of_week": "Saturday", "days": "4"},
    ]
    assert [d.of(manifest).dates for d in (WEEKDAY, SATURDAY)] == [(0,), (1,)]
    subtitle, riders = described([SATURDAY], manifest, "", "each load")
    assert subtitle == "Average Saturday, 2026-10-17"
    assert "an average Saturday, based on 4 Saturdays, all counted as" in riders
    subtitle, riders = described([WEEKDAY, SATURDAY], manifest, "", "each load")
    highest = "the highest of an average weekday's and Saturday's"
    assert subtitle == f"T{highest[1:]}, 2026-10-16 to 2026-10-17"
    assert riders.startswith("Riders are averaged over 5 weekdays and 4 ")
    assert riders.endswith(
        "For each load, the highest of its weekday and Saturday averages is shown."
    )


def test_the_fullest_hour_can_be_one_with_fewer_riders(
    tracks: Tracks, config: Config
) -> None:
    l_train = 8 * 145
    rows: list[TrainRow] = [
        # 8 AM has the most riders, but noon has fuller trains.
        ("L", "N", "L08", "L06", 8 * 60, 9 * l_train, 18.0),
        ("L", "N", "L08", "L06", 12 * 60, 4 * l_train, 5.0),
        # 5 AM has a single train that's fuller still, so that hour is only added.
        ("L", "N", "L08", "L06", 5 * 60, 0.9 * l_train, 1.0),
        # Midnight's train is even fuller,
        # but it runs only on some days, so it doesn't count.
        ("L", "N", "L08", "L06", 24 * 60, 0.2 * l_train, 0.2),
        # Such a train counts only if there's nothing else, as for the H.
        ("H", "S", "H04", "H12", 10 * 60, 20.0, 0.2),
    ]
    got = loads(rows, tracks, config, 1)
    starts = {
        measure: {x.of: x.peak.start for x in found.routes}
        for measure, found in got.items()
    }
    assert starts[Measure.RIDERS] == {"L": 8 * 60, "H": 10 * 60}
    assert starts[Measure.SHARE] == {"L": 12 * 60, "H": 10 * 60}

    both = with_few(got[Measure.SHARE], got[Measure.FEW])
    # Shown: the H's hour, and the L's 5 AM and noon hours.
    for shown in (both.routes, both.tracks, both.interstations):
        assert sorted(round(x.peak.trains, 1) for x in shown) == [0.2, 1.0, 5.0]


def test_the_highlights_are_the_busiest_and_fullest_tracks(
    tracks: Tracks, config: Config
) -> None:
    # The L into Manhattan at 8 AM has more riders,
    # and the 7 at noon has fewer but fuller trains.
    rows: list[TrainRow] = [
        ("L", "N", "L08", "L06", 8 * 60, 9000.0, 18.0),
        ("7", "S", "701", "702", 12 * 60, 4000.0, 3.0),
    ]
    names = Names({}, {}, {}, stop={"L08": "Bedford Av", "L06": "1 Av"})
    got = highlights(loads(rows, tracks, config, 1), Layout(names))
    most, full = got
    assert most.startswith(
        "- **Most riders in an hour:** [L] from Bedford Av to 1 Av (Canarsie)"
    )
    assert most.endswith("with 9,000 riders from 8:00 to 9:00 AM.")
    assert full.startswith("- **Fullest trains:** [7] from 701 to 702 (Flushing")
    assert full.endswith("with 3 trains.")

from mta_od_data.analyze.wait_times import WAIT_BIN, WAIT_SECS, Bin, stats


def test_percentiles_spread_riders_evenly_over_each_bin() -> None:
    # 1 rider in each bin from 0 to 10 minutes,
    # so waits are spread evenly from 0 to 600 s.
    bins = [Bin(s, 1.0, s + WAIT_BIN / 2) for s in range(0, 600, WAIT_BIN)]
    s = stats(bins)
    assert s.riders == 60.0
    assert s.mean == 300.0
    assert s.percentiles == [300.0, 450.0, 540.0, 570.0]


def test_hours_merge_by_bin() -> None:
    # Two hours' riders in the same bins count together.
    s = stats([Bin(0, 1.0, 4.0), Bin(10, 1.0, 12.0), Bin(0, 2.0, 7.0)])
    assert s.riders == 4.0
    assert s.mean == (4.0 + 12.0 + 14.0) / 4
    assert s.percentiles[0] == 10 * 2 / 3


def test_percentiles_past_the_last_bin_are_open_ended() -> None:
    s = stats([Bin(0, 1.0, 5.0), Bin(WAIT_SECS, 1.0, WAIT_SECS + 600.0)])
    assert s.mean == (5.0 + WAIT_SECS + 600.0) / 2
    assert s.percentiles == [10.0, None, None, None]

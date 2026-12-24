from pathlib import Path

from routed_paths import write_paths, write_texts

from mta_od_data.analyze.free_transfers_compute import compare

STATIONS = "gtfs_stop_id,complex_id\nA,1\nB,2\nC,3\nD,4\nE,4\n"


def run(
    out: Path, rows: list[tuple[int, int, int, int, float, int]], texts: list[str]
) -> Path:
    """Write a routing run of one date, which stands for 2 days,
    and return its manifest."""
    out.mkdir()
    write_paths(out / "paths-2025-09-16.parquet", rows)
    write_texts(out / "path-texts-2025-09-16.parquet", texts)
    manifest = out / "manifest.csv"
    manifest.write_text(
        "date,days,paths,path_texts\n"
        "2025-09-16,2,paths-2025-09-16.parquet,path-texts-2025-09-16.parquet\n"
    )
    return manifest


def test_time_saved_by_each_transfer(tmp_path: Path) -> None:
    stations = tmp_path / "stations.csv"
    stations.write_text(STATIONS)
    # From complex 1 to 4, 10 riders take 600 s and 30 take 1,000 s,
    # 900 s on average.
    # The last path stays within complex 4, so it isn't a journey.
    today = run(
        tmp_path / "today",
        [(8, 1, 4, 0, 10.0, 600), (8, 1, 4, 1, 30.0, 1000), (8, 4, 4, 2, 5.0, 60)],
        ["1 A>D", "1 A>B | 2 B>D", "1 D>E"],
    )
    free = run(
        tmp_path / "free",
        [
            (8, 1, 4, 0, 10.0, 600),
            # A walk from B to C, then a walk within a complex, which isn't added.
            (8, 1, 4, 1, 30.0, 500),
            # This OD row isn't in today's run, so there's nothing to compare it to.
            (9, 1, 4, 0, 7.0, 600),
        ],
        ["1 A>D", "1 A>B | walk B>C | 3 C>E | walk E>D | 4 D>E"],
    )
    (free.parent / "street-transfers-2025-09-16.csv").write_text(
        "from_stop_id,to_stop_id,walk\nB,C,120\nB,C,90\nC,B,100\n"
    )
    got = compare(today, free, stations)
    assert got.days == 2
    (pair,) = got.pairs.values()
    assert pair.complexes == ("2", "3")
    assert (pair.riders, pair.saved, pair.walk) == ([30.0, 0.0], 30 * 400.0, 90)
    totals = got.totals
    assert (totals.riders, totals.with_transfers) == (40.0, 30.0)
    assert (totals.saved_with, totals.saved_without) == (30 * 400.0, 10 * 300.0)
    # By complex: a transfer counts once at each complex
    # where its riders get off or on for it.
    changing = {c: (t.today, t.free) for c, t in got.transferring.items()}
    assert changing == {"2": (30.0, 30.0), "3": (0.0, 30.0), "4": (0.0, 30.0)}

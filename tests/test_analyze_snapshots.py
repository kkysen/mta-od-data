"""Each committed `.md` report from `analyze`, `ridership`, and `peak-loads`
must match a fresh run of the same command.

Each command runs through the CLI's own `app`, in this process.
The arguments are passed in rather than taken from `sys.argv`.
`InvocationGroup` records what it was given either way,
so the `Produced by` line comes out as it would from a shell.
Running in this process means each run costs one parse,
not the start of an interpreter.

Each command builds any input that's missing or out of date:
the OD Parquet (`downloads.od_parquet`),
and for the reports that need them,
the routing and OD factors, through the cache (`builds.routed`, `builds.od_factors`).
So a commit that changes anything the routing depends on reruns the routing here.

For the reports that need routing, every commit checks only one month,
`MONTH` for most of them.
Each of those reports has a copy for that month,
in a folder named for the month next to the full report.
One month is a fifth of the routing,
and it still shows how a commit changes the reports' numbers.
The full reports, which cover all of `builds.report_dates`, are marked `full`.
They're checked only in CI, or by hand with `pytest -m full`.
A change that makes a month's report out of date
almost always makes the full report out of date too.
So the command a failure says to run, with `--regenerate`,
rewrites every out-of-date report, full or not.
"""

import shlex
from dataclasses import dataclass
from pathlib import Path

import pytest

from mta_od_data import ROOT
from mta_od_data.cli import app
from mta_od_data.ridership.day_types import DAY_TYPES

# Every case reruns a report through the CLI.
# On a cache miss that can mean routing, which takes minutes to hours,
# so commits in agent worktrees skip these tests (`SKIP=pytest-e2e`).
pytestmark = pytest.mark.e2e

# This regenerates every out-of-date report, not only the one that failed:
# if a month's report is out of date, its full report, which no commit hook checks,
# is most likely out of date too.
REGENERATE = (
    "To update every out-of-date report, including the full-year ones, run:\n"
    "  uv run pytest tests/test_analyze_snapshots.py --regenerate\n"
    "Then commit the result."
)

# The month that every commit checks for the reports that need routing.
MONTH = "2025-09"
ANALYZE_DIR = ROOT / "src" / "mta_od_data" / "analyze"
RIDERSHIP_DIR = ROOT / "src" / "mta_od_data" / "ridership"


@dataclass(frozen=True, slots=True)
class Snapshot:
    # Also the pytest ID for this case (see `ids=` below).
    name: str
    # Keep in sync with the snapshot file's own "Produced by" line.
    cmd: list[str]
    path: Path
    # Checked in CI rather than on each commit (see the docstring).
    full: bool = False
    # Whether the command also writes a report for each kind of day,
    # each in its own folder next to this report.
    each_day: bool = False


def routed_snapshots(
    name: str, cmd: list[str], path: Path, month: str = MONTH
) -> list[Snapshot]:
    """The two snapshots of a report that needs routing:
    the full one, and one for `month` alone, in a folder named for that month."""
    return [
        Snapshot(name, cmd, path, full=True),
        Snapshot(
            f"{name}-{month}",
            [*cmd, "--month", month],
            path.parent / month / path.name,
        ),
    ]


SNAPSHOTS = [
    Snapshot(
        name="one-seat-rides-dekalb",
        cmd=[
            "mta-od-data",
            "analyze",
            "one-seat-rides",
            "--routes",
            "B,D,N,Q,R",
            "--primary-routes",
            "B,D,N,Q",
            "--trunk-b",
            "N,Q,R",
            "--all-corridor-scenarios",
            "--csv-out",
            "data/dekalb_weekday_pairs.csv",
        ],
        path=ANALYZE_DIR / "dekalb_one_seat_rides.md",
    ),
    Snapshot(
        name="one-seat-rides-nostrand",
        cmd=[
            "mta-od-data",
            "analyze",
            "one-seat-rides",
            "--boundary-complex-id",
            "626",
            "--origin-side",
            "south",
            "--dest-side",
            "north",
            "--routes",
            "2,3,4,5",
            "--primary-routes",
            "2,3,4,5",
            "--trunk-a",
            "2,3",
            "--trunk-a-label",
            "7 Av/West Side",
            "--trunk-b",
            "4,5",
            "--trunk-b-label",
            "Lexington Av/East Side",
            "--origin-corridor-a-routes",
            "2,5",
            "--origin-corridor-a-label",
            "Nostrand Av Line",
            "--origin-corridor-b-routes",
            "3,4",
            "--origin-corridor-b-label",
            "Eastern Pkwy/New Lots Line",
            "--all-corridor-scenarios",
            "--csv-out",
            "data/nostrand_weekday_pairs.csv",
        ],
        path=ANALYZE_DIR / "nostrand_one_seat_rides.md",
    ),
    Snapshot(
        name="regional-flow",
        cmd=["mta-od-data", "analyze", "regional-flow"],
        path=ANALYZE_DIR / "regional_flow.md",
    ),
    Snapshot(
        name="deinterlining-dekalb",
        cmd=["mta-od-data", "analyze", "deinterlining", "--category", "DeKalb"],
        path=ANALYZE_DIR / "dekalb_deinterlining.md",
    ),
    Snapshot(
        name="deinterlining-dekalb-2026",
        cmd=[
            "mta-od-data",
            "analyze",
            "deinterlining",
            "--category",
            "DeKalb",
            "--year",
            "2026",
        ],
        path=ANALYZE_DIR / "2026" / "dekalb_deinterlining.md",
    ),
    Snapshot(
        name="deinterlining-nostrand",
        cmd=["mta-od-data", "analyze", "deinterlining", "--category", "Nostrand"],
        path=ANALYZE_DIR / "nostrand_deinterlining.md",
    ),
    Snapshot(
        name="deinterlining-fm-swap",
        cmd=["mta-od-data", "analyze", "deinterlining", "--category", "F/M Swap"],
        path=ANALYZE_DIR / "fm_swap_deinterlining.md",
    ),
    *routed_snapshots(
        "free-transfers",
        ["mta-od-data", "analyze", "free-transfers"],
        ANALYZE_DIR / "free_transfers.md",
    ),
    *routed_snapshots(
        "wait-times",
        ["mta-od-data", "analyze", "wait-times"],
        ANALYZE_DIR / "wait_times.md",
    ),
    *routed_snapshots(
        "junctions",
        ["mta-od-data", "analyze", "junctions"],
        ANALYZE_DIR / "junctions.md",
        month="2026-10",
    ),
    Snapshot(
        name="peak-loads",
        cmd=["mta-od-data", "peak-loads", "--each-day"],
        path=RIDERSHIP_DIR / "peak_loads.md",
        full=True,
        each_day=True,
    ),
    Snapshot(
        name="peak-loads-2025-09",
        cmd=["mta-od-data", "peak-loads", "--month", "2025-09"],
        path=RIDERSHIP_DIR / "2025-09" / "peak_loads.md",
    ),
    # The F and M swapped their tunnels to Queens on weekdays in December 2025,
    # after most of the other reports' dates.
    Snapshot(
        name="peak-loads-2026-10",
        cmd=["mta-od-data", "peak-loads", "--month", "2026-10", "--each-day"],
        path=RIDERSHIP_DIR / "2026-10" / "peak_loads.md",
        each_day=True,
    ),
    Snapshot(
        name="ridership-by-trip-2026-10",
        cmd=[
            *("mta-od-data", "ridership", "--by", "trip"),
            *("--month", "2026-10", "--each-day"),
        ],
        path=RIDERSHIP_DIR / "2026-10" / "by_trip.md",
        each_day=True,
    ),
    *routed_snapshots(
        "intensity", ["mta-od-data", "intensity"], RIDERSHIP_DIR / "intensity.md"
    ),
    *routed_snapshots(
        "operating-cost",
        ["mta-od-data", "operating-cost"],
        RIDERSHIP_DIR / "operating_cost.md",
    ),
    *routed_snapshots("ntd", ["mta-od-data", "ntd"], RIDERSHIP_DIR / "ntd.md"),
    *(
        Snapshot(
            name=f"{command}-2026-10",
            cmd=["mta-od-data", command, "--month", "2026-10"],
            path=RIDERSHIP_DIR / "2026-10" / f"{command.replace('-', '_')}.md",
        )
        for command in ["intensity", "operating-cost", "ntd"]
    ),
    *(
        snapshot
        for by in [
            ["complex"],
            ["station"],
            ["station-direction"],
            ["platform"],
            ["route"],
            ["line"],
            ["line", "route"],
            ["trip"],
        ]
        for snapshot in routed_snapshots(
            f"ridership-by-{'-and-'.join(by)}",
            ["mta-od-data", "ridership", *(a for b in by for a in ("--by", b))],
            RIDERSHIP_DIR / f"by_{'_and_'.join(by).replace('-', '_')}.md",
        )
    ),
]


@pytest.mark.parametrize(
    "snapshot",
    [pytest.param(s, marks=[pytest.mark.full] if s.full else []) for s in SNAPSHOTS],
    ids=lambda s: s.name,
)
def test_snapshot_matches_fresh_run(
    snapshot: Snapshot,
    regenerate: bool,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    tmp_out = tmp_path / snapshot.path.name
    prog, *args = snapshot.cmd
    # Send `--csv-out` to the scratch directory too, not into `data/`.
    # Rewriting files there would change `ridership`'s cache key,
    # which `stat`s every file under `data/`, so every run would miss the cache.
    csv_dir: Path | None = None
    for i, arg in enumerate(args[:-1]):
        if arg == "--csv-out":
            csv_out = Path(args[i + 1])
            csv_dir = csv_out.parent
            args[i + 1] = str(tmp_path / csv_out.name)
    # `cmd` names its paths relative to the repo root, and the committed
    # `Produced by` line quotes them exactly as written, so they have to
    # be resolved from there rather than from wherever pytest was run.
    monkeypatch.chdir(ROOT)
    # Pass `args` and `prog_name`, so the command sees this list
    # and not pytest's own argv.
    # Leave `standalone_mode` on, so a command that fails
    # exits as it would in a shell.
    with pytest.raises(SystemExit) as exit:
        app(args=[*args, "--markdown-out", str(tmp_out)], prog_name=prog)
    # `None` comes from `sys.exit()` with no argument, which means success.
    assert exit.value.code in (0, None), (
        f"{shlex.join(snapshot.cmd)} exited with code {exit.value.code}. "
        f"Its output is captured above."
    )

    # The report quotes the command line that produced it,
    # so put the real path back in place of the scratch one.
    # Otherwise that line alone would differ.
    rel_path = snapshot.path.relative_to(ROOT)
    fresh = tmp_out.read_text().replace(str(tmp_out), str(rel_path))
    if csv_dir is not None:
        fresh = fresh.replace(f"{tmp_path}/", f"{csv_dir}/")
    # A missing file counts as out of date, and fails with the same message.
    committed = written(snapshot, snapshot.path.parent)
    fresh_files = {
        name: text.replace(str(tmp_out), str(rel_path))
        for name, text in written(snapshot, tmp_path).items()
    } | {snapshot.path.name: fresh}
    if regenerate:
        write_changed(snapshot.path.parent, committed, fresh_files)
        return
    stale = f"{rel_path} or one of its charts is out of date. {REGENERATE}"
    # Compare the report first, since its diff is the most informative.
    assert fresh == committed.get(snapshot.path.name), stale
    assert fresh_files == committed, stale


def written(snapshot: Snapshot, out: Path) -> dict[str, str]:
    """The report and its charts (`<report name>-<chart>.svg`) in `out`.
    With `each_day`, also those of each kind of day, from their folders in `out`."""
    folders = [out, *(out / d.slug for d in DAY_TYPES if snapshot.each_day)]
    name = snapshot.path
    return {
        str(file.relative_to(out)): file.read_text()
        for folder in folders
        for file in [folder / name.name, *folder.glob(f"{name.stem}-*.svg")]
        if file.exists()
    }


def write_changed(out: Path, old: dict[str, str], new: dict[str, str]) -> None:
    """Change the files in `out` from `old` to `new`,
    without touching the ones that are the same."""
    for name in old.keys() - new.keys():
        (out / name).unlink()
    for name, text in new.items():
        if old.get(name) != text:
            (out / name).parent.mkdir(parents=True, exist_ok=True)
            (out / name).write_text(text)


def test_write_changed(tmp_path: Path) -> None:
    old = {"same.md": "same", "stale.md": "old", "gone.svg": "gone"}
    for name, text in old.items():
        (tmp_path / name).write_text(text)
    before = (tmp_path / "same.md").stat().st_mtime_ns
    new = {"same.md": "same", "stale.md": "new", "added.svg": "added"}
    write_changed(tmp_path, old, new)
    assert {p.name: p.read_text() for p in tmp_path.iterdir()} == new
    assert (tmp_path / "same.md").stat().st_mtime_ns == before

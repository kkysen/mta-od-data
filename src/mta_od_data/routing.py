"""Routing each (month, weekday) in a range of dates, as `raptor assign-range` does,
writing the paths and a manifest of the dates run.

This module is separate from `raptor.py`, the command line around it,
so that a cached run (`builds.routed`) is keyed on the code that routes,
not on every module the commands import for their defaults.

A run is a directory with each date's files and a manifest naming them.
`split_run` splits a run into runs of one date each, which `builds.routed` keeps.
`join_runs` joins those into a run of any dates.
Neither copies a file: each file is a hard link to the one `raptor` wrote.
"""

from collections.abc import Mapping, Sequence
from csv import DictReader, DictWriter
from datetime import date
from os import link
from pathlib import Path

from mta_od_data._raptor import (
    Version,
    assign_dates,
    load_versions,
    pick_weekdays,
)

# A date routed, the feed version it's routed on, and how many days it stands for.
type Pick = tuple[date, Version, int]

MANIFEST_FIELDS = [
    "date",
    "year",
    "month",
    "day_of_week",
    "days",
    "feed",
    "paths",
    "path_texts",
    "trips",
    "riders_in",
    "riders_assigned",
    "unassigned_no_stops",
    "unassigned_unreachable",
    "unassigned_no_departure",
]


def pick_dates(
    gtfs_dir: Path, start: date, end: date, weekends: bool = False
) -> list[Pick]:
    """A representative date for each (month, weekday) from `start` to `end`,
    Monday to Friday, or Monday to Sunday with `weekends`,
    each with the latest feed version in `gtfs_dir` that covers it."""
    return pick_weekdays(load_versions(gtfs_dir), start, end, weekends)


def route_range(
    picks: list[Pick],
    od: Path,
    stations: Path,
    platforms: Path,
    config: Path,
    zstd_level: int,
    walks: tuple[Path, Path] | None,
    out_dir: Path,
    hourly: bool = True,
) -> Path:
    """Route each of `picks` (`pick_dates`) into `out_dir`,
    and write a manifest of the dates run and how many days each stands for.
    Without `hourly`, the paths by hour aren't written,
    only each path's riders over the whole day,
    and the manifest names no paths files.
    Returns the manifest's path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    outs = [out_dir / f"paths-{day}.parquet" for day, _, _ in picks]
    summaries = assign_dates(
        [
            (version, day, out)
            for (day, version, _), out in zip(picks, outs, strict=True)
        ],
        od,
        stations,
        platforms,
        config,
        zstd_level,
        walks,
        hourly,
    )
    manifest_path = out_dir / "manifest.csv"
    with manifest_path.open("w", newline="") as f:
        manifest = DictWriter(f, MANIFEST_FIELDS)
        manifest.writeheader()
        for (day, version, days), out, s in zip(picks, outs, summaries, strict=True):
            print(f"== {day} ({day:%A})")
            print(s.report, end="")
            manifest.writerow(
                {
                    "date": day,
                    "year": day.year,
                    "month": day.month,
                    "day_of_week": f"{day:%A}",
                    "days": days,
                    "feed": version.path,
                    "paths": out if hourly else "",
                    "path_texts": s.path_texts,
                    # `assign_dates` writes it next to the paths file (`trips_out`).
                    "trips": out.with_name(f"trips-{day}.parquet"),
                    "riders_in": s.riders_in,
                    "riders_assigned": s.riders_assigned,
                    "unassigned_no_stops": s.unassigned_no_stops,
                    "unassigned_unreachable": s.unassigned_unreachable,
                    "unassigned_no_departure": s.unassigned_no_departure,
                }
            )
    print(f"wrote {manifest_path}")
    return manifest_path


def read_rows(run: Path) -> list[dict[str, str]]:
    with (run / "manifest.csv").open(newline="") as f:
        return list(DictReader(f))


def write_rows(run: Path, rows: Sequence[Mapping[str, str]]) -> None:
    with (run / "manifest.csv").open("w", newline="") as f:
        manifest = DictWriter(f, MANIFEST_FIELDS)
        manifest.writeheader()
        manifest.writerows(rows)


def split_run(run: Path, day: date, out_dir: Path) -> None:
    """Make `day`'s part of `run` into a run of its own in `out_dir`.
    Several dates may share one path texts file, which is named for one of them.
    The new manifest still names the files where `run` had them.
    That works because only the file names are read (`path_riders.read_manifest`)."""
    [row] = [r for r in read_rows(run) if r["date"] == str(day)]
    out_dir.mkdir(parents=True)
    texts = run / Path(row["path_texts"]).name
    for file in {texts, *run.glob(f"*-{day}.*")}:
        # Skip a texts file that's named for this date but isn't the one it uses:
        # it belongs to other dates.
        if file == texts or not file.name.startswith("path-texts-"):
            link(file, out_dir / file.name)
    write_rows(out_dir, [row])


def join_runs(runs: Sequence[tuple[Path, int]], out_dir: Path, named: Path) -> None:
    """Join `runs` into one run in `out_dir`.
    Each of `runs` is a run of one date, with the number of days it stands for.
    The new manifest names its files as being in `named`,
    which is where `out_dir` will be moved.
    Texts files that dates share stay shared, so that each is read only once.
    Each is named for the first date that uses it,
    because `runs` routed at different times
    can have different texts files with the same name."""
    out_dir.mkdir(parents=True)
    texts: dict[int, str] = {}
    rows: list[dict[str, str]] = []
    for run, days in runs:
        [row] = read_rows(run)
        own = run / Path(row["path_texts"]).name
        for file in run.iterdir():
            if file.name != "manifest.csv" and file != own:
                link(file, out_dir / file.name)
        inode = own.stat().st_ino
        if inode not in texts:
            texts[inode] = f"path-texts-{row['date']}.parquet"
            link(own, out_dir / texts[inode])
        rows.append(
            row
            | {
                "days": str(days),
                "paths": (str(named / Path(row["paths"]).name) if row["paths"] else ""),
                "path_texts": str(named / texts[inode]),
                "trips": str(named / Path(row["trips"]).name),
            }
        )
    write_rows(out_dir, rows)

"""`od_parquet` keeps a Parquet that already exists, and downloads a missing one.
`archived_feeds` only keeps a feed that matches its pinned sha256."""

from pathlib import Path

import pytest

from mta_od_data import retry
from mta_od_data.downloads import archived_feeds, od_parquet


def test_kept_when_there(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "mta_od_2026.parquet"
    path.write_bytes(b"rows")

    def no_download(*args: object, **kwargs: object) -> None:
        raise AssertionError("downloaded again")

    monkeypatch.setattr(retry.subprocess, "run", no_download)
    assert od_parquet(path) == path


def test_downloaded_whole(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "mta_od_2026.parquet"
    calls: list[list[str]] = []

    def download(args: list[str], check: bool) -> None:
        calls.append(args)
        Path(args[args.index("--output") + 1]).write_bytes(b"rows")

    monkeypatch.setattr(retry.subprocess, "run", download)
    assert od_parquet(path) == path
    assert path.read_bytes() == b"rows"
    assert not path.with_name(f"{path.name}.part").exists()
    assert calls[0][:4] == ["gh", "release", "download", "od-data"]
    assert calls[0][calls[0].index("--pattern") + 1] == "mta_od_2026.parquet"


def test_bad_archived_feed_not_kept(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[list[str]] = []

    def download(args: list[str], check: bool) -> None:
        calls.append(args)
        Path(args[args.index("--output") + 1]).write_bytes(b"not the feed")

    monkeypatch.setattr(retry.subprocess, "run", download)
    with pytest.raises(SystemExit, match="not the pinned"):
        archived_feeds(tmp_path)
    assert calls[0][:4] == ["gh", "release", "download", "mta-gtfs-archive"]
    assert calls[0][calls[0].index("--pattern") + 1] == "early-0.zip"
    assert not (tmp_path / "early-0.zip").exists()

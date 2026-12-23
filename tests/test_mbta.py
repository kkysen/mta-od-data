"""`fetch_feed` downloads the pinned MBTA GTFS from the `mbta-gtfs` release,
checks its hash, and leaves a copy that's there alone."""

import hashlib
from pathlib import Path

import pytest

from mta_od_data import mbta, retry


def pin(monkeypatch: pytest.MonkeyPatch, content: bytes) -> None:
    monkeypatch.setattr(mbta, "SHA256", hashlib.sha256(content).hexdigest())


def test_asset_is_named_by_date_and_hash() -> None:
    assert f"20261020-{mbta.SHA256[:8]}.zip" == mbta.ASSET


def test_downloaded_from_the_release(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    feed = tmp_path / "mbta-gtfs" / "feed.zip"
    calls: list[list[str]] = []

    def download(args: list[str], check: bool) -> None:
        calls.append(args)
        Path(args[args.index("--output") + 1]).write_bytes(b"feed")

    pin(monkeypatch, b"feed")
    monkeypatch.setattr(retry.subprocess, "run", download)
    assert mbta.fetch_feed(feed) == feed
    assert feed.read_bytes() == b"feed"
    assert calls[0][:4] == ["gh", "release", "download", "mbta-gtfs"]
    assert calls[0][calls[0].index("--pattern") + 1] == mbta.ASSET


def test_kept_when_there(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    feed = tmp_path / "feed.zip"
    feed.write_bytes(b"feed")

    def no_download(*args: object, **kwargs: object) -> None:
        raise AssertionError("downloaded again")

    pin(monkeypatch, b"feed")
    monkeypatch.setattr(retry.subprocess, "run", no_download)
    monkeypatch.setattr(mbta, "retrieve", no_download)
    assert mbta.fetch_feed(feed) == feed


def test_wrong_hash_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    feed = tmp_path / "feed.zip"
    feed.write_bytes(b"other")
    pin(monkeypatch, b"feed")
    with pytest.raises(SystemExit, match="not the pinned"):
        mbta.fetch_feed(feed)


def test_fetch_from_mbta_uses_its_url(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    feed = tmp_path / "mbta-gtfs" / "feed.zip"
    urls: list[str] = []

    def fake(url: str, path: Path) -> None:
        urls.append(url)
        path.write_bytes(b"feed")

    monkeypatch.setattr(mbta, "retrieve", fake)
    assert mbta.fetch_from_mbta(feed) == feed
    assert urls == [mbta.URL]

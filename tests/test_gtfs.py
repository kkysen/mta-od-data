"""`fetch_version` and `gtfs_feeds` check each GTFS zip against its pinned sha256."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import pytest

from mta_od_data import downloads, gtfs
from mta_od_data.downloads import gtfs_feeds
from mta_od_data.gtfs import VERSIONS_FILE, fetch_version, load_versions

ID = "mdb-516-202510180014"


def feed_zip() -> bytes:
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        z.writestr(
            "calendar.txt", "service_id,start_date,end_date\nA,20250811,20251101\n"
        )
    return buf.getvalue()


def fake_download(
    monkeypatch: pytest.MonkeyPatch, content: bytes, urls: list[str]
) -> None:
    def retrieve(url: str, path: Path) -> None:
        urls.append(url)
        path.write_bytes(content)

    monkeypatch.setattr(gtfs, "retrieve", retrieve)


def test_download_matching_is_kept(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    content = feed_zip()
    urls: list[str] = []
    fake_download(monkeypatch, content, urls)
    fetch_version(ID, sha256(content).hexdigest(), tmp_path, force=False)
    assert (tmp_path / f"{ID}.zip").read_bytes() == content
    assert len(urls) == 1


def test_download_mismatching_fails_and_leaves_no_zip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_download(monkeypatch, feed_zip(), [])
    with pytest.raises(SystemExit, match="not the pinned"):
        fetch_version(ID, "0" * 64, tmp_path, force=False)
    assert not (tmp_path / f"{ID}.zip").exists()


def test_existing_matching_is_not_downloaded(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    content = feed_zip()
    (tmp_path / f"{ID}.zip").write_bytes(content)
    urls: list[str] = []
    fake_download(monkeypatch, b"other", urls)
    fetch_version(ID, sha256(content).hexdigest(), tmp_path, force=False)
    assert urls == []


def test_existing_mismatching_fails(tmp_path: Path) -> None:
    (tmp_path / f"{ID}.zip").write_bytes(feed_zip())
    with pytest.raises(SystemExit, match="not the pinned"):
        fetch_version(ID, "0" * 64, tmp_path, force=False)


def test_gtfs_feeds_checks_existing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def versions(path: Path) -> dict[str, str]:
        return {ID: "0" * 64}

    monkeypatch.setattr(downloads, "load_versions", versions)
    (tmp_path / f"{ID}.zip").write_bytes(feed_zip())
    with pytest.raises(SystemExit, match="not the pinned"):
        gtfs_feeds(tmp_path)


def test_pinned_versions_are_ids_with_sha256() -> None:
    versions = load_versions(VERSIONS_FILE)
    assert versions
    for dataset_id, digest in versions.items():
        assert dataset_id.startswith("mdb-516-")
        assert len(digest) == 64 and set(digest) <= set("0123456789abcdef")

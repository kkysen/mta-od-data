"""Downloads retry transient network errors, and only those."""

from collections.abc import Sequence
from email.message import Message
from http.client import IncompleteRead
from pathlib import Path
from subprocess import CalledProcessError
from urllib.error import HTTPError, URLError

import pytest

from mta_od_data import retry
from mta_od_data.retry import retrieve, run_download

URL = "https://example.invalid/data.csv"


def patch_urlretrieve(
    monkeypatch: pytest.MonkeyPatch, errors: Sequence[Exception]
) -> tuple[list[str], list[float]]:
    """Make `urlretrieve` raise each of `errors` in turn, then write the file.
    Returns the URLs it was called with and the seconds slept."""
    calls: list[str] = []
    sleeps: list[float] = []

    def fake(url: str, path: Path) -> None:
        calls.append(url)
        if len(calls) <= len(errors):
            raise errors[len(calls) - 1]
        path.write_bytes(b"rows")

    monkeypatch.setattr(retry, "urlretrieve", fake)
    monkeypatch.setattr(retry, "sleep", sleeps.append)
    return calls, sleeps


def test_retries_then_succeeds(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    unreachable = URLError(OSError(101, "Network is unreachable"))
    calls, sleeps = patch_urlretrieve(
        monkeypatch, [unreachable, IncompleteRead(b""), TimeoutError()]
    )
    retrieve(URL, tmp_path / "out.csv")
    assert len(calls) == 4
    assert sleeps == [2, 8, 32]
    assert (tmp_path / "out.csv").read_bytes() == b"rows"


def test_gives_up_after_four_attempts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    errors = [ConnectionResetError(f"reset {n}") for n in range(5)]
    calls, sleeps = patch_urlretrieve(monkeypatch, errors)
    with pytest.raises(ConnectionResetError, match="reset 3"):
        retrieve(URL, tmp_path / "out.csv")
    assert len(calls) == 4
    assert sleeps == [2, 8, 32]


def test_retries_a_503(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    unavailable = HTTPError(URL, 503, "Service Unavailable", Message(), None)
    calls, _ = patch_urlretrieve(monkeypatch, [unavailable])
    retrieve(URL, tmp_path / "out.csv")
    assert len(calls) == 2


def test_no_retry_on_404(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls, sleeps = patch_urlretrieve(
        monkeypatch, [HTTPError(URL, 404, "Not Found", Message(), None)]
    )
    with pytest.raises(HTTPError):
        retrieve(URL, tmp_path / "out.csv")
    assert len(calls) == 1
    assert sleeps == []


def test_no_retry_on_a_bad_url(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls, _ = patch_urlretrieve(monkeypatch, [URLError("unknown url type")])
    with pytest.raises(URLError):
        retrieve(URL, tmp_path / "out.csv")
    assert len(calls) == 1


def test_command_retried_on_nonzero_exit(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []
    sleeps: list[float] = []

    def fake(command: list[str], *, check: bool) -> None:
        calls.append(command)
        if len(calls) < 3:
            raise CalledProcessError(1, command)

    monkeypatch.setattr(retry.subprocess, "run", fake)
    monkeypatch.setattr(retry, "sleep", sleeps.append)
    run_download(["gh", "release", "download"], "downloading")
    assert len(calls) == 3
    assert sleeps == [2, 8]

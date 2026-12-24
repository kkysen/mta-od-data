"""Downloads that retry transient network failures, so a flaky connection
(`Network is unreachable`, a reset, a 503) doesn't fail a whole run."""

import subprocess
from collections.abc import Callable
from http.client import IncompleteRead, RemoteDisconnected
from pathlib import Path
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve

ATTEMPTS = 4
FIRST_BACKOFF = 2.0
BACKOFF_FACTOR = 4.0


def is_transient(error: BaseException) -> bool:
    """Whether trying the same download again could succeed."""
    if isinstance(error, HTTPError):
        return error.code == 429 or 500 <= error.code < 600
    if isinstance(error, URLError):
        return isinstance(error.reason, OSError)
    return isinstance(
        error, TimeoutError | ConnectionError | IncompleteRead | RemoteDisconnected
    )


def with_retries[T](
    attempt: Callable[[], T], transient: Callable[[Exception], bool], what: str
) -> T:
    """Calls `attempt()`, up to `ATTEMPTS` times in total,
    as long as it fails with an error that `transient` accepts.
    It waits 2 s, 8 s, then 32 s between tries,
    and raises the last error once the tries run out."""
    delay = FIRST_BACKOFF
    for number in range(1, ATTEMPTS + 1):
        try:
            return attempt()
        except Exception as error:
            if number == ATTEMPTS or not transient(error):
                raise
            print(
                f"{what} failed ({error}); "
                f"retrying in {delay:g} s (attempt {number + 1} of {ATTEMPTS})"
            )
            sleep(delay)
            delay *= BACKOFF_FACTOR
    raise AssertionError("unreachable")


def retrieve(url: str, path: Path) -> None:
    """Download `url` to `path`, overwriting anything a failed try left there."""
    with_retries(lambda: urlretrieve(url, path), is_transient, f"downloading {url}")


def run_download(command: list[str], what: str) -> None:
    """Run a download `command`, trying again on any nonzero exit,
    since `gh` doesn't say which failures are transient."""
    with_retries(
        lambda: subprocess.run(command, check=True),
        lambda error: isinstance(error, subprocess.CalledProcessError),
        what,
    )

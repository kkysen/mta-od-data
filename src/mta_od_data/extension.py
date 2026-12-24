"""Locates the `raptor` extension, `mta_od_data._raptor`,
so that caches (`artifacts`) of what it computes can be keyed on it."""

from importlib.util import find_spec
from pathlib import Path

EXTENSION = "mta_od_data._raptor"


def extension_file() -> Path:
    """The extension file this process loads.
    Only this file determines what the extension computes, not the sources beside it.
    They may have changed since it was built,
    and rebuilding after a change that doesn't affect its code, such as to a test,
    produces the same file (`.cargo/config.toml`)."""
    spec = find_spec(EXTENSION)
    assert spec is not None and spec.origin is not None, f"{EXTENSION} isn't built"
    return Path(spec.origin)


def extensions() -> dict[str, list[Path]]:
    """The extension, in the form `artifacts.modules` takes."""
    return {EXTENSION: [extension_file()]}

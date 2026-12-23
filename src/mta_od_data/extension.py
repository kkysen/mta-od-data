"""The `raptor` extension, `mta_od_data._raptor`,
for the caches (`artifacts`) of what it computes to be keyed on."""

from importlib.util import find_spec
from pathlib import Path

EXTENSION = "mta_od_data._raptor"


def extension_file() -> Path:
    """The extension this process loads.
    It alone decides what it computes, not the sources beside it:
    they may have changed since it was built, and building them again the same,
    after a change to a test, say, builds the same file (`.cargo/config.toml`)."""
    spec = find_spec(EXTENSION)
    assert spec is not None and spec.origin is not None, f"{EXTENSION} isn't built"
    return Path(spec.origin)


def extensions() -> dict[str, list[Path]]:
    """The extension, for `artifacts.modules`."""
    return {EXTENSION: [extension_file()]}

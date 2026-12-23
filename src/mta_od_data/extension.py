"""What the `raptor` extension, `mta_od_data._raptor`, is built from,
for the caches (`artifacts`) of what it computes to be keyed on."""

import tomllib
from importlib.util import find_spec
from pathlib import Path

from mta_od_data.artifacts import REPO, git_files

EXTENSION = "mta_od_data._raptor"


def crate_sources(crate: Path = REPO / "raptor") -> list[Path]:
    """What `crate` is built from: its files but its tests, docs, and builds,
    and the same of every crate it depends on by path, with the workspace's."""
    skip = [crate / d for d in ("tests", "examples", "benches")]
    found = [
        f
        for f in git_files(crate)
        if f.suffix != ".md" and not any(s in f.parents for s in skip)
    ]
    manifest = tomllib.loads((crate / "Cargo.toml").read_text())
    for dep in manifest.get("dependencies", {}).values():
        if isinstance(dep, dict) and "path" in dep:
            found += crate_sources((crate / dep["path"]).resolve())
    if crate == REPO / "raptor":
        found += [REPO / "Cargo.toml", REPO / "Cargo.lock", REPO / "pyproject.toml"]
        found += git_files(REPO / ".cargo")
    return sorted(set(found))


def extension_file() -> Path:
    """The extension this process loads, built from `crate_sources`:
    a stale build, or one built differently, computes differently
    from the same sources."""
    spec = find_spec(EXTENSION)
    assert spec is not None and spec.origin is not None, f"{EXTENSION} isn't built"
    return Path(spec.origin)


def extensions() -> dict[str, list[Path]]:
    """The extension and all it is, for `artifacts.modules`."""
    return {EXTENSION: [*crate_sources(), extension_file()]}

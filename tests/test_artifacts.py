"""A key from `artifacts` changes when what its entry is built from changes,
and only then.
An entry appears only once it's fully built."""

from os import utime
from pathlib import Path
from time import time

import pytest

from mta_od_data import artifacts
from mta_od_data.artifacts import (
    cached,
    cached_value,
    code,
    key,
    modules,
    packages,
    partial,
)


@pytest.fixture
def package(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A fake `mta_od_data`: `a` imports the module `b` from the package `sub`,
    and the extension `_ext`.
    It doesn't import `c`, or anything from `sub` itself."""
    root = tmp_path / "src" / "mta_od_data"
    (root / "sub").mkdir(parents=True)
    (root / "__init__.py").write_text("")
    (root / "sub" / "__init__.py").write_text("import mta_od_data.c\n")
    (root / "a.py").write_text(
        "import json\nfrom mta_od_data.sub import b\nfrom mta_od_data._ext import run\n"
    )
    (root / "sub" / "b.py").write_text("from .. import __name__\n")
    (root / "c.py").write_text("")
    monkeypatch.setattr(artifacts, "PACKAGE", root)
    return root


@pytest.fixture
def extension(tmp_path: Path) -> dict[str, list[Path]]:
    crate = tmp_path / "crate.rs"
    crate.write_text("fn main() {}\n")
    return {"mta_od_data._ext": [crate]}


def test_modules_follow_imports(
    package: Path, extension: dict[str, list[Path]]
) -> None:
    assert modules("mta_od_data.a", extension) == sorted(
        [
            package / "__init__.py",
            package / "a.py",
            package / "sub" / "b.py",
            *extension["mta_od_data._ext"],
        ]
    )


def test_unknown_extension_is_an_error(package: Path) -> None:
    with pytest.raises(ValueError, match="_ext has no source"):
        modules("mta_od_data.a")


def code_key(extension: dict[str, list[Path]], data: Path, args: object) -> str:
    return key(modules("mta_od_data.a", extension), [data], args)


def test_key_changes_with_inputs(
    package: Path, extension: dict[str, list[Path]], tmp_path: Path
) -> None:
    data = tmp_path / "data.parquet"
    data.write_bytes(b"rows")
    before = code_key(extension, data, ("2025-09-17", True))
    assert code_key(extension, data, ("2025-09-17", True)) == before

    # The key doesn't change with a module that nothing imports,
    # or with a package when only one of its modules is imported.
    (package / "c.py").write_text("x = 1\n")
    (package / "sub" / "__init__.py").write_text("x = 1\n")
    assert code_key(extension, data, ("2025-09-17", True)) == before

    for changed in [package / "sub" / "b.py", *extension["mta_od_data._ext"]]:
        text = changed.read_text()
        changed.write_text(text + "x = 1\n")
        assert code_key(extension, data, ("2025-09-17", True)) != before
        changed.write_text(text)
        assert code_key(extension, data, ("2025-09-17", True)) == before

    data.write_bytes(b"other rows")
    assert code_key(extension, data, ("2025-09-17", True)) != before


def test_code_is_what_it_does() -> None:
    before = code(
        b"""'Doc.'
class C:
    'Doc.'
    def f(self) -> str:
        'Doc.'
        return 'text'
"""
    )
    assert before == code(
        b"""# A comment.
class C:
    '''Another doc.'''

    def f(self) -> str:  # Another.
        return "text"
"""
    )
    assert before != code(
        b"""class C:
    def f(self) -> str:
        return 'other text'
"""
    )


def test_packages_are_those_needed_to_run() -> None:
    names = packages().decode()
    # A direct dependency and a dependency of a dependency, but no development tool.
    assert "'duckdb'" in names
    assert "'shellingham'" in names
    assert "'pytest'" not in names


def test_key_changes_with_args(
    package: Path, extension: dict[str, list[Path]], tmp_path: Path
) -> None:
    data = tmp_path / "data.parquet"
    data.write_bytes(b"rows")
    before = code_key(extension, data, ("2025-09-17", True))
    assert code_key(extension, data, ("2025-09-17", False)) != before
    assert code_key(extension, data, ("2025-09-18", True)) != before


def test_partial_keeps_the_extension_last() -> None:
    assert partial(Path("k.osm.pbf")) == Path("k.partial.osm.pbf")
    assert partial(Path("k")) == Path("k.partial")


def test_built_once(tmp_path: Path) -> None:
    builds: list[Path] = []

    def build(tmp: Path) -> None:
        builds.append(tmp)
        tmp.mkdir()
        (tmp / "manifest.csv").write_text("date\n")

    entry = tmp_path / "routing" / "abc"
    assert cached(entry, build) == entry
    assert cached(entry, build) == entry
    assert builds == [tmp_path / "routing" / "abc.partial"]
    assert (entry / "manifest.csv").read_text() == "date\n"


def test_interrupted_build_leaves_no_entry(tmp_path: Path) -> None:
    entry = tmp_path / "abc.pickle"

    def interrupted() -> int:
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        cached_value(entry, interrupted)
    assert not entry.exists()

    def half_written(tmp: Path) -> None:
        tmp.write_text("half")
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        cached(entry, half_written)
    assert not entry.exists()

    # The next build writes over the partial one.
    assert cached_value(entry, lambda: 3) == 3
    assert cached_value(entry, lambda: 4) == 3


def test_interrupted_directory_is_built_afresh(tmp_path: Path) -> None:
    entry = tmp_path / "abc"
    partial(entry).mkdir()
    (partial(entry) / "half").write_text("half")
    assert cached(entry, Path.mkdir) == entry
    assert not list(entry.iterdir())


def test_entry_read_by_content_not_its_key(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A key that reads an entry depends on the entry's contents, not its name,
    so building the same entry again under another key doesn't change it."""
    monkeypatch.setattr(artifacts, "CACHE", tmp_path)
    (tmp_path / "streets").mkdir()
    first = tmp_path / "streets" / "abc.osm.pbf"
    again = tmp_path / "streets" / "def.osm.pbf"
    first.write_bytes(b"ways")
    again.write_bytes(b"ways")
    assert key([first], [], ()) == key([again], [], ())
    again.write_bytes(b"other ways")
    assert key([first], [], ()) != key([again], [], ())


def test_linked_data_is_named_as_in_its_own_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A worktree links to the big inputs in the main checkout's `data/`,
    and a key must be the same there as in the main checkout."""
    main = tmp_path / "main"
    (main / "data" / "gtfs").mkdir(parents=True)
    feed = main / "data" / "gtfs" / "feed.zip"
    feed.write_bytes(b"zip")
    worktree = tmp_path / "worktree"
    (worktree / "data").mkdir(parents=True)
    (worktree / "data" / "gtfs").symlink_to(main / "data" / "gtfs")
    monkeypatch.setattr(artifacts, "REPO", worktree)
    assert artifacts.label(feed) == "data/gtfs/feed.zip"
    assert artifacts.label(worktree / "data" / "gtfs" / "feed.zip") == (
        "data/gtfs/feed.zip"
    )
    other = main / "elsewhere.zip"
    assert artifacts.label(other) == str(other)


@pytest.fixture
def cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A cache with one entry last used 30 days ago, and another 2 days ago."""
    monkeypatch.setattr(artifacts, "CACHE", tmp_path)
    for name, days in [("old", 30), ("new", 2)]:
        entry = tmp_path / "kind" / name
        entry.mkdir(parents=True)
        (entry / "file").write_text(name)
        artifacts.lock_of(entry).touch()
        for path in [entry, artifacts.lock_of(entry)]:
            age(path, days)
    return tmp_path


def age(path: Path, days: float) -> None:
    then = time() - days * 24 * 60 * 60
    utime(path, (then, then))


def commits(cache: Path, n: int, days: float) -> None:
    """Record `n` commits that first used `cache` `days` ago."""
    (cache / "commits").mkdir(exist_ok=True)
    for i in range(n):
        commit = cache / "commits" / f"{days}-{i}"
        commit.touch()
        age(commit, days)


def entries(cache: Path) -> set[str]:
    return {e.name for e in (cache / "kind").iterdir() if e.suffix != ".lock"}


def test_unused_for_a_week_and_ten_commits_is_deleted(cache: Path) -> None:
    commits(cache, 10, 1)
    artifacts.prune()
    # The newer entry also has 10 commits after its last use,
    # but that was less than a week ago.
    assert entries(cache) == {"new"}


def test_kept_while_the_repo_is_left_alone(cache: Path) -> None:
    # Many commits came before the old entry's last use, and few after.
    commits(cache, 20, 40)
    commits(cache, 9, 1)
    artifacts.prune()
    assert entries(cache) == {"old", "new"}


def test_used_entries_are_kept(cache: Path) -> None:
    commits(cache, 10, 1)

    def build(tmp: Path) -> None:
        tmp.write_text("built")

    cached(cache / "kind" / "old", build)
    # Building a new entry is what deletes old ones.
    cached(cache / "kind" / "newest", build)
    assert entries(cache) == {"old", "new", "newest"}

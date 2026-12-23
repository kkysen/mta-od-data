"""Derived files, built once and kept on disk under `CACHE`,
each named by a hash of everything it could depend on (its key),
so a command builds what it needs itself, and builds it again only when that changes.

A key hashes what it's built from, found rather than listed where it can be,
since a missed input is a silently stale result, and an extra one only a rebuild:
- Python's version, and that of every package the project needs to run (`packages`),
  but not of its development tools, like `ruff`;
- code, by what it does, not its comments, docstrings, or layout (`code`):
  the source of the module building it
  and of every module of the package it imports, transitively (`modules`);
- checked-in data, and any other files the caller names, by content;
- big files that aren't checked in, like downloads and other builds' outputs,
  by their size and modification time (`stat`), as reading them all would take long;
- its arguments.
Content rather than modification time for whatever git tracks,
since a checkout or a rebase rewrites the time of every file it touches.

An entry is built under a temporary name beside it and renamed into place,
so an interrupted build leaves no entry behind, only its partial build,
which the next build of the same key replaces.
An entry whose inputs changed is never read again,
so one is deleted once it's gone unused both for a week and for ten commits (`prune`):
not for its age alone, so nothing goes while the repo is left alone for a month.
"""

import ast
import os
import pickle
import sys
import tomllib
from collections.abc import Callable, Collection, Generator, Iterable, Mapping, Sequence
from contextlib import contextmanager
from datetime import datetime
from fcntl import LOCK_EX, flock
from functools import cache
from hashlib import file_digest, sha256
from pathlib import Path
from shutil import rmtree
from subprocess import run
from time import time

# The package's source, and the repository it's in.
PACKAGE = Path(__file__).resolve().parent
REPO = PACKAGE.parent.parent
# Every entry, by what builds it, then its key.
CACHE = Path.home() / ".cache" / "mta-od-data"


def files(root: Path, skip: Collection[Path] = ()) -> list[Path]:
    """Every file under `root`, in a set order,
    but those under `skip` and Python's `__pycache__`."""
    found: list[Path] = []
    for parent, dirs, names in os.walk(root):
        # Not walked into at all: `raptor/target/` alone is over 100,000 files,
        # which took 11 s to list on each key of a routing run.
        dirs[:] = sorted(
            d for d in dirs if d != "__pycache__" and Path(parent) / d not in skip
        )
        found += (Path(parent) / n for n in sorted(names))
    return [f for f in found if not any(s in f.parents for s in skip)]


def module_file(name: str) -> Path | None:
    """A module of the package's source, or `None` if it's not one."""
    if name.split(".")[0] != PACKAGE.name:
        return None
    path = PACKAGE.parent.joinpath(*name.split("."))
    for file in (path.with_suffix(".py"), path / "__init__.py"):
        if file.exists():
            return file
    return None


@cache
def imports(source: bytes, package: str) -> list[tuple[str, str | None]]:
    """What Python `source` in `package` imports: each module,
    and the name from it, if only that. Once a process for the same source,
    as every key follows the same few modules."""
    found: list[tuple[str, str | None]] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found += ((a.name, None) for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                up = package.rsplit(".", node.level - 1)[0]
                base = f"{up}.{base}" if base else up
            found += ((base, a.name) for a in node.names)
    return found


def modules(
    root: str, extensions: Mapping[str, Sequence[Path]] | None = None
) -> list[Path]:
    """The source of `root` and of every module of the package it imports,
    transitively. A package's `__init__.py` is one only if a name in it is imported,
    not a module in the package: `ridership/__init__.py` is a command's,
    whose wording and layout `ridership/compute.py` doesn't depend on.
    An extension module is the source it's built from, in `extensions`;
    an import of one with no source to hash is an error rather than left out."""
    extensions = extensions or {}
    found: dict[str, Path] = {}
    built: set[Path] = set()
    todo = [root]
    while todo:
        name = todo.pop()
        if name in found or name.split(".")[0] != PACKAGE.name:
            continue
        if name in extensions:
            built.update(extensions[name])
            continue
        file = module_file(name)
        if file is None:
            raise ValueError(f"{name} has no source to key a cache on")
        found[name] = file
        package = name if file.name == "__init__.py" else name.rpartition(".")[0]
        for base, imported in imports(file.read_bytes(), package):
            if imported is None:
                todo.append(base)
                continue
            # `from package import module`, or just a name in it.
            module = f"{base}.{imported}"
            is_module = module in extensions or module_file(module) is not None
            todo.append(module if is_module else base)
    return sorted({*found.values(), *built})


def stat(path: Path) -> tuple[str, int, int]:
    st = path.stat()
    return (str(path), st.st_size, st.st_mtime_ns)


def label(path: Path) -> str:
    """A file's name in a key: relative to the package, or else the repository,
    or to the `data/` entry it's the target of a link from,
    so the key is the same wherever the repository is, and in a worktree,
    or for another entry, only what built it, not its key,
    so one built again the same leaves this key as it was."""
    for base in (PACKAGE, REPO):
        if path.is_relative_to(base):
            return str(path.relative_to(base))
    # A big input in another checkout's `data/`, linked into this one's:
    # named as in that checkout, where it's in `data/` itself.
    for link in sorted((REPO / "data").glob("*")):
        if link.is_symlink() and path.is_relative_to(target := link.resolve()):
            return str(Path("data", link.name, path.relative_to(target)))
    if path.is_relative_to(CACHE):
        return f"{path.relative_to(CACHE).parts[0]}/{path.suffix}"
    return str(path)


@cache
def code(source: bytes) -> bytes:
    """What Python `source` does, hashed: its syntax tree,
    which has no comments or layout, less its docstrings,
    which nothing in the package reads. Once a process for the same source."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        match node:
            case (
                ast.Module(body=[ast.Expr(ast.Constant(str())), *rest])
                | ast.ClassDef(body=[ast.Expr(ast.Constant(str())), *rest])
                | ast.FunctionDef(body=[ast.Expr(ast.Constant(str())), *rest])
                | ast.AsyncFunctionDef(body=[ast.Expr(ast.Constant(str())), *rest])
            ):
                node.body = rest
            case _:
                pass
    return sha256(ast.dump(tree).encode()).digest()


def digest(path: Path) -> bytes:
    """`path`'s content, hashed, or for Python, what it does (`code`)."""
    if path.suffix == ".py":
        return code(path.read_bytes())
    with path.open("rb") as f:
        return file_digest(f, "sha256").digest()


@cache
def packages() -> bytes:
    """Every package the project needs to run, transitively, with its version,
    from `uv.lock`, by which an environment is installed."""
    locked: dict[str, list[dict[str, object]]] = {}
    for package in tomllib.loads((REPO / "uv.lock").read_text())["package"]:
        # One can be locked at several versions, for different platforms.
        locked.setdefault(package["name"], []).append(package)
    found: set[str] = set()
    todo = ["mta-od-data"]
    while todo:
        name = todo.pop()
        if name in found:
            continue
        found.add(name)
        for package in locked[name]:
            dependencies = package.get("dependencies", [])
            assert isinstance(dependencies, list)
            todo += (d["name"] for d in dependencies)
    versions = [(n, [p.get("version") for p in locked[n]]) for n in sorted(found)]
    return repr(versions).encode()


def key(contents: Iterable[Path], stats: Iterable[Path], args: object) -> str:
    """What an entry could depend on, hashed:
    `contents` by their names and what's in them (`digest`),
    `stats` by `stat`, and `args` by `repr`."""
    h = sha256()
    h.update(sys.version.encode())
    h.update(packages())
    for f in contents:
        h.update(label(f).encode())
        h.update(digest(f))
    for f in stats:
        h.update(repr(stat(f)).encode())
    h.update(repr(args).encode())
    return h.hexdigest()


def partial(entry: Path) -> Path:
    """Where `entry` is built before it's renamed into place:
    `<key>.partial.osm.pbf` for `<key>.osm.pbf`,
    the extension last, as some writers tell the format by it."""
    head, dot, rest = entry.name.partition(".")
    return entry.with_name(f"{head}.partial{dot}{rest}")


@contextmanager
def locked(path: Path) -> Generator[None]:
    """Holds the lock file `path`, once any other process holding it is done."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as lock:
        flock(lock, LOCK_EX)
        yield


# How long an entry goes unused before it's deleted: both.
UNUSED_DAYS = 7
UNUSED_COMMITS = 10


def lock_of(entry: Path) -> Path:
    """The file locked to build `entry`, whose modification time is its last use:
    not its own, as other keys have that (`stat`)."""
    return entry.with_name(f"{entry.name}.lock")


@cache
def record_commit(commits: Path) -> None:
    """Marks the checked out commit as having used the cache, when it first does,
    as an empty file in `commits`, once a process."""
    head = run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True
    ).stdout.strip()
    # None outside a repository, which then never counts towards deleting anything.
    if head and not (commit := commits / head).exists():
        commits.mkdir(parents=True, exist_ok=True)
        commit.touch()


def used(entry: Path) -> None:
    """Records that `entry` was used now, if it's in `CACHE`."""
    if entry.is_relative_to(CACHE):
        lock_of(entry).touch()
        record_commit(CACHE / "commits")


def prune() -> None:
    """Deletes `CACHE`'s entries last used over `UNUSED_DAYS` ago
    and before the last `UNUSED_COMMITS` commits to use the cache first did."""
    commits = CACHE / "commits"
    if not commits.exists():
        return
    first_uses = sorted((c.stat().st_mtime for c in commits.iterdir()), reverse=True)
    if len(first_uses) < UNUSED_COMMITS:
        return
    before = min(time() - UNUSED_DAYS * 24 * 60 * 60, first_uses[UNUSED_COMMITS - 1])
    for kind in CACHE.iterdir():
        if kind == commits or not kind.is_dir():
            continue
        for entry in list(kind.iterdir()):
            # Lock files stay: they're empty, and another process may be waiting on one.
            if entry.suffix == ".lock":
                continue
            lock = lock_of(entry)
            # What an interrupted build left has none, but nothing else `cached` built.
            if not lock.exists() and ".partial" not in entry.name:
                continue
            last_use = max(f.stat().st_mtime for f in (entry, lock) if f.exists())
            if last_use >= before:
                continue
            print(f"deleting {entry}, unused since {datetime.fromtimestamp(last_use)}")
            if entry.is_dir():
                rmtree(entry)
            else:
                entry.unlink()


def cached(entry: Path, build: Callable[[Path], None]) -> Path:
    """`entry`, a file or a directory, built first if it isn't there yet:
    `build` writes it to the path it's handed, `partial(entry)`,
    which is then renamed to `entry`.
    One process builds an entry at a time; another waits, then finds it built."""
    if entry.exists():
        used(entry)
        return entry
    with locked(lock_of(entry)):
        if not entry.exists():
            tmp = partial(entry)
            # What an interrupted build left.
            if tmp.is_dir():
                rmtree(tmp)
            build(tmp)
            tmp.rename(entry)
    used(entry)
    # Only when there's a new entry to make room for.
    if entry.is_relative_to(CACHE):
        prune()
    return entry


def cached_value[T](entry: Path, compute: Callable[[], T]) -> T:
    """`compute()`, pickled to `entry` the first time, read back after."""

    def build(tmp: Path) -> None:
        with tmp.open("wb") as f:
            pickle.dump(compute(), f)

    with cached(entry, build).open("rb") as f:
        return pickle.load(f)

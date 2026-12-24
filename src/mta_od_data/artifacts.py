"""Derived files are built once and kept on disk under `CACHE`.
Each is named by a hash of everything it could depend on, called its key.
So a command builds whatever it needs itself,
and rebuilds it only when the key changes.

A key hashes what an entry is built from.
Where possible, those inputs are discovered instead of listed by hand,
because a missed input silently gives a stale result,
while an extra one only causes a rebuild.
The inputs are:
- Python's version,
  and that of every package the project needs to run (`packages`),
  but not of its development tools, like `ruff`;
- code, hashed by what it does,
  ignoring comments, docstrings, and layout (`code`):
  the source of the module doing the build,
  and of every module of the package that it imports,
  directly or indirectly (`modules`);
- checked-in data, and any other files the caller names, by content;
- big files that aren't checked in, like downloads and the outputs of other builds,
  by their size and modification time (`stat`), as reading them all would take too long;
- the build's arguments.
Files that git tracks are hashed by content rather than modification time,
because a checkout or a rebase rewrites the time of every file it touches.

An entry is built under a temporary name next to it and renamed into place,
so an interrupted build leaves no entry behind, only a partial build,
which the next build of the same key replaces.
Once an entry's inputs change, it's never read again.
So `prune` deletes an entry once it has gone unused both for a week and for ten commits.
Age alone isn't enough,
so that nothing is deleted just because the repo was left alone for a month.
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
# The cache directory. Entries are grouped by what builds them, then named by key.
CACHE = Path.home() / ".cache" / "mta-od-data"


def files(root: Path, skip: Collection[Path] = ()) -> list[Path]:
    """Every file under `root`, in a consistent order,
    except those under `skip` or Python's `__pycache__`."""
    found: list[Path] = []
    for parent, dirs, names in os.walk(root):
        # Skipped directories aren't walked at all:
        # `raptor/target/` alone has over 100,000 files,
        # which took 11 s to list for each key of a routing run.
        dirs[:] = sorted(
            d for d in dirs if d != "__pycache__" and Path(parent) / d not in skip
        )
        found += (Path(parent) / n for n in sorted(names))
    return [f for f in found if not any(s in f.parents for s in skip)]


def module_file(name: str) -> Path | None:
    """The source file of the module `name`,
    or `None` if it isn't a module of this package."""
    if name.split(".")[0] != PACKAGE.name:
        return None
    path = PACKAGE.parent.joinpath(*name.split("."))
    for file in (path.with_suffix(".py"), path / "__init__.py"):
        if file.exists():
            return file
    return None


@cache
def imports(source: bytes, package: str) -> list[tuple[str, str | None]]:
    """What the Python `source`, in `package`, imports.
    Each item is a module, plus the name imported from it,
    or `None` if the whole module is imported.
    Cached, so each source is parsed once per process,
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
    """The source files of `root`
    and of every module of the package that it imports, directly or indirectly.
    A package's `__init__.py` is included only if a name defined in it is imported,
    not a module in the package.
    For example, `ridership/__init__.py` defines a command,
    whose wording and layout `ridership/compute.py` doesn't depend on.
    For an extension module, `extensions` gives the files to hash instead.
    Importing a module that has no file to hash is an error."""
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
            # In `from package import x`, `x` may be a module or a name in `package`.
            module = f"{base}.{imported}"
            is_module = module in extensions or module_file(module) is not None
            todo.append(module if is_module else base)
    return sorted({*found.values(), *built})


def stat(path: Path) -> tuple[str, int, int]:
    st = path.stat()
    return (str(path), st.st_size, st.st_mtime_ns)


def label(path: Path) -> str:
    """The name a file has in a key.
    It's relative to the package if possible, or else to the repository.
    A file reached through a link in `data/` is named by its path through that link.
    So the key is the same wherever the repository is, including in a worktree.
    A file that's another cache entry is named only by what built it, not by its key,
    so rebuilding it with the same content leaves this key unchanged."""
    for base in (PACKAGE, REPO):
        if path.is_relative_to(base):
            return str(path.relative_to(base))
    # A big input can be in another checkout's `data/` and linked into this one's.
    # Name it as that checkout would, where it's in `data/` itself.
    for link in sorted((REPO / "data").glob("*")):
        if link.is_symlink() and path.is_relative_to(target := link.resolve()):
            return str(Path("data", link.name, path.relative_to(target)))
    if path.is_relative_to(CACHE):
        return f"{path.relative_to(CACHE).parts[0]}/{path.suffix}"
    return str(path)


@cache
def code(source: bytes) -> bytes:
    """A hash of what the Python `source` does.
    It hashes the syntax tree, which has no comments or layout,
    after removing the docstrings, which nothing in the package reads.
    Cached, so each source is hashed once per process."""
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
    """A hash of the content of `path`,
    or, for a Python file, of what it does (`code`)."""
    if path.suffix == ".py":
        return code(path.read_bytes())
    with path.open("rb") as f:
        return file_digest(f, "sha256").digest()


@cache
def packages() -> bytes:
    """Every package the project needs to run, directly or indirectly, with its version.
    They come from `uv.lock`, which environments are installed from."""
    locked: dict[str, list[dict[str, object]]] = {}
    for package in tomllib.loads((REPO / "uv.lock").read_text())["package"]:
        # A package can be locked at several versions, for different platforms.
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
    """An entry's key: a hash of everything it could depend on.
    `contents` are hashed by name and content (`digest`),
    `stats` by name, size, and modification time (`stat`),
    and `args` by their `repr`."""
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
    """The temporary path where `entry` is built before it's renamed into place,
    such as `<key>.partial.osm.pbf` for `<key>.osm.pbf`.
    The extension stays last, as some writers tell the file format by it."""
    head, dot, rest = entry.name.partition(".")
    return entry.with_name(f"{head}.partial{dot}{rest}")


@contextmanager
def locked(path: Path) -> Generator[None]:
    """Holds a lock on the file `path`,
    first waiting for any other process that holds it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as lock:
        flock(lock, LOCK_EX)
        yield


# An entry is deleted only once it has been unused for both of these.
UNUSED_DAYS = 7
UNUSED_COMMITS = 10


def lock_of(entry: Path) -> Path:
    """The file locked while building `entry`.
    Its modification time records the entry's last use.
    The entry's own time can't, because other keys hash it (`stat`)."""
    return entry.with_name(f"{entry.name}.lock")


@cache
def record_commit(commits: Path) -> None:
    """Records that the checked-out commit has used the cache,
    as an empty file in `commits`, created the first time it does.
    Runs once per process."""
    head = run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True
    ).stdout.strip()
    # Outside a git repository there's no commit,
    # so nothing is recorded, and nothing counts towards deleting entries.
    if head and not (commit := commits / head).exists():
        commits.mkdir(parents=True, exist_ok=True)
        commit.touch()


def used(entry: Path) -> None:
    """Records that `entry` was used now, if it's in `CACHE`."""
    if entry.is_relative_to(CACHE):
        lock_of(entry).touch()
        record_commit(CACHE / "commits")


def prune() -> None:
    """Deletes the entries of `CACHE` that were last used over `UNUSED_DAYS` ago,
    and also before the `UNUSED_COMMITS` most recent commits first used the cache."""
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
            # A partial build left by an interrupted run has no lock file.
            # Anything else without one wasn't built by `cached`, so it stays.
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
    """Returns `entry`, a file or a directory, building it first if it doesn't exist.
    `build` writes to the path it's given, `partial(entry)`,
    which is then renamed to `entry`.
    Only one process builds an entry at a time.
    Any others wait, then find it already built."""
    if entry.exists():
        used(entry)
        return entry
    with locked(lock_of(entry)):
        if not entry.exists():
            tmp = partial(entry)
            # Remove what an interrupted build left behind.
            if tmp.is_dir():
                rmtree(tmp)
            build(tmp)
            tmp.rename(entry)
    used(entry)
    # Prune only after adding a new entry.
    if entry.is_relative_to(CACHE):
        prune()
    return entry


def cached_value[T](entry: Path, compute: Callable[[], T]) -> T:
    """Returns the result of `compute()`.
    The first time, it's pickled to `entry`, and later calls read it back."""

    def build(tmp: Path) -> None:
        with tmp.open("wb") as f:
            pickle.dump(compute(), f)

    with cached(entry, build).open("rb") as f:
        return pickle.load(f)

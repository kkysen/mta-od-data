from pathlib import Path

# The repository's root, as a path relative to the current directory,
# so that every default path built from it stays short in `--help`.
# It's computed once, at import,
# so it assumes the process never changes directory, which nothing here does.
ROOT = (
    Path(__file__).resolve().parent.parent.parent.relative_to(Path.cwd(), walk_up=True)
)
DATA = ROOT / "data"

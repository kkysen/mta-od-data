"""Uploads a new version of a source
to the release that its pinned versions are fetched from."""

import subprocess
from pathlib import Path


def gh(args: list[str]) -> str:
    """Runs `gh` with `args` and returns its output, failing on a nonzero exit."""
    return subprocess.run(
        ["gh", *args], check=True, capture_output=True, text=True
    ).stdout


def release_assets(release: str) -> set[str]:
    out = gh(["release", "view", release, "--json", "assets", "--jq", ".assets[].name"])
    return set(out.split())


def upload_new(release: str, asset: Path) -> None:
    """Uploads `asset` to `release` under its file name,
    unless an asset of that name is already there, as from an earlier run.
    Assets are never overwritten."""
    if asset.name in release_assets(release):
        print(f"{asset.name} is already in the {release} release")
    else:
        print(f"uploading {asset.name} to the {release} release")
        gh(["release", "upload", release, str(asset)])

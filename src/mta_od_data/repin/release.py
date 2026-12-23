"""Uploading a source's new version to the release its pinned ones are fetched from."""

import subprocess
from pathlib import Path


def gh(args: list[str]) -> str:
    """`gh` run with `args`, its output, failing on a nonzero exit."""
    return subprocess.run(
        ["gh", *args], check=True, capture_output=True, text=True
    ).stdout


def release_assets(release: str) -> set[str]:
    out = gh(["release", "view", release, "--json", "assets", "--jq", ".assets[].name"])
    return set(out.split())


def upload_new(release: str, asset: Path) -> None:
    """`asset` uploaded to `release` by its name, unless it's already there:
    never overwritten, as an earlier run may have uploaded it already."""
    if asset.name in release_assets(release):
        print(f"{asset.name} is already in the {release} release")
    else:
        print(f"uploading {asset.name} to the {release} release")
        gh(["release", "upload", release, str(asset)])

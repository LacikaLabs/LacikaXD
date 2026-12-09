#!/usr/bin/env python3
"""Read-only validation of the external Apple XNU source checkout."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = PROJECT_ROOT / "xnu" / "upstream.json"


def git(source: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(source), *args],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return completed.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check an external XNU checkout against LacikaXD's pinned baseline."
    )
    parser.add_argument(
        "--source",
        type=Path,
        help="Path to an existing XNU Git checkout (default: manifest path).",
    )
    args = parser.parse_args()

    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"FAIL: cannot read {MANIFEST_PATH}: {error}", file=sys.stderr)
        return 2

    upstream = manifest["upstream"]
    expected_tag = upstream["tag"]
    expected_commit = upstream["commit"]
    expected_repo = upstream["repository"].removesuffix(".git")
    source = args.source or (PROJECT_ROOT / manifest["local_source_default"])
    source = source.expanduser().resolve()

    print("LacikaXD XNU source integration check")
    print(f"Expected tag:    {expected_tag}")
    print(f"Expected commit: {expected_commit}")
    print(f"Source path:     {source}")

    if not source.is_dir():
        print("FAIL: source directory does not exist.")
        print("Clone the pinned Apple XNU tag or pass its path with --source.")
        return 1

    try:
        root = Path(git(source, "rev-parse", "--show-toplevel")).resolve()
        remote = git(source, "remote", "get-url", "origin")
        tag = git(source, "describe", "--tags", "--exact-match", "HEAD")
        commit = git(source, "rev-parse", "HEAD")
        dirty = git(source, "status", "--porcelain")
    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        detail = getattr(error, "stderr", "") or str(error)
        print(f"FAIL: source is not a usable Git checkout: {detail}")
        return 1

    print(f"Git root:        {root}")
    print(f"Origin:          {remote}")
    print(f"HEAD tag:        {tag}")
    print(f"HEAD commit:     {commit}")

    failures: list[str] = []
    normalized_remote = remote.removesuffix(".git").rstrip("/")
    if normalized_remote != expected_repo:
        failures.append("origin URL does not match the pinned Apple XNU repository")
    if tag != expected_tag:
        failures.append("HEAD is not exactly at the pinned XNU tag")
    if commit != expected_commit:
        failures.append("HEAD commit does not match the pinned XNU commit")

    required_paths = [
        source / "config" / "MASTER.arm64.iPhoneOS",
        source / "osfmk",
        source / "pexpert",
    ]
    missing = [str(path.relative_to(source)) for path in required_paths if not path.exists()]
    if missing:
        failures.append("expected XNU source paths are missing: " + ", ".join(missing))

    if dirty:
        print("WARNING: checkout has local modifications; this checker did not change them.")
    else:
        print("Working tree:    clean")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("PASS: external source matches the pinned upstream identity.")
    print("NOTE: this does not build XNU or establish ARM64/Moto G60 compatibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

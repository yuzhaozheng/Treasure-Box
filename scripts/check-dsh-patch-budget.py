"""Enforce the L3 DSH source-patch budget."""

from __future__ import annotations

import subprocess
import sys

BASELINE = "9054bb0da2"
ALLOWED_PREFIXES = (
    "dsh-agent/our-bundles/",
    "dsh-agent/our-profiles/",
    "dsh-agent/patches/",
    "dsh-agent/YOUR_PATCHES.md",
    "dsh-agent/UPSTREAM.json",
)
MAX_FILES = 30
MAX_LINES = 3000


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8")


def main() -> int:
    output = git("diff", "--numstat", BASELINE, "--", "dsh-agent")
    files = 0
    lines = 0
    counted: list[tuple[int, str]] = []
    for row in output.splitlines():
        added, removed, path = row.split("\t", 2)
        if path.startswith(ALLOWED_PREFIXES):
            continue
        added_count = 0 if added == "-" else int(added)
        removed_count = 0 if removed == "-" else int(removed)
        files += 1
        lines += added_count + removed_count
        counted.append((added_count + removed_count, path))

    print(f"L3 source patch budget: {files}/{MAX_FILES} files, {lines}/{MAX_LINES} lines")
    for line_count, path in sorted(counted, reverse=True)[:20]:
        print(f"  {line_count:5d} {path}")

    if files > MAX_FILES or lines > MAX_LINES:
        print("Patch budget exceeded. Update YOUR_PATCHES.md and obtain architecture review.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
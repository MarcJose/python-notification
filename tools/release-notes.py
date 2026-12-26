#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT
"""Prints the section of CHANGELOG.md for a release, and fails if the versions do not match.

tools/release-notes.py TAG
"""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(tag: str) -> None:
    """Check the version in pyproject.toml and the changelog, and print the notes."""
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    if tag != f"v{version}":
        sys.exit(f"The tag {tag} does not match the version {version} in pyproject.toml.")
    changelog = (ROOT / "CHANGELOG.md").read_text()
    section = re.search(
        rf"^## \[{re.escape(version)}\] - \d{{4}}-\d\d-\d\d\n(.*?)(?=^## \[|\Z)",
        changelog,
        re.M | re.S,
    )
    if not section or not section[1].strip():
        sys.exit(f"CHANGELOG.md has no section '## [{version}] - DATE' with text.")
    print(section[1].strip())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: tools/release-notes.py TAG")
    main(sys.argv[1])

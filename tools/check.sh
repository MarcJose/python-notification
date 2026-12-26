#!/bin/sh
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT
# Style, types and tests; the CI and the pre-push hook call it. Uses .venv if there is one.
set -eu

cd "$(dirname "$0")/.."
if [ -d .venv ]; then PATH="$PWD/.venv/bin:$PATH"; fi
ruff check
ruff format --check
mypy
pytest --cov

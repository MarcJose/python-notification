#!/bin/sh
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT
# License headers, and the English of the documentation and the comments; the CI and the pre-push
# hook call it. Needs reuse and vale.
set -eu

cd "$(dirname "$0")/.."
reuse lint --lines
# From 3.27 on, Vale downloads the grammar that finds the comments in code.
[ -d .vale/styles/config/grammars ] || vale sync
git ls-files -z '*.md' '*.py' | xargs -0 vale --no-wrap

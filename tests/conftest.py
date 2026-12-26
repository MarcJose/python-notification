# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Shared fixtures: no test shows a real notification or depends on installed icons."""

import subprocess
from pathlib import Path
from unittest import mock

import pytest


@pytest.fixture(autouse=True)
def run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> mock.Mock:
    """Pretend that notify-send and one stock icon exist, and record the commands."""
    icons = tmp_path / "icons" / "theme" / "32x32" / "apps"
    icons.mkdir(parents=True)
    (icons / "stock.png").touch()
    monkeypatch.setattr("notification.notification.ICON_DIR", tmp_path / "icons")
    monkeypatch.setattr("shutil.which", lambda _: "/usr/bin/notify-send")
    run_mock = mock.Mock(spec=subprocess.run)
    monkeypatch.setattr("subprocess.run", run_mock)
    return run_mock

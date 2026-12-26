# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Tests of the command line interface."""

from unittest import mock

import pytest

from notification.main import main


@pytest.mark.parametrize("category", ["email.arrived", "my.category"])
def test_send(run: mock.Mock, category: str) -> None:
    main(["send", "-s", "Title", "-b", "Text", "-u", "critical", "-c", category])
    cmd = run.call_args.args[0]
    assert "--urgency=critical" in cmd
    assert f"--category={category}" in cmd
    assert cmd[-2:] == ["Title", "Text"]


def test_invalid_value(run: mock.Mock, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as error:
        main(["send", "-s", "Title", "-b", "Text", "-e", "0"])
    assert error.value.code == 2
    assert "greater or equal to 1" in capsys.readouterr().err
    run.assert_not_called()


def test_without_command(capsys: pytest.CaptureFixture[str]) -> None:
    main([])
    assert "usage: notification" in capsys.readouterr().out

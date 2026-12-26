# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Tests of the Notification class."""

from unittest import mock

import pytest

from notification import Category, Notification, Urgency


def test_send_default(run: mock.Mock) -> None:
    Notification(summary="Title", body="Text").send()
    run.assert_called_once_with(
        [
            "notify-send",
            "--urgency=normal",
            "--expire-time=3000",
            "--app-name=Notification",
            "--category=im",
            "--",
            "Title",
            "Text",
        ],
        check=False,
    )


def test_send_all_values(run: mock.Mock) -> None:
    notification = Notification()
    notification.urgency = Urgency.LOW
    notification.expire_time = 1
    notification.app_name = "App"
    notification.icon = "stock"
    notification.category = "my.category"
    notification.summary = "-5 degrees"
    notification.body = "--cold"
    notification.send()
    assert run.call_args.args[0] == [
        "notify-send",
        "--urgency=low",
        "--expire-time=1",
        "--app-name=App",
        "--category=my.category",
        "--icon=stock",
        "--",
        "-5 degrees",
        "--cold",
    ]


@pytest.mark.parametrize(("summary", "body"), [(None, None), ("Title", None), (None, "Text")])
def test_send_without_summary_or_body(
    run: mock.Mock, summary: str | None, body: str | None
) -> None:
    with pytest.raises(ValueError, match="No notification"):
        Notification(summary=summary, body=body).send()
    run.assert_not_called()


@pytest.mark.parametrize("expire_time", [0, -5])
def test_invalid_expire_time(expire_time: int) -> None:
    with pytest.raises(ValueError, match="greater or equal to 1"):
        Notification(expire_time=expire_time)
    notification = Notification()
    with pytest.raises(ValueError, match="greater or equal to 1"):
        notification.expire_time = expire_time


def test_icon() -> None:
    notification = Notification(icon=__file__)
    assert notification.icon == __file__
    assert notification.stock_icons == {"stock"}
    notification.icon = "stock"
    assert notification.icon == "stock"
    with pytest.raises(ValueError, match="valid stock icon"):
        notification.icon = "missing"
    with pytest.raises(ValueError, match="valid stock icon"):
        Notification(icon="missing")


def test_missing_notify_send(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("shutil.which", lambda _: None)
    assert not Notification.is_notify_available()
    with pytest.raises(ValueError, match="libnotify"):
        Notification()


def test_available_values() -> None:
    notification = Notification()
    assert notification.urgency_levels == set(Urgency)
    assert notification.category_types == set(Category)

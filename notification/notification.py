# SPDX-FileCopyrightText: 2020 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Send desktop notifications on Linux with the notify-send command.

Example:
    Notification(summary="Backup", body="The backup is done").send()
"""

import os
import shutil
import subprocess
from pathlib import Path

from notification.category import Category
from notification.urgency import Urgency

ICON_DIR = Path("/usr/share/icons")


class Notification:
    """A desktop notification whose values can be changed and that can be sent repeatedly."""

    def __init__(
        self,
        urgency: Urgency = Urgency.NORMAL,
        expire_time: int = 3000,
        app_name: str = "Notification",
        icon: str | None = None,
        category: str | Category = Category.IM,
        summary: str | None = None,
        body: str | None = None,
    ) -> None:
        """Set the values; raise a ValueError if one is invalid or notify-send is missing."""
        if not self.is_notify_available():
            raise ValueError(
                'Could not find the notify-send command. Maybe you need to install "libnotify".'
            )
        self.urgency = urgency
        self.expire_time = expire_time
        self.app_name = app_name
        self.icon = icon
        self.category = category
        self.summary = summary
        self.body = body

    @staticmethod
    def is_notify_available() -> bool:
        """Return True if the notify-send command is available."""
        return shutil.which("notify-send") is not None

    @property
    def urgency_levels(self) -> frozenset[Urgency]:
        """All urgency levels."""
        return frozenset(Urgency)

    @property
    def stock_icons(self) -> frozenset[str]:
        """Names of all 32x32 PNG icons below /usr/share/icons."""
        return frozenset(
            path.stem
            for path in ICON_DIR.glob("**/*.png")
            if "32x32" in str(path) and path.is_file()
        )

    @property
    def category_types(self) -> frozenset[Category]:
        """All predefined categories."""
        return frozenset(Category)

    @property
    def expire_time(self) -> int:
        """Time in milliseconds that the notification is shown, at least 1."""
        return self._expire_time

    @expire_time.setter
    def expire_time(self, value: int) -> None:
        if value <= 0:
            raise ValueError(f"You need to set a time greater or equal to 1: {value}")
        self._expire_time = value

    @property
    def icon(self) -> str | None:
        """Name of a stock icon, path of an image file, or None."""
        return self._icon

    @icon.setter
    def icon(self, value: str | None) -> None:
        if value and not os.path.isfile(value) and value not in self.stock_icons:
            raise ValueError(
                "You need to provide either a valid stock icon or a path to an existing image: "
                f'"{value}"'
            )
        self._icon = value

    def send(self) -> None:
        """Send the notification; raise a ValueError if the summary or the body is empty."""
        if not self.summary:
            raise ValueError("No notification summary set!")
        if not self.body:
            raise ValueError("No notification body set!")

        category = self.category.value if isinstance(self.category, Category) else self.category
        cmd = [
            "notify-send",
            f"--urgency={self.urgency.name.lower()}",
            f"--expire-time={self.expire_time}",
            f"--app-name={self.app_name}",
            f"--category={category}",
        ]
        if self.icon:
            cmd.append(f"--icon={self.icon}")
        # "--" keeps a summary or body that starts with "-" from being read as an option
        cmd += ["--", self.summary, self.body]
        subprocess.run(cmd, check=False)

# SPDX-FileCopyrightText: 2020 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Enum for all available urgency types."""

from enum import IntEnum, unique
from typing import Self


@unique
class Urgency(IntEnum):
    """Urgency levels.

    See https://specifications.freedesktop.org/notification/latest/urgency-levels.html
    """

    LOW = 0
    NORMAL = 1
    CRITICAL = 2

    @classmethod
    def from_str(cls, urgency: str) -> Self:
        """Convert a string such as 'low' to its urgency level."""
        urgency = urgency.upper().strip()
        for entry in cls:
            if entry.name == urgency:
                return entry
        raise ValueError(f'"{urgency}" is not a valid urgency level!')

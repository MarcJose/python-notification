# SPDX-FileCopyrightText: 2020 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Send desktop notifications on Linux with the notify-send command."""

from notification.category import Category
from notification.notification import Notification
from notification.urgency import Urgency

__all__ = ["Category", "Notification", "Urgency"]

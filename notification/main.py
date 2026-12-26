# SPDX-FileCopyrightText: 2020 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Command line interface."""

import argparse
from collections.abc import Sequence

from notification import Category, Notification, Urgency


def create_parser() -> argparse.ArgumentParser:
    """Create the parser for the command line arguments."""
    parser = argparse.ArgumentParser(prog="notification", description="Send desktop notifications")
    sub_parsers = parser.add_subparsers(dest="command")

    send = sub_parsers.add_parser("send", help="Send a notification")
    send.add_argument(
        "--urgency",
        "-u",
        default="normal",
        choices=["low", "normal", "critical"],
        help="Urgency level",
    )
    send.add_argument(
        "--expire_time",
        "-e",
        type=int,
        default=3000,
        help="Time to show the notification in milliseconds",
    )
    send.add_argument("--app_name", "-a", default="Notification", help="Notification sender name")
    send.add_argument("--icon", "-i", help="Stock icon or path to icon file")
    send.add_argument("--category", "-c", default="im", help="Category type")
    send.add_argument("--summary", "-s", required=True, help="Summary / Notification title")
    send.add_argument("--body", "-b", required=True, help="Notification message")
    return parser


def send_notification(args: argparse.Namespace) -> None:
    """Send a notification."""
    category: str | Category
    try:
        category = Category.from_str(args.category)
    except ValueError:
        category = args.category

    Notification(
        urgency=Urgency.from_str(args.urgency),
        expire_time=args.expire_time,
        app_name=args.app_name,
        icon=args.icon,
        category=category,
        summary=args.summary,
        body=args.body,
    ).send()


def main(argv: Sequence[str] | None = None) -> None:
    """Parse the arguments and run the command."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if args.command == "send":
        try:
            send_notification(args)
        except ValueError as ex:
            parser.error(str(ex))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

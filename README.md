# python-notification

Python library and command to send desktop notifications on Linux. It calls `notify-send`, needs
Python 3.11 or newer and has no Python dependencies.

## Installation

Install `notify-send` with your package manager; it is part of `libnotify` (`libnotify-bin` on Debian
and Ubuntu). Then:

```shell
pip install git+https://github.com/MarcJose/python-notification.git
```

## Library

```python
from notification import Category, Notification, Urgency

Notification(
    urgency=Urgency.NORMAL,
    expire_time=3000,
    app_name="Backup",
    category=Category.TRANSFER_COMPLETE,
    summary="Backup finished",
    body="All files are <b>safe</b>.",
).send()
```

Every value is also an attribute, so that you can change a notification and send it again:

```python
notification = Notification(app_name="Backup")
notification.summary = "Backup failed"
notification.body = "The disk is full."
notification.urgency = Urgency.CRITICAL
notification.send()
```

| Value | Default | Meaning |
| --- | --- | --- |
| `summary` | none, required | Title |
| `body` | none, required | Message, may contain [simple markup](https://specifications.freedesktop.org/notification/latest/markup.html) |
| `urgency` | `Urgency.NORMAL` | [`LOW`, `NORMAL` or `CRITICAL`](https://specifications.freedesktop.org/notification/latest/urgency-levels.html) |
| `expire_time` | `3000` | Time on screen in milliseconds, at least 1 |
| `app_name` | `"Notification"` | Name of the sender |
| `icon` | `None` | Path of an image, or the name of a 32x32 PNG icon below `/usr/share/icons` |
| `category` | `Category.IM` | [Predefined category](https://specifications.freedesktop.org/notification/latest/categories.html) or any string |

`notification.stock_icons` lists the icon names. Invalid values and a missing `notify-send` raise a
`ValueError`.

## Command

```shell
notification send --summary "Backup finished" --body "All files are safe." --urgency low
```

`notification send --help` shows all options.

## Documentation

- [CHANGELOG.md](CHANGELOG.md): what changed in each release
- [CONTRIBUTING.md](CONTRIBUTING.md): submitting changes
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): how to treat each other
- [SECURITY.md](SECURITY.md): reporting vulnerabilities privately

## License

See [LICENSE](LICENSE).

# Instructions for coding agents

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. This page has only what is easy to miss.

- One subject for each pull request, on a branch of its own.
- A fix needs a test of the behavior that failed.
- Leave merging, tags, releases and pushing to protected branches to a person.
- Do not switch off a check or skip a test to make a build pass.
- The tests replace `subprocess.run`, `shutil.which` and the icon directory (`tests/conftest.py`), so
  they need no `notify-send` and show no popups. Keep it that way.
- Pass the command to `subprocess` as a list, never through a shell, and keep the `--` before the
  summary: both texts can be anything.
- `stock_icons` scans all of `/usr/share/icons` on every access, so do not read it without need.
- Run `tools/check.sh` and `tools/texts.sh` before you commit. New files need an SPDX header, see `REUSE.toml`.
- The package has no runtime dependencies. Development tools belong in the group `dev`.
- When a default or an option changes, update `notification.py`, `main.py` and the README together.
- No secrets, private paths or personal data in commits, issues and pull requests.

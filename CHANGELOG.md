# Changelog

All notable changes to python-notification. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-26

First version on GitHub, where the version numbers start again at 0.1.0. The changes are relative to
1.0.1 on GitLab.

### Added

- Categories `call`, `call.ended`, `call.incoming` and `call.unanswered`
- Type information for users of the library (`py.typed`)

### Changed

- **Breaking:** Python 3.11 or newer is required
- **Breaking:** The constructor and the command reject an invalid `expire_time` or `icon`, as the
  attributes already did
- The command reports invalid values as a usage error instead of a traceback
- The license is MIT
- Development tools are no longer installed together with the package

### Fixed

- A missing `notify-send` raises the documented `ValueError` instead of a `FileNotFoundError`
- A summary or body that starts with `-` is no longer read as an option of `notify-send`

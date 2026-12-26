# Contributing to python-notification

Thank you for helping. Bug reports, ideas and code are all welcome. Everyone taking part follows
the [Code of Conduct](CODE_OF_CONDUCT.md). Security problems go through [SECURITY.md](SECURITY.md),
not public issues.

## Issues

Bugs and ideas go into the [issues](https://github.com/MarcJose/python-notification/issues/new/choose), each with
its form. For a larger change, open an Idea first, so that you can agree on the way before you spend
time on it.

## Branches

This repository uses GitHub flow. Branch off `main` and open the pull request against it.
It is merged with a merge commit, so each of your commits ends up in `main` as it is.

Start the name of the branch with `feature/`, `fix/`, `hotfix/`, `perf/`, `refactor/`, `docs/`,
`test/`, `build/`, `ci/` or `chore/`, in lower case, such as `fix/short-name`.

## Development

You need Python 3.11 or newer and pip 25.1 or newer:

```shell
python3 -m venv .venv
. .venv/bin/activate
pip install -e . --group dev
```

`tools/check.sh` checks the style and the types and runs the tests. `tools/security.py` looks for
secrets and checks the workflows and shell scripts; it skips tools that are not installed.
`tools/texts.sh` checks the license headers with `reuse` and the English of the documentation and the
comments with `vale`. All three also run for every pull request. Turn on the Git hooks once, so that
they run before each push:

```shell
git config core.hooksPath .githooks
```

Every file names its copyright and license, in a header or in `REUSE.toml`. Add words
that Vale does not know to `.vale/styles/config/vocabularies/PythonNotification/accept.txt`.

## Commits and pull requests

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org):

```
type(scope): what the change does, in the present tense

Why it is needed, and what a reviewer should know.
```

The types are `feat`, `fix`, `perf`, `refactor`, `docs`, `test`, `build`, `ci`, `chore`, `style`
and `revert`. The scope is optional. A `!` after the type or scope marks a breaking change. The
title of a pull request follows the same form.

Sign off every commit with `git commit -s`, which certifies the
[Developer Certificate of Origin](https://developercertificate.org). A workflow checks the title, the
branch and the commits.

Sign your commits with your key as well: a pull request with unsigned commits cannot be merged.
GitHub explains [how to sign](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits).

Describe a change that users notice in `CHANGELOG.md`, under `Unreleased`.

## Releases

1. On a branch such as `release/1.2.0`, give the section `Unreleased` of `CHANGELOG.md` the version
   and the date: `## [1.2.0] - 2027-01-31`. Set the same `version` in `pyproject.toml`. Merge it into
   `main`.
2. Tag the merge on `main` and push the tag: `git tag -a v1.2.0 -m v1.2.0 && git push origin v1.2.0`

The tag starts the workflow that publishes the release. Such tags cannot be moved or deleted.

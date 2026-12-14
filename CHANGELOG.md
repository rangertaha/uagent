# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Entries before this file was introduced were reconstructed from git history.

## [Unreleased]


## [0.2.0] - 2026-12-13
### Added

- This changelog.
- CI workflow (`.github/workflows/ci.yml`) running Ruff, mypy, and pytest on
  Python 3.12, 3.13, and 3.14.
- Type annotations throughout the public API and a `py.typed` marker (PEP 561).
- mypy (strict) and coverage configuration; `mypy` and `pytest-cov` added to
  the `dev` extra.
- `uv.lock` for reproducible development environments.
- Additional tests for single-category selection, search edge cases (no
  matches), unknown categories, every category attribute, and package
  metadata.

### Changed

- Minimum supported Python raised from 3.9 to 3.12; classifiers now cover
  3.12–3.14.
- Development tool floors raised: `pytest>=9.1`, `ruff>=0.15`.
- License metadata migrated to a PEP 639 SPDX expression
  (`license = "MIT"` with `license-files = ["LICENSE.txt"]`).
- Project restructured to the `src/` layout (`src/uagent/`); tests moved from
  `uagent/tests.py` to `tests/test_uagent.py` and converted to pytest style.
  The installed import path (`import uagent`) is unchanged.
- README reorganized (What / Install / Usage / Development) with a badge row.

### Removed

- Unused `if __name__ == "__main__"` demo block in `uagent/uagent.py`.

## [0.1.0] - 2026-06-06

Never published to PyPI.

### Added

- GitHub Actions publish workflow using PyPI Trusted Publishing (OIDC).

### Changed

- Packaging migrated from a `distutils` `setup.py` to `pyproject.toml` with
  the hatchling build backend (PEP 621 metadata, dynamic version read from
  `uagent/__init__.py`).
- README rewritten with a category count table and usage examples.

### Removed

- `setup.py`, `setup.cfg`, and `MANIFEST` (replaced by `pyproject.toml`).

## [0.0.1] - 2014-07-02

Initial release, published to PyPI.

### Added

- `UserAgent` class with `random()`, `count()`, `all()`, and
  `search(query, rand=True)` methods.
- Eleven user agent categories exposed as instance attributes (`browsers`,
  `mobile`, `crawlers`, `email_clients`, `libraries`, `others`,
  `link_checkers`, `offline`, `validators`, `consoles`, `feed_readers`)
  totaling 10,899 user agent strings.
- Unit tests for the default (all-categories) behavior.
- MIT license.

<!-- No git tags exist for past releases, so version headings are not linked. -->

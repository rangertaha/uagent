# uagent

[![PyPI version](https://img.shields.io/pypi/v/uagent)](https://pypi.org/project/uagent/)
[![Python versions](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-blue)](https://github.com/rangertaha/uagent)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE.txt)
[![CI](https://github.com/rangertaha/uagent/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/uagent/actions/workflows/ci.yml)

Generate random user agent strings across a wide range of browser and device
categories. Pick a random user agent from all **10,899** bundled strings, from
a single category, or search for agents matching a substring. Pure Python,
zero runtime dependencies.

## What

`uagent` bundles curated user agent string lists in eleven categories:

| Category        | Count |
|-----------------|-------|
| `browsers`      | 9420  |
| `mobile`        | 508   |
| `crawlers`      | 442   |
| `email_clients` | 217   |
| `libraries`     | 141   |
| `others`        | 60    |
| `link_checkers` | 34    |
| `offline`       | 34    |
| `validators`    | 17    |
| `consoles`      | 13    |
| `feed_readers`  | 13    |

## Install

```bash
pip install uagent
```

Requires Python 3.12 or newer.

## Usage

Select a random user agent from all categories:

```python
from uagent import UserAgent

uas = UserAgent()

# Returns a random user agent, selected from all categories
ua = uas.random()
```

Restrict selection to a single category:

```python
# Initialize with the 'browsers' category
uas = UserAgent("browsers")

# Returns a random user agent from this category
ua = uas.random()
```

Other methods:

```python
uas = UserAgent()

uas.count()                      # Number of user agents in the selected category
uas.all()                        # List of all user agents in the selected category
uas.search("Linux")              # A random user agent containing 'Linux'
uas.search("Linux", rand=False)  # All user agents containing 'Linux'
uas.browsers                     # Each category is also an attribute (list of strings)
```

`search()` with the default `rand=True` raises `IndexError` when nothing
matches; with `rand=False` it returns an empty list.

## Development

The project uses [uv](https://docs.astral.sh/uv/) with a `src/` layout:

```bash
uv sync --extra dev              # Create .venv and install dev tools
uv run pytest --cov=uagent       # Run the test suite with coverage
uv run ruff check .              # Lint
uv run ruff format .             # Format
uv run mypy                      # Type check
uv build                         # Build sdist and wheel
```

See [CHANGELOG.md](CHANGELOG.md) for release history.

## License

[MIT](LICENSE.txt)

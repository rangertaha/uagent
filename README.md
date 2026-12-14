# uagent

[![CI](https://github.com/rangertaha/uagent/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/uagent/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/uagent/coverage.json)](https://github.com/rangertaha/uagent/actions/workflows/pages.yml)
[![PyPI](https://img.shields.io/pypi/v/uagent)](https://pypi.org/project/uagent/)
[![Python versions](https://img.shields.io/pypi/pyversions/uagent)](https://pypi.org/project/uagent/)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/uagent/)
[![License](https://img.shields.io/github/license/rangertaha/uagent)](LICENSE.txt)

Get a random user agent string, or pick one from a category: browsers, mobile,
crawlers, libraries, link checkers and more. It bundles 10,844 user agents and
has no runtime dependencies.

## Installation

```bash
pip install uagent
```

Requires Python 3.12 or newer.

## Usage

Get a random user agent from all categories:

```python
from uagent import UserAgent

uas = UserAgent()
uas.random()
```

Pass a category to pick from that category only:

```python
uas = UserAgent("browsers")
uas.random()
```

An unknown category raises `ValueError`.

Count, list and search:

```python
uas = UserAgent()

uas.count()  # number of user agents in the category
uas.all()  # list of all user agents in the category
uas.search("Linux")  # a random user agent containing 'Linux'
uas.search("Linux", rand=False)  # all user agents containing 'Linux'
uas.browsers  # each category is also an attribute (list of strings)
```

`search()` raises `IndexError` when nothing matches. With `rand=False` it
returns an empty list.

Use it with requests:

```python
import requests
from uagent import UserAgent

uas = UserAgent("browsers")
requests.get("https://example.com", headers={"User-Agent": uas.random()})
```

## Categories

| Category        | Count |
|-----------------|-------|
| `browsers`      | 9371  |
| `mobile`        | 508   |
| `crawlers`      | 438   |
| `email_clients` | 217   |
| `libraries`     | 140   |
| `others`        | 60    |
| `link_checkers` | 34    |
| `offline`       | 33    |
| `validators`    | 17    |
| `consoles`      | 13    |
| `feed_readers`  | 13    |

## Development

The project uses [uv](https://docs.astral.sh/uv/):

```bash
uv sync --group dev
uv run pytest --cov
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run --extra docs sphinx-build -W -b html docs docs/_build/html
uv build
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## TODO

* Add user agents for current browser versions. Most of the bundled strings
  were added in 2014.

## License

[MIT](LICENSE.txt)

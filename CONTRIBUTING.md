# Contributing

Bug reports and pull requests are welcome.

## Development

The project uses [uv](https://docs.astral.sh/uv/). This creates `.venv` with
the package and the dev tools:

```sh
uv sync --group dev
```

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest --cov
uv run --extra docs sphinx-build -W -b html docs docs/_build/html
uv export --all-extras --all-groups --no-emit-project -o requirements-audit.txt
uv run pip-audit --strict --disable-pip --require-hashes -r requirements-audit.txt
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.

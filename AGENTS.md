# AGENTS.md

## Project

pecker-ml is the Python and ML side of the pecker project and the Python pilot repository for weaver V1 (the Pi configuration in `davidkutt/weaver-coding-agent`). For now it is a toolchain skeleton: one dependency-free module (`src/pecker_ml/stats.py`) with tests, so agents and quality gates have real code to work on. The ML stack is not chosen yet.

## Commands

| Purpose | Command |
| --- | --- |
| Install | `uv sync` |
| Check (lint, types, tests) | `uv run ruff check . && uv run pyright && uv run pytest -q` |
| Unit tests | `uv run pytest -q` |
| One test file | `uv run pytest -q tests/test_stats.py` |
| One test by name | `uv run pytest -q -k "name"` |
| Typecheck only | `uv run pyright` |
| Lint only | `uv run ruff check .` |
| Format | `uv run ruff format .` |

The check command is the quality gate (`.pi/gate.json`). It must pass before a task counts as done.

## Architecture rules

- Package code lives in `src/pecker_ml/` (src layout), tests in `tests/` as `test_<module>.py`.
- Modules are pure unless their name says otherwise: no network, filesystem or environment access in computation code.
- No runtime dependencies yet. Adding one, including ML libraries such as numpy, needs approval first; add it with `uv add`, never by editing `uv.lock`.
- Python 3.11 or newer.

## Code conventions

- Type hints on everything; pyright runs in `strict` mode and must stay clean. No `# type: ignore` or `# noqa` without a reason in the same comment.
- Formatting and import order follow `uv run ruff format .` and ruff's isort rules.
- Docstrings on public functions state behavior and errors.
- Tests are plain pytest functions with `assert`; use `pytest.approx` for floats and `pytest.raises(..., match=...)` for errors.

## Definition of done

1. Behavior change is covered by a test that failed before the change.
2. The check command passes.
3. No unrelated changes in the diff.
4. Public API changes are noted in the PR description.

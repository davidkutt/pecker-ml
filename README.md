# pecker-ml

Python and ML side of the pecker project. Currently a toolchain skeleton and the Python pilot repository for weaver V1.

```bash
uv sync
uv run ruff check . && uv run pyright && uv run pytest -q   # the quality gate
```

Working rules for coding agents and people are in [AGENTS.md](AGENTS.md). The quality gate command is in `.pi/gate.json`.

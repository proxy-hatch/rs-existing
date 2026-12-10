# Tests

`uv run pytest` runs this directory and `tools/greeting-tools/tests/`; `testpaths` in `pyproject.toml` lists both.

mypy checks this directory and requires a type on every function, so annotate each test `-> None`. `test_cli.py` calls `main` with an explicit `argv` list and reads its output with `capsys`.

Ruff's `S101` is ignored under both test folders, so tests use plain `assert`. pytest runs with `--strict-markers`, `--strict-config`, `xfail_strict` and `filterwarnings = ["error"]`: register each marker in `pyproject.toml` and fix each warning a test raises.

`[tests] unit` in `.rapid-ship/project.toml` is `tests/unit/**`, and no test matches it. Every test therefore counts as behavioural, so in Flight the owner merges any pull request that removes one.

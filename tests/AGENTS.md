# Tests

`uv run pytest` runs this directory and `tools/greeting-tools/tests/`; `testpaths` in `pyproject.toml` lists both.

mypy checks this directory and requires a type on every function, so annotate each test `-> None`. `test_cli.py` calls `main` with an explicit `argv` list and reads its output with `capsys`.

`[tests] unit` in `.rapid-ship/project.toml` is `tests/unit/**`, and no test matches it. Every test therefore counts as behavioural, so in Flight the owner merges any pull request that removes one.

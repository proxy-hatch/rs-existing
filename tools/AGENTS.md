# Tools

`devctl/` is this project's devctl, vendored by rapid-ship. Do not edit `devctl/devctl/`; `rapid-ship sync` replaces it. Add project verbs and check steps in `devctl/devctl_project/`.

The root `pyproject.toml` keeps `devctl/` out of the uv workspace, Ruff and deptry, because devctl is its own uv workspace. Keep those exclusions: without the workspace one, every `uv run --locked` check step is blocked.

`greeting-tools/` is the `greeting-tools` package, a uv workspace member that `rs-existing` depends on. Its `normalize_name` collapses runs of whitespace and capitalises each word. `uv run pytest` runs its tests in `greeting-tools/tests/`.

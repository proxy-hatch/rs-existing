# Source

`rs_existing` is the `rs-existing` command. `cli.py` holds all of it: `main` is the entry point that `pyproject.toml` registers, and `greet` builds the greeting.

`__init__.py` re-exports the names in `cli.__all__`. Add a new public name to that list to export it from the package.

`greet` takes the name from `greeting_tools.normalize_name`, which turns the default `world` into `World`. Change how names are tidied in `tools/greeting-tools`, described in [Tools](../tools/AGENTS.md).

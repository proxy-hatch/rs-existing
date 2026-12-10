# rs-existing

A small greeting CLI. It is a sample project for trying rapid-ship on an existing repository.
It has its own Ruff, mypy and pytest settings, a pre-commit configuration, a test workflow and the rapid-ship Kit.

## Run it

Run it with `uv run rs-existing [NAME]`, and its tests with `uv run pytest`. It needs uv and Python 3.12 or later.

## Check a change

`./devctl check` runs every check CI requires. Add `--tier fast` for the quick subset that the pre-commit hook runs. `./devctl doctor` reports the tools, settings and GitHub configuration this machine and repository lack.

Turn the pre-commit hook on in a clone with `git config core.hooksPath .githooks`. That replaces the hook that `.pre-commit-config.yaml` installs.

## Work on it

Agent instructions start at [AGENTS.md](AGENTS.md), which lists the commands, the directory guides and the Rules. The parts of the system and how data moves between them are in [ARCHITECTURE.md](ARCHITECTURE.md).

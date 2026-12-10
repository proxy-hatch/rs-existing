# rs-existing architecture

## Purpose and context

rs-existing is a small greeting command-line tool. `rs-existing [NAME]` prints `Hello, <Name>!`, and greets `World` when it gets no name. People use it as a sample project for trying rapid-ship on an existing repository. It needs Python 3.12 or later, takes one optional argument and keeps no state.

## Main parts

| Part | Where | What it does |
| --- | --- | --- |
| Command | `src/rs_existing/` | `cli.py` parses the optional name, builds the greeting with `greet` and prints it. The `rs-existing` script runs `main` from here. |
| Name tidying | `tools/greeting-tools/` | The `greeting-tools` package, a uv workspace member that `rs-existing` depends on. `normalize_name` collapses runs of whitespace and capitalises each word. It never imports `rs_existing`; the `contracts` check step enforces that. |

## How data moves

The name enters as the optional `NAME` argument of `main` in `cli.py`, which defaults to `world`. `greet` passes it to `greeting_tools.normalize_name` and wraps the result as `Hello, <Name>!`. `main` prints that line to standard output and returns exit code 0. Nothing is stored.

## Decisions

The decisions behind these parts are ADRs in `docs/adr/`. Link each ADR here when you add it.

## Work on the code

Start at [AGENTS.md](AGENTS.md). It lists the commands, the directory guides and the Rules. `./devctl check` runs every check CI requires.

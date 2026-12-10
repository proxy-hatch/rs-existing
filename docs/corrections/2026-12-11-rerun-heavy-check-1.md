---
date: 2026-12-11
by: human
source: session
category: rerun-heavy-check
rungs: [3]
prevention: Save the full check's output to a file on its first run, and read that file instead of running the check again until the tree changes.
status: open
---
During Setup the agent tried to run the full `./devctl check` a second time, although nothing had changed since the first run and that run's complete output was already saved in a file. The owner refused the run and told the agent to read the saved output and summarise each step from it. The full check is a heavy command.

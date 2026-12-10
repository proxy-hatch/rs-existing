---
date: 2026-12-10
by: human
source: session
category: unrecorded-app-command
rungs: [3]
prevention: "Record the IDs and slugs of Apps that already exist under [github] before running `rapid-ship app`, so that the command can only check them."
status: open
---
The agent handed the owner `rapid-ship app` to run while no App was recorded in `.rapid-ship/project.toml`, although the Keychain already held the Worker and Reviewer Apps. The owner refused it. With nothing recorded, the command could fall through to creating an App, and the owner creates or changes an App only on purpose. The owner told the agent to record the existing Apps first and then run the command itself. With both Apps recorded, the command only checks that their Keychain items exist.

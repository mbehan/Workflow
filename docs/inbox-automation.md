# Inbox automation pilot

Future Proof is the first project. Both triggers run the same read-only workflow in T3. The agent reads the inbox over Obsidian MCP and recommends at most one task. It leaves the note and checkout untouched. Scheduled triage may suggest an untagged task. Change-triggered triage looks only for `#ready`.

## Weekday check

Create a T3 scheduled task in the project for 09:00 on weekdays. Use a fresh session and a separate thread from your current chat. Give it the project's inbox path and ask it to skip completed, claimed, in-review and `#discuss` items. Ask for the suggested task, how to verify it and any unresolved decision. If the vault is unavailable, the run should report that. Disable the task in T3 to pause it.

## From iPhone edit to Mac trigger

Open the same iCloud vault in Obsidian on both devices. Keep Obsidian open on the Mac with the Local REST API plug-in active and the API key available in the user's macOS launch environment as `OBSIDIAN_API_KEY`. The Mac runner checks the inbox through the plug-in every 30 seconds. This reads the vault Obsidian has open and avoids granting a background process direct access to iCloud Drive. The agent still uses `vault_read` for triage.

The first check records a baseline. A newly ready item must appear in two consecutive checks before the runner sends a webhook. Edits to unrelated items produce no signal. The state survives restarts, so changes that synced while the Mac was asleep can be caught after wake. Timing depends on iCloud sync, the Mac being awake, and Obsidian having loaded the edit. The runner sends only `{"event":"inbox-ready"}`. T3 reads the actual item locally.

Create a second T3 task with a webhook trigger and the read-only prompt. Set it to consider only `#ready` and coalesce repeated signals for two minutes. T3 Connect must have remote access and task-run permission for the Mac. Save the webhook URL privately in `.local/inbox-trigger/future-proof.webhook` with file mode 600. The URL is a bearer credential. An HTTP 202 from the relay means it accepted the delivery. Check T3's delivery history and the agent's transcript to confirm that the task ran. [T3 webhook delivery](https://github.com/pingdotgg/t3code/discussions/14733)

Run the following from the Workflow checkout to install the local job after saving the webhook URL. It copies the runner to `.local` so switching Git branches doesn't interrupt the pilot.

```sh
python3 - <<'PY'
from pathlib import Path
import plistlib
import shutil
import sys

local = Path(".local/inbox-trigger").resolve()
hook = local / "future-proof.webhook"
if not hook.is_file() or hook.stat().st_mode & 0o077:
    raise SystemExit("Create the webhook file with mode 600 first.")
runner = local / "inbox-trigger.py"
shutil.copyfile("scripts/inbox-trigger.py", runner)
label = "com.mbehan.workflow.future-proof-inbox"
folder = Path.home() / "Library/LaunchAgents"
folder.mkdir(exist_ok=True)
with (folder / f"{label}.plist").open("xb") as file:
    plistlib.dump({
        "Label": label,
        "ProgramArguments": [sys.executable, str(runner), "Inboxes/Future Proof.md",
                             str(local / "future-proof-state.json"), str(hook)],
        "StartInterval": 30,
        "RunAtLoad": True,
        "StandardOutPath": str(local / "future-proof.log"),
        "StandardErrorPath": str(local / "future-proof.err.log"),
    }, file)
PY
launchctl bootstrap "gui/$(id -u)" "$HOME/Library/LaunchAgents/com.mbehan.workflow.future-proof-inbox.plist"
```

Check the job with `launchctl print "gui/$(id -u)/com.mbehan.workflow.future-proof-inbox"`. The first run should exit with code 0 and create the state file. Add a new unchecked `#ready` item from the iPhone. Check that the edit appears in Obsidian on the Mac, the runner logs one signal, and the T3 transcript shows the agent using `vault_read`. Repeat an unrelated edit to check it doesn't trigger another run. If the relay accepts the signal and no run appears, check the webhook delivery and Mac connection in T3. The weekday check remains available.

To pause the local runner, use `launchctl bootout "gui/$(id -u)/com.mbehan.workflow.future-proof-inbox"`. Disable the T3 tasks separately. To keep the runner paused across logins, move its plist out of `~/Library/LaunchAgents`. Rotate the webhook URL in T3 if it is exposed.

## Before enabling unattended pickup

First verify delivery from iPhone and review several triage reports. The next trial can explicitly allow one `#ready` item to be claimed using Obsidian's version token before any edits. Pick work with an observable check, use a separate checkout and leave the result on a review branch. Record blockers on the item. Keep the owner in charge of merging.

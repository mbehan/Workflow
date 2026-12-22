import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock


SPEC = importlib.util.spec_from_file_location(
    "inbox_trigger", Path(__file__).resolve().parents[1] / "scripts/inbox-trigger.py"
)
trigger = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(trigger)


class InboxTriggerTests(unittest.TestCase):
    def test_only_eligible_ready_checkboxes(self):
        note = (
            "## Ideas\n"
            "- [ ] Candidate #ready\n"
            "- [x] Finished #ready\n"
            "- [ ] Discussion #ready #discuss\n"
            "- [ ] Already claimed #ready · In progress on branch\n"
            "- [ ] Auth needed #ready · Blocked on branch\n"
            "- [ ] Needs decision #ready · **Blocked**\n"
            "## For review\n- [ ] Handed off #ready\n"
            "## Blocked\n- [ ] Waiting #ready\n"
            "## Ideas\n"
            "- [ ] Use the literal `#ready` tag\n"
            "- [ ] Subtag #ready/later\n"
            "```md\n- [ ] Code example #ready\n```\n"
            "## In review\n- [ ] Review #ready\n"
            "## Completed\n- [ ] Old #ready\n"
        )
        self.assertEqual(trigger.ready_items(note), trigger.ready_items("- [ ] Candidate #ready"))

    def test_baseline_settle_dedupe_and_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            note = Path(directory) / "inbox.md"
            state = Path(directory) / "state.json"
            send = Mock()
            note.write_text("- [ ] Existing #ready\n")
            trigger.check(note.read_text, state, send)
            send.assert_not_called()
            note.write_text(note.read_text() + "- [ ] New #ready\n")
            trigger.check(note.read_text, state, send)
            send.assert_not_called()
            send.side_effect = OSError("relay offline")
            with self.assertRaises(OSError):
                trigger.check(note.read_text, state, send)
            send.side_effect = None
            trigger.check(note.read_text, state, send)
            trigger.check(note.read_text, state, send)
            self.assertEqual(send.call_count, 2)

    def test_agent_status_update_does_not_send_another_signal(self):
        with tempfile.TemporaryDirectory() as directory:
            note = Path(directory) / "inbox.md"
            state = Path(directory) / "state.json"
            send = Mock()
            note.write_text("- [ ] Implement the example #ready\n")
            trigger.check(note.read_text, state, send)

            with note.open("w") as file:
                file.write("- [ ] Implement the example #ready · Blocked on `task/example`\n")
            for _ in range(2):
                trigger.check(note.read_text, state, send)
            send.assert_not_called()

            with note.open("a") as file:
                file.write("- [ ] Fix an independent issue #ready\n")
            for _ in range(2):
                trigger.check(note.read_text, state, send)
            send.assert_called_once()

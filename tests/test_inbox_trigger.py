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

    def test_manual_overrides_ready_until_removed(self):
        item = "- [ ] Prepare examples #ready"
        for suffix in (" #manual", " #manual #discuss"):
            self.assertEqual(trigger.ready_items(item + suffix), [])
        for suffix in ("", " `#manual`", " #manuals"):
            self.assertEqual(len(trigger.ready_items(item + suffix)), 1)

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

            for status in ("In progress", "Blocked", "In review"):
                note.write_text(f"- [ ] Implement the example #ready · {status} on `task/example`\n")
                for _ in range(2):
                    trigger.check(note.read_text, state, send)

            completed = (
                "## Completed\n### December\n"
                "- [x] Implement the example #ready · `task/example`\n"
                "  - [ ] Old subtask #ready\n"
            )
            note.write_text(completed)
            for _ in range(2):
                trigger.check(note.read_text, state, send)
            send.assert_not_called()

            note.write_text(completed + "## Ideas\n- [ ] Fix an independent issue #ready\n")
            for _ in range(2):
                trigger.check(note.read_text, state, send)
            send.assert_called_once()


    def test_transcripts_skip_legacy_empty_and_tagged_notes(self):
        def read(path, media_type):
            if media_type == "application/json":
                return '{"files":["new.md","old.txt","folder/","tagged.md","empty.md"]}'
            if path.endswith("old.txt") or path.endswith("folder/"):
                self.fail("Non-Markdown entry was read")
            return trigger.json.dumps({
                "content": "" if path.endswith("empty.md") else "An idea",
                "frontmatter": {"tags": ["triaged"]} if path.endswith("tagged.md") else {},
                "tags": [],
                "version": "v1",
            })

        self.assertEqual(trigger.untriaged_transcripts(read, "Captures"), {"Captures/new.md": "v1"})

    def test_transcripts_settle_retry_until_tagged_and_rearm_on_new_note(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory) / "transcripts.json"
            send = Mock()
            pending = {"first.md": "v1"}

            trigger.check_transcripts(lambda: pending, state, send, 0)
            send.assert_not_called()
            pending["first.md"] = "v2"
            trigger.check_transcripts(lambda: pending, state, send, 30)
            send.assert_not_called()
            trigger.check_transcripts(lambda: pending, state, send, 60)
            trigger.check_transcripts(lambda: pending, state, send, 630)
            send.assert_called_once()
            trigger.check_transcripts(lambda: pending, state, send, 660)
            self.assertEqual(send.call_count, 2)
            pending.clear()
            trigger.check_transcripts(lambda: pending, state, send, 690)
            pending["next.md"] = "v1"
            trigger.check_transcripts(lambda: pending, state, send, 720)
            self.assertEqual(send.call_count, 2)
            trigger.check_transcripts(lambda: pending, state, send, 750)
            self.assertEqual(send.call_count, 3)

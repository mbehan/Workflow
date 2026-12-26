from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "workflow"


class ProjectStarterTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "Example site"
        self.root.mkdir()
        self.git("init", "-b", "main")
        self.git("switch", "-c", "task/context")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def seed(self, *args, name="Example site", success=True):
        result = subprocess.run(
            [sys.executable, TOOL, "seed", self.root, name, *args],
            text=True, capture_output=True
        )
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        return result

    def test_preview_then_apply(self):
        self.assertIn("would create", self.seed().stdout)
        self.assertEqual(list(self.root.glob("*.md")), [])
        self.assertFalse((self.root / "docs").exists())
        self.seed("--apply")
        guide = (self.root / "AGENTS.md").read_text()
        self.assertIn("Inboxes/Example site.md", guide)
        self.assertIn("[decisions](docs/decisions.md)", guide)
        self.assertNotIn("{{", guide)
        for doc in ("decisions", "development", "now"):
            self.assertTrue((self.root / "docs" / (doc + ".md")).is_file())

    def test_skip_decisions_preview_and_apply(self):
        preview = self.seed("--skip-decisions").stdout
        self.assertNotIn("docs/decisions.md", preview)
        self.assertIn("would create AGENTS.md", preview)
        self.seed("--skip-decisions", "--apply")
        self.assertFalse((self.root / "docs/decisions.md").exists())
        guide = (self.root / "AGENTS.md").read_text()
        self.assertIn("living spec", guide)
        self.assertNotIn("docs/decisions.md", guide)
        self.assertNotIn("{{", guide)
        for doc in ("development", "now"):
            self.assertTrue((self.root / "docs" / (doc + ".md")).is_file())

    def test_skip_decisions_preserves_existing_log_and_guide(self):
        self.seed("--apply")
        log = self.root / "docs/decisions.md"
        log.write_text("Existing decisions")
        guide = self.root / "AGENTS.md"
        original = guide.read_text()
        self.seed("--skip-decisions", "--apply")
        self.assertEqual(log.read_text(), "Existing decisions")
        self.assertEqual(guide.read_text(), original)

    def test_existing_guides_and_repeated_runs(self):
        existing = self.root / "AGENTS.md"
        existing.write_text("custom")
        self.seed("--apply", name="example.com")
        handoff = self.root / "docs/now.md"
        handoff.write_text("already started")
        self.seed("--apply")
        self.assertEqual(existing.read_text(), "custom")
        self.assertEqual(handoff.read_text(), "already started")

    def test_requires_review_branch(self):
        for branch in ("main", "master", "develop"):
            self.git("switch", "-c", branch)
            self.seed()
            self.seed("--apply", "--base", "develop", success=False)
            self.assertFalse((self.root / "AGENTS.md").exists())

    def test_honours_remote_default(self):
        self.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/task/context")
        self.seed("--apply", success=False)

    def test_rejects_misrouted_inboxes(self):
        for name in ("../outside", "General", "general", "bad\nname", ""):
            self.seed("--apply", name=name, success=False)

    def test_no_writes_through_symlinks(self):
        (self.root / "docs").symlink_to(self.root.parent)
        self.seed("--apply", success=False)
        self.assertFalse((self.root.parent / "now.md").exists())
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_requires_checkout_root(self):
        self.root = self.root.parent
        self.seed("--apply", success=False)

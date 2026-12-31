"""Run from the repository root with python test_import_codex_skills.py."""
from pathlib import Path
import shutil
import uuid
import unittest
from unittest.mock import patch

import import_codex_skills as bridge


class ImportTests(unittest.TestCase):
    def setUp(self):
        root = Path.cwd() / ("test-import-" + uuid.uuid4().hex)
        root.mkdir()
        self.addCleanup(shutil.rmtree, root)
        self.src = root / "example"
        self.dest = root / "skills"
        self.src.mkdir()
        (self.src / "SKILL.md").write_text("---\nname: example\ndescription: Example\n---\nBody\n")
        (self.src / "guide.md").write_text("Source")
        mock = patch.object(bridge, "sources", return_value={"example": self.src})
        mock.start()
        self.addCleanup(mock.stop)

    def test_preview_repeat_and_local_edits(self):
        bridge.install("antigravity", self.dest, False)
        self.assertFalse(self.dest.exists())
        for _ in range(2):
            self.assertTrue(bridge.install("antigravity", self.dest, True))
        guide = self.dest / "example/guide.md"
        self.assertEqual(guide.read_text(), "Source")
        guide.write_text("Local")
        self.assertFalse(bridge.install("antigravity", self.dest, True))
        self.assertEqual(guide.read_text(), "Local")

    def test_invalid_name(self):
        (self.src / "SKILL.md").write_text("---\nname: wrong\ndescription: Example\n---\nBody")
        with self.assertRaises(ValueError):
            bridge.install("antigravity", self.dest, True)
        self.assertFalse(self.dest.exists())

    def test_failed_copy(self):
        with patch.object(bridge.shutil, "copy2", side_effect=OSError):
            with self.assertRaises(OSError):
                bridge.install("antigravity", self.dest, True)
        self.assertFalse((self.dest / "example").exists())


if __name__ == "__main__":
    unittest.main()

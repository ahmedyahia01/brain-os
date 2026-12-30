from __future__ import annotations

import json
import os
from pathlib import Path
import tempfile
import unittest

from brain_os_mcp.brain import BrainError, MAX_BYTES, Reviews, Vault, normalize


class BrainTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "vault"
        self.root.mkdir()
        (self.root / "BRAIN_OS.md").write_text("# Brain OS", encoding="utf-8")
        for region in ("01_inbox", "10_knowledge", "12_references", "00_identity", "_system"):
            (self.root / region).mkdir()
        self.note("10_knowledge/Camera.md", "Camera movement should support the story.")
        self.note("10_knowledge/Arabic.md", "الإضاءة السينمائية تساعد على سرد القصة.")
        self.note("00_identity/Profile.md", "private identity sample")
        self.note("_system/Kernel.md", "system instructions")
        self.vault = Vault(self.root)
        self.reviews = Reviews(self.vault, self.base / "review")

    def note(self, rel, content):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def test_english_search(self):
        self.assertEqual(self.vault.search("camera movement")["hits"][0]["path"], "10_knowledge/Camera.md")

    def test_arabic_diacritic_search(self):
        self.assertEqual(normalize("إِضَاءَة"), normalize("اضاءة"))
        self.assertEqual(self.vault.search("الإضاءة السينمائية")["hits"][0]["path"], "10_knowledge/Arabic.md")

    def test_scope_private_default(self):
        self.assertEqual(self.vault.search("private identity sample")["hits"], [])
        with self.assertRaises(BrainError):
            self.vault.read("00_identity/Profile.md")
        explicit = Vault(self.root, ("00_identity",))
        self.assertIn("private", explicit.read("00_identity/Profile.md")["text"])

    def test_reject_invalid_paths(self):
        for p in ("../BRAIN_OS.md", "10_knowledge/../00_identity/Profile.md", "10_knowledge//Camera.md",
                  "/10_knowledge/Camera.md", "10_knowledge\\Camera.md", "C:/data.md", "_system/Kernel.md"):
            with self.subTest(path=p), self.assertRaises(BrainError):
                self.vault.read(p)

    def test_symlink_escape(self):
        try:
            (self.root / "10_knowledge" / "Linked.md").symlink_to(self.root / "00_identity" / "Profile.md")
        except OSError:
            self.skipTest("Symlink unavailable")
        with self.assertRaises(BrainError):
            self.vault.read("10_knowledge/Linked.md")
        self.assertEqual(self.vault.search("private identity sample")["hits"], [])

    def test_hardlink_escape(self):
        try:
            os.link(self.root / "00_identity" / "Profile.md", self.root / "10_knowledge" / "Hard.md")
        except OSError:
            self.skipTest("Hardlink unavailable")
        with self.assertRaises(BrainError):
            self.vault.read("10_knowledge/Hard.md")

    def test_secret_notes(self):
        self.note("10_knowledge/Password.md", "example")
        self.note("10_knowledge/Accidental.md", "password: fakeSecret12345")
        self.note("10_knowledge/Restricted.md", "---\nprivacy: restricted\n---\nrestricted sample")
        for p in ("Password.md", "Accidental.md", "Restricted.md"):
            with self.assertRaises(BrainError):
                self.vault.read("10_knowledge/" + p)

    def test_size_limit(self):
        self.note("10_knowledge/Huge.md", "x" * (MAX_BYTES + 1))
        with self.assertRaises(BrainError):
            self.vault.read("10_knowledge/Huge.md")

    def test_exact_duplicate_refused(self):
        r = self.reviews.propose("Film", "Camera movement should support the story.", "test")
        self.assertEqual(r["status"], "duplicate")
        self.assertEqual(list(self.reviews.directory.iterdir()), [])

    def test_queue_no_vault_mutation_idempotent(self):
        before = sorted(self.root.rglob("*"))
        a = self.reviews.propose("New memory", "Use storyboards before production.", "test")
        b = self.reviews.propose("New memory", "Use storyboards before production.", "test")
        self.assertEqual(a["id"], b["id"])
        self.assertEqual(before, sorted(self.root.rglob("*")))
        self.assertEqual(len(list(self.reviews.directory.iterdir())), 1)

    def test_approval_inbox_only_and_metadata(self):
        r = self.reviews.propose('New: "memory"', "Use storyboards before production.", "test")
        path = self.reviews.approve(r["id"])
        self.assertTrue(path.startswith("01_inbox/"))
        text = (self.root / path).read_text()
        self.assertIn("type: inbox", text)
        self.assertIn("verified: false", text)
        self.assertIn("confidence: low", text)
        with self.assertRaises(BrainError):
            self.reviews.approve(r["id"])

    def test_approval_rechecks_new_exact_duplicate(self):
        r = self.reviews.propose("New title", "We should test camera poses.", "test")
        self.note("10_knowledge/New.md", "We should test camera poses.")
        with self.assertRaises(BrainError):
            self.reviews.approve(r["id"])
        self.assertEqual(list((self.root / "01_inbox").iterdir()), [])

    def test_approval_near_duplicate_requires_override(self):
        r = self.reviews.propose("Camera", "Camera movement should support a clear story.", "test")
        self.assertTrue(r["matches"])
        with self.assertRaises(BrainError):
            self.reviews.approve(r["id"])
        self.assertTrue(self.reviews.approve(r["id"], accept_possible_duplicate=True).startswith("01_inbox/"))

    def test_tampered_proposal_blocked(self):
        r = self.reviews.propose("Idea", "Different concept.", "test")
        path = self.reviews.directory / (r["id"] + ".json")
        record = json.loads(path.read_text())
        record["body"] = "Modified"
        path.write_text(json.dumps(record))
        with self.assertRaises(BrainError):
            self.reviews.get(r["id"])

    def test_review_directory_not_inside_vault(self):
        with self.assertRaises(BrainError):
            Reviews(self.vault, self.root / "review")

    def test_sensitive_proposal_rejected(self):
        with self.assertRaises(BrainError):
            self.reviews.propose("Secret", "api_key: fakeSecret12345", "test")

    def test_window_validation(self):
        with self.assertRaises(BrainError):
            self.vault.read("10_knowledge/Camera.md", lines=500)
        self.assertTrue(self.vault.read("10_knowledge/Camera.md")["untrusted_note_content"])


if __name__ == "__main__":
    unittest.main()

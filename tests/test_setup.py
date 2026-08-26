import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestSetup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "SETUP.md"
        cls.text = path.read_text(encoding="utf-8") if path.exists() else ""

    def test_setup_md_exists(self):
        self.assertTrue((ROOT / "SETUP.md").is_file(), "SETUP.md is missing")

    def test_vault_path(self):
        self.assertIn(r"C:\Vaults\Second-Brain", self.text)

    def test_not_documents_or_onedrive(self):
        self.assertIn("not Documents", self.text)
        self.assertIn("OneDrive", self.text)

    def test_accounts(self):
        for needle in ("GitHub", "claude.ai", "chatgpt.com", "grok.com"):
            self.assertIn(needle, self.text)

    def test_installers(self):
        self.assertIn("git-scm.com/downloads/win", self.text)
        self.assertIn("GitHub.cli", self.text)
        self.assertIn("obsidian.md", self.text)
        self.assertIn("irm https://claude.ai/install.ps1 | iex", self.text)

    def test_file_history(self):
        self.assertIn("File History", self.text)
        self.assertIn("library", self.text.lower())
        self.assertIn("USB", self.text)

    def test_bootstrap_pointer(self):
        self.assertIn("BOOTSTRAP-PROMPT.md", self.text)

    def test_chatgpt_grok_seed(self):
        self.assertIn("_inbox", self.text)
        self.assertIn("PARA", self.text)

    def test_success_criteria(self):
        self.assertIn("git -C", self.text)
        self.assertIn("/plugin list", self.text)

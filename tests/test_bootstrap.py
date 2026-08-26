import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestBootstrap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "BOOTSTRAP-PROMPT.md"
        cls.text = path.read_text(encoding="utf-8") if path.exists() else ""
        cls.lower = cls.text.lower()

    def test_bootstrap_md_exists(self):
        self.assertTrue(
            (ROOT / "BOOTSTRAP-PROMPT.md").is_file(),
            "BOOTSTRAP-PROMPT.md is missing",
        )

    def test_vault_path(self):
        self.assertIn(r"C:\Vaults\Second-Brain", self.text)

    def test_para_folders(self):
        for folder in (
            "_inbox",
            "02_Projects",
            "03_Areas",
            "04_Resources",
            "05_Archive",
        ):
            self.assertIn(folder, self.text)

    def test_agent_files(self):
        self.assertIn("CLAUDE.md", self.text)
        self.assertIn("AGENTS.md", self.text)
        self.assertIn(".gitignore", self.text)

    def test_gitignore_entries(self):
        self.assertIn("workspace.json", self.text)
        self.assertIn(".trash", self.text)
        self.assertIn("Thumbs.db", self.text)

    def test_git_and_github(self):
        self.assertIn("git init", self.text)
        self.assertIn("gh auth login", self.text)
        self.assertIn("gh repo create second-brain --private", self.text)
        self.assertIn("gh issue create", self.text)
        self.assertIn("Inbox dump", self.text)
        self.assertIn("Voice", self.text)

    def test_commands_copied_from_public_repo(self):
        self.assertIn("MichaelRDionne/claude-commands", self.text)
        for name in (
            "lacuna.md",
            "low-then-rev.md",
            "redteam.md",
            "sidecar.md",
            "tidy.md",
            "vet-repo.md",
        ):
            self.assertIn(name, self.text)

    def test_does_not_install_captain(self):
        self.assertIn("captain.md", self.lower)
        self.assertRegex(
            self.text,
            r"(?i)do not copy.*captain\.md|not copy captain\.md|skip captain\.md",
        )

    def test_does_not_ship_clinic_or_legal_skills(self):
        for banned in (
            "ehr-kickoff",
            "ehr-closeout",
            "entity-cleanup",
            "clinical-agent-skills",
            "practice-site-pass",
        ):
            self.assertNotIn(banned, self.lower)

    def test_onedrive_and_sync_warning(self):
        self.assertIn("OneDrive", self.text)
        self.assertIn("Obsidian Sync", self.text)

    def test_plugin_install_lines(self):
        self.assertIn(
            "/plugin install superpowers@claude-plugins-official", self.text
        )
        self.assertIn(
            "/plugin install elements-of-style@claude-plugins-official",
            self.text,
        )

# Windows second-brain starter Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish a public GitHub repo Michael can open tomorrow that contains a click list he drives and one Claude Code paste that builds the friend's Windows second brain.

**Architecture:** Two markdown files are the product. `SETUP.md` is the sitting order. `BOOTSTRAP-PROMPT.md` is pasted verbatim into Claude Code after `C:\Vaults\Second-Brain` exists. Stdlib unittest checks both files for the spec's required strings so a later edit cannot drop File History, sneak in `captain.md`, or move the vault into Documents.

**Tech Stack:** Markdown, Python 3 stdlib unittest, git, GitHub (`gh repo create --public`).

**Spec:** `docs/superpowers/specs/2026-08-26-windows-second-brain-starter-design.md`

## Global Constraints

- Vault path is `C:\Vaults\Second-Brain` — not Documents, not Desktop, not OneDrive.
- Private repo `second-brain` lives on the friend's new GitHub account, not MichaelRDionne.
- File History to the USB drive is the Time Machine analog; File History only covers Libraries, so `C:\Vaults` must be added to a library.
- Claude Code is the only file-writing agent on day 1. ChatGPT and Grok are web apps.
- Skills: Superpowers + Elements of Style plugins; copy six commands from `MichaelRDionne/claude-commands`. Spec listed `spawn.md` and `plain.md`; those files are not in the public repo. Copy the public six minus captain: `lacuna.md`, `low-then-rev.md`, `redteam.md`, `sidecar.md`, `tidy.md`, `vet-repo.md`. Do not copy `captain.md`.
- Do not ship ehr-kickoff, ehr-closeout, entity-cleanup, practice-site-pass, or clinical-agent-skills.
- No git-dir split, no Task Scheduler autocommit, no age/rclone, no Obsidian Sync, no WSL, no Node, no API keys.
- Friend never clones this kit repo. Michael opens it and drives.

## File map

- Create: `tests/test_setup.py` — asserts `SETUP.md` contains the sitting contract.
- Create: `tests/test_bootstrap.py` — asserts `BOOTSTRAP-PROMPT.md` contains the vault/git/skills contract and excludes captain-as-install.
- Create: `SETUP.md` — Michael's click list.
- Create: `BOOTSTRAP-PROMPT.md` — one paste for Claude Code.
- Create: `README.md` — what this repo is, pointer to the two files.
- Create: `LICENSE` — MIT, matching `claude-commands`.

---

### Task 1: Setup.md contract tests

**Files:**
- Create: `tests/test_setup.py`

**Interfaces:**
- Consumes: nothing.
- Produces: `tests/test_setup.py` with `TestSetup` methods listed below. Later tasks must keep every asserted substring in `SETUP.md`.

- [ ] **Step 1: Write the failing test**

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest tests.test_setup -v`

Expected: FAIL on `test_setup_md_exists` (SETUP.md is not there yet).

- [ ] **Step 3: Commit the test**

```bash
git add tests/test_setup.py
git commit -m "test: add SETUP.md sitting-contract checks"
```

---

### Task 2: SETUP.md

**Files:**
- Create: `SETUP.md`
- Test: `tests/test_setup.py`

**Interfaces:**
- Consumes: asserted substrings from Task 1.
- Produces: `SETUP.md` at repo root. Task 4's README links to this exact filename.

- [ ] **Step 1: Write SETUP.md with this exact body**

```markdown
# Windows second-brain sitting

Michael drives. The friend watches. Do not skip File History.

This file is the click list. The paste is `BOOTSTRAP-PROMPT.md`.

## 0. Before you sit down

- USB drive in the bag.
- This repo open on your phone or laptop.
- `BOOTSTRAP-PROMPT.md` ready to copy.
- He has email access for GitHub, Anthropic, OpenAI, and xAI.

## 1. Accounts (browser)

Create them in this order. Stay logged in.

1. GitHub: https://github.com/signup — 2FA on. Write down the username.
2. Claude Pro ($20): https://claude.ai — this is the same account Claude Code will use. No API key.
3. ChatGPT Plus ($20): https://chatgpt.com
4. Grok ($20): https://grok.com

## 2. Installers

Git for Windows: https://git-scm.com/downloads/win — next/next/next is fine.

GitHub CLI, in PowerShell:

```powershell
winget install --id GitHub.cli -e --source winget
```

If winget is missing, install the MSI from https://cli.github.com.

Obsidian: https://obsidian.md — install. Do not create a vault yet.

Close the terminal after Git and `gh` install. Open a new PowerShell.

## 3. Claude Code

PowerShell, not CMD. Prompt should look like `PS C:\Users\...`.

```powershell
irm https://claude.ai/install.ps1 | iex
```

If it refuses to run scripts:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
irm https://claude.ai/install.ps1 | iex
```

Close the terminal. Open a new one. Run `claude`. Log in with the Claude Pro account from step 1.

## 4. Vault folder

Create `C:\Vaults\Second-Brain` — not Documents, not Desktop, not OneDrive.

File Explorer → This PC → C: → New folder `Vaults` → inside it, New folder `Second-Brain`.

Open Obsidian → **Open folder as vault** → `C:\Vaults\Second-Brain`.

If OneDrive offers to back up this folder, decline.

## 5. Bootstrap

```powershell
cd C:\Vaults\Second-Brain
claude
```

Paste the entire contents of `BOOTSTRAP-PROMPT.md`. Let it run. If it stops for `gh auth login`, finish the browser login, then tell it to continue the git remote and issues only.

After it finishes, in that same Claude Code session run:

```
/plugin install superpowers@claude-plugins-official
/plugin install elements-of-style@claude-plugins-official
```

Quit Claude Code. Start it again in `C:\Vaults\Second-Brain` so the plugins load. Confirm with `/plugin list`.

## 6. File History (USB)

Plug in the USB drive.

Control Panel → System and Security → File History → Select drive → pick the USB → Turn on.

File History only backs up Libraries. The vault is not in Documents, so add it:

1. File Explorer → `C:\Vaults`
2. Right-click → Show more options → Include in library → Create new library named `Vaults` (or add to Documents if that is the only option and Documents is not OneDrive).
3. File History → Run now.

Advanced settings: save copies every hour; keep saved versions until space is needed.

## 7. ChatGPT and Grok

In each web app, first message:

```
I keep notes in a local Obsidian vault. You cannot see those files. Reply in markdown I can save. I will drop your output into _inbox myself. Ask before assuming folder names. I use PARA: _inbox, 02_Projects, 03_Areas, 04_Resources, 05_Archive.
```

They stay web apps. Claude Code is the only thing that writes files.

## 8. Done when every row is true

- Obsidian opens `C:\Vaults\Second-Brain` and shows `_inbox`, `02_Projects`, `03_Areas`, `04_Resources`, `05_Archive`.
- PowerShell: `git -C C:\Vaults\Second-Brain remote -v` shows `origin` on *his* GitHub, repo `second-brain`, private.
- That repo has two issues: Inbox dump, Voice.
- `/plugin list` shows Superpowers and Elements of Style.
- `C:\Vaults\Second-Brain\.claude\commands\` has `lacuna.md`, `low-then-rev.md`, `redteam.md`, `sidecar.md`, `tidy.md`, `vet-repo.md`. It does not have `captain.md`.
- File History is on, USB selected, `C:\Vaults` is in a library, a backup has run.
- ChatGPT and Grok each have one seed-prompt chat.

If a row fails, fix that row before you leave.
```

- [ ] **Step 2: Run tests and make sure they pass**

Run: `python3 -m unittest tests.test_setup -v`

Expected: all PASS.

- [ ] **Step 3: Commit**

```bash
git add SETUP.md tests/test_setup.py
git commit -m "docs: add Windows sitting click list"
```

---

### Task 3: Bootstrap prompt contract tests

**Files:**
- Create: `tests/test_bootstrap.py`

**Interfaces:**
- Consumes: nothing from Task 2 except that the repo exists.
- Produces: `tests/test_bootstrap.py` with `TestBootstrap` methods. Task 4 must keep every asserted substring in `BOOTSTRAP-PROMPT.md`.

- [ ] **Step 1: Write the failing test**

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest tests.test_bootstrap -v`

Expected: FAIL on `test_bootstrap_md_exists`.

- [ ] **Step 3: Commit the test**

```bash
git add tests/test_bootstrap.py
git commit -m "test: add bootstrap prompt contract checks"
```

---

### Task 4: BOOTSTRAP-PROMPT.md

**Files:**
- Create: `BOOTSTRAP-PROMPT.md`
- Test: `tests/test_bootstrap.py`

**Interfaces:**
- Consumes: asserted substrings from Task 3.
- Produces: `BOOTSTRAP-PROMPT.md` at repo root. This is the entire paste. Do not wrap it in extra commentary outside the fenced body below; the file starts with the heading and is what Michael copies.

- [ ] **Step 1: Write BOOTSTRAP-PROMPT.md with this exact body**

````markdown
# Bootstrap prompt — paste into Claude Code at C:\Vaults\Second-Brain

You are setting up a personal Obsidian vault on Windows. Do the work. Do not explain the theory.

Working directory is `C:\Vaults\Second-Brain`. If it is not, stop.

## Rules

- This is his personal vault. Not a clinic. Not my (Michael's) machine.
- Confirm before deletes or anything leaving this folder except the private GitHub repo you will create.
- Never move this folder into OneDrive. Never enable Obsidian Sync.
- Do not copy `captain.md`. Do not install ehr-kickoff, ehr-closeout, entity-cleanup, practice-site-pass, or anything clinical.

## 1. Folders and ignore file

Create these directories if missing:

- `_inbox`
- `02_Projects`
- `03_Areas`
- `04_Resources`
- `05_Archive`
- `.claude/commands`

Write `.gitignore` with exactly:

```
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.trash/
Thumbs.db
.DS_Store
```

Put a `.gitkeep` in each empty PARA folder and `_inbox` so git tracks them.

## 2. CLAUDE.md

Ask once: his name, as he wants it written in the vault (first name is enough). Then write `CLAUDE.md`:

```markdown
# CLAUDE.md

This is NAME's personal Obsidian vault. Read this file before acting.

## Layout

- `_inbox/` — drops land here. File them out after a successful drop. Do not leave finished notes here.
- `02_Projects/` — active projects with an end date.
- `03_Areas/` — standing areas of life (health, money, home, work).
- `04_Resources/` — reference.
- `05_Archive/` — dead projects and cold notes.

## Rules

- Confirm before deletes, renames, or anything leaving this machine.
- Never move this folder into OneDrive. Never enable Obsidian Sync.
- The git remote is the private GitHub repo `second-brain` on his account. Commit when a coherent unit of work is done.
- ChatGPT and Grok cannot see these files. If he pastes their output, it belongs in `_inbox/` first.
```

Replace NAME with the name he gave you.

## 3. AGENTS.md

Write `AGENTS.md` with the same contract as CLAUDE.md (same layout, same rules), titled `AGENTS.md`. Codex is not installed today; the file is for later.

## 4. README.md in the vault

Write a short `README.md`: this is a personal Obsidian vault; open the folder in Obsidian; Claude Code is the file-writing agent; backup is GitHub plus Windows File History to a USB drive.

## 5. Commands from the public kit

Download these six files from `https://raw.githubusercontent.com/MichaelRDionne/claude-commands/main/commands/` into `.claude/commands/`:

- `lacuna.md`
- `low-then-rev.md`
- `redteam.md`
- `sidecar.md`
- `tidy.md`
- `vet-repo.md`

Do not copy `captain.md`. If a download pulls `captain.md`, delete it.

PowerShell example:

```powershell
$dest = ".claude\commands"
$base = "https://raw.githubusercontent.com/MichaelRDionne/claude-commands/main/commands"
foreach ($f in @(
  "lacuna.md",
  "low-then-rev.md",
  "redteam.md",
  "sidecar.md",
  "tidy.md",
  "vet-repo.md"
)) {
  Invoke-WebRequest -UseBasicParsing "$base/$f" -OutFile (Join-Path $dest $f)
}
```

## 6. Git and GitHub

```powershell
git init
git add -A
git commit -m "Initial vault"
gh auth status
```

If `gh` is not logged in, stop and tell the operator to run `gh auth login` (GitHub.com, HTTPS, login with browser). Wait. Then continue:

```powershell
gh repo create second-brain --private --source=. --remote=origin --push
```

If the repo name is taken, use `second-brain-vault` and say so.

Create two issues:

```powershell
gh issue create --title "Inbox dump" --body "Paste whatever is in your head this week into _inbox as markdown files. Then ask Claude Code to file those notes into PARA (02_Projects, 03_Areas, 04_Resources, 05_Archive). Do not leave finished notes in _inbox."

gh issue create --title "Voice" --body "Write about 10 lines in CLAUDE.md for how you want the agent to talk (direct, blunt, short, jokes ok or not, when to push back). Commit that change."
```

## 7. Print this and stop

Print a checklist for the operator. Do not mark File History done; they have to click it.

```
BOOTSTRAP DONE
- vault files written
- six commands in .claude/commands (no captain.md)
- private GitHub repo pushed
- two issues opened

YOU STILL DO BY HAND
1. In this Claude Code session:
   /plugin install superpowers@claude-plugins-official
   /plugin install elements-of-style@claude-plugins-official
   Then quit and start claude again in C:\Vaults\Second-Brain
   Confirm with /plugin list
2. Plug in the USB. Control Panel → File History → Select drive → Turn on.
   Add C:\Vaults to a library so File History actually backs it up. Run now.
3. ChatGPT and Grok: paste the seed from SETUP.md once each.
```
````

- [ ] **Step 2: Run tests and make sure they pass**

Run: `python3 -m unittest tests.test_bootstrap tests.test_setup -v`

Expected: all PASS.

- [ ] **Step 3: Commit**

```bash
git add BOOTSTRAP-PROMPT.md tests/test_bootstrap.py
git commit -m "docs: add Claude Code bootstrap paste"
```

---

### Task 5: README and license

**Files:**
- Create: `README.md`
- Create: `LICENSE`

**Interfaces:**
- Consumes: filenames `SETUP.md` and `BOOTSTRAP-PROMPT.md` from Tasks 2 and 4.
- Produces: root README that states this repo is the sitting kit, not the friend's vault.

- [ ] **Step 1: Write README.md**

```markdown
# windows-second-brain-starter

Sitting kit for a green Windows setup: Obsidian vault, Claude Code, private GitHub, File History to a USB drive.

This repo is not the vault. The vault is a **private** repo named `second-brain` on the friend's GitHub account, created during the sitting.

## Tomorrow

1. Open [SETUP.md](SETUP.md). Drive it in order.
2. When SETUP says to paste, paste [BOOTSTRAP-PROMPT.md](BOOTSTRAP-PROMPT.md) into Claude Code at `C:\Vaults\Second-Brain`.

## What this is not

Not a clone of a Mac Time Machine / launchd / encrypted-bundle stack. Day 1 is GitHub (offsite git) plus Windows File History (USB). No Obsidian Sync. No OneDrive on the vault folder.

Commands come from [claude-commands](https://github.com/MichaelRDionne/claude-commands) minus `/captain`. Skills plugins: Superpowers and Elements of Style.
```

- [ ] **Step 2: Write LICENSE**

MIT. Copyright line: `Copyright (c) 2026 Michael R Dionne`. Body is the standard MIT permission text (same as `MichaelRDionne/claude-commands` LICENSE).

- [ ] **Step 3: Run the full test suite**

Run: `python3 -m unittest discover -s tests -v`

Expected: all PASS.

- [ ] **Step 4: Commit**

```bash
git add README.md LICENSE
git commit -m "docs: add kit README and MIT license"
```

---

### Task 6: Publish the public repo

**Files:**
- Modify: git remotes only. No content change unless tests failed.

**Interfaces:**
- Consumes: all files from Tasks 1–5 on `main`.
- Produces: `https://github.com/MichaelRDionne/windows-second-brain-starter` public, default branch `main`.

- [ ] **Step 1: Rename branch to main if needed**

```bash
git branch -m main
```

- [ ] **Step 2: Create the public repo and push**

```bash
gh repo create MichaelRDionne/windows-second-brain-starter --public --source=. --remote=origin --push --description "Sitting kit: Windows Obsidian vault, Claude Code bootstrap, private GitHub, File History to USB."
```

- [ ] **Step 3: Verify**

```bash
gh repo view MichaelRDionne/windows-second-brain-starter --web=false
git ls-remote --exit-code origin refs/heads/main
```

Expected: repo exists, visibility PUBLIC, `main` is on the remote, `SETUP.md` and `BOOTSTRAP-PROMPT.md` are at the root.

Do not add the friend's private vault as a submodule. Do not make this repo private.

---

## Spec coverage (self-review)

| Spec section | Task |
| --- | --- |
| Day-1 sequence (accounts → installers → Claude Code → vault folder → paste → File History → web AIs) | Task 2 SETUP.md |
| Vault tree PARA + CLAUDE.md + AGENTS.md + .gitignore | Task 4 BOOTSTRAP-PROMPT.md |
| Git inside vault, private `second-brain`, two issues | Task 4 |
| Skills: Superpowers, Elements of Style, six commands, no captain | Task 4 + Task 2 step 5 |
| ChatGPT/Grok seed | Task 2 section 7 (text also asserted) |
| Deliverable public repo with SETUP + BOOTSTRAP | Task 6 |
| Failure points (execution policy, PATH, gh login, File History library, OneDrive) | Task 2 |
| Success criteria | Task 2 section 8 |
| spawn.md/plain.md vs public sidecar.md/tidy.md | Global Constraints + Tasks 2 and 4 |

No placeholders. Tests are real unittest files with the asserted strings copied into the markdown tasks.

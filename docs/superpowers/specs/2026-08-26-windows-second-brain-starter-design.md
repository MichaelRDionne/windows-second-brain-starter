# Windows second-brain starter — design

Date: 2026-08-26
Status: draft, awaiting review
Owner: Michael Dionne
Audience: Michael, sitting with a green Windows friend tomorrow

## Goal

In one sitting, give the friend a personal Obsidian vault that behaves like Michael's second brain: markdown on disk, git history, a private GitHub remote, and an external-drive backup. Claude Code is the agent that writes files. ChatGPT and Grok are web apps that produce markdown he drops into `_inbox` himself.

## Constraints locked in this session

- Month-1 use: personal second brain (notes, writing, research, life admin).
- He has no GitHub account yet. The vault repo is private under his new account, not under MichaelRDionne.
- External USB drive will be present. Windows File History is the Time Machine analog.
- He is green: browser and installers only. Michael drives. One paste into Claude Code does the vault work.
- Starter content: two learn-the-system GitHub issues, not a document import.
- Skills: curated beginner pack. No clinic, legal, PHI, practice, or `/captain`.
- Kit lives as public repo `MichaelRDionne/windows-second-brain-starter`. Friend does not clone it. Michael opens it on his phone or laptop and drives.

## Out of scope (day 1)

- git-dir split (`GIT_DIR` outside the vault)
- 15-minute autocommit / Task Scheduler
- age / rclone / encrypted git bundles
- Obsidian Sync
- OneDrive as the backup
- WSL, Node, Python
- ChatGPT filesystem connector, Codex CLI, Grok CLI
- Community Obsidian plugins (Dataview, etc.)
- Firecrawl, Context7, GitHub Claude plugin, API keys
- `captain.md`, `ehr-kickoff`, `ehr-closeout`, `entity-cleanup`, `practice-site-pass`, clinical-agent-skills

Those are month-2 options if he actually uses the vault.

## Architecture

Two repos, one sitting.

1. **Public kit** (`MichaelRDionne/windows-second-brain-starter`): `SETUP.md` (click list Michael drives) and `BOOTSTRAP-PROMPT.md` (paste into Claude Code). This spec lives under `docs/superpowers/specs/`.
2. **Private vault** (friend's GitHub, `second-brain`): the Obsidian vault at `C:\Vaults\Second-Brain`.

Backup is two legs:

- GitHub private repo = offsite git history.
- File History to the USB drive = local versioned copies, including files git is not tracking.

Claude Code is the only file-writing agent on day 1. ChatGPT and Grok reply in markdown. He saves that markdown into `_inbox`.

## Day-1 sequence

Michael sits at the keyboard. Order is fixed.

1. **Accounts (browser)**
   - GitHub: github.com/signup. 2FA on. Note the username.
   - Claude Pro ($20): claude.ai. Same account will log in Claude Code.
   - ChatGPT Plus ($20): chatgpt.com.
   - Grok ($20): grok.com / x.ai.
2. **Installers**
   - Git for Windows: git-scm.com/downloads/win. Defaults are fine.
   - GitHub CLI: `winget install --id GitHub.cli -e` in PowerShell, or the MSI from cli.github.com.
   - Obsidian: obsidian.md. Install, do not create a vault yet.
3. **Claude Code**
   - PowerShell (not CMD): `irm https://claude.ai/install.ps1 | iex`
   - If execution policy blocks: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` then retry.
   - Close and reopen the terminal. `claude` then log in with the Claude Pro account.
4. **Vault folder**
   - Create `C:\Vaults\Second-Brain`. Not Documents, not Desktop, not OneDrive.
   - Open that folder as an Obsidian vault (Open folder as vault).
5. **Bootstrap**
   - In PowerShell: `cd C:\Vaults\Second-Brain` then `claude`.
   - Paste `BOOTSTRAP-PROMPT.md` in full.
6. **File History**
   - Plug in the USB drive.
   - Control Panel → System and Security → File History → Select drive → Turn on.
   - File History only backs up Libraries by default. Add `C:\Vaults` to a library (right-click the folder → Include in library → create a "Vaults" library if needed).
   - Advanced: save copies every hour; keep saved versions until space is needed.
7. **Web AIs**
   - Log into ChatGPT and Grok. Paste the seed prompt from SETUP.md once in each.

Do not enable Obsidian Sync. Do not add `C:\Vaults` to OneDrive.

## Vault tree after bootstrap

```
C:\Vaults\Second-Brain\
  _inbox/
  02_Projects/
  03_Areas/
  04_Resources/
  05_Archive/
  CLAUDE.md
  AGENTS.md
  README.md
  .gitignore
  .claude/commands/     # copied command files, no captain.md
  .git/
```

`.gitignore` excludes `.obsidian/workspace.json`, `.obsidian/workspace-mobile.json`, `.trash/`, `Thumbs.db`, `.DS_Store`. Track the rest of `.obsidian` so core settings survive a clone.

Obsidian: core plugins only. No community plugins on day 1.

## CLAUDE.md and AGENTS.md

Short. No hard-rules, no PHI firewall, no practice paths.

CLAUDE.md states:

- This is `<his name>`'s personal Obsidian vault.
- File new drops out of `_inbox/` into PARA. Do not leave finished notes in `_inbox`.
- Confirm before deletes, renames, or anything leaving this machine.
- Never move this folder into OneDrive or enable Obsidian Sync.
- Git remote is the private GitHub repo. Commit when asked, or when a coherent unit of work is done.

AGENTS.md is the same contract in Codex/AGENTS form, for later, even though Codex is not installed on day 1.

Bootstrap fills `<his name>` from the Windows username or by asking once.

## Git and GitHub

Normal `.git` inside the vault. One PC, no Sync, vault is outside OneDrive.

Bootstrap, after files exist:

```
git init
git add -A
git commit -m "Initial vault"
gh auth login
gh repo create second-brain --private --source=. --remote=origin --push
```

`gh auth login` is browser-based. If `gh` is not authenticated, the prompt stops and tells Michael to finish login, then re-run the create/push lines.

Two issues on that private repo:

1. **Inbox dump.** Paste whatever is in his head this week into `_inbox`, then ask Claude Code to file it into PARA.
2. **Voice.** Write about 10 lines in CLAUDE.md for how he wants the agent to talk.

## Skills

Installed inside Claude Code after the vault exists:

```
/plugin install superpowers@claude-plugins-official
/plugin install elements-of-style@claude-plugins-official
```

Commands copied from https://github.com/MichaelRDionne/claude-commands into `.claude/commands/`:

- `low-then-rev.md`
- `redteam.md`
- `vet-repo.md`
- `lacuna.md`
- `spawn.md`
- `plain.md`

Do not copy `captain.md`.

A new Claude Code session after plugin install is required for Superpowers to load.

## ChatGPT and Grok seed

Paste as the first message in each web app:

```
I keep notes in a local Obsidian vault. You cannot see those files. Reply in markdown I can save. I will drop your output into _inbox myself. Ask before assuming folder names. I use PARA: _inbox, 02_Projects, 03_Areas, 04_Resources, 05_Archive.
```

## Deliverables (implementation, after this spec is approved)

Public repo `MichaelRDionne/windows-second-brain-starter`:

| File | Who uses it |
| --- | --- |
| `SETUP.md` | Michael. Numbered click list matching the day-1 sequence. |
| `BOOTSTRAP-PROMPT.md` | Friend's Claude Code session. One paste. Creates the tree, CLAUDE.md, git, private repo, two issues, copies the six commands, prints File History reminder. |
| `docs/superpowers/specs/2026-08-26-windows-second-brain-starter-design.md` | This spec. |

No installer script. The green path is clicks plus one paste.

## Failure points and what to do

- **PowerShell execution policy.** `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`, then re-run the Claude installer.
- **`claude` or `gh` not found after install.** Close the terminal, open a new one. Winget and the Claude installer both mutate PATH only for new sessions.
- **`gh` not logged in.** Stop. Finish `gh auth login`. Re-run repo create/push only.
- **File History ran but vault is missing from the drive.** Vault was not in a library. Add `C:\Vaults` to a library and run backup now.
- **OneDrive offers to back up the folder.** Decline. If Documents is already OneDrive-backed, that is why the vault is at `C:\Vaults`, not in Documents.
- **GitHub rate-limits or username taken.** Pick another username. Repo name stays `second-brain`.
- **Claude Code Pro vs Console API.** Day 1 uses the Claude Pro login in the `claude` CLI, not an API key.

## Success criteria

Sitting is done when all of these are true:

- `C:\Vaults\Second-Brain` opens in Obsidian and shows the PARA folders.
- `git -C C:\Vaults\Second-Brain remote -v` shows a private `origin` on his GitHub.
- Two issues exist on that repo.
- Superpowers plugin is installed (`/plugin list`).
- `.claude/commands/` contains the six files and does not contain `captain.md`.
- File History is on, USB selected, `C:\Vaults` included in a library.
- ChatGPT and Grok each have one seed-prompt chat.

## Testing

Michael runs this checklist at the end of the sitting. There is no automated test. If any row fails, fix that row before leaving; do not "finish" with a missing backup leg.

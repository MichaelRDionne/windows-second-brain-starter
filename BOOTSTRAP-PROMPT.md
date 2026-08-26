# Bootstrap prompt — paste into Claude Code at C:\Vaults\Second-Brain

You are setting up a personal Obsidian vault on Windows. Do the work. Do not explain the theory.

Working directory is `C:\Vaults\Second-Brain`. If it is not, stop.

## Rules

- This is his personal vault. Not a clinic. Not my (Michael's) machine.
- Confirm before deletes or anything leaving this folder except the private GitHub repo you will create.
- Never move this folder into OneDrive. Never enable Obsidian Sync.
- Do not copy `captain.md`. Do not install clinic, legal, or practice-automation skills.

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

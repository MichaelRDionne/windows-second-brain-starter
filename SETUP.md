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

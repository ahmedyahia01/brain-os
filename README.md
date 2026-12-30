# Brain OS

A **privacy-first, AI-ready personal knowledge operating system** for Obsidian and file-capable AI agents (Cursor, Claude Code, Codex, and others).

> Plain Markdown + folders are the source of truth. Architecture stays stable; your life fills the placeholders.

## What is Brain OS?

Brain OS separates **Identity**, **Working Memory**, **Knowledge**, **Projects**, **Business**, **Content**, **Logs**, and **Archive** into cognitive regions. Controllers (`BRAIN_OS`, `BRAIN_STATE`, `BRAIN_CHANGELOG`) govern how humans and AIs read and write.

## Features

- Kernel + live State + Changelog
- Identity layer (Profile, Goals, Values, Brand, Preferences)
- Memory Engine (routing, lifecycle, metadata, relationships, retrieval, health)
- Brain API + templates
- Agents, cognitive modes, approval tiers, session protocol, cross-AI handoff
- Workflows (capture, triage, distill, reviews, content pipeline, health)
- Context Packs (`CTX_*`) — summaries, never source of truth
- MOCs / Daily OS / Store & Retrieve prompts
- Progressive onboarding + safe installers

## Privacy model

- Local-first vault
- Public template ships **placeholders** and **fictional examples** only
- Installers never require admin/root and never delete vaults silently
- See [docs/PRIVACY.md](docs/PRIVACY.md) and `template/_system/onboarding/PRIVACY_GUIDE.md`

## Architecture overview

Installable vault lives in [`template/`](template/):

```
template/
  BRAIN_OS.md, BRAIN_STATE.md, BRAIN_CHANGELOG.md
  00_identity/ … 90_indexes/
  _system/   (engine, agents, workflows, context, prompts, onboarding)
```

## Installation

### Windows

See [docs/INSTALL_WINDOWS.md](docs/INSTALL_WINDOWS.md)

```powershell
cd installer
.\install.ps1 -TargetPath "$env:USERPROFILE\Vaults" -VaultName "Brain OS"
```

### macOS / Linux

See [docs/INSTALL_MAC_LINUX.md](docs/INSTALL_MAC_LINUX.md)

```bash
cd installer
chmod +x install.sh verify-installation.sh
./install.sh --target "$HOME/Vaults" --name "Brain OS"
```

### AI-assisted

See [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md) and [`prompts/AI_INSTALLER_PROMPT.md`](prompts/AI_INSTALLER_PROMPT.md).

## MCP bridge (developer preview)

The optional [Brain OS MCP server](mcp_server/README.md) adds scoped Arabic/English note search, bounded retrieval, and a human-reviewed capture queue using local stdio. It is read-only by default and never rewrites canonical notes. The existing plain-Markdown vault and installers remain unchanged.

## First-run onboarding

Open `START_HERE.md` in the installed vault. Minimum questions only; everything else can stay **Unknown**.

## STORE and RETRIEVE

Inside the vault:

- `_system/prompts/STORE_BRAIN_OS_v1.0.md`
- `_system/prompts/RETRIEVE_BRAIN_OS_v1.0.md`
- Index: `PROMPT_INDEX.md`

## Screenshots

> Placeholders — add non-personal screenshots under `docs/screenshots/` if desired.

## Upgrade policy

See [docs/UPGRADING.md](docs/UPGRADING.md). Prefer merging `_system/` carefully; never overwrite your Identity with template placeholders blindly.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

## Disclaimer

Brain OS is a methodology and file architecture, not medical, legal, or financial advice. You are responsible for what you store and what you publish.

---

*Public template — fictional examples labeled `status: example` / `fictional: true`*

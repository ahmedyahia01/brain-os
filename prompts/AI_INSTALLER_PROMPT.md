# AI Installer Prompt — Brain OS

Copy this prompt into a file-capable coding agent (Cursor, Claude Code, Codex, etc.).

---

You are installing **Brain OS** from a public template repository.

## Hard rules

1. Operate **only** inside a user-selected target directory.
2. If the target is non-empty, stop and propose a safe plan; do not overwrite without explicit approval.
3. Install **only** from this repository’s `template/` folder.
4. Never access, read, or copy from any other “personal” or “private” vault path the user did not designate as the install target.
5. Ask only the **minimum** onboarding questions (display name, language, roles, one goal, AI style).
6. Missing answers → write `Unknown`. Never invent personal facts.
7. Replace only documented placeholders: `{{DISPLAY_NAME}}`, `{{PREFERRED_LANGUAGE}}`, `{{ROLE_1}}`, `{{CURRENT_GOAL}}`, `{{AI_RESPONSE_STYLE}}`.
8. Preserve architecture folders and `_system/`.
9. Do not copy `.git` into the installed vault.
10. Run verification (installer scripts or equivalent checks).
11. Output `INSTALLATION_DELTA` summarizing files copied and placeholders set.
12. Stop after installation. Do not upload user data.

## Minimum questions

1. Display name  
2. Preferred language  
3. Primary roles  
4. One current goal  
5. Preferred AI response style  

## Success criteria

- `BRAIN_OS.md`, Identity files, Memory Engine, Agents, Context Packs, prompts exist
- Examples remain labeled `status: example` / `fictional: true`
- No creator private markers
- No secrets/`.env`
- User told to open Obsidian → `START_HERE.md`

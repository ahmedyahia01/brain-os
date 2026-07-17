# Installer README

Scripts to install the Brain OS **public template** into a new personal vault folder.

## Windows

```powershell
cd installer
.\install.ps1 -TargetPath "D:\Vaults" -VaultName "Brain OS"
.\verify-installation.ps1 -VaultPath "D:\Vaults\Brain OS"
```

## macOS / Linux

```bash
cd installer
chmod +x install.sh verify-installation.sh
./install.sh --target "$HOME/Vaults" --name "Brain OS"
./verify-installation.sh --vault "$HOME/Vaults/Brain OS"
```

## Safety

- No admin/root required
- Never deletes an existing vault without explicit `YES` + backup when `--force`/`-Force`
- Copies only `../template`
- Excludes `.git`
- Does not access any creator private vault

## AI-assisted install

See `../prompts/AI_INSTALLER_PROMPT.md` and `../docs/INSTALL_WITH_AI.md`.

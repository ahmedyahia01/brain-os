# Install on Windows

1. Clone or download this repository.
2. Open PowerShell in `installer/`.
3. Run:

```powershell
.\install.ps1 -TargetPath "$env:USERPROFILE\Vaults" -VaultName "Brain OS"
```

4. Open the new folder in Obsidian.
5. Open `START_HERE.md`.

## Flags

- `-TargetPath` parent directory
- `-VaultName` default `Brain OS`
- `-Force` requires typing `YES` and creates a backup first; never deletes the vault

No administrator rights required.

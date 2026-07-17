# Brain OS Installer (Windows PowerShell)
# No admin rights required. UTF-8. Never touches creator private vaults.
# Usage:
#   .\install.ps1 -TargetPath "D:\Vaults" -VaultName "Brain OS"
#   .\install.ps1 -TargetPath "D:\Vaults" -VaultName "Brain OS" -Force

[CmdletBinding()]
param(
  [string]$TargetPath = "",
  [string]$VaultName = "Brain OS",
  [switch]$Force
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false) } catch {}
$OutputEncoding = [Text.UTF8Encoding]::new($false)

$InstallerDir = $PSScriptRoot
$RepoRoot = Split-Path $InstallerDir -Parent
$TemplateDir = Join-Path $RepoRoot 'template'

function Fail([string]$m) { Write-Host "ERROR: $m" -ForegroundColor Red; exit 1 }

if (-not (Test-Path -LiteralPath $TemplateDir)) { Fail "Missing template directory: $TemplateDir" }

if ([string]::IsNullOrWhiteSpace($TargetPath)) {
  $TargetPath = Read-Host "Target parent path (folder that will CONTAIN the vault)"
}
if ([string]::IsNullOrWhiteSpace($VaultName)) {
  $VaultName = Read-Host "Vault name [Brain OS]"
  if ([string]::IsNullOrWhiteSpace($VaultName)) { $VaultName = "Brain OS" }
}

$TargetPath = $TargetPath.Trim().Trim('"')
$VaultName = $VaultName.Trim().Trim('"')
if ($VaultName -match '[<>:"/\\|?*]') { Fail "Vault name contains invalid characters." }
if (-not (Test-Path -LiteralPath $TargetPath)) {
  $create = Read-Host "Target path does not exist. Create it? (y/N)"
  if ($create -notin @('y','Y','yes','YES')) { Fail "Aborted." }
  New-Item -ItemType Directory -Path $TargetPath | Out-Null
}

$Dest = Join-Path ([IO.Path]::GetFullPath($TargetPath)) $VaultName
if ($Dest.Length -lt 3) { Fail "Invalid destination." }

$Placeholders = @{
  '{{DISPLAY_NAME}}' = ''
  '{{PREFERRED_LANGUAGE}}' = ''
  '{{ROLE_1}}' = ''
  '{{CURRENT_GOAL}}' = ''
  '{{AI_RESPONSE_STYLE}}' = ''
}

Write-Host ""
Write-Host "Minimum onboarding (press Enter to leave Unknown):"
$Placeholders['{{DISPLAY_NAME}}'] = (Read-Host "Display name").Trim()
$Placeholders['{{PREFERRED_LANGUAGE}}'] = (Read-Host "Preferred language").Trim()
$Placeholders['{{ROLE_1}}'] = (Read-Host "Primary role").Trim()
$Placeholders['{{CURRENT_GOAL}}'] = (Read-Host "One current goal").Trim()
$Placeholders['{{AI_RESPONSE_STYLE}}'] = (Read-Host "AI response style").Trim()

if (Test-Path -LiteralPath $Dest) {
  $items = @(Get-ChildItem -LiteralPath $Dest -Force)
  if ($items.Count -gt 0) {
    if (-not $Force) {
      Fail "Destination exists and is not empty: $Dest`nRe-run with -Force only after you understand a backup will be created."
    }
    $confirm = Read-Host "WARNING: Destination is not empty. Type YES to backup then merge-copy template files"
    if ($confirm -ne 'YES') { Fail "Aborted. Existing vault was not deleted." }
    $backup = "$Dest.backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
    Write-Host "Creating backup: $backup"
    Copy-Item -LiteralPath $Dest -Destination $backup -Recurse -Force
  }
} else {
  New-Item -ItemType Directory -Path $Dest | Out-Null
}

Write-Host "Copying template -> $Dest"
& robocopy $TemplateDir $Dest /E /COPY:DAT /DCOPY:DAT /R:2 /W:1 /XD '.git' '_release' /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { Fail "Copy failed (robocopy exit $LASTEXITCODE)" }

# Replace placeholders in identity-ish markdown only
$targets = @(
  '00_identity\PROFILE.md','00_identity\GOALS.md','00_identity\PREFERENCES.md','00_identity\BRAND.md','BRAIN_STATE.md','BRAIN_OS.md'
)
foreach ($rel in $targets) {
  $p = Join-Path $Dest $rel
  if (-not (Test-Path -LiteralPath $p)) { continue }
  $text = [IO.File]::ReadAllText($p, [Text.UTF8Encoding]::new($false))
  foreach ($k in $Placeholders.Keys) {
    $v = $Placeholders[$k]
    if ([string]::IsNullOrWhiteSpace($v)) { $v = 'Unknown' }
    $text = $text.Replace($k, $v)
  }
  [IO.File]::WriteAllText($p, $text, [Text.UTF8Encoding]::new($false))
}

$verify = Join-Path $InstallerDir 'verify-installation.ps1'
if (Test-Path -LiteralPath $verify) {
  Write-Host "Running verification..."
  & $verify -VaultPath $Dest
  if ($LASTEXITCODE -ne 0) { Fail "Verification did not PASS." }
}

Write-Host ""
Write-Host "INSTALLATION COMPLETE" -ForegroundColor Green
Write-Host "Vault: $Dest"
Write-Host "Next steps:"
Write-Host "  1. Open the folder as an Obsidian vault"
Write-Host "  2. Open START_HERE.md"
Write-Host "  3. Boot AI with BRAIN_OS.md"
Write-Host "INSTALLATION_DELTA: template copied; placeholders replaced where answered; examples left fictional"
exit 0

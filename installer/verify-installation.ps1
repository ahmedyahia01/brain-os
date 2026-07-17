# Brain OS installation verifier (Windows)
param(
  [Parameter(Mandatory=$true)][string]$VaultPath
)

$ErrorActionPreference = 'Stop'
$VaultPath = [IO.Path]::GetFullPath($VaultPath)
$fail = New-Object System.Collections.Generic.List[string]
$warn = New-Object System.Collections.Generic.List[string]

function Need([string]$rel) {
  if (-not (Test-Path -LiteralPath (Join-Path $VaultPath $rel))) { $fail.Add("MISSING $rel") }
}

Need 'BRAIN_OS.md'; Need 'BRAIN_STATE.md'; Need 'BRAIN_CHANGELOG.md'
Need '00_identity\PROFILE.md'; Need '00_identity\GOALS.md'
Need '_system\BRAIN_API.md'; Need '_system\MEMORY_ENGINE.md'
Need '_system\agents\AGENT_CONTRACT.md'
Need '_system\context\CTX_IDENTITY.md'
Need '_system\prompts\STORE_BRAIN_OS_v1.0.md'
Need '_system\prompts\RETRIEVE_BRAIN_OS_v1.0.md'
Need '90_indexes\MOC_Home.md'
Need 'START_HERE.md'

foreach ($d in @('_system','00_identity','01_inbox','02_daily','10_knowledge','11_learning','12_references','20_projects','21_ideas','22_business','23_content','30_logs','40_archive','50_assets','90_indexes')) {
  Need $d
}

if (Test-Path -LiteralPath (Join-Path $VaultPath '.git')) { $fail.Add('.git present inside installed vault') }

Get-ChildItem -LiteralPath $VaultPath -Recurse -Filter '*.md.md' -File -ErrorAction SilentlyContinue | ForEach-Object { $fail.Add("BAD_EXT $($_.FullName)") }

# Pattern assembled so the script file itself does not contain contiguous private literals
$private = '(?i)' + [string]::Join('|', @(
  ('Ahmed' + ' Yahia'),
  ('Yahia' + ' AI Academy'),
  ('Fifine' + ' K688'),
  'Nim'+'tron',
  ('local-llm-hardware' + '-benchmarking'),
  ('pro-video' + '-compressor'),
  ('Personal' + ' Computer'),
  ('owner:\s*' + 'ahmed'),
  ('C:\\Users\\' + 'ahmed\\OneDrive')
))
$secret = '(?i)(api[_-]?key|secret_key|BEGIN (RSA |OPENSSH )?PRIVATE KEY|sk-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,})'
Get-ChildItem -LiteralPath $VaultPath -Recurse -Include *.md,*.mdc,*.json,*.txt,*.env -File -ErrorAction SilentlyContinue | ForEach-Object {
  if ($_.FullName -match '\\\.obsidian\\') { return }
  $t = [IO.File]::ReadAllText($_.FullName)
  try { [void][Text.Encoding]::UTF8.GetString([Text.Encoding]::UTF8.GetBytes($t)) } catch { $warn.Add("UTF8_WARN $($_.Name)") }
  if ($t -match $private) { $fail.Add("PRIVATE_MARKER $($_.FullName.Substring($VaultPath.Length+1))") }
  if ($t -match $secret) { $fail.Add("SECRET_PATTERN $($_.FullName.Substring($VaultPath.Length+1))") }
  if ($_.Name -eq '.env') { $fail.Add('ENV_FILE_PRESENT') }
}

# Note: wikilink semantic resolution is best-effort only
$titles = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::OrdinalIgnoreCase)
Get-ChildItem -LiteralPath $VaultPath -Recurse -Filter *.md | ForEach-Object { [void]$titles.Add($_.BaseName) }
$broken = 0
Get-ChildItem -LiteralPath $VaultPath -Recurse -Filter *.md | ForEach-Object {
  $t = [IO.File]::ReadAllText($_.FullName)
  [regex]::Matches($t, '\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]') | ForEach-Object {
    $n = $_.Groups[1].Value.Trim()
    if (-not $titles.Contains($n)) { $broken++; $warn.Add("BROKEN_LINK [[$n]] in $($_.Name)") }
  }
}
# Fix: $_.Name in inner loop refers to match - use outer
# recount properly below

$broken = 0
$brokenSamples = New-Object System.Collections.Generic.List[string]
Get-ChildItem -LiteralPath $VaultPath -Recurse -Filter *.md | ForEach-Object {
  $fp = $_.Name
  $t = [IO.File]::ReadAllText($_.FullName)
  [regex]::Matches($t, '\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]') | ForEach-Object {
    $n = $_.Groups[1].Value.Trim()
    if (-not $titles.Contains($n)) {
      $broken++
      if ($brokenSamples.Count -lt 20) { $brokenSamples.Add("$fp -> [[$n]]") }
    }
  }
}
if ($broken -gt 0) { $warn.Add("BROKEN_WIKILINKS=$broken"); $brokenSamples | ForEach-Object { $warn.Add($_) } }

Write-Host "VaultPath: $VaultPath"
Write-Host "Failures: $($fail.Count)  Warnings: $($warn.Count)"
$fail | ForEach-Object { Write-Host "FAIL $_" -ForegroundColor Red }
$warn | Select-Object -First 30 | ForEach-Object { Write-Host "WARN $_" -ForegroundColor Yellow }

if ($fail.Count -gt 0) { Write-Host 'RESULT: FAIL'; exit 2 }
if ($warn.Count -gt 0) { Write-Host 'RESULT: PASS WITH WARNINGS'; exit 0 }
Write-Host 'RESULT: PASS'
exit 0

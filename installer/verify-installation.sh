#!/usr/bin/env bash
# Brain OS installation verifier (macOS/Linux)
set -euo pipefail
VAULT=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --vault) VAULT="${2:-}"; shift 2 ;;
    *) echo "Usage: verify-installation.sh --vault /path/to/vault"; exit 1 ;;
  esac
done
[[ -n "$VAULT" ]] || { echo "Missing --vault"; exit 1; }
VAULT="$(cd "$VAULT" && pwd)"
FAIL=0
WARN=0
need() { [[ -e "$VAULT/$1" ]] || { echo "FAIL MISSING $1"; FAIL=$((FAIL+1)); }; }

need BRAIN_OS.md
need BRAIN_STATE.md
need BRAIN_CHANGELOG.md
need 00_identity/PROFILE.md
need 00_identity/GOALS.md
need _system/BRAIN_API.md
need _system/MEMORY_ENGINE.md
need _system/agents/AGENT_CONTRACT.md
need _system/context/CTX_IDENTITY.md
need _system/prompts/STORE_BRAIN_OS_v1.0.md
need _system/prompts/RETRIEVE_BRAIN_OS_v1.0.md
need 90_indexes/MOC_Home.md
need START_HERE.md

for d in _system 00_identity 01_inbox 02_daily 10_knowledge 11_learning 12_references 20_projects 21_ideas 22_business 23_content 30_logs 40_archive 50_assets 90_indexes; do
  need "$d"
done

[[ -d "$VAULT/.git" ]] && { echo "FAIL .git present"; FAIL=$((FAIL+1)); }

while IFS= read -r -d '' f; do
  echo "FAIL BAD_EXT $f"; FAIL=$((FAIL+1))
done < <(find "$VAULT" -name '*.md.md' -print0 2>/dev/null || true)

python3 - "$VAULT" <<'PY' || true
import re, sys
from pathlib import Path
vault = Path(sys.argv[1])
private = re.compile('|'.join([
  'Ahmed'+' Yahia',
  'Yahia'+' AI Academy',
  'Fifine'+' K688',
  'Nim'+'tron',
  'local-llm-hardware'+'-benchmarking',
  'pro-video'+'-compressor',
  'Personal'+' Computer',
  r'owner:\s*'+'ahmed',
  r'C:\\Users\\'+'ahmed'+r'\\OneDrive',
]), re.I)
secret = re.compile(r'(api[_-]?key|secret_key|BEGIN (RSA |OPENSSH )?PRIVATE KEY|sk-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,})', re.I)
fail=0; warn=0
titles=set()
mds=list(vault.rglob('*.md'))
for p in mds:
  titles.add(p.stem)
for p in vault.rglob('*'):
  if not p.is_file():
    continue
  if p.suffix.lower() not in {'.md','.mdc','.json','.txt','.env'} and p.name != '.env':
    continue
  if '.obsidian' in p.parts:
    continue
  try:
    t=p.read_text(encoding='utf-8')
  except Exception:
    print('WARN UTF8', p); warn+=1; continue
  if private.search(t):
    print('FAIL PRIVATE_MARKER', p.relative_to(vault)); fail+=1
  if secret.search(t) or p.name=='.env':
    print('FAIL SECRET_PATTERN', p.relative_to(vault)); fail+=1
broken=0
for p in mds:
  t=p.read_text(encoding='utf-8')
  for m in re.finditer(r'\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]', t):
    n=m.group(1).strip()
    if n not in titles:
      broken+=1
      if broken<=20:
        print('WARN BROKEN_LINK', p.name, '->', n)
      warn+=1
print(f'META fail={fail} warn={warn} broken_wikilinks={broken}')
open('/tmp/brain_os_verify_meta.txt','w').write(f'{fail},{warn},{broken}')
PY

META=$(cat /tmp/brain_os_verify_meta.txt 2>/dev/null || echo "0,0,0")
IFS=, read -r PF PW PB <<<"$META"
FAIL=$((FAIL+PF))
WARN=$((WARN+PW))

echo "VaultPath: $VAULT"
if [[ "$FAIL" -gt 0 ]]; then echo "RESULT: FAIL"; exit 2; fi
if [[ "$WARN" -gt 0 ]]; then echo "RESULT: PASS WITH WARNINGS"; exit 0; fi
echo "RESULT: PASS"
exit 0

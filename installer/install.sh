#!/usr/bin/env bash
# Brain OS Installer (macOS/Linux) — no root/sudo required
set -euo pipefail
export LC_ALL="${LC_ALL:-en_US.UTF-8}"

TARGET=""
NAME="Brain OS"
FORCE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="${2:-}"; shift 2 ;;
    --name) NAME="${2:-}"; shift 2 ;;
    --force) FORCE=1; shift ;;
    -h|--help)
      echo "Usage: ./install.sh --target /path/to/parent --name 'Brain OS' [--force]"
      exit 0 ;;
    *) echo "Unknown arg: $1"; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TEMPLATE="$REPO_ROOT/template"

die() { echo "ERROR: $*" >&2; exit 1; }

[[ -d "$TEMPLATE" ]] || die "Missing template: $TEMPLATE"

if [[ -z "$TARGET" ]]; then
  read -r -p "Target parent path: " TARGET
fi
if [[ -z "$NAME" ]]; then
  read -r -p "Vault name [Brain OS]: " NAME
  NAME="${NAME:-Brain OS}"
fi

TARGET="${TARGET%\"}"; TARGET="${TARGET#\"}"
NAME="${NAME%\"}"; NAME="${NAME#\"}"

if [[ "$NAME" == *"/"* || "$NAME" == *"\\"* ]]; then
  die "Vault name must not contain path separators"
fi

mkdir -p "$TARGET"
DEST="$(cd "$TARGET" && pwd)/$NAME"

ask() { local v; read -r -p "$1" v; echo "$v"; }
DISPLAY_NAME="$(ask 'Display name (Enter=Unknown): ')"
PREFERRED_LANGUAGE="$(ask 'Preferred language (Enter=Unknown): ')"
ROLE_1="$(ask 'Primary role (Enter=Unknown): ')"
CURRENT_GOAL="$(ask 'One current goal (Enter=Unknown): ')"
AI_RESPONSE_STYLE="$(ask 'AI response style (Enter=Unknown): ')"

if [[ -e "$DEST" ]]; then
  if [[ -n "$(ls -A "$DEST" 2>/dev/null || true)" ]]; then
    if [[ "$FORCE" -ne 1 ]]; then
      die "Destination exists and is not empty: $DEST (re-run with --force after backup consent)"
    fi
    read -r -p "WARNING: type YES to backup then copy: " CONF
    [[ "$CONF" == "YES" ]] || die "Aborted. Existing vault not deleted."
    BACKUP="${DEST}.backup-$(date +%Y%m%d-%H%M%S)"
    echo "Backup -> $BACKUP"
    cp -a "$DEST" "$BACKUP"
  fi
else
  mkdir -p "$DEST"
fi

echo "Copying template -> $DEST"
# Prefer rsync if available
if command -v rsync >/dev/null 2>&1; then
  rsync -a --exclude '.git' --exclude '_release' "$TEMPLATE"/ "$DEST"/
else
  cp -a "$TEMPLATE"/. "$DEST"/
  rm -rf "$DEST/.git" 2>/dev/null || true
fi

replace_in() {
  local file="$1"
  [[ -f "$file" ]] || return 0
  local dn="${DISPLAY_NAME:-Unknown}"
  local pl="${PREFERRED_LANGUAGE:-Unknown}"
  local r1="${ROLE_1:-Unknown}"
  local cg="${CURRENT_GOAL:-Unknown}"
  local st="${AI_RESPONSE_STYLE:-Unknown}"
  # portable sed-ish via python
  python3 - "$file" "$dn" "$pl" "$r1" "$cg" "$st" <<'PY'
import sys
path, dn, pl, r1, cg, st = sys.argv[1:]
text = open(path, encoding='utf-8').read()
reps = {
  '{{DISPLAY_NAME}}': dn or 'Unknown',
  '{{PREFERRED_LANGUAGE}}': pl or 'Unknown',
  '{{ROLE_1}}': r1 or 'Unknown',
  '{{CURRENT_GOAL}}': cg or 'Unknown',
  '{{AI_RESPONSE_STYLE}}': st or 'Unknown',
}
for k,v in reps.items():
  text = text.replace(k, v)
open(path, 'w', encoding='utf-8', newline='\n').write(text)
PY
}

for rel in \
  "00_identity/PROFILE.md" "00_identity/GOALS.md" "00_identity/PREFERENCES.md" \
  "00_identity/BRAND.md" "BRAIN_STATE.md" "BRAIN_OS.md"
do
  replace_in "$DEST/$rel"
done

VERIFY="$SCRIPT_DIR/verify-installation.sh"
if [[ -x "$VERIFY" || -f "$VERIFY" ]]; then
  bash "$VERIFY" --vault "$DEST"
fi

echo
echo "INSTALLATION COMPLETE"
echo "Vault: $DEST"
echo "Next: open in Obsidian → START_HERE.md → boot BRAIN_OS.md"
echo "INSTALLATION_DELTA: template copied; placeholders replaced where answered"

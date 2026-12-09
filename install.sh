#!/usr/bin/env bash
# Install Crissa Tools into a Crissa state home (default ~/.crissa).
# Stacks cleanly on Crissa Core; Krew stacks on top of Crissa Tools.
# Does not start any service or download any model.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
HOME_DIR="${CRISSA_HOME:-$HOME/.crissa}"
while [ $# -gt 0 ]; do
  case "$1" in
    --home) HOME_DIR="$2"; shift 2 ;;
    *) echo "usage: $0 [--home DIR]" >&2; exit 2 ;;
  esac
done

mkdir -p "$HOME_DIR/tools.d" "$HOME_DIR/addons.d"
for d in "$ROOT"/modules/tools/*/; do
  [ -f "$d/tool.json" ] || continue
  id="$(basename "$d")"
  mkdir -p "$HOME_DIR/tools.d/$id"
  cp -f "$d/tool.json" "$HOME_DIR/tools.d/$id/tool.json"
done

python3 "$ROOT/scripts/crissa-tools.py" --install --home "$HOME_DIR" >/dev/null
VER="$(tr -d '[:space:]' < "$ROOT/VERSION")"
python3 - "$HOME_DIR/addons.d/crissa-tools.json" "$VER" "$ROOT" <<'PY'
import json, sys
from pathlib import Path
Path(sys.argv[1]).write_text(json.dumps({
    "id": "crissa-tools",
    "title": "Crissa Tools",
    "version": sys.argv[2],
    "root": sys.argv[3],
    "brain": "ops",
    "stacks_with": ["krew"],
}, indent=2) + "\n", encoding="utf-8")
PY
echo "crissa-tools $VER installed into $HOME_DIR (23 tool manifests + index schema; no service started)."

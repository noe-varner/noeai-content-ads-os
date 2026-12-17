#!/bin/bash
# Builds the person's workspace from the template. Never overwrites a file that already exists.
# Usage: build_workspace.sh <installer folder> <target folder>
set -euo pipefail
SRC="${1:?installer folder}"; DEST="${2:?target folder}"
[ -d "$SRC/workspace" ] || { echo "ERROR: $SRC/workspace not found"; exit 1; }
[ -d "$SRC/agents" ] && [ -d "$SRC/skills" ] || { echo "ERROR: $SRC/agents or $SRC/skills not found"; exit 1; }
mkdir -p "$DEST/.claude/agents" "$DEST/.claude/skills"
copy_tree() { # copy_tree <from> <to>: copy every file that is not already there
  local from="$1" to="$2" rel
  ( cd "$from" && find . -type f ! -name '.DS_Store' -print0 ) | while IFS= read -r -d '' rel; do
    rel="${rel#./}"
    if [ -e "$to/$rel" ]; then echo "kept    $to/$rel"; else mkdir -p "$(dirname "$to/$rel")"; cp "$from/$rel" "$to/$rel"; echo "created $to/$rel"; fi
  done
}
copy_tree "$SRC/workspace" "$DEST"
copy_tree "$SRC/agents" "$DEST/.claude/agents"
copy_tree "$SRC/skills" "$DEST/.claude/skills"
echo "DONE $DEST"

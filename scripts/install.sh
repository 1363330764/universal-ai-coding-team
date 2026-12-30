#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET=".agents/skills"
FORCE=0
ONLY=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --skill) ONLY="$2"; shift 2 ;;
    --force) FORCE=1; shift ;;
    -h|--help)
      echo "Usage: bash scripts/install.sh [--target PATH] [--skill NAME] [--force]"
      exit 0 ;;
    *) echo "Unknown argument: $1" >&2; exit 2 ;;
  esac
done

DEST="$TARGET"
[[ "$DEST" = /* ]] || DEST="$PWD/$DEST"
mkdir -p "$DEST"

count=0
for src in "$ROOT"/skills/*; do
  [[ -d "$src" ]] || continue
  name="$(basename "$src")"
  [[ -n "$ONLY" && "$name" != "$ONLY" ]] && continue
  [[ -f "$src/SKILL.md" ]] || continue
  out="$DEST/$name"
  if [[ -e "$out" && "$FORCE" -ne 1 ]]; then
    echo "SKIP existing: $out (use --force to replace)"
    continue
  fi
  rm -rf "$out"
  cp -R "$src" "$out"
  echo "INSTALLED: $out"
  count=$((count+1))
done

if [[ -n "$ONLY" && "$count" -eq 0 ]]; then
  echo "Skill not found or already exists: $ONLY" >&2
  exit 1
fi
echo "Done. Installed $count skill(s) into $DEST"

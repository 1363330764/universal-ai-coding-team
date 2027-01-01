#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target=.agents/skills
only=
force=0
while (($#)); do
  case "$1" in
    --target) target="${2:?missing target}"; shift 2 ;;
    --skill) only="${2:?missing role}"; shift 2 ;;
    --force) force=1; shift ;;
    -h|--help) echo 'bash scripts/install.sh [--target PATH] [--skill ROLE] [--force]'; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; exit 2 ;;
  esac
done
case "$only" in ''|architect|developer|tester|reviewer) ;; *) echo 'Unknown role' >&2; exit 2 ;; esac

copy_resource() {
  local src="$1" dst="$2"
  if [[ -L "$dst" || ( -e "$dst" && ! -f "$dst" ) ]]; then
    echo "Unsafe target: $dst" >&2; exit 1
  fi
  if [[ -e "$dst" && "$force" != 1 ]]; then echo "Conflict: $dst" >&2; exit 1; fi
  if [[ -e "$dst" && "$src" -ef "$dst" ]]; then echo 'Source is target' >&2; exit 1; fi
  cp -- "$src" "$dst"
}

mkdir -p -- "$target"
target="$(cd "$target" && pwd -P)"
if [[ "$target" = "$(cd "$root/skills" && pwd -P)" ]]; then echo 'Source is target' >&2; exit 1; fi
for role in architect developer tester reviewer; do
  if [[ -n "$only" && "$only" != "$role" ]]; then continue; fi
  out="$target/$role"
  if [[ -e "$out" && "$force" != 1 ]]; then echo "SKIP $role"; continue; fi
  for dir in "$out" "$out/references" "$out/references/templates" "$out/scripts"; do
    if [[ -L "$dir" ]]; then echo "Linked directory: $dir" >&2; exit 1; fi
    mkdir -p -- "$dir"
  done
  copy_resource "$root/workflows/INDEPENDENT_SESSION_COLLABORATION.md" "$out/references/PROTOCOL.md"
  copy_resource "$root/docs/TOOLING.md" "$out/references/TOOLING.md"
  for f in "$root"/templates/*_TEMPLATE.md; do
    copy_resource "$f" "$out/references/templates/${f##*/}"
  done
  copy_resource "$root/scripts/team.py" "$out/scripts/team.py"
  copy_resource "$root/skills/$role/SKILL.md" "$out/SKILL.md"
  echo "INSTALLED $role"
done

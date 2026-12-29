#!/usr/bin/env bash
# Install skill dari paket ini ke Hermes Agent, Claude Code, dan/atau Muse.
# Pakai: bash install.sh [--hermes] [--claude] [--muse]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGETS=()
for arg in "$@"; do
  case "$arg" in
    --hermes) TARGETS+=("${HOME}/.hermes/skills") ;;
    --claude) TARGETS+=("${HOME}/.claude/skills") ;;
    --muse)   TARGETS+=("${HOME}/workspace/custom-skills") ;;
    *)
      echo "Pakai: $0 [--hermes] [--claude] [--muse]" >&2
      exit 1
      ;;
  esac
done
if [ ${#TARGETS[@]} -eq 0 ]; then
  echo "Tidak ada target. Pakai: $0 [--hermes] [--claude] [--muse]" >&2
  exit 1
fi

count=0
for dest in "${TARGETS[@]}"; do
  echo "Memasang skill ke ${dest} ..."
  mkdir -p "$dest"
  for src in "$SCRIPT_DIR"/skills/*/; do
    [ -d "$src" ] || continue
    name="$(basename "$src")"
    mkdir -p "$dest/$name"
    cp -r "$src"SKILL.md "$dest/$name/"
    if [ -d "$src/references" ]; then
      mkdir -p "$dest/$name/references"
      cp -r "$src"references/. "$dest/$name/references/"
    fi
    if [ -d "$src/scripts" ]; then
      mkdir -p "$dest/$name/scripts"
      cp -r "$src"scripts/. "$dest/$name/scripts/"
    fi
    echo "  terpasang: $name"
    count=$((count + 1))
  done
done
echo "Selesai. ${count} folder skill diproses per target."
echo "Mulai sesi baru / muat ulang skill supaya terbaca."

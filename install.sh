#!/usr/bin/env bash
# Install skill dari paket ini ke Hermes Agent, Claude Code, dan/atau Muse.
# Pakai: bash install.sh [--hermes] [--claude] [--muse]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGETS=()
file_hash() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum -- "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    echo "Perlu sha256sum atau shasum untuk menyinkronkan instalasi." >&2
    return 1
  fi
}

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
    src_dir="${src%/}"
    skill_dest="$dest/$name"
    mkdir -p "$skill_dest"
    if [ -L "$skill_dest" ]; then
      echo "Menolak direktori skill berupa symlink: $skill_dest" >&2
      exit 1
    fi

    manifest="$skill_dest/.bounty-skill-lab-manifest"
    new_manifest="$(mktemp "$skill_dest/.bounty-skill-lab-manifest.XXXXXX")"
    while IFS= read -r -d '' source_file; do
      relative="${source_file#"$src_dir"/}"
      case "$relative" in
        SKILL.md) ;;
        references/*.md)
          [[ "${relative#references/}" != */* ]] || continue
          ;;
        scripts/*.py)
          [[ "${relative#scripts/}" != */* ]] || continue
          ;;
        *) continue ;;
      esac
      target="$skill_dest/$relative"
      if [ -L "$skill_dest/references" ] \
        || [ -L "$skill_dest/scripts" ] \
        || [ -L "$target" ]; then
        echo "Menolak symlink pada jalur skill: $target" >&2
        exit 1
      fi
      mkdir -p "$(dirname "$target")"
      cp "$source_file" "$target"
      printf '%s\t%s\n' "$(file_hash "$source_file")" "$relative" >> "$new_manifest"
    done < <(
      find "$src" -type f \
        \( -path "$src_dir/SKILL.md" -o -path "$src_dir/references/*.md" -o -path "$src_dir/scripts/*.py" \) \
        -print0
    )

    if [ -f "$manifest" ] && [ ! -L "$manifest" ]; then
      while IFS=$'\t' read -r old_hash relative; do
        case "$relative" in
          SKILL.md) ;;
          references/*.md)
            [[ "${relative#references/}" != */* ]] || continue
            ;;
          scripts/*.py)
            [[ "${relative#scripts/}" != */* ]] || continue
            ;;
          *) continue ;;
        esac
        case "$relative" in
          *".."*|/*) continue ;;
        esac
        if ! grep -Fq $'\t'"$relative" "$new_manifest"; then
          target="$skill_dest/$relative"
          parent="$(dirname "$target")"
          if [ ! -L "$parent" ] && [ -f "$target" ] && [ ! -L "$target" ]; then
            if [ "$(file_hash "$target")" = "$old_hash" ]; then
              rm -- "$target"
            fi
          fi
        fi
      done < "$manifest"
    fi
    mv -f -- "$new_manifest" "$manifest"
    echo "  terpasang: $name"
    count=$((count + 1))
  done
done
echo "Selesai. ${count} folder skill diproses per target."
echo "Mulai sesi baru / muat ulang skill supaya terbaca."

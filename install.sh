#!/usr/bin/env bash
# install.sh — Install LaTeX style files into your local texmf tree
# Works on macOS (MacTeX) and Linux (TeX Live/MiKTeX).
# Usage:
#   bash install.sh                 # install *.sty beside this script
#   bash install.sh --prefix DIR    # install into DIR instead of auto TEXMFHOME
#   bash install.sh --uninstall     # remove installed notestyle directory
#   bash install.sh --update        # refresh installation with new changes
#   bash install.sh --dry-run       # show what would happen
#   bash install.sh --help
#
# Notes:
# - Default install target:
#     macOS (MacTeX):  ~/Library/texmf/tex/latex/notestyle/
#     Linux (TeX Live): ~/texmf/tex/latex/notestyle/
# - Installs both assignmentstyle.sty and notestyle-*.sty (two different style systems)
# - Sources are resolved relative to this script, regardless of the working directory.

set -euo pipefail
DRYRUN=0
UNINSTALL=0
UPDATE=0
PREFIX=""
SOURCE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
log() { printf '[*] %s\n' "$*"; }
die() { printf '[x] %s\n' "$*" >&2; exit 1; }
run() {
  if [[ "$DRYRUN" -eq 1 ]]; then
    printf 'DRYRUN:'; printf ' %q' "$@"; printf '\n'
  else
    "$@"
  fi
}
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRYRUN=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    --update) UPDATE=1; shift ;;
    --prefix) [[ $# -ge 2 && -n "$2" ]] || die '--prefix needs a directory'; PREFIX="$2"; shift 2 ;;
    --help|-h) sed -n 's/^# //p' "$0"; exit 0 ;;
    *) die "Unknown argument: $1" ;;
  esac
done
[[ "$UNINSTALL" -eq 0 || "$UPDATE" -eq 0 ]] || die '--uninstall and --update are mutually exclusive'
if [[ -z "$PREFIX" ]]; then
  if command -v kpsewhich >/dev/null 2>&1; then
    PREFIX="$(kpsewhich -var-value=TEXMFHOME)"
  fi
  if [[ -z "$PREFIX" ]]; then
    case "$(uname -s)" in
      Darwin) PREFIX="$HOME/Library/texmf" ;;
      *) PREFIX="$HOME/texmf" ;;
    esac
  fi
fi
TARGET="$PREFIX/tex/latex/notestyle"
if [[ "$UNINSTALL" -eq 1 ]]; then
  run rm -rf -- "$TARGET"
else
  [[ "$UPDATE" -eq 0 || -d "$TARGET" ]] || die "No installation at $TARGET; install first"
  shopt -s nullglob
  sources=("$SOURCE_DIR/"*.sty)
  [[ ${#sources[@]} -gt 0 ]] || die "No .sty files in $SOURCE_DIR"
  run mkdir -p -- "$TARGET"
  run cp -f -- "${sources[@]}" "$TARGET/"
fi
if command -v mktexlsr >/dev/null 2>&1; then
  run mktexlsr "$PREFIX"
elif command -v texhash >/dev/null 2>&1; then
  run texhash "$PREFIX"
fi
log "Complete: $TARGET"

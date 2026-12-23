#!/bin/bash
# ══════════════════════════════════════════════════════════════════════════════
# publish.sh — assemble chapters into a sellable ePub/PDF
# Generic template: copy into the book project directory alongside ralph.sh.
# ══════════════════════════════════════════════════════════════════════════════
#
# Usage:
#   ./publish.sh [--draft|--release] [--epub-only|--pdf-only]
#   --draft (default)  Build dist/book-draft.epub/.pdf from the manuscripts that exist;
#                      missing or unapproved manuscripts only produce warnings.
#   --release          Build dist/book.epub/.pdf only if ralph_state.py release-check passes:
#                      all 18 manuscripts present and APPROVED for their current text, no
#                      unresolved [CONTINUE]/[BLOCKED], no open row in CORREZIONI_APERTE.md,
#                      bibliografia.md present, a global
#                      Book-level review covering all 18 current texts with verdict PASS.
#
# Requires: pandoc, and a PDF engine (default assumes `weasyprint`; see below).
#
# ─── CUSTOMIZE PER PROJECT ────────────────────────────────────────────────────
# 1. PUBLISH_CONFIG.md — Author, Description, and any other pandoc metadata
#    you want on the title page / ebook store listing. Title/Language are
#    read from INSTRUCTION.md so they stay a single source of truth.
# 2. MANUSCRIPTS below — the explicit reading order.
# 3. PDF_ENGINE below — swap for `xelatex`/`pdflatex` if you want LaTeX-quality
#    typography and have a LaTeX distribution installed; weasyprint (HTML-based)
#    needs nothing extra beyond pandoc and is used here as the zero-setup default.
# 4. Back matter — BACK_MATTER below.
#
# Book-local changes (Quindici): an explicit reading order of 18 manuscripts
# (preface, introduction chapter_0, the fifteen lives, conclusion chapter_16)
# replaces the filename glob; the subtitle is read from INSTRUCTION.md;
# bibliografia.md is back matter (required for --release); metadata values are
# YAML-escaped; --draft / --release modes.
# Footnotes in the chapters ([^1]) are rendered natively by pandoc.
# ══════════════════════════════════════════════════════════════════════════════

set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

PUBLISH_CONFIG="${PROJECT_DIR}/PUBLISH_CONFIG.md"
INSTRUCTION="${PROJECT_DIR}/INSTRUCTION.md"
COVER="${PROJECT_DIR}/cover.png"
DIST_DIR="${PROJECT_DIR}/dist"

# ─── CUSTOMIZE PER PROJECT: manuscripts and PDF engine ───────────────────────
# Reading order: preface, introduction, the fifteen lives, conclusion.
MANUSCRIPTS=("chapter_prefazione.md")
for n in $(seq 0 16); do MANUSCRIPTS+=("chapter_${n}.md"); done
PDF_ENGINE="${PDF_ENGINE:-weasyprint}"
BACK_MATTER=("bibliografia.md")

MODE="draft"
DO_EPUB=true
DO_PDF=true
for arg in "$@"; do
  case "$arg" in
    --draft)     MODE="draft" ;;
    --release)   MODE="release" ;;
    --epub-only) DO_PDF=false ;;
    --pdf-only)  DO_EPUB=false ;;
    *) echo "[PUBLISH] ERROR: unknown argument $arg" >&2; exit 1 ;;
  esac
done

log()  { echo "[PUBLISH] $*"; }
err()  { echo "[PUBLISH] ERROR: $*" >&2; }
state() { python3 "${PROJECT_DIR}/ralph_state.py" --root "$PROJECT_DIR" "$@"; }

if [[ "$MODE" == "release" ]]; then
  log "Release build: checking the manuscripts..."
  if ! state release-check; then
    err "Release blocked: fix the problems above, or build a draft with --draft."
    exit 1
  fi
  log "Release check passed."
  OUT_BASE="book"
else
  OUT_BASE="book-draft"
  log "Draft build (not for release)."
fi

command -v pandoc >/dev/null || { err "pandoc not found."; exit 1; }
[[ -f "$PUBLISH_CONFIG" ]] || { err "PUBLISH_CONFIG.md not found. Create it first (see SKILL.md Phase 2 Step 2.4)."; exit 1; }
[[ -f "$INSTRUCTION" ]] || { err "INSTRUCTION.md not found."; exit 1; }

yaml_escape() { local v="${1//\\/\\\\}"; printf '%s' "${v//\"/\\\"}"; }

field() { grep -m1 -- "\*\*$1:\*\*" "$2" 2>/dev/null | sed -E "s/^.*\*\*$1:\*\* *//"; }

TITLE="$(field Title "$INSTRUCTION")"
SUBTITLE="$(field Subtitle "$INSTRUCTION")"
AUTHOR="$(field Author "$PUBLISH_CONFIG")"
LANGUAGE="$(field Language "$INSTRUCTION")"
DESCRIPTION="$(field Description "$PUBLISH_CONFIG")"

[[ -z "$TITLE" ]] && { err "Could not read '**Title:**' from INSTRUCTION.md."; exit 1; }
if [[ -z "$AUTHOR" ]]; then
  log "Warning: no '**Author:**' field in PUBLISH_CONFIG.md — using placeholder 'Unknown'."
  AUTHOR="Unknown"
fi

LANG_CODE="it"
[[ "$LANGUAGE" =~ [Ee]nglish ]] && LANG_CODE="en"

log "Title: ${TITLE}"
[[ -n "$SUBTITLE" ]] && log "Subtitle: ${SUBTITLE}"
log "Author: ${AUTHOR}"
log "Language: ${LANG_CODE}"

mkdir -p "$DIST_DIR"
MANUSCRIPT="${DIST_DIR}/manuscript.md"
METADATA="${DIST_DIR}/metadata.yaml"

{
  echo "---"
  echo "title: \"$(yaml_escape "$TITLE")\""
  [[ -n "$SUBTITLE" ]] && echo "subtitle: \"$(yaml_escape "$SUBTITLE")\""
  echo "author: \"$(yaml_escape "$AUTHOR")\""
  echo "lang: \"${LANG_CODE}\""
  [[ -n "$DESCRIPTION" ]] && echo "description: \"$(yaml_escape "$DESCRIPTION")\""
  [[ -f "$COVER" ]] && echo "cover-image: \"${COVER}\""
  echo "---"
} > "$METADATA"

[[ -f "$COVER" ]] || log "Warning: cover.png not found — building without a cover (run generate_cover.sh first)."

: > "$MANUSCRIPT"

append_with_pagebreak() {
  # Every chapter numbers its notes from [^1]: prefix the labels with the chapter id so that the
  # concatenated manuscript has no duplicate note labels (pandoc would keep only the first one).
  local tag="${1#chapter_}"; tag="${tag%.md}"
  sed -E "s/\[\^([0-9]+)\]/[^${tag}-\1]/g" "$1" >> "$MANUSCRIPT"
  printf '\n\n<div style="page-break-after: always;"></div>\n\n' >> "$MANUSCRIPT"
}

included=0
for f in "${MANUSCRIPTS[@]}"; do
  if [[ ! -f "$f" ]]; then
    log "  Warning: ${f} missing (draft only)"
    continue
  fi
  if [[ "$MODE" == "draft" ]]; then
    id="${f#chapter_}"; id="${id%.md}"
    st_now="$(state state "$id" 2>/dev/null || echo UNKNOWN)"
    [[ "$st_now" == "APPROVED" ]] || log "  Warning: ${f} is ${st_now}, not APPROVED (draft only)"
  fi
  log "  + $f"
  append_with_pagebreak "$f"
  included=$((included + 1))
done

if [[ $included -eq 0 ]]; then
  err "No manuscript found (${MANUSCRIPTS[0]} … ${MANUSCRIPTS[-1]})."
  exit 1
fi

if [[ "$MODE" == "draft" ]]; then
  while IFS= read -r line; do [[ -z "$line" ]] || log "  Warning: ${line} (draft only)"; done < <(state open-corrections)
fi

for f in "${BACK_MATTER[@]}"; do
  if [[ -f "$f" ]]; then log "  + (back matter) $f"; append_with_pagebreak "$f"; else log "  Warning: ${f} missing"; fi
done

if $DO_EPUB; then
  log "Building EPUB..."
  pandoc "$METADATA" "$MANUSCRIPT" -o "${DIST_DIR}/${OUT_BASE}.epub" --toc --toc-depth=1
  log "EPUB: ${DIST_DIR}/${OUT_BASE}.epub"
fi

if $DO_PDF; then
  log "Building PDF (engine: ${PDF_ENGINE})..."
  pandoc "$METADATA" "$MANUSCRIPT" -o "${DIST_DIR}/${OUT_BASE}.pdf" --pdf-engine="$PDF_ENGINE" --toc --toc-depth=1
  log "PDF: ${DIST_DIR}/${OUT_BASE}.pdf"
fi

log "Done. Output in ${DIST_DIR}/"

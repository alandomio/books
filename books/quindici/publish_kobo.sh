#!/bin/bash
# ══════════════════════════════════════════════════════════════════════════════
# publish_kobo.sh — Quindici for the Kobo: the 3-chapter preview or the whole draft
# ══════════════════════════════════════════════════════════════════════════════
#
# Usage:
#   ./publish_kobo.sh              Build dist/anteprima.epub and dist/anteprima.pdf
#   ./publish_kobo.sh --epub-only  Build only the EPUB
#   ./publish_kobo.sh --pdf-only   Build only the PDF
#   ./publish_kobo.sh --bozza      Build dist/bozza.epub and dist/bozza.pdf: the whole book
#                                  (preface, introduction, fifteen lives, conclusion) as a
#                                  reading copy; combines with --epub-only / --pdf-only
#
# Same pattern as the other books' publish.sh (pandoc EPUB + weasyprint PDF, then a
# copy to the Google Drive Kobo folder as <KOBO_PREFIX>.<ext>), restricted to the
# three pilot chapters, in this order: 1 (Confucio), 6 (Gutenberg), 13 (Haber).
# The book's own publish.sh (--draft / --release, all 18 manuscripts) is unchanged.
#
# --bozza is the author's own reading copy: it needs all 18 manuscripts but no approval,
# says so on its first page, lists what is not approved, and goes to the Kobo folder under
# another name (QUINDICI_BOZZA). It never replaces the preview or a release.
#
# Before building the preview, every chapter must be APPROVED and its sha256 must match the one
# recorded in PILOT_REVIEW.md («Versioni lette»): the preview prints only the texts
# the pilot gate recorded. In both modes the output has no HTML or review comments, and the build
# stops if a chapter holds a claim id, a [CONTINUE]/[BLOCKED] marker, a local path or
# a phrase about the research process.
#
# Requires: pandoc and weasyprint.
# ══════════════════════════════════════════════════════════════════════════════

set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

PUBLISH_CONFIG="${PROJECT_DIR}/PUBLISH_CONFIG.md"
INSTRUCTION="${PROJECT_DIR}/INSTRUCTION.md"
PILOT_REVIEW="${PROJECT_DIR}/PILOT_REVIEW.md"
COVER="${PROJECT_DIR}/cover.png"
DIST_DIR="${PROJECT_DIR}/dist"
KOBO_DIR="${KOBO_DIR:-${HOME}/googledrive/Rakuten Kobo}"
KOBO_PREFIX="QUINDICI_ANTEPRIMA"
OUT_BASE="anteprima"

CHAPTERS=("chapter_1.md" "chapter_6.md" "chapter_13.md")
PDF_ENGINE="${PDF_ENGINE:-weasyprint}"

DO_EPUB=true
DO_PDF=true
DRAFT=false
for arg in "$@"; do
  case "$arg" in
    --epub-only) DO_PDF=false ;;
    --pdf-only)  DO_EPUB=false ;;
    --bozza)     DRAFT=true ;;
    *) echo "[PUBLISH] ERROR: unknown argument $arg" >&2; exit 1 ;;
  esac
done

NOTICE_TITLE="Questa anteprima"
PREVIEW_FIELD="Preview"
if $DRAFT; then
  # Same reading order as publish.sh.
  CHAPTERS=("chapter_prefazione.md")
  for n in $(seq 0 16); do CHAPTERS+=("chapter_${n}.md"); done
  KOBO_PREFIX="QUINDICI_BOZZA"
  OUT_BASE="bozza"
  NOTICE_TITLE="Questa bozza"
  PREVIEW_FIELD="Draft"
fi

log()  { echo "[PUBLISH] $*"; }
err()  { echo "[PUBLISH] ERROR: $*" >&2; }

command -v pandoc >/dev/null || { err "pandoc not found."; exit 1; }
for f in "$PUBLISH_CONFIG" "$INSTRUCTION" "$PILOT_REVIEW"; do
  [[ -f "$f" ]] || { err "${f##*/} not found."; exit 1; }
done

yaml_escape() { local v="${1//\\/\\\\}"; printf '%s' "${v//\"/\\\"}"; }
field() { grep -m1 -- "\*\*$1:\*\*" "$2" 2>/dev/null | sed -E "s/^.*\*\*$1:\*\* *//"; }

TITLE="$(field Title "$INSTRUCTION")"
SUBTITLE="$(field Subtitle "$INSTRUCTION")"
AUTHOR="$(field Author "$PUBLISH_CONFIG")"
LANGUAGE="$(field Language "$INSTRUCTION")"
PREVIEW="$(field "$PREVIEW_FIELD" "$PUBLISH_CONFIG")"
PREVIEW_DESCRIPTION="$(field "$PREVIEW_FIELD description" "$PUBLISH_CONFIG")"

[[ -n "$TITLE" ]] || { err "Could not read '**Title:**' from INSTRUCTION.md."; exit 1; }
[[ -n "$AUTHOR" ]] || { err "Could not read '**Author:**' from PUBLISH_CONFIG.md."; exit 1; }
[[ -n "$PREVIEW" ]] || { err "Could not read '**${PREVIEW_FIELD}:**' from PUBLISH_CONFIG.md."; exit 1; }
LANG_CODE="it"
[[ "$LANGUAGE" =~ [Ee]nglish ]] && LANG_CODE="en"

# ─── Only the recorded, approved texts ──────────────────────────────────────
if $DRAFT; then
  log "Reading copy of the whole book: approval is not required, only reported."
  for f in "${CHAPTERS[@]}"; do
    [[ -f "$f" ]] || { err "${f} missing."; exit 1; }
    id="${f#chapter_}"; id="${id%.md}"
    st_now="$(python3 "${PROJECT_DIR}/ralph_state.py" --root "$PROJECT_DIR" state "$id")"
    [[ "$st_now" == "APPROVED" ]] || log "  Warning: ${f} is ${st_now}, not APPROVED"
  done
else
  log "Checking the three chapters against PILOT_REVIEW.md..."
  for f in "${CHAPTERS[@]}"; do
    [[ -f "$f" ]] || { err "${f} missing."; exit 1; }
    id="${f#chapter_}"; id="${id%.md}"
    recorded="$(grep -E "^- ${f}: [0-9a-f]{64}\s*$" "$PILOT_REVIEW" | awk '{print $3}')"
    actual="$(sha256sum "$f" | awk '{print $1}')"
    [[ -n "$recorded" ]] || { err "PILOT_REVIEW.md records no sha256 for ${f}."; exit 1; }
    [[ "$recorded" == "$actual" ]] || { err "${f} changed after the pilot review (sha256 ${actual})."; exit 1; }
    st_now="$(python3 "${PROJECT_DIR}/ralph_state.py" --root "$PROJECT_DIR" state "$id")"
    [[ "$st_now" == "APPROVED" ]] || { err "${f} is ${st_now}, not APPROVED."; exit 1; }
    log "  ok ${f} (${actual:0:12}…, APPROVED)"
  done
fi

# Nothing for the public edition but the prose and its notes.
python3 - "$PROJECT_DIR" "${CHAPTERS[@]}" <<'PY'
import re, sys
sys.path.insert(0, sys.argv[1])
import ralph_state as rs
bad = []
for name in sys.argv[2:]:
    text = re.sub(r"<!--.*?-->", "", open(f"{sys.argv[1]}/{name}", encoding="utf-8").read(), flags=re.S)
    if rs.CLAIM_REF_RE.search(text):
        bad.append(f"{name}: claim id")
    for marker in ("[CONTINUE]", "[BLOCKED]", "/home/", "file://"):
        if marker in text:
            bad.append(f"{name}: {marker}")
    bad += [f"{name}: {pid} «{x}»" for pid, x in rs.metadiscourse(text)]
if bad:
    sys.exit("[PUBLISH] ERROR: not for a public edition: " + "; ".join(bad))
PY

log "Title: ${TITLE} — ${PREVIEW}"
log "Author: ${AUTHOR}"

mkdir -p "$DIST_DIR"
MANUSCRIPT="${DIST_DIR}/${OUT_BASE}.md"
METADATA="${DIST_DIR}/${OUT_BASE}.yaml"

{
  echo "---"
  echo "title: \"$(yaml_escape "$TITLE")\""
  [[ -n "$SUBTITLE" ]] && echo "subtitle: \"$(yaml_escape "$SUBTITLE") — $(yaml_escape "$PREVIEW")\"" \
    || echo "subtitle: \"$(yaml_escape "$PREVIEW")\""
  echo "author: \"$(yaml_escape "$AUTHOR")\""
  echo "lang: \"${LANG_CODE}\""
  [[ -n "$PREVIEW_DESCRIPTION" ]] && echo "description: \"$(yaml_escape "$PREVIEW_DESCRIPTION")\""
  [[ -f "$COVER" ]] && echo "cover-image: \"${COVER}\""
  echo "---"
} > "$METADATA"

[[ -f "$COVER" ]] || log "Note: no cover.png — building without a cover."

: > "$MANUSCRIPT"

# HTML and review comments out; footnote labels prefixed with the chapter id, since
# every chapter numbers its notes from [^1].
append_with_pagebreak() {
  local tag="${1#chapter_}"; tag="${tag%.md}"
  python3 -c 'import re,sys; sys.stdout.write(re.sub(r"<!--.*?-->\n?", "", open(sys.argv[1], encoding="utf-8").read(), flags=re.S))' "$1" \
    | sed -E "s/\[\^([0-9]+)\]/[^${tag}-\1]/g" >> "$MANUSCRIPT"
  printf '\n\n<div style="page-break-after: always;"></div>\n\n' >> "$MANUSCRIPT"
}

# A short notice before the chapters: what this edition is.
{
  echo "# ${NOTICE_TITLE} {.unnumbered}"
  echo
  echo "${PREVIEW_DESCRIPTION:-$PREVIEW}"
  printf '\n\n<div style="page-break-after: always;"></div>\n\n'
} >> "$MANUSCRIPT"

for f in "${CHAPTERS[@]}"; do
  log "  + $f"
  append_with_pagebreak "$f"
done

if grep -q "<!--" "$MANUSCRIPT"; then
  err "a comment survived in the manuscript."; exit 1
fi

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

# Copy the EPUB/PDF built in this run to the Google Drive Kobo folder.
copy_to_kobo() {
  local -a exts=()
  local ext src dest
  $DO_EPUB && exts+=("epub")
  $DO_PDF && exts+=("pdf")
  if [[ ! -d "$KOBO_DIR" ]]; then
    log "Warning: Kobo folder not found at '${KOBO_DIR}' (Google Drive not mounted?) — skipping copy."
    return 0
  fi
  for ext in "${exts[@]}"; do
    src="${DIST_DIR}/${OUT_BASE}.${ext}"
    [[ -f "$src" ]] || continue
    dest="${KOBO_DIR}/${KOBO_PREFIX}.${ext}"
    if cp -f "$src" "$dest"; then
      log "Kobo: ${dest}"
    else
      err "Could not copy ${src} to ${dest}."
    fi
  done
}
copy_to_kobo

log "Done. Output in ${DIST_DIR}/"

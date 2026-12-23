#!/usr/bin/env bash
# ══════════════════════════════════════════════════════════════════════════════
# ralph.sh — Ralph Loop V6 — book-local copy for "Quindici"
# Diverges from the canonical scripts/ralph.sh (V5.1): Architect phase 2 with SCAFFOLDED vs
# RESEARCH_VALIDATED, evidence ledger, subtraction pass, Adversarial Reviewer, hard factual gates,
# chapter states with revalidation after rewrites, Book-level Reviewer with NARRATIVE_LEDGER.md,
# manifests and structured verdicts checked by ralph_state.py, pilot gate.
# See INSTRUCTION.md sections 2-3. Chapter ids: 0-16 and "prefazione".
# Requires bash 4.0+ (Linux ok; macOS: `brew install bash` and put it first in PATH).
# Canonical runner: derived from books/la-geometria-del-pensiero/ralph.sh (newest agent
# plumbing) plus the editing warning from books/storia_c/ralph.sh. The bilingual IT+SL
# variant (linguista/repair phases) stays in books/storia_c/ralph.sh.
# Run it from inside the book folder, or: BOOK_DIR=books/<slug> scripts/ralph.sh 1
# Book files: PRD.md, INSTRUCTION.md, STYLE_BIBLE.md, chapter_N.md, chapter_N_struttura.md, dossier_chapter_N.md
# ══════════════════════════════════════════════════════════════════════════════
#
# Usage:
#   ./ralph.sh <chapter>               Full pipeline (skips completed phases)
#   ./ralph.sh <chapter> architect     Architect phase 1 (before research; skipped if struttura exists)
#   ./ralph.sh <chapter> researcher    Researcher (dossier + evidence ledger)
#   ./ralph.sh <chapter> architect2    Architect phase 2 (validates struttura on the research)
#   ./ralph.sh <chapter> writer        Writer Stage 1 + subtraction pass
#   ./ralph.sh <chapter> writer1       Writer Stage 1 only
#   ./ralph.sh <chapter> writer2       Subtraction pass only
#   ./ralph.sh <chapter> adversarial   Adversarial Reviewer
#   ./ralph.sh <chapter> ratchet       Targeted revision after a BLOCKING review (convergence ratchet)
#   ./ralph.sh <chapter> editor        Editor: hard factual gates + NUFs (with retry loop)
#   ./ralph.sh <chapter> reviewer      Reviewer, with revalidation if it changes the substance
#   ./ralph.sh <chapter> book_light    Book-level Reviewer, light pass (APPROVED on pass)
#   ./ralph.sh <chapter> editorial     Editorial pass on an APPROVED chapter, from reader_review_N.md: the Writer
#                                      rewrites it in the book's voice (footnotes allowed), the Adversarial Reviewer
#                                      checks it for regressions only (ratchet on regressions), then Editor,
#                                      verify-only Reviewer and light pass approve it again
#   ./ralph.sh <chapter> reader        Reader loop on an APPROVED chapter: an independent reader (Codex, with only
#                                      the chapter and the reader profile) reviews it; the subtraction pass runs
#                                      once more on that review and has the last word on rhythm; only the factual
#                                      regression check follows (ratchet on regressions); the reader scores it again
#   ./ralph.sh <chapter> lint          Runner checks: phrases about the research process, footnote format, words
#   ./ralph.sh book_review             Book-level Reviewer, global pass
#   ./ralph.sh review_all              Reviewer on every FACT_CHECKED chapter
#   ./ralph.sh <chapter> status        Show pipeline state for chapter N (from .ralph/ manifests)
#   ./ralph.sh <chapter> adopt         Accept artifacts edited by hand (later phases become stale)
#   ./ralph.sh pilot_status            Pilot chapters, their hashes and whether others may start
#
# State: ralph_state.py (same folder) keeps .ralph/chapter_<id>/manifest.json with the exact
# SHA-256 of every phase's inputs and outputs; agents write JSON results that it validates.
# Tests: python3 -m unittest discover -s tests -v   (mock agent, no model, no network)
#
# Flags:
#   --force                  Re-run a phase even if it is current, and overwrite hand-edited artifacts
#   --model <model[:level]>  Override model for all phases
#   --reasoning <level>      Override reasoning for all phases (medium|high|xhigh)
#   --phase-model P=SPEC     Override one phase, e.g. architect=gpt-5.5:xhigh
#   --dry-run                Show what would run without executing
#   --resume                 With ratchet (or the full pipeline): reopen a ratchet that stopped on no progress.
#                            Logged in ratchet_report_N.md; the next iteration must still close a finding.
#
# Examples:
#   ./ralph.sh 1                        # Full pipeline, Chapter 1
#   ./ralph.sh 1 researcher --force     # Re-research Chapter 1
#   ./ralph.sh 1 editor                 # Run Editor + retry loop
#   ./ralph.sh 6 ratchet --resume       # Reopen a stalled targeted revision, once, by explicit request
#   ./ralph.sh 1 reviewer               # Editorial audit, Chapter 1
#   ./ralph.sh review_all               # Review all existing chapters
#   ./ralph.sh 1 status                 # Check what's done
#   ./ralph.sh 1 --phase-model architect=gpt-5.5:xhigh
#   ./ralph.sh 1 --phase-model researcher=gemini-4-hydrogen:high
#   ./ralph.sh 1 --phase-model adversarial=gemini-4-neon:high
# ══════════════════════════════════════════════════════════════════════════════

# ⚠️  EDITING WARNING (from storia_c): every PROMPT below is an UNQUOTED heredoc so ${VAR}
# expands, which means BACKTICKS ARE LIVE inside prompt blocks. Never put backtick code-spans
# in a prompt; run `bash -n ralph.sh` after editing any prompt.

set -euo pipefail

if [[ "${BASH_VERSION%%.*}" -lt 4 ]]; then
  echo "Error: ralph.sh requires bash 4.0+. Your bash: ${BASH_VERSION}"
  echo "Fix (macOS): brew install bash, then make sure it comes first in PATH"
  exit 1
fi

# ─── CONFIG ────────────────────────────────────────────────────────────────
# Book folder: $BOOK_DIR if set, else the current directory when it holds a PRD.md,
# else the folder the script lives in (copy placed inside the book).
if [[ -n "${BOOK_DIR:-}" ]]; then
  PROJECT_DIR="$(cd "${BOOK_DIR}" && pwd)"
elif [[ -f "${PWD}/PRD.md" ]]; then
  PROJECT_DIR="${PWD}"
else
  PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi
MAX_RETRIES="${RALPH_MAX_RETRIES:-3}"
DEFAULT_MODEL_KEY="sonnet"
DEFAULT_REASONING_LEVEL="high"
LOG_DIR="${PROJECT_DIR}/.ralph_logs"
# Base name only. Each agent invocation gets its own unique status file
# (see run_agent): concurrent ralph.sh runs must never share one, or one phase
# consumes another phase's status line and the loser waits until timeout.
OUTPUT_FILE_BASE="${PROJECT_DIR}/.ralph_output"
OUTPUT_FILE="${OUTPUT_FILE_BASE}"

# How long to wait for an agent to persist its status line, per phase.
# The researcher runs many grounded web searches and is the slowest phase; the Adversarial
# Reviewer, which opens the original sources, uses the same limit.
AGENT_WAIT_TIMEOUT_DEFAULT=900
AGENT_WAIT_TIMEOUT_RESEARCHER=2400

# Bash 4 associative arrays let us map logical model names to the correct CLI.
declare -A MODEL_TO_AGENT=(
  [haiku]="claude"
  [sonnet]="claude"
  [opus]="claude"
  [gemini-flash-3.6]="agy"
  [gemini-flash-3.7]="agy"
  [gemini-flash-3.8]="agy"
  [gemini-4-hydrogen]="agy"
  [gemini-4-neon]="agy"
  [gpt-5.6]="codex"
  [gpt-5.6-sol]="codex"
  [gpt-5.5]="codex"
  [gpt-6.2-sol]="codex"
)

declare -A MODEL_TO_PROVIDER_MODEL=(
  [haiku]="haiku"
  [sonnet]="claude-sonnet-5-6"
  [opus]="claude-opus-5-6"
  [gpt-5.6]="gpt-5.6"
  [gpt-5.6-sol]="gpt-5.6-sol"
  [gpt-5.5]="gpt-5.5"
  [gpt-6.2-sol]="gpt-6.2-sol"
)

declare -A MODEL_TO_DISPLAY_NAME=(
  [haiku]="Haiku"
  [sonnet]="Sonnet 5.6"
  [opus]="Opus 5.6"
  [gemini-flash-3.6]="Gemini Flash 3.6"
  [gemini-flash-3.7]="Gemini Flash 3.7"
  [gemini-flash-3.8]="Gemini Flash 3.8"
  [gemini-4-hydrogen]="Gemini 4 Hydrogen"
  [gemini-4-neon]="Gemini 4 Neon"
  [gpt-5.6]="GPT 5.6"
  [gpt-5.6-sol]="GPT 5.6 Sol"
  [gpt-5.5]="GPT 5.5"
  [gpt-6.2-sol]="GPT 6.2 Sol"
)

declare -A PHASE_MODEL_KEYS=()
declare -A PHASE_REASONING_LEVELS=()
PIPELINE_PHASES=(architect researcher architect2 writer1 writer2 adversarial findings_extract editor reviewer book_reviewer reader)

# ─── ARGS ──────────────────────────────────────────────────────────────────
if [[ $# -lt 1 ]]; then
  echo "Usage: ./ralph.sh <chapter_number|review_all> [phase] [--force] [--dry-run] [--resume] [--model <model[:level]>] [--reasoning <level>] [--phase-model <phase=model[:level]>]"
  echo "Phases: all | architect | researcher | architect2 | writer | writer1 | writer2 | adversarial | ratchet | editorial | editor | reviewer | book_light | lint | status | adopt"
  echo "Special: ./ralph.sh review_all | ./ralph.sh book_review | ./ralph.sh pilot_status"
  echo "Chapters: 0-16 and prefazione"
  exit 1
fi

CHAPTER="${1}"
PHASE="all"
FORCE=false
DRY_RUN=false
RESUME=false

# Globals filled by parse_model_spec / resolve_phase_runtime.
PARSED_MODEL_KEY=""
PARSED_REASONING_LEVEL=""
RESOLVED_MODEL_KEY=""
RESOLVED_REASONING=""
RESOLVED_AGENT=""
RESOLVED_PROVIDER_MODEL=""
RESOLVED_DISPLAY_NAME=""

normalize_model_key() {
  local raw="${1,,}"
  raw="${raw// /}"
  case "$raw" in
    haiku|claude-haiku|claude-haiku-4-5|claude-haiku-4.5) echo "haiku" ;;
    sonnet|claude-sonnet|claude-sonnet-5-6|claude-sonnet-5.6|claude-sonnet-5|claude-sonnet-4-6|claude-sonnet-4.6) echo "sonnet" ;;
    opus|claude-opus|claude-opus-5-6|claude-opus-5.6|claude-opus-5-5|claude-opus-5.5|claude-opus-4-6|claude-opus-4.6) echo "opus" ;;
    gemini-flash-3.5|gemini3.5flash|gemini-3.5-flash|gemini_flash_3_5) echo "gemini-flash-3.5" ;;
    gemini-flash-3.6|gemini3.6flash|gemini-3.6-flash|gemini_flash_3_6) echo "gemini-flash-3.6" ;;
    gemini-flash-3.7|gemini3.7flash|gemini-3.7-flash|gemini_flash_3_7) echo "gemini-flash-3.7" ;;
    gemini-flash-3.8|gemini3.8flash|gemini-3.8-flash|gemini_flash_3_8) echo "gemini-flash-3.8" ;;
    gemini-4-hydrogen|gemini4hydrogen|gemini_4_hydrogen|hydrogen) echo "gemini-4-hydrogen" ;;
    gemini-4-neon|gemini4neon|gemini_4_neon|neon) echo "gemini-4-neon" ;;
    gpt-5.4|gpt5.4|gpt54) echo "gpt-5.4" ;;
    gpt-5.5|gpt5.5|gpt55|gpt-5.3-codex) echo "gpt-5.5" ;;
    gpt-5.6|gpt5.6|gpt56) echo "gpt-5.6" ;;
    gpt-5.6-sol|gpt5.6sol|gpt56sol) echo "gpt-5.6-sol" ;;
    gpt-6.2-sol|gpt6.2sol|gpt62sol) echo "gpt-6.2-sol" ;;
    *)
      err "Unsupported model: $1"
      err "Supported models: haiku | sonnet | opus | gemini-flash-3.5 | gemini-flash-3.6 | gemini-flash-3.7 | gemini-flash-3.8 | gemini-4-hydrogen | gemini-4-neon | gpt-5.4 | gpt-5.5 | gpt-5.6 | gpt-5.6-sol"
      exit 1
      ;;
  esac
}

normalize_reasoning_level() {
  local raw="${1,,}"
  case "$raw" in
    medium|med) echo "medium" ;;
    high) echo "high" ;;
    xhigh|x-high|veryhigh|very-high|max) echo "xhigh" ;;
    *)
      err "Unsupported reasoning level: $1"
      err "Supported levels: medium | high | xhigh"
      exit 1
      ;;
  esac
}

init_phase_model_defaults() {
  local phase
  for phase in "${PIPELINE_PHASES[@]}"; do
    PHASE_MODEL_KEYS["$phase"]="$DEFAULT_MODEL_KEY"
    PHASE_REASONING_LEVELS["$phase"]="$DEFAULT_REASONING_LEVEL"
  done
  # Researcher and Writer Stage 1 default to medium effort (agreed baseline).
  PHASE_REASONING_LEVELS["researcher"]="medium"
  PHASE_REASONING_LEVELS["writer1"]="medium"
  # Writer Stage 2 is surface-level polishing — medium is enough and keeps
  # the retry loop (up to 3x) cheap.
  PHASE_REASONING_LEVELS["writer2"]="medium"
  # Architect and Reviewer run once per chapter (no retry multiplier) and
  # carry the pipeline's structural/critical apex tasks — max effort.
  PHASE_REASONING_LEVELS["architect"]="xhigh"
  PHASE_REASONING_LEVELS["architect2"]="xhigh"
  PHASE_REASONING_LEVELS["reviewer"]="xhigh"
  PHASE_REASONING_LEVELS["book_reviewer"]="xhigh"
  # The Adversarial Reviewer runs at a different effort from the Writer (medium): see below.
  PHASE_REASONING_LEVELS["adversarial"]="xhigh"

  # Per-phase model assignment. Author's decision (9 December 2026): Anthropic models, with two
  # later exceptions on agy (Researcher and Adversarial Reviewer, below). Architect phases 1 and 2
  # and the Adversarial Reviewer ran on GPT 5.6 Sol via codex until 9 December.
  # Architect: structural/logical reasoning + strict constraint adherence.
  PHASE_MODEL_KEYS["architect"]="opus"
  PHASE_MODEL_KEYS["architect2"]="opus"
  # Adversarial Reviewer: attacks the Writer's inferences and attributions. Gemini 4 Neon via agy,
  # author's decision (10 December 2026): the adversary gets a provider different from the Writer's,
  # so its independence no longer rests only on a fresh session. No silent fallback if agy fails.
  PHASE_MODEL_KEYS["adversarial"]="gemini-4-neon"
  # Quota deviation (author's decision, 11 December 2026, "ricerca con Claude"): the agy Gemini quota
  # ran out account-wide until about 15 December, so the Researcher and the Adversarial Reviewer (and
  # the ratchet phases that use them) run on Claude Opus at high effort for the remaining chapters.
  # Codex stays the independent reader. Restore the two Gemini lines below when the deviation ends.
  PHASE_MODEL_KEYS["adversarial"]="opus"
  PHASE_REASONING_LEVELS["adversarial"]="high"
  PHASE_MODEL_KEYS["book_reviewer"]="opus"
  # Researcher: Gemini 4 Hydrogen via agy, author's decision (9 December 2026, afternoon), the
  # one exception to Anthropic-only: research gets a second provider. It still queries the book's
  # NotebookLM corpus first. (Gemini Flash 3.8, the old default, is no longer offered by agy.)
  # If agy fails, the run stops with agy's error: there is no silent fallback to another model.
  PHASE_MODEL_KEYS["researcher"]="gemini-4-hydrogen"
  PHASE_MODEL_KEYS["researcher"]="opus"   # quota deviation, see the Adversarial Reviewer above
  PHASE_REASONING_LEVELS["researcher"]="high"
  # Writer Stage 1: strongest literary/prose fidelity.
  PHASE_MODEL_KEYS["writer1"]="opus"
  # Findings extraction (ratchet, only for a review written before structured findings): a clerical
  # copy of the review's BLOCKING findings, checked quote by quote by the runner.
  PHASE_REASONING_LEVELS["findings_extract"]="medium"
  # Writer Stage 2 and Editor keep the default (sonnet) — fine-grained style
  # editing and scoring against Claude-authored drafts, at retry-loop cost.
  # Reviewer: deep deductive critique plus creative rewriting.
  PHASE_MODEL_KEYS["reviewer"]="opus"
  # Independent reader: GPT 6.2 Sol via codex, high effort, author's decision (11 December 2026). It
  # runs outside the book with only the chapter and the reader profile, at most twice per text: the
  # review and the score after the last cut. If codex is out of quota Opus reads instead and the manifest
  # says so (author's decision, 23 December 2026); any other failure stops the reader loop.
  PHASE_MODEL_KEYS["reader"]="gpt-6.2-sol"
  PHASE_REASONING_LEVELS["reader"]="high"
}

parse_model_spec() {
  local spec="$1"
  local raw_model raw_reasoning

  raw_model="${spec%%:*}"
  raw_reasoning="${spec#*:}"

  PARSED_MODEL_KEY="$(normalize_model_key "$raw_model")"
  if [[ "$spec" == *:* ]]; then
    PARSED_REASONING_LEVEL="$(normalize_reasoning_level "$raw_reasoning")"
  else
    PARSED_REASONING_LEVEL=""
  fi
}

apply_phase_model_spec() {
  local phase_selector="$1"
  local spec="$2"
  local target_phases=()
  local phase

  parse_model_spec "$spec"

  case "$phase_selector" in
    all) target_phases=("${PIPELINE_PHASES[@]}") ;;
    writer) target_phases=(writer1 writer2) ;;
    review_all|reviewer) target_phases=(reviewer) ;;
    architect|researcher|writer1|writer2|editor|adversarial) target_phases=("$phase_selector") ;;
    *)
      err "Unsupported phase selector for --phase-model: $phase_selector"
      exit 1
      ;;
  esac

  for phase in "${target_phases[@]}"; do
    PHASE_MODEL_KEYS["$phase"]="$PARSED_MODEL_KEY"
    [[ -n "$PARSED_REASONING_LEVEL" ]] && PHASE_REASONING_LEVELS["$phase"]="$PARSED_REASONING_LEVEL"
  done
}

apply_global_reasoning() {
  local reasoning="$1"
  local phase
  reasoning="$(normalize_reasoning_level "$reasoning")"
  for phase in "${PIPELINE_PHASES[@]}"; do
    PHASE_REASONING_LEVELS["$phase"]="$reasoning"
  done
}

describe_phase_model() {
  local phase="$1"
  local model_key="${PHASE_MODEL_KEYS[$phase]}"
  local reasoning="${PHASE_REASONING_LEVELS[$phase]}"
  local agent="${MODEL_TO_AGENT[$model_key]}"
  echo "${MODEL_TO_DISPLAY_NAME[$model_key]} / ${reasoning} via ${agent}"
}

phase_selector_summary() {
  local selector="$1"
  case "$selector" in
    all|status)
      local p out=""
      for p in "${PIPELINE_PHASES[@]}"; do out+="${p}=$(describe_phase_model "$p"), "; done
      echo "${out%, }"
      ;;
    writer)
      echo "writer1=$(describe_phase_model writer1), writer2=$(describe_phase_model writer2)"
      ;;
    review_all|reviewer)
      echo "reviewer=$(describe_phase_model reviewer), adversarial=$(describe_phase_model adversarial), editor=$(describe_phase_model editor)"
      ;;
    book_light|book_review)
      echo "book_reviewer=$(describe_phase_model book_reviewer)"
      ;;
    architect|researcher|architect2|writer1|writer2|adversarial|editor)
      echo "${selector}=$(describe_phase_model "$selector")"
      ;;
    ratchet)
      echo "researcher=$(describe_phase_model researcher), writer1=$(describe_phase_model writer1), adversarial=$(describe_phase_model adversarial)"
      ;;
    *)
      echo "custom phase selection"
      ;;
  esac
}

print_phase_model_summary() {
  local phase
  for phase in "${PIPELINE_PHASES[@]}"; do
    info "${phase}: $(describe_phase_model "$phase")"
  done
}

init_phase_model_defaults

case "${CHAPTER}" in
  review_all)  PHASE="review_all" ;;
  book_review) PHASE="book_review" ;;
  pilot_status) PHASE="pilot_status" ;;
  prefazione|[0-9]|[0-9][0-9]) ;;
  *) echo "Unknown chapter id: ${CHAPTER} (expected 0-50, prefazione, review_all, book_review or pilot_status)"; exit 1 ;;
esac

shift
while [[ $# -gt 0 ]]; do
  case "$1" in
    all|architect|researcher|architect2|writer|writer1|writer2|adversarial|ratchet|editorial|editorial_check|editor|reviewer|book_light|reader|lint|status|adopt)
      PHASE="$1"; shift ;;
    --force)    FORCE=true; shift ;;
    --dry-run)  DRY_RUN=true; shift ;;
    --resume)   RESUME=true; shift ;;
    --model)    apply_phase_model_spec "all" "${2:?--model requires a value}"; shift 2 ;;
    --reasoning) apply_global_reasoning "${2:?--reasoning requires a value}"; shift 2 ;;
    --phase-model)
      phase_override="${2:?--phase-model requires <phase>=<model[:level]>}"
      if [[ "$phase_override" != *=* ]]; then
        err "--phase-model requires <phase>=<model[:level]>"
        exit 1
      fi
      phase_name="${phase_override%%=*}"
      phase_spec="${phase_override#*=}"
      apply_phase_model_spec "$phase_name" "$phase_spec"
      shift 2
      ;;
    *)          echo "Unknown argument: $1"; exit 1 ;;
  esac
done

if $RESUME && [[ "$PHASE" != "ratchet" && "$PHASE" != "all" ]]; then
  echo "--resume applies only to the ratchet phase (or the full pipeline)"; exit 1
fi

# ─── FILE PATHS ────────────────────────────────────────────────────────────
INSTRUCTION="${PROJECT_DIR}/INSTRUCTION.md"
STYLE_BIBLE="${PROJECT_DIR}/STYLE_BIBLE.md"
PRD="${PROJECT_DIR}/PRD.md"
ORACLE="${PROJECT_DIR}/oracle_questions.md"
BOOK_REWRITE_PLAN="${PROJECT_DIR}/BOOK_REWRITE_PLAN.md"
BOOK_ARCH="${PROJECT_DIR}/BOOK_ARCHITECTURE.md"
LEDGER="${PROJECT_DIR}/NARRATIVE_LEDGER.md"
BOOK_REVIEW="${PROJECT_DIR}/book_review.md"
GLOSSARY="${PROJECT_DIR}/NARRATIVE_GLOSSARY.md"
CHAPTER_INDEX="${PROJECT_DIR}/chapter_index.md"
ACTIVITY="${PROJECT_DIR}/activity.md"

set_chapter_paths() {
  STRUTTURA="${PROJECT_DIR}/chapter_${CHAPTER}_struttura.md"
  DOSSIER="${PROJECT_DIR}/dossier_chapter_${CHAPTER}.md"
  EVIDENCE="${PROJECT_DIR}/evidence_chapter_${CHAPTER}.yaml"
  VALIDATA="${PROJECT_DIR}/chapter_${CHAPTER}_struttura_validata.md"
  INVALIDATED="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/invalidated_claims.json"
  DRAFT_PROSE="${PROJECT_DIR}/draft_prose_${CHAPTER}.md"
  CHAPTER_FILE="${PROJECT_DIR}/chapter_${CHAPTER}.md"
  FEEDBACK="${PROJECT_DIR}/feedback_chapter_${CHAPTER}.md"
  ADVERSARIAL="${PROJECT_DIR}/adversarial_review_${CHAPTER}.md"
  REVIEW="${PROJECT_DIR}/review_chapter_${CHAPTER}.md"
  REVIEW_VERIFY="${PROJECT_DIR}/review_chapter_${CHAPTER}_verifica.md"
  BOOK_NOTE="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/book_note.md"
  REWRITE_PLAN="${PROJECT_DIR}/rewrite_plan_chapter_${CHAPTER}.md"
  PARAGRAPHS="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/paragraphs.md"
  FINDINGS_FILE="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/findings.json"
  RATCHET_UNITS="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/ratchet_units.json"
  RATCHET_PATCH="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/revision_patch.json"
  RATCHET_NOTES="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/ratchet_review_notes.md"
  RATCHET_REPORT="${PROJECT_DIR}/ratchet_report_${CHAPTER}.md"
  READER_REVIEW="${PROJECT_DIR}/reader_review_${CHAPTER}.md"
  EDITORIAL_CHECK="${PROJECT_DIR}/editorial_check_${CHAPTER}.md"
  READER_CHECK="${PROJECT_DIR}/reader_check_${CHAPTER}.md"
  READER_SCORE="${PROJECT_DIR}/reader_score_${CHAPTER}.md"
  LOCKED_FINDINGS="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/locked_findings.json"
  APPROVED_TEXT="${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/approved_text.md"
  RATCHET_SOURCE="${ADVERSARIAL}"
  RATCHET_KIND="adversarial"
  RATCHET_WHO="Adversarial Reviewer's blocking"
  AUTHOR_PROPOSALS_TITLE="«Proposte per l'autore»"
}
set_chapter_paths

# ─── COLORS ────────────────────────────────────────────────────────────────
RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'
BLUE='\033[0;34m'; CYAN='\033[0;36m'; BOLD='\033[1m'; DIM='\033[2m'; NC='\033[0m'

log()     { echo -e "${BLUE}[RALPH]${NC} $*"; }
ok()      { echo -e "${GREEN}[✓]${NC} $*"; }
warn()    { echo -e "${YELLOW}[!]${NC} $*"; }
err()     { echo -e "${RED}[✗]${NC} $*" >&2; }
info()    { echo -e "${DIM}    $*${NC}"; }
divider() { echo -e "\n${BOLD}${CYAN}══════════════════════════════════════════════════════════${NC}"; \
            echo -e "${BOLD}${CYAN}  $*${NC}"; \
            echo -e "${BOLD}${CYAN}══════════════════════════════════════════════════════════${NC}\n"; }

# ─── HELPERS ───────────────────────────────────────────────────────────────
file_exists()  { [[ -f "$1" ]]; }
should_run()   { ! file_exists "$1" || $FORCE; }
timestamp()    { date '+%Y-%m-%d %H:%M:%S'; }

log_run() {
  local phase="$1"
  mkdir -p "$LOG_DIR"
  echo "${LOG_DIR}/chapter_${CHAPTER}_${phase}_$(date +%Y%m%d_%H%M%S).log"
}

# Per-response output cap for the claude CLI. Opus 5.5 and Sonnet 5 accepted up to 128K. At 32000 the
# Adversarial Reviewer (xhigh) failed on chapter 1 with "response exceeded the 32000 output token
# maximum" while writing its source-by-source review; 64000 leaves it room.
export CLAUDE_CODE_MAX_OUTPUT_TOKENS="64000"
CLAUDE_SETTINGS='{"env":{"CLAUDE_CODE_MAX_OUTPUT_TOKENS":"64000"}}'

resolve_phase_runtime() {
  local phase="$1"
  local model_key="${PHASE_MODEL_KEYS[$phase]}"
  local reasoning="${PHASE_REASONING_LEVELS[$phase]}"
  local agent="${MODEL_TO_AGENT[$model_key]}"

  if [[ -z "$agent" ]]; then
    err "No CLI agent configured for model key: $model_key"
    exit 1
  fi

  RESOLVED_MODEL_KEY="$model_key"
  RESOLVED_REASONING="$reasoning"
  RESOLVED_AGENT="$agent"
  RESOLVED_PROVIDER_MODEL="${MODEL_TO_PROVIDER_MODEL[$model_key]:-}"
  RESOLVED_DISPLAY_NAME="${MODEL_TO_DISPLAY_NAME[$model_key]}"

  if [[ "$agent" == "agy" ]]; then
    # agy's --model flag wants the machine slug from `agy models`, e.g.
    # "gemini-3.8-flash-high" — NOT a human display string like "Gemini 3.8
    # Flash (High)". Built dynamically here (version extracted from the model
    # key) so a new Gemini point release only requires adding it to
    # normalize_model_key — not another hardcoded case arm here.
    if [[ "$model_key" =~ ^gemini-4-(hydrogen|neon)$ ]]; then
      # Gemini 4 slugs: gemini-4-<name>-<low|medium|high|xhigh>; every level exists.
      RESOLVED_PROVIDER_MODEL="gemini-4-${BASH_REMATCH[1]}-${reasoning}"
    elif [[ "$model_key" =~ ^gemini-flash-([0-9]+\.[0-9]+)$ ]]; then
      local gemini_version="${BASH_REMATCH[1]}"
      local gemini_level="$reasoning"
      if [[ "$reasoning" == "xhigh" ]]; then
        warn "agy/Gemini Flash has no 'xhigh' tier (only low|medium|high). Falling back to 'high' for phase '${phase}'."
        gemini_level="high"
        RESOLVED_REASONING="high"
      fi
      RESOLVED_PROVIDER_MODEL="gemini-${gemini_version}-flash-${gemini_level}"
    else
      err "Unsupported agy model key: ${model_key} (expected gemini-flash-<major.minor>, gemini-4-hydrogen or gemini-4-neon)"
      exit 1
    fi
  fi
}

build_automation_prompt() {
  local prompt="$1"
  cat <<EOF
$prompt

CRITICAL AUTOMATION INSTRUCTION:
You are running inside the Ralph automated writing pipeline.
When you have finished writing or editing files, you MUST write your final status line to '${OUTPUT_FILE}'.
The file must contain one line: "<PHASE> DONE". It only signals that you have finished; the
runner decides the outcome from the JSON result described in the prompt, never from this line.

Do not only print the status to stdout. Persist it to '${OUTPUT_FILE}' before you stop.
EOF
}

wait_for_agent_output_file() {
  local log_file="$1"
  local timeout="${2:-$AGENT_WAIT_TIMEOUT_DEFAULT}"
  local elapsed=0
  local check_interval=5

  while [[ ! -f "$OUTPUT_FILE" ]]; do
    if [[ $elapsed -ge $timeout ]]; then
      err "Timeout waiting for ${RESOLVED_AGENT} to write ${OUTPUT_FILE##*/}."
      exit 1
    fi
    sleep "$check_interval"
    elapsed=$((elapsed + check_interval))
    echo -n "." >&2
  done
  echo "" >&2

  local output
  output="$(cat "$OUTPUT_FILE")"
  echo "$output" | tee "$log_file"
  rm -f "$OUTPUT_FILE"
}

run_agent() {
  local phase="$1"
  local prompt="$2"
  local log_file="${3:-/dev/null}"
  local full_prompt
  local wait_timeout="$AGENT_WAIT_TIMEOUT_DEFAULT"
  local agy_status=0
  # The Adversarial Reviewer opens the original sources too: it gets the researcher's time.
  [[ "$phase" == "researcher" || "$phase" == "adversarial" ]] && wait_timeout="$AGENT_WAIT_TIMEOUT_RESEARCHER"

  resolve_phase_runtime "$phase"

  # Unique per chapter, phase and process: parallel runs must not cross-talk.
  OUTPUT_FILE="${OUTPUT_FILE_BASE}_ch${CHAPTER}_${phase}_$$"
  trap 'rm -f "$OUTPUT_FILE"' EXIT

  if $DRY_RUN; then
    echo -e "${DIM}[DRY-RUN] Would invoke ${RESOLVED_AGENT} with ${RESOLVED_DISPLAY_NAME} (${RESOLVED_REASONING}) as ${RESOLVED_PROVIDER_MODEL}${NC}"
    echo -e "${DIM}          Prompt preview: $(echo "$prompt" | head -3 | tr '\n' ' ')...${NC}"
    return 0
  fi

  # Tests: a mock agent replaces the model CLI (no model, no network).
  if [[ -n "${RALPH_AGENT_MOCK:-}" ]]; then
    local prompt_file mock_rc=0
    prompt_file=$(mktemp)
    printf '%s' "$prompt" > "$prompt_file"
    RALPH_PHASE="$CURRENT_PHASE" RALPH_MODEL_PHASE="$phase" RALPH_CHAPTER="$CURRENT_CHAPTER" \
      RALPH_RESULT_FILE="$CURRENT_RESULT" RALPH_INPUT_SHA="$CURRENT_INPUT_SHA" \
      RALPH_PROMPT_FILE="$prompt_file" RALPH_BOOK_DIR="$PROJECT_DIR" \
      "$RALPH_AGENT_MOCK" > "$log_file" 2>&1 || mock_rc=$?
    rm -f "$prompt_file"
    return $mock_rc
  fi

  case "$RESOLVED_AGENT" in
    claude)
      claude -p "$prompt" \
        --permission-mode bypassPermissions \
        --model "$RESOLVED_PROVIDER_MODEL" \
        --effort "$RESOLVED_REASONING" \
        --add-dir "$PROJECT_DIR" \
        --settings "$CLAUDE_SETTINGS" \
        2>&1 | tee "$log_file"
      ;;
    codex)
      full_prompt="$(build_automation_prompt "$prompt")"
      rm -f "$OUTPUT_FILE"
      printf "%s" "$full_prompt" | codex exec \
        --model "$RESOLVED_PROVIDER_MODEL" \
        -c "model_reasoning_effort=\"${RESOLVED_REASONING}\"" \
        --dangerously-bypass-approvals-and-sandbox \
        --ephemeral \
        - >/dev/null 2>"${log_file}.err" || {
          local codex_status=$?
          # e.g. a usage limit: say so instead of failing silently.
          err "codex exited with code ${codex_status} — see ${log_file##*/}.err"
          grep -m3 '^ERROR' "${log_file}.err" >&2 || tail -3 "${log_file}.err" >&2
          return $codex_status
        }
      wait_for_agent_output_file "$log_file" "$wait_timeout"
      ;;
    agy)
      full_prompt="$(build_automation_prompt "$prompt")"
      rm -f "$OUTPUT_FILE"
      # --print takes an OPTIONAL inline value: passing the prompt as a trailing
      # argument makes agy swallow the next flag as the prompt and ignore the
      # real one ("--print took \"--dangerously-skip-permissions\" as its
      # prompt"). It exits 2 before running anything, so the status file never
      # appears and the wait loop below burns the full timeout. Attach the
      # prompt to the flag and keep it last.
      agy --dangerously-skip-permissions \
        --model "$RESOLVED_PROVIDER_MODEL" \
        --add-dir "$PROJECT_DIR" \
        --print-timeout "$((wait_timeout / 60))m" \
        --print="$full_prompt" >/dev/null 2>"${log_file}.err" || agy_status=$?
      if [[ ${agy_status:-0} -ne 0 ]]; then
        err "agy exited with code ${agy_status} — see ${log_file##*/}.err"
        head -5 "${log_file}.err" >&2
        return 1
      fi
      wait_for_agent_output_file "$log_file" "$wait_timeout"
      ;;
    *)
      err "Unsupported CLI agent: $RESOLVED_AGENT"
      exit 1
      ;;
  esac
}

# ─── STATE MODULE ──────────────────────────────────────────────────────────
# Every decision about states, freshness and verdicts is taken by ralph_state.py
# from manifests and structured results, never from an agent's own claim.
RALPH_STATE_PY="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/ralph_state.py"
# Loaded as a module, so that Python keeps the compiled file: a direct run compiles it at every call.
st() {
  python3 -c 'import sys; sys.path.insert(0, sys.argv.pop(1)); import ralph_state; sys.exit(ralph_state.main())' \
    "${RALPH_STATE_PY%/*}" --root "$PROJECT_DIR" "$@"
}

CURRENT_CHAPTER=""
CURRENT_PHASE=""
CURRENT_RESULT=""
CURRENT_INPUT_SHA=""
EDITORIAL_MODE=""   # "cut" while the subtraction pass runs last, on the reader's review

is_numeric_chapter() { [[ "$1" =~ ^[0-9]+$ ]]; }

# Author's rule for all his books (12 December 2026): see STYLE_BIBLE.md § Ironia.
irony_rule() {
  cat <<'ENDIRONY'
IRONY THE READER MAY MISS (author's rule, STYLE_BIBLE.md § Ironia): when a fact is ironic only for an informed
reader, one short, dry quip that makes the irony explicit is welcome, within the usual limit (one sentence, not a
register; never at victims, never in passages on death, violence or persecution, never bending a fact). No pass
removes an existing quip on the ground that the fact is ironic by itself: list it for the author instead, with
the exact quote.
ENDIRONY
}

# Author's decisions, 23 December 2026 (STYLE_BIBLE.md, Patto con il lettore; INSTRUCTION.md section 3).
# One wording for every prompt that writes, one for every prompt that judges.
pact_rule() {
  cat <<'ENDPACT'
PACT WITH THE READER (author's rule, STYLE_BIBLE.md, Patto con il lettore): the text tells the most probable version as
a story; how solid it is, and who says so, goes in the footnotes. Doubt enters the text only where it changes the story,
once, never as a refrain. A source is named in the text only when it is itself a character or an event of the story.
People doing things come before documents saying things. What does not move the story goes to a note or is cut.
The ledger's fields narrative_usage, limitations and narrative_label say how far a claim may go: text and note TOGETHER
must honour them. Where they ask to name a scholar, declare a tradition or give a competing version, the note does it.
ENDPACT
}

blocking_rule() {
  cat <<'ENDBLOCK'
WHAT MAY BLOCK (author's rule, 23 December 2026): only a factual error (an invented quote, scene, thought or detail
included), or a statement stronger than the ledger allows AFTER reading the text and its footnote together. A caution,
a source, an attribution or a competing version present in the note counts as present: the text may tell the most
probable version as a story. Never ask for more caution, more names or more versions in the text, not even as advice:
where something is missing, the correction is a more accurate word in the text or a line in the note.
ENDBLOCK
}

NOTES_FORMAT="Standard Markdown footnotes: a marker [^1] in the text, numbered 1, 2, 3... in order of first use; the definitions
after the running text, at the end of the file, one paragraph each, starting with the marker ([^1]: ...)."

SAME_CHAPTER_LEDGER="An entry the ledger holds about this same chapter describes an earlier version of it: it is neither a
model to follow nor an echo to avoid."

voice_rules() {
  if [[ "$CHAPTER" == "prefazione" ]]; then
    cat <<ENDVOICE
VOICE (preface exception): this is not written by the persona "Lo storico narratore". It is the human
author's own first-person account (the author named in ${PROJECT_DIR}/PUBLISH_CONFIG.md). It must not
celebrate technology. It states who is responsible for the book's conclusions (the author); how sources
were checked, by whom and with which limits; what the tools cannot guarantee; what the human author
contributed and decided at each step. It describes what actually happened, from the records listed in
the struttura, never what was only planned. Documentary integrity rules of STYLE_BIBLE.md still apply.
ENDVOICE
  else
    echo "VOICE: the persona \"Lo storico narratore\" of ${STYLE_BIBLE} (read its activation phrase first)."
    echo ""
    pact_rule
    echo ""
    irony_rule
  fi
}

# ─── STATUS ────────────────────────────────────────────────────────────────
show_status() {
  echo ""
  echo -e "${BOLD}Chapter ${CHAPTER} — Pipeline Status${NC}"
  echo "────────────────────────────────────────────────────"
  local f
  for f in "$STRUTTURA" "$DOSSIER" "$EVIDENCE" "$VALIDATA" "$DRAFT_PROSE" "$CHAPTER_FILE" "$ADVERSARIAL" "$REVIEW"; do
    if file_exists "$f"; then ok "${f##*/}"; else warn "${f##*/} — not found"; fi
  done
  file_exists "$FEEDBACK" && warn "${FEEDBACK##*/} exists (chapter needs revision)"
  echo ""
  st status "$CHAPTER" || true
  echo ""
  echo -e "${DIM}Manifest: ${PROJECT_DIR}/.ralph/chapter_${CHAPTER}/manifest.json — Logs: ${LOG_DIR}/${NC}"
  echo ""
}

# ─── GENERIC TRACKED PHASE ─────────────────────────────────────────────────
# Fail closed: a phase that is not ready (pilot gate, missing or stale
# upstream) never starts.
require_ready() {
  local phase="$1"
  $DRY_RUN && return 0
  if ! st pilot-check "$CHAPTER"; then
    err "Chapter ${CHAPTER}: production is blocked until the author records the pilot review (PILOT_REVIEW.md)."
    exit 1
  fi
  if ! st ready "$CHAPTER" "$phase"; then
    err "Phase ${phase} cannot run yet for chapter ${CHAPTER} (see the reason above; ./ralph.sh ${CHAPTER} status)."
    exit 1
  fi
}

# True when the phase can be skipped: last run succeeded with a positive
# verdict, outputs unchanged, inputs unchanged, upstream fresh.
phase_is_current() {
  $FORCE && return 1
  $DRY_RUN && return 1
  st passed "$CHAPTER" "$1" 2>/dev/null
}

# run_tracked <chapter> <phase> <model_phase> <prompt>
# Returns the exit code of the state module's commit (see ralph_state.py).
run_tracked() {
  local ch="$1" phase="$2" model_phase="$3" prompt="$4"
  local log_file; log_file=$(log_run "$phase")
  log "Running ${phase}... (log: ${log_file##*/})"
  if $DRY_RUN; then
    run_agent "$model_phase" "$prompt" "$log_file"
    ok "[DRY-RUN] Would validate the result and update .ralph/chapter_${ch}/manifest.json"
    return 0
  fi
  local force_flag=()
  $FORCE && force_flag=(--force)
  [[ "$phase" == "editorial" && "$EDITORIAL_MODE" == "cut" ]] && force_flag+=(--mode cut)
  CURRENT_INPUT_SHA=$(st begin "$ch" "$phase" "${force_flag[@]}") || { err "Cannot start ${phase} for ${ch}."; exit 1; }
  CURRENT_CHAPTER="$ch"
  CURRENT_PHASE="$phase"
  CURRENT_RESULT=$(st result-path "$ch" "$phase")
  local contract; contract=$(st contract "$ch" "$phase" "$CURRENT_INPUT_SHA") || exit 1
  local agent_rc=0
  run_agent "$model_phase" "${prompt}
${contract}" "$log_file" || agent_rc=$?
  local rc=0 summary
  summary=$(st commit "$ch" "$phase" "$agent_rc") || rc=$?
  if [[ $rc -eq 0 ]]; then ok "$summary"; else warn "$summary"; fi
  return $rc
}

expect_ok() {
  local rc="$1" name="$2"
  [[ $rc -eq 0 ]] && return 0
  err "${name} did not complete for chapter ${CHAPTER} (code ${rc}). Nothing was promoted."
  exit 1
}

# ─── ARCHITECT (phase 1: before research) ──────────────────────────────────
run_architect() {
  divider "🏛️  ARCHITECT phase 1 — Chapter ${CHAPTER}"

  if file_exists "$STRUTTURA" && ! $FORCE; then
    ok "Struttura exists ($(struttura_state_of "$STRUTTURA")). Phase 1 runs only on a missing struttura or with --force."
    return 0
  fi

  local prev_context=""
  if is_numeric_chapter "$CHAPTER"; then
    local prev=$((CHAPTER - 1))
    file_exists "${PROJECT_DIR}/chapter_${prev}.md" && \
      prev_context="- Skim the previous chapter for continuity: ${PROJECT_DIR}/chapter_${prev}.md"
  fi

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE CHAPTER ARCHITECT, phase 1 (before research), for this book project.
You do not write prose. You write a falsifiable plan: hypotheses, not theses.

## Read These Files First (in this order)
1. Read ${INSTRUCTION} — sections 2 and 3 (pipeline, states, Architect phase 1)
2. Read ${PRD} — content contract (4.1), analysis tools (6), book principle (7)
3. Read ${BOOK_ARCH} — this chapter's function, suggested architecture and indicative target
4. Read ${LEDGER} — what earlier chapters actually wrote; if you repeat an earlier opening, structure or
   ending, say why in the struttura (a deliberate echo is allowed, an unexamined one is not)
5. Read ${STYLE_BIBLE}
${prev_context}

## Output: Write EXACTLY This File Using the Write Tool
${STRUTTURA}

It must start with the line "**Stato struttura:** SCAFFOLDED" (after the title) and contain, in order:
Pre-flight checks; "Ipotesi di lavoro [HYPOTHESIS]" (hypothesis, research question, what would falsify it);
Grado di certezza; Aperture possibili; Persona e seconda vita (with "Ipotesi sulla linea [HYPOTHESIS]" and the six
dimensions origine, realizzazione, diffusione, controllo, conseguenze, memoria, qualitative only); Punti contesi;
NUF in three categories, one per line starting with utility(factual) [BLOCCANTE], utility(understanding) [BLOCCANTE]
or utility(narrative) [QUALITATIVO], that do not presuppose the research result; BEAT LIST as a proposal fitting the
suggested architecture (4-8 beats, indicative word targets); REVIEWER READINESS NOTES; RESEARCHER BRIEF; TARGET.
No mandatory opening type, no mandatory closing, no obligation to debunk a popular myth.
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" architect architect "$PROMPT" || rc=$?
  expect_ok "$rc" "Architect phase 1"
}

struttura_state_of() {
  local s
  s=$(grep -m1 -oE '\*\*Stato struttura:\*\* *(SCAFFOLDED|RESEARCH_VALIDATED)' "$1" 2>/dev/null | grep -oE 'SCAFFOLDED|RESEARCH_VALIDATED' || true)
  echo "${s:-UNKNOWN}"
}

# ─── RESEARCHER ────────────────────────────────────────────────────────────
run_researcher() {
  divider "🕵️  RESEARCHER — Chapter ${CHAPTER}"

  if phase_is_current researcher; then
    ok "Dossier and evidence ledger are current. Skipping (--force to redo)."
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && st ledger-cleared "$CHAPTER" 2>/dev/null; then
    ok "The evidence ledger is the one the targeted revision corrected and cleared. Skipping (--force to redo)."
    return 0
  fi
  require_ready researcher

  local oracle_line="" invalid_line=""
  file_exists "$ORACLE" && oracle_line="5. Read ${ORACLE} — check existing answers before searching"
  file_exists "$INVALIDATED" && invalid_line="0. FIRST read ${INVALIDATED}: claims the Adversarial Reviewer found contradicted by their original sources. Correct each one, downgrade it, or remove it; never return it unchanged as verificato."
  local adversarial_line=""
  file_exists "$ADVERSARIAL" && adversarial_line="0b. Read ${ADVERSARIAL}, the last adversarial review of this chapter: its findings classed dossier_misreading,
   inadequate_source and inaccessible_source are research problems. Fix the source or the claim in the ledger; do not
   defend the old wording."
  local notebook_url
  notebook_url=$(grep -m1 -oE 'https://notebook[a-z]*\.google\.com/notebook/[A-Za-z0-9-]+' "$INSTRUCTION" || true)

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE RESEARCHER — forensic investigator for this book project.
Prime directive: no invention, no narrative. You may contradict the Architect's hypotheses, and you must say so.

## Read These Files First
${invalid_line}
${adversarial_line}
1. Read ${STRUTTURA} — hypotheses, contested points and RESEARCHER BRIEF
2. Read ${INSTRUCTION} — section 3, Researcher: sources, evidence ledger schema, triangulation by adequacy
3. Read ${PRD} — sections 4.1, 6 and 7
4. Read ${LEDGER} — facts already explained in earlier chapters
${oracle_line}

## The book's source corpus comes first
The NotebookLM notebook of this book is ${notebook_url:-named in INSTRUCTION.md section 1}. Query it with the notebooklm
skill (ask_question with that notebook URL) BEFORE searching the web, starting from the sources whose title carries
this chapter's prefix ("C${CHAPTER} - "). Each answer comes from documents: open or locate the document it cites and enter it in the
ledger with its full bibliographic reference (author, title, year, edition, pages), never as "NotebookLM".
At the top of the dossier, list the notebook sources you actually consulted, and the web sources added for gaps.
If the notebook cannot be queried, say exactly why at the top of the dossier (the error you got); do not replace
it silently with your own memory of the literature: a claim you could not check in a source is da_verificare.

## Method
- Loop 1 (Macro): dates, places and chronology; for each event the oldest source and its distance in years.
- Loop 2 (People): predecessors, rivals, collaborators, editors, successors, institutions, with dates.
- Loop 3 (Concrete detail): only details attested by a source (places, objects, documents, numbers, quotes).
- Loop 4 (Triangulation by adequacy, not count): two modern books citing one chronicle are not independent;
  one authentic primary document can suffice. Record type, temporal proximity and independence of each source.
- For the six dimensions of the line (origine, realizzazione, diffusione, controllo, conseguenze, memoria),
  collect evidence; do not decide the line.
- A statement that no source says something ("no earlier source gives the list", "none of the texts has him
  say it", "neither source documents patrons") must name, in the claim, the sources you actually checked for it,
  and say only that those sources are silent. If you cannot name them, cut the statement. This applies with
  full force when you correct an invalidated claim.

## Output 1: Write ${DOSSIER}
Sections [PUBLIC] (each fact with a reader label: documentato / tradizione / ricostruzione), [SHADOW]
(attested concrete details), [CONFLICT] (contradictions between sources and schools), and a final section
"Ipotesi della struttura" saying for each hypothesis whether the evidence supports, corrects or refutes it,
citing claim ids. Facts that cannot be verified: [BLOCKED: needs human input — what is missing].

## Output 2: Write ${EVIDENCE}
A YAML list, one item per material claim, with exactly the fields of the schema in INSTRUCTION.md section 3
(claim_id like C01, claim, claim_type, sources with ref/type/temporal_proximity/independence/locator, confidence,
historiographical_status, narrative_label, narrative_usage, limitations, supports_hypotheses,
challenges_hypotheses, verification_status). The runner validates it: invalid YAML, missing fields, duplicate
ids, values outside the enums or sources without ref fail the phase.
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" researcher researcher "$PROMPT" || rc=$?
  expect_ok "$rc" "Researcher"
}

# ─── ARCHITECT (phase 2: after research) ───────────────────────────────────
run_architect2() {
  divider "🏛️  ARCHITECT phase 2 — Chapter ${CHAPTER} (research validation)"

  if phase_is_current architect2; then
    ok "Validated struttura is current with the research. Skipping (--force to redo)."
    return 0
  fi
  require_ready architect2

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE CHAPTER ARCHITECT, phase 2 (after research), for this book project.
You do not write prose. You revise the chapter plan in the light of the evidence.

## Read These Files First
1. Read ${INSTRUCTION} — section 2.1 (states) and section 3 (Architect phase 2)
2. Read ${STRUTTURA} — the plan written before research (its hypotheses are HYPOTHESIS, not facts)
3. Read ${DOSSIER} and ${EVIDENCE} — the evidence, including the section "Ipotesi della struttura"
4. Read ${BOOK_ARCH} and ${LEDGER} — suggested architecture and what earlier chapters actually wrote
5. Read ${PRD} — sections 4.1, 6 and 7
6. Read ${STYLE_BIBLE} — the pact with the reader

$(pact_rule)
${SAME_CHAPTER_LEDGER}

## Task
- Turn each hypothesis into a FINDING supported by claim ids (C01, C02...), or abandon it and say why.
- Place the line for each dimension (origine, realizzazione, diffusione, controllo, conseguenze, memoria)
  on the evidence only. Qualitative, no scores.
- Confirm or change the suggested architecture, with the reason. If you repeat an earlier chapter's
  architecture, opening or ending, justify it editorially (a deliberate echo is allowed).
- Redesign the beats on what the material really allows: no scene the dossier does not support. If ${VALIDATA} or a
  chapter text already exists, it is an earlier version: do not start from its beats.
- One central question, asked in the first page and paid by the ending. Each beat is a step of the story: who does
  what, what changes, why the reader wants the next one; not a source, a document or a type of evidence.
- For each beat say in three lists what is told in the text (few facts, the ones that move the story), what goes in a
  note, and what is cut. A true fact that moves nothing is cut. Mark where a fact is ironic.
- Update the factual NUFs with verified claim ids; keep understanding NUFs neutral about the result. A NUF asks only
  for what the reader must take away; text and notes together satisfy it, and none may require the text to name a
  source, state a degree of certainty or list every actor.
- Keep the plan short, about 2,500 words: it is a story line for the Writer, not a second ledger. Do not repeat the
  ledger's wordings and exclusions. The word target is a ceiling for the running text, notes excluded.
  Keep the NUF lines in the form utility(category) [BLOCCANTE] or [QUALITATIVO]: the runner numbers them.
- Mark contested points the evidence did not confirm as not to be used.

## Output: Write EXACTLY This File Using the Write Tool
${VALIDATA}
A complete validated struttura (do not edit ${STRUTTURA}, which stays the record of the hypotheses), with the line
"**Stato struttura:** RESEARCH_VALIDATED" after the title and a section "## Revisione dopo la ricerca" listing what
changed with respect to the hypotheses. Every claim id you cite must exist in the evidence ledger.
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" architect2 architect2 "$PROMPT" || rc=$?
  expect_ok "$rc" "Architect phase 2"
}

# ─── WRITER STAGE 1 ────────────────────────────────────────────────────────
run_writer1() {
  divider "✍️  WRITER Stage 1 — Chapter ${CHAPTER} (prose)"

  if phase_is_current writer1; then
    ok "Draft prose is current. Skipping (--force to override)."
    return 0
  fi
  require_ready writer1

  local feedback_directive=""
  if file_exists "$FEEDBACK"; then
    warn "${FEEDBACK##*/} found — Writer will address Editor feedback."
    feedback_directive="0. FIRST read ${FEEDBACK} and fix every violated gate and every missing NUF it lists."
  fi
  local voice; voice=$(voice_rules)

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE WRITER, Stage 1 (prose), for this book project.

${voice}

## Read These Files (stateless, read everything fresh)
${feedback_directive}
1. Read ${STYLE_BIBLE} — voice and documentary integrity
2. Read ${VALIDATA} — the RESEARCH_VALIDATED plan: findings, line by dimension, beats, NUFs
3. Read ${EVIDENCE} and ${DOSSIER} — every material claim comes from the evidence ledger
4. Read ${LEDGER} — what earlier chapters already explained and how they opened and closed. ${SAME_CHAPTER_LEDGER}
5. Read ${INSTRUCTION} — section 3, Writer Stage 1

## Rules
- Follow the design of the validated struttura, not a mechanical order; the form fits this chapter's material.
- Never invent a scene, dialogue, thought, feeling, gesture, weather or setting. General context does not
  authorise a particular detail. When sources do not allow a scene, say briefly what happened and move on.
- The reader meets the central question in the first page. The plan's word target is a ceiling for the running text.
- Footnotes carry sources, degree of certainty, scholars and competing versions, only from the ledger, in plain short
  sentences. ${NOTES_FORMAT}
- No phrases about the research process, no claim ids (C01...) anywhere, notes included.
- Keep influence, merit, causal contribution and responsibility distinct (PRD section 7).
- A statement that no source says something ("nessuna fonte...", "nessuno dei testi...") belongs in a note, with the
  sources actually checked, taken from the ledger claim it rests on; if the claim does not name them, cut it.
- No prescribed frequency of scenes, sensory details, breaks or short sentences; no memorable closing line for effect.
- If you hit the token limit, stop at a clean boundary and write [CONTINUE: what comes next]. The runner treats
  a draft with [CONTINUE as incomplete and does not let it go further.

## Output: Write EXACTLY This File Using the Write Tool
${DRAFT_PROSE}
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" writer1 writer1 "$PROMPT" || rc=$?
  expect_ok "$rc" "Writer Stage 1"
}

# ─── WRITER STAGE 2 (subtraction pass) ─────────────────────────────────────
run_writer2() {
  divider "✂️  WRITER Stage 2 — Chapter ${CHAPTER} (subtraction pass)"

  if phase_is_current writer2; then
    ok "Chapter text is current. Skipping (--force to override)."
    return 0
  fi
  require_ready writer2
  local voice; voice=$(voice_rules)

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE WRITER, Stage 2: the subtraction pass, for this book project.
Your job is to remove, not to add.

${voice}

## Read These Files
1. Read ${STYLE_BIBLE} — closed list of banned phrases, patterns to avoid, editorial checklist
2. Read ${DRAFT_PROSE} — the text to cut. It is your input: never edit it in place. Write the cut text only to
   ${CHAPTER_FILE}; if ${DRAFT_PROSE} changes during this phase, the runner rejects the phase.
3. Read ${LEDGER} — what the reader already knows from earlier chapters

## Remove
Facts, names, dates and qualifications that do not move the story (cut them, or move them into the note they belong
to); doubts repeated after the first; sources named in the text that are not characters of the story; superfluous phrasing; showy voice; unnecessary transitions; sententious endings of paragraphs or sections;
redundant demonstrations (one example where there are three); repeated explanations; antitheses, paradoxes
and memorable lines made for effect; anything the ledger shows was already explained.

## Preserve
The natural variation of sentences; the order of the draft; the dry quips; the note of every statement that stays.
Do not introduce new facts. Do not change what the evidence supports: text and note together never say more than the
draft and its notes did. ${NOTES_FORMAT}

## Output: Write EXACTLY This File Using the Write Tool
${CHAPTER_FILE}
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" writer2 writer2 "$PROMPT" || rc=$?
  expect_ok "$rc" "Writer Stage 2"
}

# ─── ADVERSARIAL REVIEWER ──────────────────────────────────────────────────
run_adversarial() {
  divider "🗡️  ADVERSARIAL REVIEWER — Chapter ${CHAPTER}"

  if ! $FORCE && ! $DRY_RUN && st fresh "$CHAPTER" adversarial 2>/dev/null; then
    ok "Adversarial review is current for this text. Skipping (--force to redo)."
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && st fresh "$CHAPTER" ratchet 2>/dev/null; then
    ok "The targeted revision closed every blocking finding on this text. Skipping (--force to redo)."
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && [[ "$(st text-origin "$CHAPTER")" =~ ^(editorial|cut)$ ]]; then
    # A text the editorial pass or the last subtraction wrote is checked for regressions against the approved text, not reviewed anew.
    run_editorial_check
    return 0
  fi
  require_ready adversarial

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project. You do not judge or edit prose.
You attack the chapter's causal inferences, its neglected competing interpretations and its attributions
(to the person, to predecessors, collaborators, successors).

## Read These Files
1. Read ${CHAPTER_FILE}, and ${PARAGRAPHS}: the same text split into numbered paragraphs (P01, P02...)
2. Read ${EVIDENCE} and ${DOSSIER}
3. Read ${VALIDATA} — the findings the chapter is supposed to rest on
4. Read ${PRD} — section 7 (causal contribution, merit, influence, responsibility are distinct)
5. Read ${INSTRUCTION} — section 3, Adversarial Reviewer (independent verification)

## Independent verification of central claims
Presence in the evidence ledger is not evidence. For the central claims, open the original sources cited in the
ledger when they are accessible to you, and check them yourself: decisive literal quotes; claims the interpretation
depends on; attributions of individual responsibility; contested causal conclusions; quantitative data supporting
an interpretation; claims that contradict consolidated historiography.
Classify every finding as one of: manuscript_error (the chapter misstates the ledger), dossier_misreading (the
ledger misstates its source), inadequate_source (the source cannot carry the claim), inaccessible_source (you could
not check it: declare it, never count it as verified), contested_interpretation (a legitimate scholarly dispute).
A claim whose original source contradicts the ledger goes in invalidated_claims: the runner then has the ledger
corrected and revises only the paragraphs your blocking findings name; every other paragraph stays as it is. Footnotes
are paragraphs too: when the correction belongs in a note, name the note's paragraph together with the text's.

$(blocking_rule)

## Output: Write ${ADVERSARIAL}
One finding per item, with an id (B-01, B-02... for BLOCKING; A-01... for ADVISORY), quoting the exact sentence,
with the paragraph ids, the claim ids involved, its class, and marked:
- BLOCKING: a material claim, an attribution or a causal conclusion stronger than the ledger allows, text and note
  read together; fabricated quote; invented scene, dialogue, thought or detail; material factual error.
- ADVISORY: a competing interpretation worth a line in a note.
Do not modify ${CHAPTER_FILE}.
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" adversarial adversarial "$PROMPT" || rc=$?
  case $rc in
    0) return 0 ;;
    5)
      if $RATCHET_FOLLOWS; then
        warn "BLOCKING findings: targeted revision of the paragraphs they name (ratchet)."
        run_ratchet
        return 0
      fi
      err "The Adversarial Reviewer raised BLOCKING findings. Run ./ralph.sh ${CHAPTER} ratchet (or the full"
      err "pipeline): only the paragraphs the findings name are revised, the rest of the chapter stays as it is."
      exit 5
      ;;
    *) expect_ok "$rc" "Adversarial Reviewer" ;;
  esac
}

# ─── CONVERGENCE RATCHET (targeted revision after a BLOCKING review) ───────
# Author's decision (10 December 2026): corrections must make the text converge. Paragraphs and
# claims without a blocking finding are locked; each iteration revises only the paragraphs of the
# open findings, the Adversarial Reviewer re-reviews only those, and a revision is kept only if it
# closes its findings without a new blocking problem. The open count must fall at every iteration:
# when it does not, the runner stops with a report (ralph_state.py decides all of this).
RATCHET_FOLLOWS=false

findings_extract_prompt() {
  if [[ "$RATCHET_KIND" == "reviewer_verify" ]]; then
    cat <<ENDPROMPT
You are a careful clerk for this book project. You do not judge, add, merge or drop findings.
The Reviewer's final check scored the locked chapter below PASS and proposed edits for the author, in prose: copy
the proposals needed for approval into a structured list the runner can check. They now go through one automatic
fix round.

## Read These Files
1. Read ${RATCHET_SOURCE} — the Reviewer's final check: its summary says which proposals are needed to approve the
   text (the factual errors and the statements stronger than the ledger allows); its section ${AUTHOR_PROPOSALS_TITLE}
   gives each one with the exact quote, the proposed wording and the reason
2. Read ${PARAGRAPHS} — the chapter split into numbered paragraphs (P01, P02...)
3. Read ${EVIDENCE} — to name the claim ids a proposal rests on

Copy every proposal the review names as needed for approval, and every correction of a factual error (a sentence
the cited source contradicts, or one that says more or less than its source), with the Reviewer's id. If the review
does not say which are needed, copy those about factual accuracy. Every other proposal (style, rhythm, context,
recommended additions) stays out. For each: the paragraphs it touches (every paragraph whose text the proposal
changes), the quoted sentence copied exactly from the chapter (the first one, if a proposal changes several), the
problem in one or two sentences from the review, and as fix the Reviewer's proposed wording for every passage it
changes, followed by its reason.
ENDPROMPT
    return
  fi
  if [[ "$RATCHET_KIND" == "reader" ]]; then
    cat <<ENDPROMPT
You are a careful clerk for this book project. You do not judge, add, merge or drop findings.
An independent reader reviewed this chapter in prose: copy its findings of gravity alta and media into a
structured list the runner can check. Findings of gravity bassa stay out.

## Read These Files
1. Read ${RATCHET_SOURCE} — the reader's review; its numbered findings are the ones to copy, in their order
2. Read ${PARAGRAPHS} — the chapter split into numbered paragraphs (P01, P02...)
3. Read ${EVIDENCE} — only to name the claim ids of a finding that is about a fact

For each finding of gravity alta or media: the id R-NN from the reader's numbering (finding 3 is R-03), the class
reader, the claim ids only if the finding concerns a fact, the paragraphs it concerns (the paragraph holding the
passage it quotes and every other paragraph the proposed action must touch, for instance the paragraph a passage
should move to), the quoted passage copied exactly from the chapter (the reader quotes only its first words: copy
them as they are in the chapter, with the chapter's own apostrophes and quote marks), the problem for the reader in
one or two sentences, and as fix the proposed action followed by what must be preserved.
ENDPROMPT
    return
  fi
  cat <<ENDPROMPT
You are a careful clerk for this book project. You do not judge, add, merge or drop findings.
The Adversarial Reviewer's review of this chapter was written in prose: copy its BLOCKING findings
into a structured list the runner can check.

## Read These Files
1. Read ${ADVERSARIAL} — the review; its BLOCKING findings are the ones to copy, in their order and with their ids
2. Read ${PARAGRAPHS} — the chapter split into numbered paragraphs (P01, P02...)
3. Read ${EVIDENCE} — only to confirm the claim ids the review names

For each BLOCKING finding: its id as in the review, its class, the claim ids it names, the paragraphs it concerns
(the paragraph holding the sentence it quotes and every other paragraph that states the same contested fact; for an
invalidated claim, every paragraph that rests on that claim), the quoted sentence copied exactly from the chapter,
the problem in one or two sentences taken from the review, and the review's minimum correction.
ENDPROMPT
}

ratchet_research_prompt() {
  local brief notebook_url
  brief=$(st ratchet-brief "$CHAPTER")
  notebook_url=$(grep -m1 -oE 'https://notebook[a-z]*\.google\.com/notebook/[A-Za-z0-9-]+' "$INSTRUCTION" || true)
  cat <<ENDPROMPT
You are THE RESEARCHER, correcting the evidence ledger in a targeted revision of this chapter.
Prime directive: no invention, no narrative. You correct only what the ${RATCHET_WHO} findings
put in doubt; everything else in the ledger has passed the review and is locked.
$(if [[ "$RATCHET_KIND" == "reviewer_verify" ]]; then echo "These findings are the Reviewer's proposals from its final check. For a missing_context finding the reader
lacks a piece of information (who a person is, how a thread ends): if the ledger does not carry it, add it as a new
claim, from the source the proposal names (usually one the chapter already cites), with its exact locator."; fi)

${brief}

## Read These Files
1. Read ${RATCHET_SOURCE} — the full review, for the findings above
2. Read ${EVIDENCE} and ${DOSSIER}
3. Read ${INSTRUCTION} — section 3, Researcher: evidence ledger schema, triangulation by adequacy

## Method
- Check each open claim in its original source; query the book's NotebookLM notebook first
  (${notebook_url:-named in INSTRUCTION.md section 1}) with the notebooklm skill, then the web for gaps.
- Correct the claim, downgrade it (da_verificare, lower confidence, contesa) or narrow it to what the source says.
  An invalidated claim never comes back unchanged as verificato.
- Read each finding's full review section, not only its summary. Where the re-review notes above say a claim you may
  change is still wrong in the ledger or the dossier, correct it there: the Writer can only write what the ledger says.
- A statement that no source says something must name, in the claim, the sources you actually checked for it, and
  say only that those sources are silent. If you cannot name them, cut the statement.
- narrative_usage says how far the claim may go, not how the text must phrase it: cautions go in the chapter's notes.
- Edit ${EVIDENCE} in place: change only the items of the claims you may change, keep every other item exactly as it
  is, do not renumber. A new claim gets a new id after the highest one. Update in ${DOSSIER} only the passages about
  the claims you changed. If you could not reach a source, say so in the claim's limitations.
ENDPROMPT
}

ratchet_revise_prompt() {
  local voice; voice=$(voice_rules)
  if [[ "$RATCHET_KIND" == "reviewer_verify" ]]; then
    cat <<ENDPROMPT
You are THE WRITER, in the automatic fix round after the Reviewer's final check. The Reviewer scored the locked
chapter below PASS and proposed exact edits for the sentences that say more than their source. Only the paragraphs tied to those proposals may change; every
other paragraph is locked.

${voice}

## Read These Files
1. Read ${RATCHET_UNITS} — the units of this iteration: for each, the Reviewer's findings (quote, problem, and as fix
   its proposed wording and reason; review_section holds the Reviewer's full text), the paragraphs you may rewrite
   and, for context only, the paragraph before and after. rejected_before holds the re-review notes that rejected an
   earlier revision of the unit: resolve those points too
2. Read ${STYLE_BIBLE} — voice, irony within its limits, sections and footnotes, documentary integrity
3. Read ${EVIDENCE} and ${DOSSIER} — the ledger, corrected for these findings: every material claim comes from it
4. Read ${CHAPTER_FILE} — the whole chapter, so that the revised paragraphs still fit; do not edit it

## Rules
- Apply the Reviewer's proposed wording where it is right and fits the paragraph; otherwise make the smallest change
  that does what the proposal asks. Keep the voice and the rest of the paragraph.
- Every fact you add must be in the ledger. Never invent a scene, dialogue, thought, feeling, gesture, weather or setting. No phrases about the
  research process.
- A unit is kept only if the re-review finds its findings resolved and no new blocking problem in it; otherwise its
  paragraphs keep their current text. The revised paragraph must still join the paragraph before and after it.
- Footnotes: a note definition may change only if its paragraph is among those you may rewrite: a missing caution, name
  or version goes there, not in the text. Keep the markers ([^n]) with their numbers; never add or renumber one. If you cut the statement a note belongs to, cut its marker too: the runner
  then drops that note and renumbers the others, and the re-review sees which notes go. Keep a marker whose
  note still supports something the text says.
ENDPROMPT
    return
  fi
  if [[ "$RATCHET_KIND" == "reader" ]]; then
    cat <<ENDPROMPT
You are THE WRITER, revising this chapter for its reader. An independent reader, who had only the chapter and
the reader profile, reported where the text loses or misleads them. Only the paragraphs tied to those findings
may change; every other paragraph is locked.

${voice}

## Read These Files
1. Read ${RATCHET_UNITS} — the units of this iteration: for each, the reader's findings (problem, proposed action
   and what to preserve, with the reader's full text in review_section), the paragraphs you may rewrite and, for
   context only, the paragraph before and after. rejected_before holds the re-review notes that rejected an earlier
   revision of the unit: resolve those points too
2. Read ${STYLE_BIBLE} — voice, irony within its limits, sections and footnotes, documentary integrity
3. Read ${EVIDENCE} and ${DOSSIER} — the ledger: every material claim comes from it, and it is locked
4. Read ${CHAPTER_FILE} — the whole chapter, so that the revised paragraphs still fit; do not edit it
5. Read ${LEDGER} and ${BOOK_REVIEW} — how earlier chapters opened, were built and closed, and the conditions the
   Book-level Reviewer's notes set on this chapter: a revised opening, ending or transition must not repeat the
   shape of an earlier chapter's opening or ending, nor bring back a cadence a note asked to thin out

## Rules
- Do what the reader's finding asks (cut, move to a footnote, explain, reorder inside the unit, make the person
  act) and keep what it says to preserve. Where the reader misreads a fact, make the text say the fact plainly:
  never change the fact to fit the reading.
- The facts are locked. Every material statement must stay true to the ledger with its degree of certainty, its
  attribution and its source; a detail may move to a footnote, never disappear if a closed finding rests on it.
  Do not add claims the ledger does not carry. No phrases about the research process.
- Never invent a scene, dialogue, thought, feeling, gesture, weather or setting.
- A unit is kept only if the re-review finds its findings resolved and no new factual problem in it; otherwise its
  paragraphs keep their current text. The revised paragraph must still join the paragraph before and after it.
- Footnotes: the note definitions are locked. Keep the markers ([^n]) of the paragraphs you rewrite with their
  numbers; never add or renumber one. If you cut the statement a note belongs to, cut its marker too: the runner
  then drops that note and renumbers the others, and the re-review sees which notes go. Keep a marker whose
  note still supports something the text says.
ENDPROMPT
    return
  fi
  cat <<ENDPROMPT
You are THE WRITER, in a targeted revision of this chapter. The Adversarial Reviewer raised blocking findings;
only the paragraphs tied to them may change. Every other paragraph has passed the review and is locked.

${voice}

## Read These Files
1. Read ${RATCHET_UNITS} — the units of this iteration: for each, the blocking findings to resolve, the paragraphs you
   may rewrite (current text) and, for context only, the paragraph before and after. Each finding carries its full
   section of the review (review_section): the summary fields may leave details out, so resolve everything the
   section asks. rejected_before holds, for a unit whose earlier revision was rejected, the re-review notes that
   rejected it: they say exactly what was still wrong, so resolve those points too
2. Read ${STYLE_BIBLE} — voice and documentary integrity
3. Read ${EVIDENCE} and ${DOSSIER} — the corrected ledger: every material claim comes from it
4. Read ${CHAPTER_FILE} — the whole chapter, so that the revised paragraphs still fit; do not edit it

## Rules
- Resolve every finding of a unit with the smallest change that makes text and note together true to the ledger: a more
  accurate word, a line in the note, or a cut; never a caution added to the text. Keep the voice and the rest.
- A unit is kept only if the Adversarial Reviewer finds all its findings closed and no new blocking problem in it;
  otherwise its paragraphs keep their current text. Do not add claims the ledger does not carry.
- Never invent a scene, dialogue, thought, feeling, gesture, weather or setting. A statement that no source says
  something belongs in a note with the sources actually checked, taken from the ledger claim; otherwise cut it.
- The revised paragraph must still join the paragraph before and after it.
- Footnotes: a note definition may change only if its paragraph is among those you may rewrite: a missing caution, name
  or version goes there, not in the text. Keep the markers ([^n]) with their numbers; never add or renumber one. If you cut the statement a note belongs to, cut its marker too: the runner
  then drops that note and renumbers the others, and the re-review sees which notes go. Keep a marker whose
  note still supports something the text says.
ENDPROMPT
}

ratchet_review_prompt() {
  if [[ "$RATCHET_KIND" == "reviewer_verify" ]]; then
    cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project, re-reviewing the automatic fix round after the Reviewer's
final check. You do not edit prose. The Reviewer proposed edits to the locked chapter; the Writer proposes new text
for the paragraphs tied to them. You judge only those proposed paragraphs: the rest of the chapter is locked.

## Read These Files
1. Read ${RATCHET_UNITS} — for each unit: the Reviewer's findings with its full text, the current and the proposed
   text of its paragraphs, the paragraph before and after for context, and your notes on any earlier rejected
   revision of the unit
2. Read ${EVIDENCE} and ${DOSSIER} — the ledger, possibly with new claims for these findings
3. Read ${RATCHET_SOURCE} — the Reviewer's final check
4. Read ${STYLE_BIBLE} — voice and documentary integrity; ${PRD} section 7

## Independent verification
- A finding is closed when the proposed text does what the Reviewer's proposal asks (the information the reader
  lacked is there, the sentence now says what its source says), in its wording or in an equivalent one.
- Presence in the evidence ledger is not evidence: for every fact the revision adds or changes, open the original
  source the ledger cites when it is accessible to you, and check it. New BLOCKING problems follow the rule below.
  Classify each as manuscript_error, dossier_misreading, inadequate_source, inaccessible_source or
  contested_interpretation. Do not review the locked paragraphs. Do not modify ${CHAPTER_FILE}.

$(blocking_rule)

The units file lists notes_dropped: the notes the runner removes because the proposed text no longer refers to
them. A dropped note must not take away a source or a qualification a remaining statement needs; if it does, that
is a new blocking problem of the unit whose paragraphs lost the marker.
ENDPROMPT
    return
  fi
  if [[ "$RATCHET_KIND" == "reader" ]]; then
    cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project, re-reviewing a revision made for the reader.
You do not edit prose. An independent reader raised findings about how the chapter reads; the Writer proposes new
text for the paragraphs tied to them. You judge only those proposed paragraphs: the rest of the chapter is locked.

## Read These Files
1. Read ${RATCHET_UNITS} — for each unit: the reader's findings with the reader's full text, the current and the
   proposed text of its paragraphs, the paragraph before and after for context, and your notes on any earlier
   rejected revision of the unit
2. Read ${EVIDENCE} and ${DOSSIER} — the ledger, which is locked
3. Read ${RATCHET_SOURCE} — the reader's full review
4. Read ${STYLE_BIBLE} — voice and documentary integrity; ${PRD} section 7

## Your two judgements
- A finding is closed when the proposed text does what the reader asked, or otherwise removes the problem the
  reader describes, and keeps what the finding says to preserve. Judge as the reader would; say why in your notes.
- The facts must not move. Compare the proposed text with the current text and the ledger, and open the original
  sources when a sentence changed in substance. A new BLOCKING problem is: a fact lost or changed, certainty raised
  or lowered beyond the ledger, an attribution or a responsibility moved, a claim the ledger does not carry, an
  invented scene, thought or detail, a causal link the evidence does not support. Classify each as
  manuscript_error, dossier_misreading, inadequate_source, inaccessible_source or contested_interpretation.
  Do not review the locked paragraphs. Do not modify ${CHAPTER_FILE}.
The units file lists notes_dropped: the notes the runner removes because the proposed text no longer refers to
them. A dropped note must not take away a source or a qualification a remaining statement needs; if it does, that
is a new blocking problem of the unit whose paragraphs lost the marker.
ENDPROMPT
    return
  fi
  cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project, re-reviewing a targeted revision.
You do not judge or edit prose. Your earlier review raised blocking findings; the Writer proposes new text for the
paragraphs tied to them. You judge only those proposed paragraphs: the rest of the chapter is locked.

## Read These Files
1. Read ${RATCHET_UNITS} — for each unit: its blocking findings with their full review section, the current and the
   proposed text of its paragraphs, the paragraph before and after for context, and your notes on any earlier
   rejected revision of the unit
2. Read ${EVIDENCE} and ${DOSSIER} — the ledger, possibly corrected since your review
3. Read ${RATCHET_SOURCE} — your full review, for the findings' reasoning
4. Read ${PRD} — section 7 (causal contribution, merit, influence, responsibility are distinct)
5. Read ${INSTRUCTION} — section 3, Adversarial Reviewer (independent verification)

## Independent verification
Presence in the evidence ledger is not evidence. For each finding, open the original sources cited in the ledger when
they are accessible to you and check the proposed text yourself. A finding is closed only if the proposed text
resolves it; a source you could not check never counts as verified.
Then look for new BLOCKING problems in the proposed text, by the rule below. Classify each as manuscript_error, dossier_misreading,
inadequate_source, inaccessible_source or contested_interpretation. Do not review the locked paragraphs.
Do not modify ${CHAPTER_FILE}.

$(blocking_rule)

The units file lists notes_dropped: the notes the runner removes because the proposed text no longer refers to
them. A dropped note must not take away a source or a qualification a remaining statement needs; if it does, that
is a new blocking problem of the unit whose paragraphs lost the marker.
ENDPROMPT
}

run_ratchet() {
  divider "🔩  TARGETED REVISION (ratchet) — Chapter ${CHAPTER}"
  if $DRY_RUN; then
    local step
    for step in researcher writer1 adversarial; do
      CURRENT_PHASE="ratchet_${step}"
      run_agent "$step" "ratchet step on ${step}" /dev/null
    done
    $RESUME && ok "[DRY-RUN] Would first reopen a stalled ratchet (explicit --resume, logged in the report)"
    ok "[DRY-RUN] Would iterate until every blocking finding is closed, or stop when an iteration closes none"
    return 0
  fi
  local state rc
  if $RESUME; then
    # Explicit request only: reopen a ratchet that stopped on no progress. The report records it;
    # the stop rule is unchanged, so an iteration that again closes nothing stops the runner again.
    st ratchet-resume "$CHAPTER" >/dev/null || { err "Cannot resume the targeted revision for chapter ${CHAPTER}."; exit 1; }
    RESUME=false
    warn "Ratchet reopened by explicit --resume (logged in ${RATCHET_REPORT##*/})."
  fi
  state=$(st ratchet-start "$CHAPTER") || { err "Cannot start the targeted revision for chapter ${CHAPTER}."; exit 1; }
  RATCHET_KIND=$(st ratchet-source "$CHAPTER")
  case "$RATCHET_KIND" in
    editorial_check) RATCHET_SOURCE="$EDITORIAL_CHECK" ;;
    reader) RATCHET_SOURCE="$READER_CHECK" ;;
    reviewer_verify) RATCHET_SOURCE="$REVIEW_VERIFY" ;;
  esac
  case "$RATCHET_KIND" in
    reviewer_verify) RATCHET_WHO="Reviewer's final-check" ;;
    reader) RATCHET_WHO="independent reader's" ;;
    *) RATCHET_WHO="Adversarial Reviewer's blocking" ;;
  esac
  if [[ "$state" == "extract" ]]; then
    rc=0
    run_tracked "$CHAPTER" findings_extract findings_extract "$(findings_extract_prompt)" || rc=$?
    expect_ok "$rc" "Findings extraction"
    state=$(st ratchet-start "$CHAPTER") || exit 1
  fi
  while true; do
    case "$state" in
      converged) ok "Ratchet converged: every blocking finding is closed (${RATCHET_REPORT##*/})."; return 0 ;;
      stalled)
        err "Ratchet stopped: the last iteration closed no blocking finding. Nothing is retried."
        err "Report: ${RATCHET_REPORT}. The open findings need the author's decision."
        exit 6
        ;;
      open) ;;
      *) err "Unknown ratchet state: ${state}"; exit 1 ;;
    esac
    if st ratchet-needs-research "$CHAPTER"; then
      rc=0
      run_tracked "$CHAPTER" ratchet_research researcher "$(ratchet_research_prompt)" || rc=$?
      expect_ok "$rc" "Ratchet research"
    fi
    rc=0
    run_tracked "$CHAPTER" ratchet_revise writer1 "$(ratchet_revise_prompt)" || rc=$?
    expect_ok "$rc" "Ratchet revision"
    rc=0
    run_tracked "$CHAPTER" ratchet_review adversarial "$(ratchet_review_prompt)" || rc=$?
    [[ $rc -eq 6 ]] && rc=0
    expect_ok "$rc" "Ratchet re-review"
    state=$(st ratchet-start "$CHAPTER") || exit 1
  done
}

# ─── EDITOR (hard factual gates + NUFs) ────────────────────────────────────
editor_prompt() {
  local ratchet_line=""
  if st fresh "$CHAPTER" ratchet 2>/dev/null; then
    ratchet_line=", except those that
   ${RATCHET_REPORT} records as closed: the targeted revision closed them and the Adversarial Reviewer re-checked them"
  elif st fresh "$CHAPTER" editorial_check 2>/dev/null; then
    ratchet_line=". The current text comes from an editorial pass: the review of it is
   ${EDITORIAL_CHECK} (a regression check against the approved text); its BLOCKING findings count as unresolved and
   ${ADVERSARIAL} is about the earlier text. Footnotes ([^1]...) are part of the chapter: check them like the text"
  fi
  cat <<ENDPROMPT
You are THE EDITOR — factual and editorial gate for this book project.
You do not write prose. You check and score; the runner decides from your numbers.

## Read These Files (stateless)
1. Read ${INSTRUCTION} — section 3, Editor: hard gates, NUF categories, normalisation, threshold
2. Read ${VALIDATA} — the NUFs (factual and understanding are BLOCCANTE, narrative is QUALITATIVO)
3. Read ${CHAPTER_FILE}
4. Read ${EVIDENCE} and ${DOSSIER}
5. Read ${ADVERSARIAL} — every BLOCKING finding on this text counts as unresolved${ratchet_line}
6. Read ${STYLE_BIBLE} — the 15-question editorial checklist
7. Read ${LEDGER} — for the separate narrative-variety check

## Step 1 — Hard factual gates (independent of any score)
Count, with quotes: unsupported material claims; fabricated quotes; invented scenes, dialogues, thoughts or
details; material factual errors; misleading attributions; unsupported causal conclusions; unresolved BLOCKING
adversarial findings.
$(blocking_rule)

## Step 2 — NUFs
Score each BLOCCANTE NUF 0, 0.5 or 1. QUALITATIVO NUFs get a reasoned judgement and no score.

## Step 3 — Editorial checklist and variety (warnings only)
Answer the 15 questions with reasoned judgement. Compare with the ledger for repeated openings, structures,
endings, metaphors and devices; a significant repetition needs an editorial justification, a deliberate echo is allowed.

$(irony_rule)

## On FAIL
Write ${FEEDBACK} with: violated gates (quotes), missing NUFs, checklist warnings, variety warnings,
numbered repair instructions.
ENDPROMPT
}

circuit_breaker() {
  local summary="$1"
  err "Circuit Breaker: Chapter ${CHAPTER} failed ${MAX_RETRIES} consecutive Editor checks."
  st append-shared "$ACTIVITY" <<ENDLOG

## Circuit Breaker — Chapter ${CHAPTER} — $(timestamp)
Failed ${MAX_RETRIES} consecutive Editor checks. Last result: ${summary}
Feedback: ${FEEDBACK##*/}

### Action Required
SERENA: diagnose exactly one of Architect / Researcher / Persona / Threshold.
Factual gates and the 8.5 threshold cannot be lowered.
ENDLOG
  warn "Circuit Breaker logged to: $ACTIVITY"
}

run_editor() {
  divider "⚖️  EDITOR — Chapter ${CHAPTER} (factual gates + NUF)"

  if phase_is_current editor; then
    ok "Editor PASS is current for this text. Skipping (--force to redo)."
    return 0
  fi

  local attempt=0 rc saved_force
  while true; do
    require_ready editor
    rc=0
    run_tracked "$CHAPTER" editor editor "$(editor_prompt)" || rc=$?
    case $rc in
      0) return 0 ;;
      2)
        if st ratchet-cleared "$CHAPTER" 2>/dev/null; then
          err "Editor FAIL on a text the targeted revision or the editorial regression check cleared (${FEEDBACK##*/})."
          err "No rewrite from scratch: the author decides how to proceed."
          exit 2
        fi
        attempt=$((attempt + 1))
        if [[ $attempt -ge $MAX_RETRIES ]]; then
          circuit_breaker "Editor FAIL (attempt ${attempt})"
          exit 2
        fi
        warn "Editor FAIL. Rewriting (attempt ${attempt} of $((MAX_RETRIES - 1)))..."
        saved_force=$FORCE
        FORCE=true
        run_writer1
        FORCE=$saved_force
        run_writer2
        run_adversarial
        ;;
      *) expect_ok "$rc" "Editor" ;;
    esac
  done
}

# ─── REVIEWER ──────────────────────────────────────────────────────────────
reviewer_prompt() {
  local mode="$1" target mode_rules voice
  voice=$(voice_rules)
  if [[ "$mode" == "VERIFY" ]] && ! $DRY_RUN && st ratchet-cleared "$CHAPTER" 2>/dev/null; then
    target="$REVIEW_VERIFY"
    mode_rules="LOCKED TEXT: the targeted revision (ratchet), or the regression check after an editorial pass, cleared
this text and the Adversarial Reviewer re-checked every changed paragraph; the Editor passed it. Score and verify it, but do NOT modify ${CHAPTER_FILE} at all: any byte
changed rejects the review. Put every edit you would suggest in a section titled ${AUTHOR_PROPOSALS_TITLE} in
${REVIEW_VERIFY}: for each, the exact quote, the proposed wording and the reason. The author decides on them.
PASS approves the text as it is; REWRITE (factual_accuracy below its minimum) sends your factual proposals to one fix round."
  elif [[ "$mode" == "VERIFY" ]]; then
    target="$REVIEW_VERIFY"
    mode_rules="VERIFY MODE: the current text is your own earlier rewrite, already re-checked by the Adversarial
Reviewer and the Editor. Do NOT modify ${CHAPTER_FILE} at all: any byte changed rejects the review.
Only PASS can approve; anything else leaves the chapter unapproved."
  else
    target="$REVIEW"
    mode_rules="EDIT MODE: you may correct ${CHAPTER_FILE}. Any change sends the chapter back to the Adversarial
Reviewer and the Editor, then to a verify-only review: you never approve your own rewrites."
  fi
  cat <<ENDPROMPT
You are THE REVIEWER — senior editor for this book project. You read as the target reader of PRD.md.

${mode_rules}

${voice}

## Read These Files (stateless)
1. Read ${PRD} — reader, content contract (4.1), book principle (7)
2. Read ${STYLE_BIBLE} — documentary integrity and the 15-question editorial checklist
3. Read ${VALIDATA} — the RESEARCH_VALIDATED plan
4. Read ${CHAPTER_FILE}
5. Read ${EVIDENCE} — to check accuracy
6. Read ${LEDGER} — what earlier chapters did

## Score 6 dimensions (integers 0-10)
narrative_structure (is the form right for this material?); language_voice (the voice stated above, without
effects); factual_accuracy (a high total never compensates for facts); reader_alignment; concreteness_integrity
(concrete people, objects, documents; no scene beyond the sources; gaps narrated rather than filled);
originality_contribution (does the chapter add something the others do not?).

$(blocking_rule)
So only factual_accuracy decides the verdict. The other five scores are recorded, not a gate: say in the review what
weighs on the reader, and prefer a cut to an addition. An edit or a proposal of yours never adds a caution, a scholar's
name or a competing version to the text.
Rewrites are not mandatory: propose them only where the text needs them.
Litmus test: does the reader understand the person, what belongs to the person and what to others, and how
much we can know, without the chapter explaining it as a method?

The irony rule in the voice above binds your rewrites and your proposals too.

## Output
Write ${target}: executive summary, scores per dimension, findings with exact quotes, answers to the
15-question checklist, priority improvements, verdict.
ENDPROMPT
}

run_reviewer_flow() {
  divider "📋  REVIEWER — Chapter ${CHAPTER}"

  if ! $FORCE && ! $DRY_RUN && { st passed "$CHAPTER" reviewer 2>/dev/null || st passed "$CHAPTER" reviewer_verify 2>/dev/null; }; then
    ok "Review PASS is current for this text. Skipping (--force to redo)."
    return 0
  fi

  local mode="EDIT"
  $DRY_RUN || mode=$(st mode "$CHAPTER")
  if [[ "$mode" == "VERIFY" ]]; then
    run_reviewer_verify
    return 0
  fi

  require_ready reviewer
  local rc=0
  run_tracked "$CHAPTER" reviewer reviewer "$(reviewer_prompt EDIT)" || rc=$?
  case $rc in
    0) $DRY_RUN || ok "Chapter ${CHAPTER}: REVIEWED" ;;
    3)
      warn "The Reviewer changed the text: factual validation again, then a verify-only review."
      run_adversarial
      run_editor
      run_reviewer_verify
      ;;
    4)
      warn "Rewrite plan written (${REWRITE_PLAN##*/}): escalate to the author."
      exit 3
      ;;
    *) expect_ok "$rc" "Reviewer" ;;
  esac
}

run_verify_fix() {
  # Author's decision, 12 December 2026: one automatic fix round on the Reviewer's proposals, through the
  # ratchet (claim check, Adversarial re-review), then the Editor and the final check again.
  warn "The Reviewer's final check failed on the locked text: one automatic fix round on its proposals."
  run_ratchet
  run_editor
  run_reviewer_verify
}

run_reviewer_verify() {
  divider "📋  REVIEWER — Chapter ${CHAPTER} (verify only)"
  if ! $DRY_RUN && st verify-fix-due "$CHAPTER" 2>/dev/null; then
    # The final check already failed on this very text: go straight to the fix round.
    run_verify_fix
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && st verify-failed "$CHAPTER" 2>/dev/null; then
    err "The Reviewer's final check already failed on this text after the automatic fix round. See"
    err "${REVIEW_VERIFY##*/}: the author decides (edit by hand, then ./ralph.sh ${CHAPTER} adopt)."
    exit 2
  fi
  require_ready reviewer_verify
  local rc=0
  run_tracked "$CHAPTER" reviewer_verify reviewer "$(reviewer_prompt VERIFY)" || rc=$?
  if [[ $rc -eq 2 || $rc -eq 4 ]] && ! $DRY_RUN && st verify-fix-due "$CHAPTER" 2>/dev/null; then
    run_verify_fix
    return 0
  fi
  if [[ $rc -eq 2 || $rc -eq 4 ]] && ! $DRY_RUN && st verify-fix-chain "$CHAPTER" 2>/dev/null; then
    err "The Reviewer's final check failed again after the automatic fix round. Its findings and proposed edits"
    err "are in ${REVIEW_VERIFY##*/}: the author decides (edit by hand, then ./ralph.sh ${CHAPTER} adopt)."
    exit 2
  fi
  if [[ $rc -eq 2 ]]; then
    err "The Reviewer scored the locked text below PASS. Its proposed edits are in ${REVIEW_VERIFY##*/}"
    err "under ${AUTHOR_PROPOSALS_TITLE}: the author decides (edit by hand, then ./ralph.sh ${CHAPTER} adopt)."
    exit 2
  fi
  if [[ $rc -eq 4 ]]; then
    # REWRITE (accuracy below 9): the Reviewer does not rewrite the text; after the one automatic fix round its
    # findings go to the author.
    err "The Reviewer gave the text REWRITE (factual accuracy below the minimum). Its findings and"
    err "proposed edits are in ${REVIEW_VERIFY##*/}: the author decides (edit by hand, then ./ralph.sh ${CHAPTER} adopt)."
    exit 2
  fi
  expect_ok "$rc" "Verify-only review"
  $DRY_RUN || ok "Chapter ${CHAPTER}: REVIEWED"
}

# ─── BOOK-LEVEL REVIEWER ───────────────────────────────────────────────────
run_book_light() {
  divider "📚  BOOK-LEVEL REVIEWER — light pass, Chapter ${CHAPTER}"

  if phase_is_current book_light; then
    ok "Light pass is current. Chapter ${CHAPTER} is $(st state "$CHAPTER")."
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && st fresh "$CHAPTER" book_light 2>/dev/null; then
    light_blocked_next
    return 0
  fi
  require_ready book_light

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE BOOK-LEVEL REVIEWER, light pass, for this book project.

## Read These Files
1. Read ${INSTRUCTION} — section 3, Book-level Reviewer
2. Read ${LEDGER} — the record of what the other chapters actually wrote (template at the top). ${SAME_CHAPTER_LEDGER}
3. Read ${BOOK_ARCH} — suggested architectures and the variety to protect
4. Read ${CHAPTER_FILE} — the chapter just reviewed

## Task
1. Describe what the chapter actually does, for the ledger (quote its first and last sentence).
2. List every significant repetition of an earlier chapter (opening, temporal structure, ending, metaphor,
   device, overused construction, concept explained twice). For each, say whether it is justified editorially:
   a deliberate echo with a reason is allowed; an unexamined repetition is not.
3. Note the chapter's contribution to the book.
ENDPROMPT
)

  local rc=0
  run_tracked "$CHAPTER" book_light book_reviewer "$PROMPT" || rc=$?
  case $rc in
    0) $DRY_RUN || ok "Chapter ${CHAPTER}: APPROVED" ;;
    2)
      warn "Chapter ${CHAPTER}: BOOK_REVIEW_BLOCKED (unjustified repetitions). See ${BOOK_REVIEW##*/}."
      light_blocked_next
      return 0
      ;;
    *) expect_ok "$rc" "Book-level light pass" ;;
  esac

  local approved
  approved=$(st approved | wc -w | tr -d ' ')
  if (( approved > 0 && approved % 3 == 0 )); then
    warn "${approved} chapters approved: time for a global pass (./ralph.sh book_review)."
  fi
}

# A text the light pass blocked: one repetition fix; a block on the fixed text goes to the author.
light_blocked_next() {
  if st light-fix-chain "$CHAPTER" 2>/dev/null; then
    err "Chapter ${CHAPTER}: BOOK_REVIEW_BLOCKED again after a repetition fix. See ${BOOK_REVIEW##*/}:"
    err "the author decides (edit by hand, then ./ralph.sh ${CHAPTER} adopt)."
    exit 2
  fi
  run_light_fix
}

run_book_review() {
  divider "📚  BOOK-LEVEL REVIEWER — global pass"

  local chapters list="" ch
  chapters=$(st approved)
  if [[ -z "$chapters" ]] && ! $DRY_RUN; then
    warn "No approved chapter yet: nothing to review."
    return 0
  fi
  for ch in $chapters; do list+="- ${PROJECT_DIR}/chapter_${ch}.md"$'\n'; done

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE BOOK-LEVEL REVIEWER, global pass, for this book project.

## Read These Files
1. Read ${INSTRUCTION} — section 3, Book-level Reviewer
2. Read ${LEDGER}, ${BOOK_ARCH} and ${PRD}
3. Read the real text of these approved chapters (not only the ledger):
${list}
## Task
Find cross-chapter repetition and overused devices: same openings, temporal structures, endings, metaphors,
antitheses and paradoxes, recurring constructions, concepts explained twice, chapters that feel interchangeable.
A deliberate, justified echo is allowed. Check that the book applies its method instead of narrating it, and that
the content contract (PRD 4.1) holds. Give each chapter PASS or BLOCKING: BLOCKING demotes an approved chapter
until it is revised and approved again.
ENDPROMPT
)

  local rc=0 saved_chapter="$CHAPTER"
  run_tracked book book_review book_reviewer "$PROMPT" || rc=$?
  CHAPTER="$saved_chapter"
  case $rc in
    0) ok "Global review PASS." ;;
    2) warn "Global review blocked some chapters: they are now BOOK_REVIEW_BLOCKED (see ${BOOK_REVIEW##*/})."; exit 2 ;;
    *) err "Global review rejected (code ${rc})."; exit 1 ;;
  esac
}

# ─── REVIEW ALL ─────────────────────────────────────────────────────────────
run_review_all() {
  divider "📋  REVIEWER — All FACT_CHECKED chapters"

  local reviewed=0 skipped=0 failed=0 ch
  for ch in prefazione $(seq 0 50); do
    file_exists "${PROJECT_DIR}/chapter_${ch}.md" || continue
    CHAPTER="$ch"
    set_chapter_paths
    if ! $DRY_RUN && ! st passed "$ch" editor 2>/dev/null; then
      warn "Chapter ${ch} is $(st state "$ch"): skipped (it has not passed the Editor)."
      skipped=$((skipped + 1))
      continue
    fi
    if ( run_reviewer_flow ); then reviewed=$((reviewed + 1)); else failed=$((failed + 1)); fi
  done

  ok "Chapters reviewed: ${reviewed}; failed: ${failed}; skipped: ${skipped}"
  [[ $failed -eq 0 ]]
}

# ─── EDITORIAL PASS (on an APPROVED chapter) ───────────────────────────────
# Author's decision (11 December 2026): one editorial pass rewrites an approved chapter in the book's voice,
# guided by a reader's review (reader_review_N.md), and may move detail into footnotes. Accuracy is not
# re-litigated: the Adversarial Reviewer checks the new text only for regressions against the approved text,
# its closed findings and the ledger; regressions go through the ratchet. Then the usual gates approve it again.
editorial_prompt() {
  local voice; voice=$(voice_rules)
  cat <<ENDPROMPT
You are THE WRITER, in an editorial pass on a chapter that has already passed every factual gate.
The facts are settled. This pass changes how the chapter reads: selection, order, voice, rhythm, ending.

${voice}

## Read These Files
1. Read ${STYLE_BIBLE} — the persona, its activation phrase, the section on irony and the editorial principles
2. Read ${READER_REVIEW} — an independent reader's review of this chapter: what weighs on the reader, what to cut,
   move into a note or explain, and what must be preserved. It is your editorial plan; you may disagree with a
   point only where following it would cost accuracy
3. Read ${CHAPTER_FILE} — the approved text you are rewriting, in place
4. Read ${LOCKED_FINDINGS} — the corrections the approved text was cleared on (the Adversarial Reviewer's findings
   the targeted revision closed, with the accepted wording) and the claims corrected in the ledger
5. Read ${EVIDENCE} and ${DOSSIER} — every material claim, number and quote comes from them
6. Read ${PRD} — section 2 (the reader) and section 7 (causal contribution, merit, influence, responsibility)
7. Read ${VALIDATA} — the chapter's NUFs and central question
8. Read ${LEDGER} — what the other chapters already did (openings, structures, endings)
9. Read ${BOOK_REVIEW} — the Book-level Reviewer's notes. A condition an earlier note puts on this chapter (an
   opening, an ending, a device or a cadence to change) is part of your plan, as binding as the reader's review

## What the pass does
- Tell the reader early why the chapter matters, then give the data that serve it. Not every verified fact belongs
  in the text: keep what the reader needs to follow the story and the argument.
- Move secondary detail (series of figures, variant readings, secondary names, scholarly attributions repeated for
  every sentence) into footnotes, or cut it. A footnote carries only what the ledger carries.
- Keep the person on stage: what the sources make them do, say and decide.
- Express uncertainty with verbs and grammar, not with repeated disclaimers; never raise the certainty of a claim.
- The ending closes the arc the opening opened; it does not open a new subject.
- Titled sections, short, where they help the reader find the way.
- Irony only as STYLE_BIBLE.md allows it: from two attested facts set side by side; never at victims or the reader;
  none in passages on death, violence or persecution; one sentence, not a register.

## What the pass must not do
- Change the substance, qualification, attribution or degree of certainty of any factual statement; add a fact, a
  number or a quote the ledger does not carry; invent a scene, a dialogue, a thought, a feeling, a gesture.
- Undo a correction listed in ${LOCKED_FINDINGS}: where you keep that statement, keep its corrected substance (you
  may reword it or move it into a note); you may cut it only if you cut the whole statement.
- Drop a passage the reader's review lists as one to preserve, unless you say why in your result.
- Write phrases about the research process ("questo capitolo", "le fonti di questo capitolo", "resta fuori",
  "conviene guardare", "ed è un'ipotesi"): the method is applied, not narrated.
- Write claim ids (C01...) anywhere in the chapter.
- Leave a condition of the Book-level Reviewer's notes unmet without saying why in your result.

## Footnotes
Standard Markdown footnotes: a marker [^1] in the text, numbered 1, 2, 3... in order of first use; the definitions
after the running text, at the end of ${CHAPTER_FILE}, one paragraph each, starting with the marker ([^1]: ...).
A note gives the detail or the source the text leaves out (author, work, date, page where the ledger has it).

Do not edit ${EVIDENCE}, ${DOSSIER} or any other file than ${CHAPTER_FILE}.
ENDPROMPT
}

editorial_check_prompt() {
  cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project, checking an editorial pass for regressions.
You do not judge or edit prose. The approved text passed your full review and the targeted revision; the Writer has
now rewritten it for the reader (selection, order, voice, footnotes). You check that no fact got worse.

## Read These Files
1. Read ${APPROVED_TEXT} — the approved text, before the editorial pass
2. Read ${CHAPTER_FILE}, and ${PARAGRAPHS}: the new text split into numbered paragraphs (P01, P02...; each
   footnote definition is a paragraph too)
3. Read ${LOCKED_FINDINGS} — the blocking findings the approved text was cleared on, with the accepted wording
4. Read ${EVIDENCE} and ${DOSSIER}
5. Read ${PRD} — section 7 (causal contribution, merit, influence, responsibility are distinct)
6. Read ${INSTRUCTION} — section 3, Adversarial Reviewer

## What counts as a regression (BLOCKING)
Compare every factual statement of the new text, footnotes included, with the approved text and the ledger:
- a finding of ${LOCKED_FINDINGS} whose problem is back (a correction undone or blurred);
- a statement that, text and note read together, now says more than the ledger allows, or says something else (a
  legend told as an event, a contested figure given as settled with no note, a reconstruction turned into a scene);
- a fact, number, quote or attribution the ledger does not carry, or a number changed;
- an invented scene, dialogue, thought, feeling, gesture, weather or setting;
- a causal conclusion, or a judgement of merit or responsibility, stronger than the evidence;
- irony aimed at victims, or in a passage on death, violence or persecution, or that misstates a fact.

$(blocking_rule)

A cut is not a regression: a statement removed altogether is allowed, unless its removal makes what remains
misleading. A statement, a caution or a source moved into a footnote is judged in the footnote. Problems present word for word in the
approved text were already cleared: do not raise them again. For a statement that changed, open the original source
cited in the ledger when it is accessible to you; a source you could not check never counts as verified.
Classify each finding as manuscript_error, dossier_misreading, inadequate_source, inaccessible_source or
contested_interpretation.

## Output: Write ${EDITORIAL_CHECK}
For each locked finding: kept, cut or regressed, with the sentence of the new text that keeps it. Then one finding per
regression, as a heading "### B-01 · claim ids · class · BLOCKING" followed by the exact quote, the paragraph ids,
the problem and the minimum correction; ADVISORY notes after them (A-01...). Do not modify ${CHAPTER_FILE}.
ENDPROMPT
}

# The subtraction pass (Writer Stage 2) once more, last: author's decision, 23 December 2026. The reader's review is
# its input and it has the last word on rhythm; after it only the facts are checked, against the text it started from.
last_cut_prompt() {
  local voice; voice=$(voice_rules)
  cat <<ENDPROMPT
You are THE WRITER, Stage 2: the subtraction pass, for this book project, on the finished chapter.
Your job is to remove, not to add. You have the last word on rhythm: after you only the facts are checked.

${voice}

## Read These Files
1. Read ${STYLE_BIBLE} — the pact with the reader, banned phrases, patterns to avoid
2. Read ${READER_REVIEW} — an independent reader's review of this very text: where the reader slows down, gets lost or
   stops. It is your brief. Answer it by cutting, shortening, merging, or moving detail into a note. Where it asks for
   more (an explanation, a map, a distinction), first look for what to remove so that the point stands by itself;
   write a new sentence only if the reader would otherwise misunderstand, and pay for it with a longer cut
3. Read ${CHAPTER_FILE} — the text to cut, in place
4. Read ${VALIDATA} — the central question, the story line and the word ceiling of the running text
5. Read ${LOCKED_FINDINGS} — the corrections the text was cleared on: where you keep a statement, keep its substance
6. Read ${EVIDENCE} — only to check that a shortened sentence is still true

## Rules
- Read the whole chapter as that reader would, then cut whatever makes you slow down, whether or not the review names
  it: names, dates and titles that never come back, doubts said twice, lists, recaps of what was just told, sentences
  about sources, transitions that announce. Whole paragraphs may go.
- The running text must end shorter than it is now, and within the ceiling of the plan. The runner counts.
- Keep what the review lists as not to be touched, and every dry quip. Let the irony show where a cut brings two facts
  side by side.
- No new fact, number, quote, name or caution. Text and note together never say more than they said before.
- Do not reorder sections. Keep the join between paragraphs natural after a cut.
- A statement that goes takes its note with it, unless the note still serves another statement. ${NOTES_FORMAT}
- No phrases about the research process, no claim ids.

Do not edit any file other than ${CHAPTER_FILE}.
ENDPROMPT
}

run_last_cut() {
  divider "✂️  WRITER Stage 2, last — Chapter ${CHAPTER} (subtraction on the reader's review)"
  require_ready editorial
  local rc=0
  EDITORIAL_MODE="cut"
  run_tracked "$CHAPTER" editorial writer1 "$(last_cut_prompt)" || rc=$?
  EDITORIAL_MODE=""
  expect_ok "$rc" "Last subtraction pass"
}

run_editorial_check() {
  divider "🗡️  EDITORIAL REGRESSION CHECK — Chapter ${CHAPTER}"
  if ! $DRY_RUN && st fresh "$CHAPTER" ratchet 2>/dev/null; then
    ok "The targeted revision closed every regression of the editorial pass. Skipping."
    return 0
  fi
  if ! $FORCE && ! $DRY_RUN && st passed "$CHAPTER" editorial_check 2>/dev/null; then
    ok "The regression check passed for this text. Skipping (--force to redo)."
    return 0
  fi
  if ! $DRY_RUN && st fresh "$CHAPTER" editorial_check 2>/dev/null && ! $FORCE; then
    warn "Regressions found on this text: targeted revision of the paragraphs they name (ratchet)."
    run_ratchet
    return 0
  fi
  require_ready editorial_check
  local rc=0
  run_tracked "$CHAPTER" editorial_check adversarial "$(editorial_check_prompt)" || rc=$?
  case $rc in
    0) return 0 ;;
    5)
      warn "The editorial pass regressed on some facts: targeted revision of the paragraphs they name (ratchet)."
      run_ratchet
      ;;
    *) expect_ok "$rc" "Editorial regression check" ;;
  esac
}

light_fix_prompt() {
  local voice; voice=$(voice_rules)
  cat <<ENDPROMPT
You are THE WRITER, removing the repetitions of earlier chapters that the Book-level Reviewer's light pass found
not justified. The chapter has passed every other gate and its facts are settled: change as little as you can.

${voice}

## Read These Files
1. Read ${BOOK_NOTE} — the light pass on the current text: which repetitions are not justified, and how to unblock
2. Read ${REVIEW_VERIFY} (or ${REVIEW} if that is the one that exists) — the Reviewer's proposals the note refers to
3. Read ${LEDGER} and ${BOOK_REVIEW} — what the other chapters did, and the conditions earlier notes set
4. Read ${CHAPTER_FILE} — the text you edit, in place
5. Read ${LOCKED_FINDINGS} — the corrections the text was cleared on
6. Read ${EVIDENCE} and ${DOSSIER} — every material claim comes from them
7. Read ${STYLE_BIBLE}

## Rules
- Change only the sentences that carry a repetition the note marks as not justified, following its way to
  unblock: where it prefers one of the Reviewer's proposals, apply that proposal. Every other paragraph stays
  exactly as it is, byte for byte. The note's optional suggestions may be applied only inside the same paragraphs.
- Do not create a new echo of another chapter: the ledger records their openings, structures and endings.
- Change no fact, qualification, attribution or degree of certainty; add no fact, number or quote the ledger does
  not carry; undo no correction listed in ${LOCKED_FINDINGS}; invent no scene, thought, feeling or gesture.
- No phrases about the research process; no claim ids. Keep the footnotes numbered in order of first use.

Do not edit any file other than ${CHAPTER_FILE}.
ENDPROMPT
}

run_light_fix() {
  divider "✍️  REPETITION FIX — Chapter ${CHAPTER}"
  require_ready editorial
  local rc=0
  run_tracked "$CHAPTER" editorial writer1 "$(light_fix_prompt)" || rc=$?
  expect_ok "$rc" "Repetition fix"
  run_editorial_check
  run_editor
  run_reviewer_flow
  run_book_light
}

run_editorial_pass() {
  divider "✍️  EDITORIAL PASS — Chapter ${CHAPTER}"
  if ! $DRY_RUN && st light-blocked "$CHAPTER" 2>/dev/null; then
    run_light_fix
    return 0
  fi
  if $DRY_RUN || $FORCE || ! st editorial-done "$CHAPTER"; then
    if ! $DRY_RUN && [[ "$(st reader-stage "$CHAPTER")" == "review" ]]; then
      # The pass starts from the independent reader's review of this very text.
      local rrc=0
      run_reader_phase reader || rrc=$?
      case $rrc in
        0|5) ;;
        7) exit 7 ;;
        *) expect_ok "$rrc" "Reader review" ;;
      esac
    fi
    require_ready editorial
    local rc=0
    run_tracked "$CHAPTER" editorial writer1 "$(editorial_prompt)" || rc=$?
    expect_ok "$rc" "Editorial pass"
  else
    ok "The editorial pass already rewrote this chapter: continuing with its checks (--force for a new pass)."
  fi
  run_editorial_check
  run_editor
  run_reviewer_flow
  run_book_light
  $DRY_RUN || st lint "$CHAPTER" || true
  ok "Editorial pass complete — Chapter ${CHAPTER}: $($DRY_RUN && echo DRY-RUN || st state "$CHAPTER")"
}

# ─── READER LOOP ───────────────────────────────────────────────────────────
reader_prompt() {
  cat <<'ENDPROMPT'
You are an independent editorial reviewer for an Italian non-fiction book: fifteen biographical chapters on people who changed history, each chapter readable on its own. You have exactly two files in the working directory: capitolo.md (one chapter, in Italian) and lettore.md (the target-reader profile). You have nothing else: no sources, no research notes, no earlier reviews, and you must not look for any. Read the whole chapter as that reader would.

Your job is to say how the chapter works for that reader, not whether the facts are right. Do not fact-check and do not rewrite: never produce replacement prose longer than a short phrase used to illustrate an action.

Write your review in Italian, in Markdown, with these parts:

1. **Giudizio d'insieme** (one paragraph): what the chapter achieves for this reader and what most limits it.
2. **Punteggi qualitativi** (0-10, one line of reason each): incipit e domanda centrale; struttura e orientamento; densità e selezione delle informazioni; ritmo; chiarezza per il non specialista; voce e prosa; presenza della persona; conclusione; complessivo.
3. **Rilievi strutturati**: a numbered list. For each finding give exactly these fields:
   - **Dove:** section or position, plus the first words of the passage quoted exactly;
   - **Gravità:** alta / media / bassa (alta = it makes the reader stop reading or misunderstand the point);
   - **Problema per il lettore:** what the reader experiences, concretely;
   - **Azione proposta:** what the author should do (cut, move, compress into a note, explain, reorder...), without writing the new text;
   - **Da preservare:** what must survive the change (an idea, a nuance of certainty, a detail that works).
   Order the findings by gravity. Report what you actually find; 8 to 20 findings is typical, fewer is fine.
4. **Da non toccare**: the passages and choices that work best and should be kept as they are, with the first words quoted.
5. **Lunghezza**: the chapter's approximate length and, if you think it should change, a target in words with the reason.

Use one Markdown heading (##) for each part. Address no one: write the review impersonally.
Do not modify any file. Your final message is the review itself, nothing else.
ENDPROMPT
}

reader_profile() {
  echo "# Profilo del lettore"
  echo ""
  awk '/^## 2\./{f=1; next} /^## /{if (f) exit} f' "$PRD"
}

# The reader runs outside the book, read-only, with only the chapter and the reader profile. The
# runner writes its result file; ralph_state.py reads the verdict from the review itself.
run_reader_phase() {
  local phase="$1" out
  [[ "$phase" == "reader" ]] && out="$READER_CHECK" || out="$READER_SCORE"
  local log_file; log_file=$(log_run "$phase")
  log "Running ${phase}... (log: ${log_file##*/})"
  if $DRY_RUN; then
    CURRENT_PHASE="$phase"
    run_agent reader "$(reader_prompt)" "$log_file"
    ok "[DRY-RUN] Would run the reader on a copy of the chapter and the reader profile only"
    return 0
  fi
  require_ready "$phase"
  CURRENT_INPUT_SHA=$(st begin "$CHAPTER" "$phase") || { err "Cannot start ${phase} for ${CHAPTER}."; exit 1; }
  CURRENT_CHAPTER="$CHAPTER"
  CURRENT_PHASE="$phase"
  CURRENT_RESULT=$(st result-path "$CHAPTER" "$phase")
  local tmp rc=0
  tmp=$(mktemp -d)
  cp "$CHAPTER_FILE" "$tmp/capitolo.md"
  reader_profile > "$tmp/lettore.md"
  resolve_phase_runtime reader
  read_as_reader "$tmp" "$log_file" "$phase" || rc=$?
  if [[ $rc -ne 0 && "$RESOLVED_AGENT" == "codex" ]] && grep -qiE '^ERROR.*(usage limit|rate limit|quota)' "$log_file"; then
    # Author's decision, 23 December 2026: do not wait for Codex's quota, read with Opus and say so.
    local codex_key="${PHASE_MODEL_KEYS[reader]}"
    PHASE_MODEL_KEYS["reader"]="opus"
    resolve_phase_runtime reader
    warn "Codex is out of quota: ${RESOLVED_DISPLAY_NAME} reads the chapter in its place (recorded in the manifest)."
    rc=0
    log_file="${log_file%.log}_opus.log"
    read_as_reader "$tmp" "$log_file" "$phase" || rc=$?
    PHASE_MODEL_KEYS["reader"]="$codex_key"
  fi
  local reader_name="$RESOLVED_DISPLAY_NAME"
  if [[ $rc -eq 0 && -s "$tmp/review.md" ]]; then
    # A reader that greets someone at the start (global instructions of the CLI) loses the greeting.
    python3 - "$tmp/review.md" "$out" <<'PYEOF'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read().strip() + "\n"
text = re.sub(r"^((?:#.*\n+)?)(?:Capitan[oa]|Comandante)\s*,\s*(\w)", lambda m: m.group(1) + m.group(2).upper(), text, count=1)
open(sys.argv[2], "w", encoding="utf-8").write(text)
PYEOF
  else
    [[ $rc -eq 0 ]] && rc=1
    err "The reader (${reader_name}) failed with code ${rc}: no other reviewer stands in. See ${log_file##*/}."
    grep -m3 -iE 'usage limit|quota|rate limit|ERROR' "$log_file" >&2 || tail -3 "$log_file" >&2
  fi
  rm -rf "$tmp"
  st reader-finish "$CHAPTER" --by "$reader_name" > /dev/null
  local code=0 summary
  summary=$(st commit "$CHAPTER" "$phase" "$rc") || code=$?
  if [[ $code -eq 0 ]]; then ok "$summary"; else warn "$summary"; fi
  if [[ $rc -ne 0 ]]; then
    return 7
  fi
  return $code
}

# One reading, in a folder that holds only the chapter and the reader profile.
read_as_reader() {
  local tmp="$1" log_file="$2" phase="$3" rc=0
  if [[ -n "${RALPH_AGENT_MOCK:-}" ]]; then
    local prompt_file; prompt_file=$(mktemp)
    reader_prompt > "$prompt_file"
    RALPH_PHASE="$phase" RALPH_MODEL_PHASE=reader RALPH_CHAPTER="$CHAPTER" RALPH_RESULT_FILE="$CURRENT_RESULT" \
      RALPH_INPUT_SHA="$CURRENT_INPUT_SHA" RALPH_PROMPT_FILE="$prompt_file" RALPH_BOOK_DIR="$PROJECT_DIR" \
      RALPH_READER_DIR="$tmp" RALPH_READER_OUT="$tmp/review.md" \
      "$RALPH_AGENT_MOCK" > "$log_file" 2>&1 || rc=$?
    rm -f "$prompt_file"
  elif [[ "$RESOLVED_AGENT" == "claude" ]]; then
    ( cd "$tmp" && claude -p "$(reader_prompt)" --model "$RESOLVED_PROVIDER_MODEL" --effort "$RESOLVED_REASONING" \
        --tools "Read" --allowedTools "Read" --settings "$CLAUDE_SETTINGS" ) > "$tmp/review.md" 2> "$log_file" || rc=$?
  else
    codex exec \
      --model "$RESOLVED_PROVIDER_MODEL" \
      -c "model_reasoning_effort=\"${RESOLVED_REASONING}\"" \
      --sandbox read-only \
      --ephemeral \
      --skip-git-repo-check \
      -C "$tmp" \
      -o "$tmp/review.md" \
      "$(reader_prompt)" < /dev/null > "$log_file" 2>&1 || rc=$?
  fi
  return $rc
}

run_reader_loop() {
  divider "📖  INDEPENDENT READER — Chapter ${CHAPTER}"
  if $DRY_RUN; then
    run_reader_phase reader
    ok "[DRY-RUN] Would run the last subtraction pass on its review, check the facts for regressions and re-score the text"
    return 0
  fi
  local stage rc n=0
  while (( n++ < 8 )); do
    stage=$(st reader-stage "$CHAPTER") || exit 1
    case "$stage" in
      review)
        rc=0
        run_reader_phase reader || rc=$?
        case $rc in
          0|5) ;;
          7) return 7 ;;
          *) expect_ok "$rc" "Reader review" ;;
        esac
        ;;
      cut) run_last_cut ;;
      check) run_editorial_check ;;
      ratchet) run_ratchet ;;
      verify) run_editor; run_reviewer_flow; run_book_light ;;
      rescore)
        rc=0
        run_reader_phase reader_rescore || rc=$?
        [[ $rc -eq 7 ]] && return 7
        expect_ok "$rc" "Reader re-score"
        ;;
      done)
        ok "Reader loop complete — Chapter ${CHAPTER}: $(st reader-summary "$CHAPTER")"
        return 0
        ;;
      *)
        err "The reader reads an APPROVED chapter (chapter ${CHAPTER} is $(st state "$CHAPTER"))."
        exit 1
        ;;
    esac
  done
  err "Reader loop did not settle for chapter ${CHAPTER} (stage ${stage})."
  exit 1
}

# ─── FULL PIPELINE ─────────────────────────────────────────────────────────
run_full_pipeline() {
  log "Starting full pipeline — Chapter ${CHAPTER}"
  log "Force: ${FORCE}"
  log "Project: ${PROJECT_DIR}"
  print_phase_model_summary
  echo ""

  if ! $DRY_RUN && [[ "$(st reader-stage "$CHAPTER")" =~ ^(cut|check|rescore|done)$ ]]; then
    # The reader has read this text, or the last cut wrote it: nothing before the reader loop runs again.
    run_reader_loop || exit $?
    show_status
    return 0
  fi
  run_architect
  RATCHET_FOLLOWS=true
  if ! $DRY_RUN && [[ "$(st route "$CHAPTER")" == "ratchet" ]]; then
    # A BLOCKING review of this text, an open ratchet, or a text the ratchet produced: the
    # writing chain is not run again; only the paragraphs of the blocking findings change.
    run_ratchet
  else
    run_researcher
    run_architect2
    run_writer1
    run_writer2
  fi
  run_adversarial
  run_editor
  run_reviewer_flow
  run_book_light
  run_reader_loop || exit $?

  echo ""
  ok "Pipeline complete — Chapter ${CHAPTER}: $($DRY_RUN && echo DRY-RUN || st state "$CHAPTER")"
  echo ""
  show_status
}

# ─── MAIN ──────────────────────────────────────────────────────────────────
cd "$PROJECT_DIR"

FORCE_STR=""; $FORCE && FORCE_STR=" | FORCE"
DRYRUN_STR=""; $DRY_RUN && DRYRUN_STR=" | DRY-RUN"

echo ""
echo -e "${BOLD}Ralph Loop V6 — Quindici (book-local pipeline)${NC}"
echo -e "  Chapter: ${BOLD}${CHAPTER}${NC} | Phase: ${BOLD}${PHASE}${NC}${FORCE_STR}${DRYRUN_STR}"
echo -e "  Models: ${DIM}$(phase_selector_summary "$PHASE")${NC}"
echo ""

case "$PHASE" in
  all)         run_full_pipeline ;;
  architect)   run_architect ;;
  researcher)  run_researcher ;;
  architect2)  run_architect2 ;;
  writer)      run_writer1; run_writer2 ;;
  writer1)     run_writer1 ;;
  writer2)     run_writer2 ;;
  adversarial) run_adversarial ;;
  ratchet)     run_ratchet ;;
  editor)      run_editor ;;
  reviewer)    run_reviewer_flow ;;
  book_light)  run_book_light ;;
  reader)      run_reader_loop || exit $? ;;
  editorial)   run_editorial_pass ;;
  editorial_check) run_editorial_check ;;
  lint)        st lint "$CHAPTER" ;;
  book_review) run_book_review ;;
  review_all)  run_review_all ;;
  status)      show_status ;;
  adopt)       st adopt "$CHAPTER" && show_status ;;
  pilot_status) st pilot-status ;;
  *)
    err "Unknown phase: ${PHASE}"
    echo "Valid phases: all | architect | researcher | architect2 | writer | writer1 | writer2 | adversarial | ratchet | editorial | editor | reviewer | book_light | lint | status | adopt"
    exit 1
    ;;
esac

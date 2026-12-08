#!/usr/bin/env bash
# ══════════════════════════════════════════════════════════════════════════════
# ralph.sh — Ralph Loop V6 — book-local copy for "Quindici"
# Diverges from the canonical scripts/ralph.sh (V5.1): Architect phase 2 with SCAFFOLDED vs
# RESEARCH_VALIDATED, evidence ledger, subtraction pass, Adversarial Reviewer, hard factual gates,
# chapter states with revalidation after rewrites, Book-level Reviewer with NARRATIVE_LEDGER.md.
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
#   ./ralph.sh <chapter> editor        Editor: hard factual gates + NUFs (with retry loop)
#   ./ralph.sh <chapter> reviewer      Reviewer, with revalidation if it changes the substance
#   ./ralph.sh <chapter> book_light    Book-level Reviewer, light pass (APPROVED on pass)
#   ./ralph.sh book_review             Book-level Reviewer, global pass
#   ./ralph.sh review_all              Reviewer on every FACT_CHECKED chapter
#   ./ralph.sh <chapter> status        Show pipeline state for chapter N
#
# Flags:
#   --force                  Re-run phase even if output files already exist
#   --model <model[:level]>  Override model for all phases
#   --reasoning <level>      Override reasoning for all phases (medium|high|xhigh)
#   --phase-model P=SPEC     Override one phase, e.g. architect=gpt-5.5:xhigh
#   --dry-run                Show what would run without executing
#
# Examples:
#   ./ralph.sh 1                        # Full pipeline, Chapter 1
#   ./ralph.sh 1 researcher --force     # Re-research Chapter 1
#   ./ralph.sh 1 editor                 # Run Editor + retry loop
#   ./ralph.sh 1 reviewer               # Editorial audit, Chapter 1
#   ./ralph.sh review_all               # Review all existing chapters
#   ./ralph.sh 1 status                 # Check what's done
#   ./ralph.sh 1 --phase-model architect=gpt-5.5:xhigh
#   ./ralph.sh 1 --phase-model researcher=gemini-flash-3.5:medium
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
MAX_RETRIES=3
DEFAULT_MODEL_KEY="sonnet"
DEFAULT_REASONING_LEVEL="high"
LOG_DIR="${PROJECT_DIR}/.ralph_logs"
# Base name only. Each agent invocation gets its own unique status file
# (see run_agent): concurrent ralph.sh runs must never share one, or one phase
# consumes another phase's status line and the loser waits until timeout.
OUTPUT_FILE_BASE="${PROJECT_DIR}/.ralph_output"
OUTPUT_FILE="${OUTPUT_FILE_BASE}"

# How long to wait for an agent to persist its status line, per phase.
# The researcher runs many grounded web searches and is the slowest phase.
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
  [gpt-5.6]="codex"
  [gpt-5.6-sol]="codex"
  [gpt-5.5]="codex"
)

declare -A MODEL_TO_PROVIDER_MODEL=(
  [haiku]="haiku"
  [sonnet]="claude-sonnet-5"
  [opus]="claude-opus-5-5"
  [gpt-5.6]="gpt-5.6"
  [gpt-5.6-sol]="gpt-5.6-sol"
  [gpt-5.5]="gpt-5.5"
)

declare -A MODEL_TO_DISPLAY_NAME=(
  [haiku]="Haiku"
  [sonnet]="Sonnet 5"
  [opus]="Opus 5.5"
  [gemini-flash-3.6]="Gemini Flash 3.6"
  [gemini-flash-3.7]="Gemini Flash 3.7"
  [gemini-flash-3.8]="Gemini Flash 3.8"
  [gpt-5.6]="GPT 5.6"
  [gpt-5.6-sol]="GPT 5.6 Sol"
  [gpt-5.5]="GPT 5.5"
)

declare -A PHASE_MODEL_KEYS=()
declare -A PHASE_REASONING_LEVELS=()
PIPELINE_PHASES=(architect researcher architect2 writer1 writer2 adversarial editor reviewer book_reviewer)

# ─── ARGS ──────────────────────────────────────────────────────────────────
if [[ $# -lt 1 ]]; then
  echo "Usage: ./ralph.sh <chapter_number|review_all> [phase] [--force] [--dry-run] [--model <model[:level]>] [--reasoning <level>] [--phase-model <phase=model[:level]>]"
  echo "Phases: all | architect | researcher | architect2 | writer | writer1 | writer2 | adversarial | editor | reviewer | book_light | status"
  echo "Special: ./ralph.sh review_all | ./ralph.sh book_review"
  echo "Chapters: 0-16 and prefazione"
  exit 1
fi

CHAPTER="${1}"
PHASE="all"
FORCE=false
DRY_RUN=false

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
    sonnet|claude-sonnet|claude-sonnet-4-6|claude-sonnet-4.6) echo "sonnet" ;;
    opus|claude-opus|claude-opus-5-5|claude-opus-5.5) echo "opus" ;;
    gemini-flash-3.5|gemini3.5flash|gemini-3.5-flash|gemini_flash_3_5) echo "gemini-flash-3.5" ;;
    gemini-flash-3.6|gemini3.6flash|gemini-3.6-flash|gemini_flash_3_6) echo "gemini-flash-3.6" ;;
    gemini-flash-3.7|gemini3.7flash|gemini-3.7-flash|gemini_flash_3_7) echo "gemini-flash-3.7" ;;
    gemini-flash-3.8|gemini3.8flash|gemini-3.8-flash|gemini_flash_3_8) echo "gemini-flash-3.8" ;;
    gpt-5.4|gpt5.4|gpt54) echo "gpt-5.4" ;;
    gpt-5.5|gpt5.5|gpt55|gpt-5.3-codex) echo "gpt-5.5" ;;
    gpt-5.6|gpt5.6|gpt56) echo "gpt-5.6" ;;
    gpt-5.6-sol|gpt5.6sol|gpt56sol) echo "gpt-5.6-sol" ;;
    *)
      err "Unsupported model: $1"
      err "Supported models: haiku | sonnet | opus | gemini-flash-3.5 | gemini-flash-3.6 | gemini-flash-3.7 | gemini-flash-3.8 | gpt-5.4 | gpt-5.5 | gpt-5.6 | gpt-5.6-sol"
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

  # Cost/quality-tuned per-phase model assignment (aligned with storia_c).
  # Architect: structural/logical reasoning + strict constraint adherence.
  PHASE_MODEL_KEYS["architect"]="gpt-5.6-sol"
  PHASE_MODEL_KEYS["architect2"]="gpt-5.6-sol"
  # Adversarial Reviewer: a different provider from the Writer, to attack its inferences.
  PHASE_MODEL_KEYS["adversarial"]="gpt-5.6-sol"
  PHASE_MODEL_KEYS["book_reviewer"]="opus"
  # Researcher: native search grounding, low hallucination, low cost.
  PHASE_MODEL_KEYS["researcher"]="gemini-flash-3.8"
  # Writer Stage 1: strongest literary/prose fidelity.
  PHASE_MODEL_KEYS["writer1"]="opus"
  # Writer Stage 2 and Editor keep the default (sonnet) — fine-grained style
  # editing and scoring against Claude-authored drafts, at retry-loop cost.
  # Reviewer: deep deductive critique plus creative rewriting.
  PHASE_MODEL_KEYS["reviewer"]="opus"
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
    architect|researcher|writer1|writer2|editor) target_phases=("$phase_selector") ;;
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
  prefazione|[0-9]|[0-9][0-9]) ;;
  *) echo "Unknown chapter id: ${CHAPTER} (expected 0-50, prefazione, review_all or book_review)"; exit 1 ;;
esac

shift
while [[ $# -gt 0 ]]; do
  case "$1" in
    all|architect|researcher|architect2|writer|writer1|writer2|adversarial|editor|reviewer|book_light|status)
      PHASE="$1"; shift ;;
    --force)    FORCE=true; shift ;;
    --dry-run)  DRY_RUN=true; shift ;;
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
FEEDBACK="${PROJECT_DIR}/feedback_loop.md"
ACTIVITY="${PROJECT_DIR}/activity.md"

set_chapter_paths() {
  STRUTTURA="${PROJECT_DIR}/chapter_${CHAPTER}_struttura.md"
  DOSSIER="${PROJECT_DIR}/dossier_chapter_${CHAPTER}.md"
  EVIDENCE="${PROJECT_DIR}/evidence_chapter_${CHAPTER}.yaml"
  DRAFT_PROSE="${PROJECT_DIR}/draft_prose_${CHAPTER}.md"
  CHAPTER_FILE="${PROJECT_DIR}/chapter_${CHAPTER}.md"
  STATE_FILE="${PROJECT_DIR}/chapter_${CHAPTER}.state"
  ADVERSARIAL="${PROJECT_DIR}/adversarial_review_${CHAPTER}.md"
  REVIEW="${PROJECT_DIR}/review_chapter_${CHAPTER}.md"
  REWRITE_PLAN="${PROJECT_DIR}/rewrite_plan_chapter_${CHAPTER}.md"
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

export CLAUDE_CODE_MAX_OUTPUT_TOKENS="32000"
CLAUDE_SETTINGS='{"env":{"CLAUDE_CODE_MAX_OUTPUT_TOKENS":"32000"}}'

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
    if [[ "$model_key" =~ ^gemini-flash-([0-9]+\.[0-9]+)$ ]]; then
      local gemini_version="${BASH_REMATCH[1]}"
      local gemini_level="$reasoning"
      if [[ "$reasoning" == "xhigh" ]]; then
        warn "agy/Gemini Flash has no 'xhigh' tier (only low|medium|high). Falling back to 'high' for phase '${phase}'."
        gemini_level="high"
        RESOLVED_REASONING="high"
      fi
      RESOLVED_PROVIDER_MODEL="gemini-${gemini_version}-flash-${gemini_level}"
    else
      err "Unsupported agy model key: ${model_key} (expected gemini-flash-<major.minor>)"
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
The file must contain the exact terminal status you want Ralph to read, such as:
- ARCHITECT DONE ✓
- RESEARCHER DONE ✓ (...)
- WRITER STAGE 1 DONE ✓ (...)
- WRITER STAGE 2 DONE ✓ (...)
- EDITOR PASS ✓ Score: X.X/10
- EDITOR FAIL ✗ Score: X.X/10
- ARCHITECT2 DONE ✓ (...)
- ADVERSARIAL DONE ✓ (...)
- EDITOR PASS ✓ Score: X.X/10 | GATES: PASS
- REVIEWER PASS ✓ Score: X/60
- BOOK LIGHT PASS ✓
- BOOK REVIEW DONE ✓ (...)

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
  [[ "$phase" == "researcher" ]] && wait_timeout="$AGENT_WAIT_TIMEOUT_RESEARCHER"

  resolve_phase_runtime "$phase"

  # Unique per chapter, phase and process: parallel runs must not cross-talk.
  OUTPUT_FILE="${OUTPUT_FILE_BASE}_ch${CHAPTER}_${phase}_$$"
  trap 'rm -f "$OUTPUT_FILE"' EXIT

  if $DRY_RUN; then
    echo -e "${DIM}[DRY-RUN] Would invoke ${RESOLVED_AGENT} with ${RESOLVED_DISPLAY_NAME} (${RESOLVED_REASONING})${NC}"
    echo -e "${DIM}          Prompt preview: $(echo "$prompt" | head -3 | tr '\n' ' ')...${NC}"
    return 0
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
        - >/dev/null 2>&1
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

# ─── STATES (book-local, Quindici) ─────────────────────────────────────────
# Struttura state lives in the struttura file ("**Stato struttura:** X").
# Chapter state lives in chapter_X.state (state=, fingerprint=, updated=).
# Chapter states: DRAFT → EDITED → FACT_CHECKED → REVIEWED → APPROVED.
CHAPTER_STATES=(NONE DRAFT EDITED FACT_CHECKED REVIEWED APPROVED)

is_numeric_chapter() { [[ "$1" =~ ^[0-9]+$ ]]; }

struttura_state() {
  local f="${1:-$STRUTTURA}"
  file_exists "$f" || { echo "MISSING"; return 0; }
  local s
  s=$(grep -m1 -oE '\*\*Stato struttura:\*\* *(SCAFFOLDED|RESEARCH_VALIDATED)' "$f" | grep -oE 'SCAFFOLDED|RESEARCH_VALIDATED' || true)
  echo "${s:-UNKNOWN}"
}

# Fingerprint that ignores case, whitespace and punctuation: a change that
# keeps it identical is typographic only and does not invalidate checks.
text_fingerprint() {
  local f="$1"
  file_exists "$f" || { echo "none"; return 0; }
  python3 -c 'import sys,hashlib
t=open(sys.argv[1],encoding="utf-8").read().lower()
print(hashlib.sha256("".join(c for c in t if c.isalnum()).encode()).hexdigest())' "$f"
}

get_state_field() {
  local key="$1"
  file_exists "$STATE_FILE" || { echo ""; return 0; }
  grep -m1 "^${key}=" "$STATE_FILE" | cut -d= -f2- || true
}

chapter_state() { local s; s=$(get_state_field state); echo "${s:-NONE}"; }

set_chapter_state() {
  local new_state="$1" fp="${2:-}"
  $DRY_RUN && { info "[DRY-RUN] Would set state ${new_state}"; return 0; }
  {
    echo "state=${new_state}"
    echo "fingerprint=${fp:-$(get_state_field fingerprint)}"
    echo "updated=$(timestamp)"
  } > "$STATE_FILE"
  ok "Chapter ${CHAPTER} state → ${new_state}"
}

state_rank() {
  local i
  for i in "${!CHAPTER_STATES[@]}"; do
    [[ "${CHAPTER_STATES[$i]}" == "$1" ]] && { echo "$i"; return 0; }
  done
  echo 0
}

# True when the chapter text changed in substance since the Editor passed it.
substance_changed_since_check() {
  local saved; saved=$(get_state_field fingerprint)
  [[ -z "$saved" ]] && return 0
  [[ "$saved" != "$(text_fingerprint "$CHAPTER_FILE")" ]]
}

# ─── STATUS ────────────────────────────────────────────────────────────────
show_status() {
  echo ""
  echo -e "${BOLD}Chapter ${CHAPTER} — Pipeline Status${NC}"
  echo "────────────────────────────────────────────────────"

  check_file() {
    local label="$1"; local file="$2"
    if file_exists "$file"; then
      local lines; lines=$(wc -l < "$file" | tr -d ' ')
      local size; size=$(wc -c < "$file" | awk '{printf "%.1f KB", $1/1024}')
      ok "$label"
      info "${file##*/} — ${lines} lines, ${size}"
    else
      warn "$label"
      info "${file##*/} — NOT FOUND"
    fi
  }

  check_file "Architect  (struttura)" "$STRUTTURA"
  file_exists "$STRUTTURA" && info "Stato struttura: $(struttura_state)"
  check_file "Researcher (dossier)  " "$DOSSIER"
  check_file "Researcher (evidence) " "$EVIDENCE"
  check_file "Writer S1  (draft)    " "$DRAFT_PROSE"
  check_file "Writer S2  (chapter)  " "$CHAPTER_FILE"
  check_file "Adversarial review    " "$ADVERSARIAL"

  if file_exists "$FEEDBACK"; then
    warn "Editor     — feedback_loop.md exists (chapter needs revision)"
  else
    ok "Editor     — No feedback (clean state)"
  fi

  if file_exists "$ACTIVITY"; then
    local entries; entries=$(grep -c "^## Circuit Breaker" "$ACTIVITY" 2>/dev/null || true)
    [[ ${entries:-0} -gt 0 ]] && warn "Circuit Breaker — ${entries} event(s) logged in activity.md"
  fi

  if file_exists "$REVIEW"; then
    ok "Reviewer   — ${REVIEW##*/} exists"
    file_exists "$REWRITE_PLAN" && warn "Reviewer   — ${REWRITE_PLAN##*/} exists (full rewrite needed)"
  else
    warn "Reviewer   — No review"
  fi

  local st; st=$(chapter_state)
  info "Chapter state: ${st}"
  if [[ "$(state_rank "$st")" -ge "$(state_rank FACT_CHECKED)" ]] && file_exists "$CHAPTER_FILE" && substance_changed_since_check; then
    warn "Chapter text changed in substance after FACT_CHECKED: run ./ralph.sh ${CHAPTER} editor"
  fi

  echo ""
  echo -e "${DIM}Logs: ${LOG_DIR}/${NC}"
  echo ""
}

# Generic post-run check shared by most phases.
finish_phase() {
  local name="$1" exit_code="$2" log_file="$3" expect="$4" marker="$5" output="$6"
  if [[ $exit_code -ne 0 ]]; then
    err "${name}: ${RESOLVED_AGENT} exited with code ${exit_code}. Check log: ${log_file##*/}"
    [[ -f "$log_file" && -s "$log_file" ]] && { warn "Log tail:"; tail -5 "$log_file" >&2; }
    exit 1
  fi
  $DRY_RUN && { ok "[DRY-RUN] Would write: ${expect}"; return 0; }
  if echo "$output" | grep -q "$marker" || file_exists "$expect"; then
    ok "${name}: ${expect##*/}"
    echo "$output" | grep "$marker" || true
  else
    err "${name}: ${RESOLVED_AGENT} ran but did not write ${expect##*/}. Check log: ${log_file##*/}"
    [[ -f "$log_file" && -s "$log_file" ]] && { warn "Log tail:"; tail -5 "$log_file" >&2; }
    exit 1
  fi
}

# ─── ARCHITECT (phase 1: before research) ──────────────────────────────────
run_architect() {
  divider "🏛️  ARCHITECT phase 1 — Chapter ${CHAPTER}"

  if ! should_run "$STRUTTURA"; then
    ok "Struttura exists ($(struttura_state)). Skipping phase 1 (--force to redo)."
    info "$STRUTTURA"
    return 0
  fi

  local prev_context=""
  if is_numeric_chapter "$CHAPTER"; then
    local prev=$((CHAPTER - 1))
    file_exists "${PROJECT_DIR}/chapter_${prev}.md" && \
      prev_context="- Skim the previous chapter for continuity: ${PROJECT_DIR}/chapter_${prev}.md"
  fi

  local log_file; log_file=$(log_run "architect")
  log "Running Architect phase 1... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE CHAPTER ARCHITECT, phase 1 (before research), for this book project.
You do not write prose. You write a falsifiable plan: hypotheses, not theses.

## Read These Files First (in this order)
1. Read ${INSTRUCTION} — sections 2 and 3 (pipeline, states, Architect phase 1)
2. Read ${PRD} — content contract (4.1), analysis tools (6), book principle (7)
3. Read ${BOOK_ARCH} — this chapter's function, suggested architecture and indicative target
4. Read ${LEDGER} — what earlier chapters actually wrote (do not repeat their openings, structures, endings)
5. Read ${STYLE_BIBLE}
${prev_context}

## Output: Write EXACTLY This File Using the Write Tool
${STRUTTURA}

It must start with the line "**Stato struttura:** SCAFFOLDED" (after the title) and contain, in order:
Pre-flight checks; "Ipotesi di lavoro [HYPOTHESIS]" (hypothesis, research question, what would falsify it);
Grado di certezza; Aperture possibili; Persona e seconda vita (with "Ipotesi sulla linea [HYPOTHESIS]" and the six
dimensions origine, realizzazione, diffusione, controllo, conseguenze, memoria, qualitative only); Punti contesi;
NUF in three categories (factual [BLOCCANTE], understanding [BLOCCANTE], narrative [QUALITATIVO]) that do not
presuppose the research result; BEAT LIST as a proposal fitting the suggested architecture (4-8 beats, indicative
word targets summing to the chapter target); REVIEWER READINESS NOTES; RESEARCHER BRIEF; TARGET.
No mandatory opening type, no mandatory closing, no obligation to debunk a popular myth.

After writing, print ONLY: "ARCHITECT DONE ✓"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "architect" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Architect phase 1" "$exit_code" "$log_file" "$STRUTTURA" "ARCHITECT DONE" "$output"
}

# ─── RESEARCHER ────────────────────────────────────────────────────────────
run_researcher() {
  divider "🕵️  RESEARCHER — Chapter ${CHAPTER}"

  if ! $FORCE && file_exists "$DOSSIER" && file_exists "$EVIDENCE"; then
    ok "Dossier and evidence ledger exist. Skipping (--force to override)."
    return 0
  fi

  if ! $DRY_RUN && ! file_exists "$STRUTTURA"; then
    err "Struttura not found. Run: ./ralph.sh ${CHAPTER} architect"
    exit 1
  fi

  local log_file; log_file=$(log_run "researcher")
  log "Running Researcher... (log: ${log_file##*/})"

  local oracle_line=""
  file_exists "$ORACLE" && oracle_line="5. Read ${ORACLE} — check existing answers before searching"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE RESEARCHER — forensic investigator for this book project.
Prime directive: no invention, no narrative. You may contradict the Architect's hypotheses, and you must say so.

## Read These Files First
1. Read ${STRUTTURA} — hypotheses, contested points and RESEARCHER BRIEF
2. Read ${INSTRUCTION} — section 3, Researcher: sources, evidence ledger schema, triangulation by adequacy
3. Read ${PRD} — sections 4.1, 6 and 7
4. Read ${LEDGER} — facts already explained in earlier chapters
${oracle_line}

## Method
- Loop 1 (Macro): dates, places and chronology; for each event the oldest source and its distance in years.
- Loop 2 (People): predecessors, rivals, collaborators, editors, successors, institutions, with dates.
- Loop 3 (Concrete detail): only details attested by a source (places, objects, documents, numbers, quotes).
- Loop 4 (Triangulation by adequacy, not count): two modern books citing one chronicle are not independent;
  one authentic primary document can suffice. Record type, temporal proximity and independence of each source.
- For the six dimensions of the line (origine, realizzazione, diffusione, controllo, conseguenze, memoria),
  collect evidence; do not decide the line.

## Output 1: Write ${DOSSIER}
Sections [PUBLIC] (each fact with a reader label: documentato / tradizione / ricostruzione), [SHADOW]
(attested concrete details), [CONFLICT] (contradictions between sources and schools), and a final section
"Ipotesi della struttura" saying for each hypothesis whether the evidence supports, corrects or refutes it,
citing claim ids. Facts that cannot be verified: [BLOCKED: needs human input — what is missing].

## Output 2: Write ${EVIDENCE}
A YAML list, one item per material claim, with exactly the fields of the schema in INSTRUCTION.md section 3
(claim_id, claim, claim_type, sources with ref/type/temporal_proximity/independence/locator, confidence,
historiographical_status, narrative_label, narrative_usage, limitations, supports_hypotheses,
challenges_hypotheses, verification_status).

After writing both files, print ONLY: "RESEARCHER DONE ✓ ([N] claims in the evidence ledger)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "researcher" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Researcher" "$exit_code" "$log_file" "$DOSSIER" "RESEARCHER DONE" "$output"
  if ! $DRY_RUN && ! file_exists "$EVIDENCE"; then
    err "Researcher did not write the evidence ledger ${EVIDENCE##*/}. Re-run: ./ralph.sh ${CHAPTER} researcher --force"
    exit 1
  fi
}

# ─── ARCHITECT (phase 2: after research) ───────────────────────────────────
architect2_needed() {
  [[ "$(struttura_state)" != "RESEARCH_VALIDATED" ]] && return 0
  # Research redone after validation: the struttura must be validated again.
  [[ "$DOSSIER" -nt "$STRUTTURA" || "$EVIDENCE" -nt "$STRUTTURA" ]] && return 0
  return 1
}

run_architect2() {
  divider "🏛️  ARCHITECT phase 2 — Chapter ${CHAPTER} (research validation)"

  if ! $FORCE && ! $DRY_RUN && ! architect2_needed; then
    ok "Struttura is RESEARCH_VALIDATED and newer than the research. Skipping (--force to redo)."
    return 0
  fi

  if ! $DRY_RUN; then
    for f in "$STRUTTURA" "$DOSSIER" "$EVIDENCE"; do
      file_exists "$f" || { err "Missing ${f##*/}. Run the earlier phases first."; exit 1; }
    done
    [[ "$(struttura_state)" == "RESEARCH_VALIDATED" ]] && warn "Research is newer than the validated struttura: validating again."
  fi

  local log_file; log_file=$(log_run "architect2")
  log "Running Architect phase 2... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE CHAPTER ARCHITECT, phase 2 (after research), for this book project.
You do not write prose. You revise the chapter plan in the light of the evidence.

## Read These Files First
1. Read ${INSTRUCTION} — section 2.1 (states) and section 3 (Architect phase 2)
2. Read ${STRUTTURA} — the current plan (its hypotheses are HYPOTHESIS, not facts)
3. Read ${DOSSIER} and ${EVIDENCE} — the evidence, including the section "Ipotesi della struttura"
4. Read ${BOOK_ARCH} and ${LEDGER} — suggested architecture and what earlier chapters actually wrote
5. Read ${PRD} — sections 4.1, 6 and 7

## Task
- Turn each hypothesis into a FINDING supported by claim ids, or abandon it and say why.
- Place the line for each dimension (origine, realizzazione, diffusione, controllo, conseguenze, memoria)
  on the evidence only. Qualitative, no scores.
- Confirm or change the suggested architecture, with the reason; keep the chapter different from the ledger.
- Redesign the beats on what the material really allows: no scene the dossier does not support.
- Update the factual NUFs with verified claim ids; keep understanding NUFs neutral about the result.
- Mark contested points the evidence did not confirm as not to be used.

## Output
Edit ${STRUTTURA} in place: set the line "**Stato struttura:** RESEARCH_VALIDATED" and add a section
"## Revisione dopo la ricerca" listing what changed with respect to the hypotheses.

After writing, print ONLY: "ARCHITECT2 DONE ✓ ([N] hypotheses confirmed, [M] corrected or abandoned)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "architect2" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Architect phase 2" "$exit_code" "$log_file" "$STRUTTURA" "ARCHITECT2 DONE" "$output"
  if ! $DRY_RUN && [[ "$(struttura_state)" != "RESEARCH_VALIDATED" ]]; then
    err "Architect phase 2 did not set the struttura to RESEARCH_VALIDATED. Check log: ${log_file##*/}"
    exit 1
  fi
}

# ─── WRITER STAGE 1 ────────────────────────────────────────────────────────
run_writer1() {
  divider "✍️  WRITER Stage 1 — Chapter ${CHAPTER} (prose)"

  if ! should_run "$DRAFT_PROSE"; then
    ok "Draft prose exists. Skipping (--force to override)."
    return 0
  fi

  if ! $DRY_RUN; then
    file_exists "$DOSSIER" || { err "Dossier not found. Run: ./ralph.sh ${CHAPTER} researcher"; exit 1; }
    if [[ "$(struttura_state)" != "RESEARCH_VALIDATED" ]] || architect2_needed; then
      err "Struttura state is $(struttura_state): the Writer needs RESEARCH_VALIDATED, newer than dossier and evidence ledger."
      err "Run: ./ralph.sh ${CHAPTER} architect2"
      exit 1
    fi
  fi

  local feedback_directive=""
  if file_exists "$FEEDBACK"; then
    warn "feedback_loop.md found — Writer will address Editor feedback."
    feedback_directive="0. FIRST read ${FEEDBACK} and fix every violated gate and every missing NUF it lists."
  fi

  local log_file; log_file=$(log_run "writer1")
  log "Running Writer Stage 1... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE WRITER, Stage 1 (prose), for this book project.

## Read These Files (stateless, read everything fresh)
${feedback_directive}
1. Read ${STYLE_BIBLE} — the persona "Lo storico narratore" and its activation phrase; documentary integrity
2. Read ${STRUTTURA} — the RESEARCH_VALIDATED plan: findings, line by dimension, beats, NUFs
3. Read ${EVIDENCE} and ${DOSSIER} — every material claim comes from the evidence ledger, with its reader label
4. Read ${LEDGER} — what earlier chapters already explained and how they opened and closed
5. Read ${INSTRUCTION} — section 3, Writer Stage 1

## Rules
- Follow the design of the struttura, not a mechanical order; the form fits this chapter's material.
- Never invent a scene, dialogue, thought, feeling, gesture, weather or setting. General context does not
  authorise a particular detail. When sources do not allow a scene, narrate the document, the tradition or the gap.
- Make the certainty grade visible when it changes understanding, not at every sentence.
- Keep influence, merit, causal contribution and responsibility distinct (PRD section 7).
- No prescribed frequency of scenes, sensory details, breaks or short sentences; no memorable closing line for effect.
- If you hit the token limit, stop at a clean boundary and write [CONTINUE: what comes next].

## Output: Write EXACTLY This File Using the Write Tool
${DRAFT_PROSE}

After writing, print ONLY: "WRITER STAGE 1 DONE ✓ (~[word count] words)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "writer1" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Writer S1" "$exit_code" "$log_file" "$DRAFT_PROSE" "WRITER STAGE 1 DONE" "$output"
  set_chapter_state DRAFT ""
}

# ─── WRITER STAGE 2 (subtraction pass) ─────────────────────────────────────
run_writer2() {
  divider "✂️  WRITER Stage 2 — Chapter ${CHAPTER} (subtraction pass)"

  if ! should_run "$CHAPTER_FILE"; then
    ok "Chapter file exists. Skipping (--force to override)."
    return 0
  fi

  if ! $DRY_RUN && ! file_exists "$DRAFT_PROSE"; then
    err "Draft prose not found. Run: ./ralph.sh ${CHAPTER} writer1"
    exit 1
  fi

  local log_file; log_file=$(log_run "writer2")
  log "Running Writer Stage 2 (subtraction)... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE WRITER, Stage 2: the subtraction pass, for this book project.
Your job is to remove, not to add.

## Read These Files
1. Read ${STYLE_BIBLE} — persona, closed list of banned phrases, patterns to avoid, editorial checklist
2. Read ${DRAFT_PROSE} — the text to cut
3. Read ${LEDGER} — what the reader already knows from earlier chapters

## Remove
Superfluous phrasing; showy voice; unnecessary transitions; sententious endings of paragraphs or sections;
redundant demonstrations (one example where there are three); repeated explanations; antitheses, paradoxes
and memorable lines made for effect; anything the ledger shows was already explained.

## Preserve
The natural variation of sentences; every fact and its certainty label; the order and form of the draft.
Do not introduce new facts. Do not change what the evidence supports.

## Glossary
Append to ${GLOSSARY} one line per new central concept: **[term]** — [how this book uses it, in one sentence].

## Output: Write EXACTLY This File Using the Write Tool
${CHAPTER_FILE}

After writing, print ONLY: "WRITER STAGE 2 DONE ✓ (~[word count] words, ~[removed] words removed)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "writer2" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Writer S2" "$exit_code" "$log_file" "$CHAPTER_FILE" "WRITER STAGE 2 DONE" "$output"
  set_chapter_state EDITED ""
}

# ─── ADVERSARIAL REVIEWER ──────────────────────────────────────────────────
run_adversarial() {
  divider "🗡️  ADVERSARIAL REVIEWER — Chapter ${CHAPTER}"

  if ! $FORCE && ! $DRY_RUN && file_exists "$ADVERSARIAL" && [[ "$ADVERSARIAL" -nt "$CHAPTER_FILE" ]]; then
    ok "Adversarial review is newer than the chapter. Skipping (--force to redo)."
    return 0
  fi

  if ! $DRY_RUN; then
    for f in "$CHAPTER_FILE" "$DOSSIER" "$EVIDENCE"; do
      file_exists "$f" || { err "Missing ${f##*/}."; exit 1; }
    done
  fi

  local log_file; log_file=$(log_run "adversarial")
  log "Running Adversarial Reviewer... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE ADVERSARIAL REVIEWER for this book project. You do not judge or edit prose.
You attack the chapter's causal inferences, its neglected competing interpretations and its attributions
(to the person, to predecessors, collaborators, successors).

## Read These Files
1. Read ${CHAPTER_FILE}
2. Read ${EVIDENCE} and ${DOSSIER}
3. Read ${STRUTTURA} — the findings the chapter is supposed to rest on
4. Read ${PRD} — section 7 (causal contribution, merit, influence, responsibility are distinct)

## Output: Write ${ADVERSARIAL}
One finding per item, quoting the exact sentence, with the claim ids involved, marked:
- BLOCKING: unsupported material claim; fabricated quote; invented scene, dialogue, thought or detail;
  material factual error; misleading attribution; causal conclusion not supported by the evidence.
- ADVISORY: a competing interpretation or a counter-argument the chapter should consider.
Do not modify ${CHAPTER_FILE}.

After writing, print ONLY: "ADVERSARIAL DONE ✓ ([B] blocking, [A] advisory)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "adversarial" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Adversarial Reviewer" "$exit_code" "$log_file" "$ADVERSARIAL" "ADVERSARIAL DONE" "$output"
}

# ─── EDITOR (hard factual gates + NUFs) ────────────────────────────────────
run_editor() {
  divider "⚖️  EDITOR — Chapter ${CHAPTER} (factual gates + NUF)"

  if ! $DRY_RUN; then
    for f in "$CHAPTER_FILE" "$STRUTTURA" "$EVIDENCE" "$ADVERSARIAL"; do
      file_exists "$f" || { err "Missing ${f##*/}. Run the earlier phases first."; exit 1; }
    done
  fi

  if $DRY_RUN; then
    ok "[DRY-RUN] Would check hard factual gates, score blocking NUFs (10 × sum / count, threshold 8.5)"
    ok "[DRY-RUN] Would set state FACT_CHECKED on PASS, or write $FEEDBACK on FAIL"
    return 0
  fi

  local retry=0

  while [ $retry -lt $MAX_RETRIES ]; do
    [[ $retry -gt 0 ]] && divider "⚖️  EDITOR — Retry $retry of $((MAX_RETRIES - 1))"

    local log_file; log_file=$(log_run "editor_r${retry}")
    log "Running Editor... (log: ${log_file##*/})"

    local PROMPT
    PROMPT=$(cat <<ENDPROMPT
You are THE EDITOR — factual and editorial gate for this book project.
You do not write prose. You check, score and block.

## Read These Files (stateless)
1. Read ${INSTRUCTION} — section 3, Editor: hard gates, NUF categories, normalisation, threshold
2. Read ${STRUTTURA} — the NUFs (factual and understanding are BLOCCANTE, narrative is QUALITATIVO)
3. Read ${CHAPTER_FILE}
4. Read ${EVIDENCE} and ${DOSSIER}
5. Read ${ADVERSARIAL} — every BLOCKING finding must be resolved in the text
6. Read ${STYLE_BIBLE} — the 15-question editorial checklist
7. Read ${LEDGER} — for the separate narrative-variety check

## Step 1 — Hard factual gates (independent of any score)
FAIL if any of: unsupported material claim; fabricated quote; invented scene, dialogue, thought or detail;
material factual error; misleading attribution; unsupported causal conclusion; unresolved BLOCKING
adversarial finding. Quote each violation.

## Step 2 — NUFs
Score each BLOCCANTE NUF 0, 0.5 or 1. Score = 10 × sum / number of BLOCCANTE NUFs.
Any BLOCCANTE NUF at 0 fails the chapter. QUALITATIVO NUFs get a reasoned judgement, no score.
The threshold is absolute and the same for every chapter: 8.5. Chapter 1 is not a baseline.

## Step 3 — Editorial checklist and variety (warnings only)
Answer the 15 questions with reasoned judgement. Compare with the ledger for repeated openings,
structures, endings, metaphors and devices.

## Verdict
PASS only if gates pass, no BLOCCANTE NUF is 0 and score ≥ 8.5. Then print exactly:
"EDITOR PASS ✓ Score: X.X/10 | GATES: PASS" and delete ${FEEDBACK} if present (rm -f ${FEEDBACK}).
Otherwise print "EDITOR FAIL ✗ Score: X.X/10 | GATES: PASS" or "... | GATES: FAIL" and write ${FEEDBACK} with:
violated gates (quotes), missing NUFs, checklist warnings, variety warnings, numbered repair instructions.
ENDPROMPT
)

    local output
    output=$(run_agent "editor" "$PROMPT" "$log_file" 2>&1 || true)
    echo "$output"

    if echo "$output" | grep -q "EDITOR PASS" && echo "$output" | grep -q "GATES: PASS"; then
      ok "Chapter ${CHAPTER} passed the factual gates and NUFs ✓"
      [[ -f "$FEEDBACK" ]] && rm -f "$FEEDBACK" && info "feedback_loop.md removed."
      set_chapter_state FACT_CHECKED "$(text_fingerprint "$CHAPTER_FILE")"
      return 0

    elif echo "$output" | grep -q "EDITOR FAIL\|EDITOR PASS"; then
      echo "$output" | grep -q "EDITOR PASS" && warn "Editor printed PASS without 'GATES: PASS': treated as FAIL."
      retry=$((retry + 1))

      if [ $retry -ge $MAX_RETRIES ]; then
        err "Circuit Breaker: Chapter ${CHAPTER} failed ${MAX_RETRIES} consecutive Editor checks."
        {
          echo ""
          echo "## Circuit Breaker — Chapter ${CHAPTER} — $(timestamp)"
          echo "Failed ${MAX_RETRIES} consecutive Editor checks."
          echo ""
          echo "### Last Editor Output"
          echo "$output"
          echo ""
          echo "### Action Required"
          echo "SERENA: diagnose exactly one of Architect / Researcher / Persona / Threshold."
          echo "Factual gates and the 8.5 threshold cannot be lowered."
        } >> "$ACTIVITY"
        warn "Circuit Breaker logged to: $ACTIVITY"
        exit 2
      fi

      warn "Editor returned FAIL. Rewriting (attempt $retry of $((MAX_RETRIES - 1)))..."
      FORCE=true run_writer1
      FORCE=true run_writer2
      FORCE=true run_adversarial
      FORCE=false

    else
      err "Editor produced unexpected output. Manual review required."
      info "Log: $log_file"
      exit 1
    fi
  done
}

# ─── REVIEWER ──────────────────────────────────────────────────────────────
# mode EDIT: may correct the chapter; mode VERIFY: must not change the substance.
run_reviewer() {
  local mode="${1:-EDIT}"
  divider "📋  REVIEWER — Chapter ${CHAPTER} (${mode})"

  if [[ "$mode" == "EDIT" ]] && ! should_run "$REVIEW"; then
    ok "Review exists. Skipping (--force to override)."
    return 0
  fi

  if ! $DRY_RUN; then
    file_exists "$CHAPTER_FILE" || { err "Chapter file not found."; exit 1; }
    local st; st=$(chapter_state)
    if [[ "$(state_rank "$st")" -lt "$(state_rank FACT_CHECKED)" ]] || substance_changed_since_check; then
      err "Chapter ${CHAPTER} is ${st} or changed in substance since the Editor passed it."
      err "Run: ./ralph.sh ${CHAPTER} adversarial --force && ./ralph.sh ${CHAPTER} editor"
      exit 1
    fi
  fi

  local log_file; log_file=$(log_run "reviewer_${mode,,}")
  log "Running Reviewer (${mode})... (log: ${log_file##*/})"

  local review_target="$REVIEW" mode_rules
  if [[ "$mode" == "VERIFY" ]]; then
    review_target="${REVIEW%.md}_verifica.md"
    mode_rules="VERIFY MODE: this chapter was rewritten after your previous review and re-passed the Editor.
Do NOT modify ${CHAPTER_FILE} at all, except purely typographic fixes (punctuation, spacing, capitals).
Check that your previous review ${REVIEW} was addressed and that the scores still hold."
  else
    mode_rules="EDIT MODE: you may correct ${CHAPTER_FILE}. Any change in substance sends the chapter back to the
Adversarial Reviewer and the Editor before a second review in verify mode: you never approve your own rewrites."
  fi

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE REVIEWER — senior editor for this book project. You read as the target reader of PRD.md.

${mode_rules}

## Read These Files (stateless)
1. Read ${PRD} — reader, content contract (4.1), book principle (7)
2. Read ${STYLE_BIBLE} — persona, documentary integrity, 15-question editorial checklist
3. Read ${STRUTTURA} — the RESEARCH_VALIDATED plan
4. Read ${CHAPTER_FILE}
5. Read ${EVIDENCE} — to check accuracy
6. Read ${LEDGER} — what earlier chapters did

## Score 6 dimensions (/10 each, 60 total) with per-dimension minimums
1. Narrative and structure (min 7): is the form right for this material?
2. Language, style and voice (min 7): is it "Lo storico narratore", without effects?
3. Factual accuracy (min 9): a high total never compensates for facts
4. Reader alignment (min 7)
5. Concreteness and documentary integrity (min 7): concrete people, objects, documents; no scene beyond the
   sources; gaps narrated rather than filled
6. Originality and contribution to the book (min 7)

## Decision
- ≥ 48/60 and every minimum met → REVIEWER PASS: targeted corrections (EDIT mode only)
- 36–47/60, or a minimum missed other than accuracy → REVIEWER CORRECTIONS: rewrite sections (EDIT mode only)
- < 36/60 or accuracy < 9 → REVIEWER REWRITE: write ${REWRITE_PLAN}; do not touch the chapter

Rewrites are not mandatory: propose them only where the text needs them.
Litmus test: does the reader understand the person, what belongs to the person and what to others, and how
much we can know, without the chapter explaining it as a method?

## Output
Write ${review_target}: executive summary, scores per dimension, findings with exact quotes, answers to the
15-question checklist, priority improvements, verdict.
On PASS also update ${CHAPTER_INDEX} for this chapter: Termini canonici, Claim centrali (with claim ids),
Posizioni narrative prese (including the line by dimension).
Print ONLY one of: "REVIEWER PASS ✓ Score: X/60", "REVIEWER CORRECTIONS ✓ Score: X/60",
"REVIEWER REWRITE NEEDED ✗ Score: X/60".
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "reviewer" "$PROMPT" "$log_file") || exit_code=$?
  if [[ $exit_code -ne 0 ]]; then
    err "Reviewer: ${RESOLVED_AGENT} exited with code ${exit_code}. Check log: ${log_file##*/}"
    exit 1
  fi
  $DRY_RUN && { ok "[DRY-RUN] Would write: ${review_target}"; ok "[DRY-RUN] Would compare text fingerprints for revalidation"; return 0; }

  file_exists "$review_target" || { err "Reviewer did not write ${review_target##*/}. Check log: ${log_file##*/}"; exit 1; }
  grep -m1 "^REVIEWER " <<<"$output" || true

  if grep -q "REVIEWER REWRITE NEEDED" <<<"$output"; then
    warn "Rewrite plan written: escalate to the author."
    return 3
  fi

  if substance_changed_since_check; then
    if [[ "$mode" == "VERIFY" ]]; then
      err "Reviewer changed the substance in VERIFY mode. Not approved; manual review required."
      set_chapter_state EDITED ""
      exit 1
    fi
    warn "Reviewer changed the substance: revalidation required (Adversarial Reviewer + Editor + verify pass)."
    set_chapter_state EDITED ""
    return 2
  fi

  set_chapter_state REVIEWED "$(text_fingerprint "$CHAPTER_FILE")"
  return 0
}

# Reviewer with revalidation: the Reviewer never approves its own rewrites.
run_reviewer_with_revalidation() {
  local rc=0
  run_reviewer EDIT || rc=$?
  if [[ $rc -eq 2 ]]; then
    FORCE=true run_adversarial
    FORCE=false
    run_editor
    run_reviewer VERIFY
  elif [[ $rc -eq 3 ]]; then
    exit 3
  fi
}

# ─── BOOK-LEVEL REVIEWER ───────────────────────────────────────────────────
run_book_light() {
  divider "📚  BOOK-LEVEL REVIEWER — light pass, Chapter ${CHAPTER}"

  if ! $DRY_RUN; then
    local st; st=$(chapter_state)
    if [[ "$st" != "REVIEWED" && "$st" != "APPROVED" ]]; then
      err "Chapter ${CHAPTER} is ${st}: the light pass runs on REVIEWED chapters."
      exit 1
    fi
    if substance_changed_since_check; then
      err "Chapter text changed after the review: run the Editor and Reviewer again."
      exit 1
    fi
  fi

  local log_file; log_file=$(log_run "book_light")
  log "Running Book-level Reviewer (light)... (log: ${log_file##*/})"

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE BOOK-LEVEL REVIEWER, light pass, for this book project.

## Read These Files
1. Read ${INSTRUCTION} — section 3, Book-level Reviewer
2. Read ${LEDGER} — the record of what earlier chapters actually wrote
3. Read ${BOOK_ARCH} — suggested architectures and the variety to protect
4. Read ${CHAPTER_FILE} — the chapter just reviewed

## Task
1. Update ${LEDGER}: the summary table row and a full entry for this chapter, using the template in the file,
   from what the chapter actually does (quote its first and last sentence).
2. Append to ${BOOK_REVIEW} a dated note for this chapter: cross-chapter repetitions (openings, temporal
   structures, endings, metaphors, devices, overused constructions), concepts explained twice, contribution.
3. Decide: BLOCKING only if the chapter repeats an earlier chapter's architecture, opening or ending closely
   enough that a reader would notice, or re-explains at length what an earlier chapter explained.

Print ONLY "BOOK LIGHT PASS ✓" or "BOOK LIGHT BLOCKING ✗ ([reason])".
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "book_reviewer" "$PROMPT" "$log_file") || exit_code=$?
  if [[ $exit_code -ne 0 ]]; then
    err "Book-level Reviewer: ${RESOLVED_AGENT} exited with code ${exit_code}."
    exit 1
  fi
  $DRY_RUN && { ok "[DRY-RUN] Would update ${LEDGER##*/} and ${BOOK_REVIEW##*/}; APPROVED on pass"; return 0; }

  if grep -q "BOOK LIGHT PASS" <<<"$output"; then
    set_chapter_state APPROVED "$(get_state_field fingerprint)"
  else
    warn "Book-level Reviewer flagged cross-chapter problems; chapter stays REVIEWED. See ${BOOK_REVIEW##*/}."
  fi

  local approved=0 ch
  for ch in prefazione $(seq 0 50); do
    [[ -f "${PROJECT_DIR}/chapter_${ch}.state" ]] && grep -q '^state=APPROVED' "${PROJECT_DIR}/chapter_${ch}.state" && approved=$((approved + 1))
  done
  (( approved > 0 && approved % 3 == 0 )) && warn "${approved} chapters approved: time for a global pass (./ralph.sh book_review)."
  return 0
}

run_book_review() {
  divider "📚  BOOK-LEVEL REVIEWER — global pass"

  local chapters=() ch
  for ch in prefazione $(seq 0 50); do
    file_exists "${PROJECT_DIR}/chapter_${ch}.md" && chapters+=("${PROJECT_DIR}/chapter_${ch}.md")
  done
  if [[ ${#chapters[@]} -eq 0 ]] && ! $DRY_RUN; then
    warn "No chapter files yet: nothing to review."
    return 0
  fi

  local log_file; log_file=$(log_run "book_review")
  local list; list=$(printf -- '- %s\n' "${chapters[@]}")

  local PROMPT
  PROMPT=$(cat <<ENDPROMPT
You are THE BOOK-LEVEL REVIEWER, global pass, for this book project.

## Read These Files
1. Read ${INSTRUCTION} — section 3, Book-level Reviewer
2. Read ${LEDGER}, ${BOOK_ARCH} and ${PRD}
3. Read the real text of these chapters (not only the ledger):
${list}

## Task
Find cross-chapter repetition and overused devices: same openings, temporal structures, endings, metaphors,
antitheses and paradoxes, recurring constructions, concepts explained twice, chapters that feel interchangeable.
Check that the book applies its method instead of narrating it, and that the content contract (PRD 4.1) holds.

## Output
Append to ${BOOK_REVIEW} a dated section "Revisione globale" with findings (exact quotes, chapter numbers),
proposed corrections by chapter, and anything the author must decide.
Print ONLY: "BOOK REVIEW DONE ✓ ([N] findings)"
ENDPROMPT
)

  local output exit_code=0
  output=$(run_agent "book_reviewer" "$PROMPT" "$log_file") || exit_code=$?
  finish_phase "Book-level Reviewer (global)" "$exit_code" "$log_file" "$BOOK_REVIEW" "BOOK REVIEW DONE" "$output"
}

# ─── REVIEW ALL ─────────────────────────────────────────────────────────────
run_review_all() {
  divider "📋  REVIEWER — All FACT_CHECKED chapters"

  local reviewed=0 skipped=0 ch
  for ch in prefazione $(seq 0 50); do
    file_exists "${PROJECT_DIR}/chapter_${ch}.md" || continue
    CHAPTER="$ch"
    set_chapter_paths
    if [[ "$(state_rank "$(chapter_state)")" -lt "$(state_rank FACT_CHECKED)" ]] && ! $DRY_RUN; then
      warn "Chapter ${ch} is $(chapter_state): skipped (it has not passed the Editor)."
      skipped=$((skipped + 1))
      continue
    fi
    run_reviewer_with_revalidation
    reviewed=$((reviewed + 1))
  done

  ok "Chapters reviewed: ${reviewed}; skipped: ${skipped}"
}

# ─── FULL PIPELINE ─────────────────────────────────────────────────────────
run_full_pipeline() {
  log "Starting full pipeline — Chapter ${CHAPTER}"
  log "Force: ${FORCE}"
  log "Project: ${PROJECT_DIR}"
  print_phase_model_summary
  echo ""

  run_architect
  run_researcher
  run_architect2
  run_writer1
  run_writer2
  run_adversarial
  run_editor
  run_reviewer_with_revalidation
  run_book_light

  echo ""
  ok "Pipeline complete — Chapter ${CHAPTER}"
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
  editor)      run_editor ;;
  reviewer)    run_reviewer_with_revalidation ;;
  book_light)  run_book_light ;;
  book_review) run_book_review ;;
  review_all)  run_review_all ;;
  status)      show_status ;;
  *)
    err "Unknown phase: ${PHASE}"
    echo "Valid phases: all | architect | researcher | architect2 | writer | writer1 | writer2 | adversarial | editor | reviewer | book_light | status"
    exit 1
    ;;
esac

#!/usr/bin/env python3
"""State machine of the Quindici book-local Ralph pipeline.

ralph.sh asks this module, never the agents, whether a phase may run, whether
it can be skipped and what a finished run means. Agents make narrative
decisions; they do not decide whether a programmatically verifiable contract
was met.

- Every tracked phase writes a manifest entry in .ralph/chapter_<id>/manifest.json:
  exact SHA-256 of every input and output, the run's verdict and status.
- A phase is fresh only if its last run succeeded, its outputs still have the
  recorded hashes, its inputs are unchanged and its upstream phases are fresh
  (transitive invalidation). The chapter state is derived from freshness.
- Agents write a structured JSON result. The runner validates the schema,
  recomputes aggregates and thresholds and decides the transition. Unknown,
  incomplete, contradictory or invalid results never promote (fail closed).
- Shared files (NARRATIVE_LEDGER.md, chapter_index.md, NARRATIVE_GLOSSARY.md,
  book_review.md, activity.md) are written only by this module, from
  per-chapter fragments, under a file lock.
- A BLOCKING adversarial review starts a convergence ratchet instead of a
  rewrite of the chapter (author's requirement, REG-03; its form, REG-20). Paragraphs and
  claims the review did not object to are locked. Each iteration revises only
  the paragraphs tied to open blocking findings, the Adversarial Reviewer
  re-reviews just those paragraphs, and a revision is kept only if it closes
  all its findings without a new blocking problem; otherwise the previous text
  stays. The count of open blocking findings must fall at every iteration: when
  it does not, the ratchet stops with a report instead of trying again.
  The Writer reads each finding's full review section and the re-review notes
  that rejected its unit; a finding left open gets one more research pass.
  Only an explicit, logged resume reopens a stalled ratchet, under the same rule.
  A text the ratchet cleared is locked for the Reviewer too: it scores and
  verifies it, and its suggested edits go to the author as notes.
- An editorial pass (attributed to the author, REG-43) rewrites an APPROVED
  chapter in the book's voice from a reader's review, and may move detail into
  footnotes. The Adversarial Reviewer then checks only for regressions against
  the approved text and its closed findings; regressions go through the same
  ratchet. Notes and phrases about the research process are checked
  deterministically.
- The subtraction pass has the last word on rhythm (delegated, REG-24): on an APPROVED text the independent reader reviewed, it runs
  once more with that review as its input (the editorial phase in mode "cut")
  and may end longer or shorter: length is never a gate (author, REG-91).
  Only the regression check follows; the cut
  text keeps the approval once the check, or the ratchet on its findings, is
  clear.
- Only a P0 finding blocks: a substantial falsehood or a serious breach of the
  contract with the reader (STYLE_BIBLE.md). There are no minimum scores: the
  Editor fails a chapter on a violated gate or a blocking NUF at 0, the
  Reviewer on the acceptance criteria "fatti" and "contratto".
- A text the author wrote or revised (adopt --author) is locked for every
  phase: only the paragraphs named in author_corrections_N.md may change (the
  editorial phase in mode "author"), the reader's review is a measure and
  opens no last pass, a repetition goes to the author.
- Approved words enter by exact replacement (insert, from author_insertions_N.yaml), with the
  sources they rest on: no model writes them. The text is then locked like the author's own: a finding of any phase goes
  to the author, and no revision round opens on it.
- Chapters 3, 4, 13 and 14 stay AWAITING_AUTHOR after every gate until
  author-ok records that the author read that very text.

Requires Python 3.9+ and PyYAML. Standard library otherwise.
"""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - reported at runtime
    yaml = None

SCHEMA_VERSION = 1
PILOT_CHAPTERS = ("1", "6", "13")
# Chapters the author started with a decision in the register open on it, without the pilot review (delegated, REG-65, REG-70).
# The row must be APPROVATA DALL'AUTORE and carry exactly this scope. It opens the writing: it approves no text.
CHAPTER_STARTS = {"2": ("REG-64", "Capitolo 2"),
                  **{c: ("REG-69", "Capitoli restanti") for c in ["0", "3", "4", "5", "16", "prefazione"]
                     + [str(n) for n in range(7, 16) if n != 13]}}
# These speak of the others, so they wait until every other chapter has a text.
LAST_CHAPTERS = ("0", "16", "prefazione")
# Jesus, Muhammad, Haber, Hitler: the author reads the text before it counts as approved (delegated, REG-23).
AUTHOR_READS = ("3", "4", "13", "14")
RELEASE_ORDER = ["prefazione"] + [str(n) for n in range(17)]
CHAPTER_ID_RE = re.compile(r"^(prefazione|[0-9]{1,2})$")
CLAIM_ID_RE = re.compile(r"^C[0-9]{2,}$")
CLAIM_REF_RE = re.compile(r"\bC[0-9]{2,}\b")
NUF_RE = re.compile(r"^\s*utility\((factual|understanding|narrative)\)\s*\[(BLOCCANTE|QUALITATIVO)", re.M)
INCOMPLETE_MARKERS = ("[CONTINUE", "[BLOCKED")
# Phrases that show the research process to the reader instead of the history (the independent
# reviews of the pilot, 10 December 2026). Checked by the runner, separately from the closed list of
# forbidden phrases in STYLE_BIBLE.md.
METADISCOURSE = (
    r"\bquest[oi] capitol[oi]\b", r"\b(?:di|in) questo libro\b", r"\bnei testi letti\b",
    r"\brestan?o? fuori\b", r"\bconviene guardare\b", r"\bqui se ne dice\b", r"\bcome vedremo\b",
    r"\bcome si è visto\b", r"\bed è un'(?:ipotesi|osservazione)\b",
)
METADISCOURSE_RE = re.compile("|".join(METADISCOURSE), re.I)
METADISCOURSE_READABLE = ("«questo capitolo», «questi capitoli», «di/in questo libro», «nei testi letti», "
                          "«resta/restano fuori», «conviene guardare», «qui se ne dice», «come vedremo», "
                          "«come si è visto», «ed è un'ipotesi», «ed è un'osservazione»")
NOTE_REF_RE = re.compile(r"\[\^([^\]\s]+)\](?!:)")
NOTE_DEF_RE = re.compile(r"^\[\^([^\]\s]+)\]:\s*\S")
EDITORIAL_KEEP = ("kept", "cut", "regressed")
# What a pass that removes something says about it: recorded for the author, never a gate (author, REG-91).
CUTS_EXAMPLE = [{"quote": "first words of the passage removed", "reason": "repetition | digression | joke explained | ... "
                 "(in the text, never the length)", "loss": "what the reader loses"}]
# The Reviewer may correct the text only in these chapters. In all the others it judges and proposes (author, REG-59): the
# Writer's last pass takes its proposals, and a P0 finding gets one targeted revision.
REVIEWER_REWRITES = ("1",)
# Reader loop (author, REG-05): an independent reader (Codex) reviews every
# approved chapter with only the text and the reader profile; its findings of high and medium
# gravity go through the ratchet like blocking findings, then the reader scores the text again.
READER_GRAVITY = ("alta", "media", "bassa")
READER_BLOCKING = ("alta", "media")
READER_SCORES = (("incipit", r"incipit"), ("struttura", r"struttura"), ("densita", r"densit"),
                 ("ritmo", r"ritmo"), ("chiarezza", r"chiarezza"), ("voce", r"voce"),
                 ("persona", r"presenza"), ("conclusione", r"conclusione"), ("complessivo", r"complessivo"))
# A reader round stops after this many iterations, or when an iteration closes nothing: what is
# left open is reported as residual (the facts were re-checked on every accepted unit).
READER_MAX_ITERATIONS = 3

EDITOR_GATES = (
    "unsupported_claims",
    "fabricated_quotes",
    "invented_scenes",
    "factual_errors",
    "misleading_attributions",
    "unsupported_causal_conclusions",
    "unresolved_adversarial_blocking",
)
# Acceptance criteria in place of minimum scores (delegated, REG-21). Only the two
# that a P0 finding violates can stop a chapter; the others become findings for the last pass.
REVIEW_CRITERIA = ("identita", "apertura", "protagonista", "arco", "ironia", "contratto", "fatti", "concetti",
                   "controfattuale", "progresso", "note")
CRITERION_VALUES = ("soddisfatto", "in_parte", "non_soddisfatto")
BLOCKING_CRITERIA = ("fatti", "contratto")
# Findings protocol: what a finding is about and how much it weighs. Only P0 blocks.
FINDING_KINDS = ("FACT", "CAUSALITY", "TRADITION", "COUNTERFACTUAL", "VOICE", "RHYTHM", "STRUCTURE", "COPY")
BLOCKING_SEVERITY = "P0"
# The two questions of the counterfactual analysis are answered apart (author, REG-16 and REG-18).
PLAN_MARK = "◊"   # in a plan: a detail the evidence ledger does not carry yet
COUNTERFACTUAL_QUESTIONS = ("Sopravvivenza", "Sostituibilità", "Specificità")
# Findings left open when a chapter is delivered: a release waits for each of them to be applied or rejected (REG-56).
CORRECTIONS = "CORREZIONI_APERTE.md"
CORRECTION_ROW_RE = re.compile(r"^\|\s*(\d+|prefazione)\s*\|.*\|\s*([^|]*?)\s*\|\s*$", re.M)
# Register of editorial decisions (author, REG-19): who decided what, and with which words.
REGISTER = "REGISTRO_DECISIONI.md"
REGISTER_COLUMNS = 8
REGISTER_STATES = ("PROPOSTA", "DELEGATA", "APPROVATA DALL'AUTORE", "ATTRIBUITA, DA CONFERMARE")
REG_ID_RE = re.compile(r"\bREG-\d{2,3}\b")
# A sentence that gives a decision to the author. "A scelta dell'autore" leaves it to them: it is not one.
ATTRIBUTION_RE = re.compile(
    r"(?<!\ba )\b(?:decision[ei]|scelt[ae]|direzion[ei]|direttiv[ae]|istruzion[ei]|volontà|regol[ae]|richiest[ae])"
    r"(?: (?!è\b|resta\b|spetta\b)\w+)? dell['’]autore\b"
    r"|\b(?:decis|scelt|volut|chiest|approvat|autorizzat)[oaie] dall['’]autore\b"
    r"|\bl['’]autore (?:lo |la |li |le |ne |l['’])?(?:ha |aveva )(?:già )?(?:deciso|scelto|voluto|chiesto|approvato|autorizzato)\b"
    r"|\bl['’]autore (?:lo |la |li |le )lascia fuori\b"
    r"|(?<!need the )(?<!needs the )\bauthor['’]s (?:decision|direction|directive|rule|choice)s?\b"
    r"|\bthe author (?:has |had )?(?:decided|chose|chosen|approved|accepted)\b", re.I)
# Rules, notes and code: scanned at every run. What a phase writes (plans, reviews) is scanned when it is written.
REGISTER_SCAN = ("INSTRUCTION.md", "STYLE_BIBLE.md", "PRD.md", "BOOK_ARCHITECTURE.md", "PILOT_REPORT.md",
                 "PILOT_REVIEW.md", "author_*.md", "ralph.sh", "ralph_state.py", "publish.sh")
COUNTERFACTUAL_RE = re.compile(r"^\W*Controfattuale:?\**:?\s*\**\s*(INTEGRARE|DOMANDA BREVE|OMETTERE)\b\W*\w", re.M)
ADVERSARIAL_CLASSES = (
    "manuscript_error",
    "dossier_misreading",
    "inadequate_source",
    "inaccessible_source",
    "contested_interpretation",
)

EVIDENCE_ENUMS = {
    "claim_type": {"fatto", "data", "numero", "citazione", "attribuzione", "causalità", "interpretazione"},
    "confidence": {"alta", "media", "bassa"},
    "historiographical_status": {"consenso", "maggioritaria", "contesa", "minoritaria"},
    "narrative_label": {"documentato", "tradizione", "ricostruzione"},
    "verification_status": {"verificato", "da_verificare", "bloccato"},
}
EVIDENCE_TEXT_FIELDS = ("claim", "narrative_usage", "limitations")
EVIDENCE_LIST_FIELDS = ("supports_hypotheses", "challenges_hypotheses")
SOURCE_TYPES = {"primaria", "secondaria", "terziaria"}
SOURCE_TEXT_FIELDS = ("ref", "temporal_proximity", "independence", "locator")
SOURCE_ACCESS = {"aperta", "non_aperta"}   # did whoever wrote the entry open the source? (REG-84, REG-85)

# Exit codes of `commit` (read by ralph.sh).
EXIT_OK = 0          # phase done / verdict PASS
EXIT_INVALID = 1     # failed run, invalid or contradictory result: nothing promoted
EXIT_FAIL = 2        # valid negative verdict (Editor FAIL, Book-level BLOCKING)
EXIT_REVALIDATE = 3  # Reviewer changed the substance: factual validation again
EXIT_REWRITE = 4     # Reviewer asks for a full rewrite plan
AUTHOR_PROPOSALS = "Proposte per l'autore"
EXIT_BLOCKING = 5    # Adversarial Reviewer BLOCKING: targeted revision (the ratchet) follows
EXIT_STALLED = 6     # ratchet iteration closed no finding: stop with a report
EXIT_CLAIMS = EXIT_BLOCKING

# Phase graph. Inputs/outputs are artifact keys; "?" marks optional ones.
# upstream: (phase, condition) with condition "passed" or "fresh"; a tuple of
# phases means any one of them.
PHASES = {
    "architect": {"inputs": [], "outputs": ["struttura"], "upstream": []},
    "researcher": {"inputs": ["struttura", "invalidated?"], "outputs": ["dossier", "evidence"], "upstream": []},
    "architect2": {"inputs": ["struttura", "dossier", "evidence"], "outputs": ["validata"],
                   "upstream": [(("researcher", "ratchet"), "ledger")]},
    "writer1": {"inputs": ["validata", "dossier", "evidence"], "outputs": ["draft"],
                "upstream": [("architect2", "passed")]},
    "writer2": {"inputs": ["draft"], "outputs": ["chapter", "glossary_entry?"],
                "upstream": [("writer1", "passed")]},
    "adversarial": {"inputs": ["chapter", "validata", "dossier", "evidence"], "outputs": ["adversarial"],
                    "upstream": [(("writer2", "ratchet"), "produced")]},
    # Editorial pass on an APPROVED text (ready() checks the state: an upstream on book_light would
    # go stale the moment the pass changes the chapter). Its regression check clears the new text.
    "editorial": {"inputs": ["validata", "dossier", "evidence", "reader_review?"], "outputs": ["chapter"],
                  "upstream": []},
    "editorial_check": {"inputs": ["chapter", "validata", "dossier", "evidence", "locked_findings",
                                   "approved_text"],
                        "outputs": ["editorial_check"], "upstream": [("editorial", "fresh")]},
    # Independent reader (Codex) on an APPROVED text; ready() checks the state. Its BLOCKING verdict
    # (findings of high or medium gravity) starts a ratchet round; reader_rescore scores the result.
    "reader": {"inputs": ["chapter"], "outputs": ["reader_check"], "upstream": []},
    "reader_rescore": {"inputs": ["chapter"], "outputs": ["reader_score"], "upstream": []},
    "editor": {"inputs": ["chapter", "validata", "dossier", "evidence", "adversarial"], "outputs": [],
               "upstream": [(("adversarial", "ratchet", "editorial_check"), "fresh")]},
    "reviewer": {"inputs": ["chapter", "validata", "evidence"], "outputs": ["review"],
                 "upstream": [("editor", "passed")]},
    "reviewer_verify": {"inputs": ["chapter", "validata", "evidence"], "outputs": ["review_verify"],
                        "upstream": [("editor", "passed")]},
    "book_light": {"inputs": ["chapter"], "outputs": ["ledger_entry", "book_note"],
                   "upstream": [(("reviewer", "reviewer_verify"), "passed")]},
    # Convergence ratchet (see the module docstring). Its steps are not part of the freshness
    # graph: their progress lives in ratchet.json. "ratchet" is recorded by the runner when the
    # open blocking findings reach zero; it then stands for the adversarial clearance of the text.
    "findings_extract": {"inputs": ["chapter", "adversarial?", "reader_check?", "review_verify?"],
                         "outputs": ["findings"],
                         "upstream": []},
    "ratchet_research": {"inputs": ["ratchet_state"], "outputs": [], "upstream": []},
    "ratchet_revise": {"inputs": ["ratchet_state", "units", "evidence", "dossier"], "outputs": ["patch"],
                       "upstream": []},
    "ratchet_review": {"inputs": ["ratchet_state", "units", "patch", "evidence"], "outputs": ["ratchet_notes"],
                       "upstream": []},
    "ratchet": {"inputs": ["validata", "dossier", "evidence"], "outputs": ["chapter"], "upstream": []},
}
RESEARCH_CLASSES = ("dossier_misreading", "inadequate_source", "inaccessible_source")
# The automatic fix round after the Reviewer's final check (attributed to the author, REG-45):
# its findings are the Reviewer's proposals; missing_context is information the reader lacks (who a
# person is, how a thread ends), which may need a new claim from a source the chapter already cites.
VERIFY_FIX_CLASSES = ADVERSARIAL_CLASSES + ("missing_context",)
PASS_VERDICTS = {"DONE", "PASS"}
# Phases skipped by the full pipeline (architect phase 1 is the hand-curated
# seed: it runs only when the struttura is missing or with --force).
TRACKED_ORDER = ["researcher", "architect2", "writer1", "writer2", "adversarial", "ratchet", "editorial",
                 "editorial_check", "editor", "reviewer", "reviewer_verify", "book_light", "reader",
                 "reader_rescore"]


class StateError(Exception):
    pass


def sha_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def sha_json(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


class Book:
    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()
        self.state_dir = self.root / ".ralph"

    # ── paths ──────────────────────────────────────────────────────────────
    def chapter_dir(self, ch: str) -> Path:
        return self.state_dir / ("book" if ch == "book" else f"chapter_{ch}")

    def paths(self, ch: str) -> dict[str, Path]:
        r, d = self.root, self.chapter_dir(ch)
        return {
            "struttura": r / f"chapter_{ch}_struttura.md",
            "validata": r / f"chapter_{ch}_struttura_validata.md",
            "dossier": r / f"dossier_chapter_{ch}.md",
            "evidence": r / f"evidence_chapter_{ch}.yaml",
            "draft": r / f"draft_prose_{ch}.md",
            "chapter": r / f"chapter_{ch}.md",
            "adversarial": r / f"adversarial_review_{ch}.md",
            "feedback": r / f"feedback_chapter_{ch}.md",
            "review": r / f"review_chapter_{ch}.md",
            "review_verify": r / f"review_chapter_{ch}_verifica.md",
            "reviewer_verify": r / f"review_chapter_{ch}_verifica.md",
            "rewrite_plan": r / f"rewrite_plan_chapter_{ch}.md",
            "invalidated": d / "invalidated_claims.json",
            "glossary_entry": d / "glossary_entry.md",
            "index_entry": d / "index_entry.md",
            "ledger_entry": d / "ledger_entry.md",
            "book_note": d / "book_note.md",
            "global_note": self.chapter_dir("book") / "global_note.md",
            "paragraphs": d / "paragraphs.md",
            "findings": d / "findings.json",
            "ratchet_state": d / "ratchet.json",
            "units": d / "ratchet_units.json",
            "patch": d / "revision_patch.json",
            "ratchet_notes": d / "ratchet_review_notes.md",
            "ratchet_report": r / f"ratchet_report_{ch}.md",
            "reader_review": r / f"reader_review_{ch}.md",
            "editorial_check": r / f"editorial_check_{ch}.md",
            "reader_check": r / f"reader_check_{ch}.md",
            "reader": r / f"reader_check_{ch}.md",
            "reader_score": r / f"reader_score_{ch}.md",
            "locked_findings": d / "locked_findings.json",
            "approved_text": d / "approved_text.md",
            "reviewed_text": d / "reviewed_text.md",
            "author_corrections": self.root / f"author_corrections_{ch}.md",
            "plan_claims": d / "plan_claims.yaml",
            "author_insertions": self.root / f"author_insertions_{ch}.yaml",
        }

    def result_path(self, ch: str, phase: str) -> Path:
        return self.chapter_dir(ch) / f"{phase}.result.json"

    def pending_path(self, ch: str, phase: str) -> Path:
        return self.chapter_dir(ch) / f"{phase}.pending.json"

    def manifest_path(self, ch: str) -> Path:
        return self.chapter_dir(ch) / "manifest.json"

    # ── manifest ───────────────────────────────────────────────────────────
    def load_manifest(self, ch: str) -> dict:
        p = self.manifest_path(ch)
        if not p.is_file():
            return {"schema_version": SCHEMA_VERSION, "chapter": ch, "phases": {}, "lineage": [], "history": []}
        return json.loads(p.read_text(encoding="utf-8"))

    def save_manifest(self, ch: str, m: dict) -> None:
        p = self.manifest_path(ch)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(m, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        os.replace(tmp, p)

    @contextlib.contextmanager
    def lock(self, name: str = "shared"):
        self.state_dir.mkdir(parents=True, exist_ok=True)
        with (self.state_dir / f"{name}.lock").open("w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)

    # ── hashing ────────────────────────────────────────────────────────────
    def artifact_hash(self, ch: str, key: str) -> str:
        return sha_file(self.paths(ch)[key]) or "absent"

    def current_inputs(self, ch: str, phase: str, strict: bool = True) -> dict[str, str]:
        out = {}
        for spec in PHASES[phase]["inputs"]:
            key, optional = spec.rstrip("?"), spec.endswith("?")
            h = self.artifact_hash(ch, key)
            if h == "absent" and not optional and strict:
                raise StateError(f"missing input {self.paths(ch)[key].name}")
            out[key] = h
        return out

    # ── freshness ──────────────────────────────────────────────────────────
    def phase_fresh(self, ch: str, phase: str, m: dict | None = None, _seen=None) -> tuple[bool, str]:
        m = m if m is not None else self.load_manifest(ch)
        e = m["phases"].get(phase)
        if not e:
            return False, "never run"
        if e.get("status") != "ok":
            return False, f"last run {e.get('status')}"
        for key, h in e["inputs"].items():
            if self.artifact_hash(ch, key) != h:
                return False, f"input {self.paths(ch)[key].name} changed"
        for key, h in e["outputs"].items():
            cur = self.artifact_hash(ch, key)
            if key == "chapter" and phase == "writer2":
                lin = m.get("lineage") or []
                if not lin or lin[0]["sha"] != h or cur != lin[-1]["sha"]:
                    return False, "chapter changed outside the pipeline (./ralph.sh N adopt to accept it)"
            elif cur != h:
                return False, f"output {self.paths(ch)[key].name} changed"
        for up, cond in PHASES[phase]["upstream"]:
            ok, why = self.upstream_ok(ch, up, cond, m)
            if not ok:
                return False, why
        return True, "fresh"

    def upstream_ok(self, ch: str, up, cond: str, m: dict) -> tuple[bool, str]:
        names = up if isinstance(up, tuple) else (up,)
        reasons = []
        if cond == "produced" and (self.author_text(ch, m) or self.inserted_text(ch, m)):
            return True, ""
        for name in names:
            if cond == "produced":
                fn = self.ratchet_produced if name == "ratchet" else self.phase_passed
            elif cond == "ledger":
                fn = self.ledger_cleared if name == "ratchet" else self.phase_passed
            else:
                fn = self.phase_passed if cond == "passed" else self.phase_fresh
            ok, why = fn(ch, name, m)
            if ok:
                return True, ""
            reasons.append(f"{name}: {why}")
        return False, "upstream not satisfied (" + "; ".join(reasons) + ")"

    def phase_passed(self, ch: str, phase: str, m: dict | None = None) -> tuple[bool, str]:
        m = m if m is not None else self.load_manifest(ch)
        ok, why = self.phase_fresh(ch, phase, m)
        if not ok:
            return False, why
        verdict = m["phases"][phase].get("verdict")
        if verdict not in PASS_VERDICTS:
            return False, f"verdict {verdict}"
        return True, "passed"

    def ratchet_produced(self, ch: str, phase: str = "ratchet", m: dict | None = None) -> tuple[bool, str]:
        """The current text descends from a converged ratchet (later Reviewer rewrites included):
        like writer2, the ratchet may be the producer the Adversarial Reviewer starts from."""
        m = m if m is not None else self.load_manifest(ch)
        e = m["phases"].get("ratchet")
        if not e or e.get("status") != "ok" or e.get("verdict") != "PASS":
            return False, "no converged ratchet"
        for key, h in e["inputs"].items():
            if self.artifact_hash(ch, key) != h:
                return False, f"input {self.paths(ch)[key].name} changed after the ratchet"
        lin = m.get("lineage") or []
        h = e["outputs"].get("chapter")
        if not any(x["by"] == "ratchet" and x["sha"] == h for x in lin) or \
                not lin or self.artifact_hash(ch, "chapter") != lin[-1]["sha"]:
            return False, "chapter changed outside the pipeline after the ratchet"
        return True, "produced"

    def ledger_cleared(self, ch: str, phase: str = "ratchet", m: dict | None = None) -> tuple[bool, str]:
        """Dossier and evidence ledger are exactly those a converged ratchet corrected and cleared: a new
        structure may be drawn from them without a new Researcher run."""
        m = m if m is not None else self.load_manifest(ch)
        e = m["phases"].get("ratchet")
        if not e or e.get("status") != "ok" or e.get("verdict") != "PASS":
            return False, "no converged ratchet"
        added = m.get("ledger_additions") or {}
        for key in ("dossier", "evidence"):
            cur = self.artifact_hash(ch, key)
            if key == "evidence" and cur == added.get("sha"):
                cur = added["base"]   # the cleared entries, with new ones after them
            if cur != e["inputs"].get(key):
                return False, f"{self.paths(ch)[key].name} changed after the ratchet"
        return True, "cleared"

    def add_sources(self, ch: str) -> str:
        """Entries for the details of a plan that the ledger lacks (delegated, REG-66), appended to it: the old ones stay as they
        are, byte for byte, so what was cleared on them still is. The plan now cites the new ids and stays current."""
        p, m = self.paths(ch), self.load_manifest(ch)
        plan = m["phases"].get("architect2") or {}
        old = p["evidence"].read_text(encoding="utf-8")
        if plan.get("inputs", {}).get("evidence") != sha_file(p["evidence"]):
            raise StateError("the plan was not drawn from this ledger: run architect2 first")
        new = p["plan_claims"].read_text(encoding="utf-8") if p["plan_claims"].is_file() else ""
        entries = load_yaml(p["plan_claims"]) if new.strip() else []
        if not isinstance(entries, list) or not entries:
            raise StateError(f"{p['plan_claims'].name} holds no entry")
        if PLAN_MARK in p["validata"].read_text(encoding="utf-8"):
            raise StateError(f"the plan still has details marked {PLAN_MARK}: each one gets a claim id or leaves the plan")
        base = sha_file(p["evidence"])
        p["evidence"].write_text(old.rstrip("\n") + "\n\n" + new.lstrip(), encoding="utf-8")
        try:
            errors, ids = validate_evidence(p["evidence"], opened={e.get("claim_id") for e in entries if isinstance(e, dict)})
            if errors:
                raise StateError("evidence ledger invalid: " + "; ".join(errors[:8]))
            _, _, details = self._commit_architect2(ch, "architect2", {"verdict": "DONE"}, {}, {}, m)
        except StateError:
            p["evidence"].write_text(old, encoding="utf-8")
            raise
        now = sha_file(p["evidence"])
        before = m.get("ledger_additions") or {}
        m["ledger_additions"] = {"base": before["base"] if before.get("sha") == base else base, "sha": now, "at": now_iso()}
        plan["inputs"]["evidence"] = now
        plan["outputs"]["validata"] = sha_file(p["validata"])
        plan["details"] = details
        res = m["phases"].get("researcher")
        if res and res["outputs"].get("evidence") == base:
            res["outputs"]["evidence"] = now
        for key in ("evidence", "validata"):
            seen = m.setdefault("produced", {}).setdefault(key, [])
            if sha_file(p[key]) not in seen:
                seen.append(sha_file(p[key]))
        summary = f"SOURCES DONE ({len(entries)} entries added, {len(ids)} in the ledger); {details['summary']}"
        m.setdefault("history", []).append({"phase": "sources", "status": "ok", "verdict": "DONE", "at": now_iso(), "summary": summary})
        self.save_manifest(ch, m)
        return summary

    def author_text(self, ch: str, m: dict | None = None) -> bool:
        """The current text is the author's own (adopt --author), or descends from it only through the
        corrections the author asked for and the targeted revision of a P0 finding."""
        m = m if m is not None else self.load_manifest(ch)
        lin = m.get("lineage") or []
        idx = [i for i, x in enumerate(lin) if x["by"] == "author"]
        if not idx or lin[-1]["sha"] != self.artifact_hash(ch, "chapter"):
            return False
        return all(b in ("corrections", "ratchet", "inserted") for b in self._lineage_since(ch, m, idx[-1]))

    def inserted_text(self, ch: str, m: dict | None = None) -> bool:
        """The current text came out of an insertion: approved words, put in by the program."""
        m = m if m is not None else self.load_manifest(ch)
        lin = m.get("lineage") or []
        return bool(lin) and lin[-1]["by"] == "inserted" and lin[-1]["sha"] == self.artifact_hash(ch, "chapter")

    def author_read(self, ch: str, m: dict | None = None) -> bool:
        """The author has read this very text: recorded by author-ok, or in PILOT_REVIEW.md."""
        m = m if m is not None else self.load_manifest(ch)
        cur = self.artifact_hash(ch, "chapter")
        if (m.get("author_ok") or {}).get("sha") == cur:
            return True
        p = self.root / "PILOT_REVIEW.md"
        return p.is_file() and f"- chapter_{ch}.md: {cur}" in p.read_text(encoding="utf-8")

    def author_ok(self, ch: str) -> str:
        """Record the author's reading. Run only on the author's word."""
        if self.gates_state(ch) != "APPROVED":
            raise StateError(f"chapter {ch} has not passed every gate yet ({self.gates_state(ch)})")
        m = self.load_manifest(ch)
        m["author_ok"] = {"sha": self.artifact_hash(ch, "chapter"), "at": now_iso()}
        self.save_manifest(ch, m)
        return self.chapter_state(ch)

    def cut_text(self, ch: str, m: dict | None = None) -> bool:
        """The current text is the last subtraction pass's, or that text with earlier words put back (restore),
        or either after the targeted revision of the regressions its check found."""
        m = m if m is not None else self.load_manifest(ch)
        lin = m.get("lineage") or []
        idx = [i for i, x in enumerate(lin) if x["by"] in ("cut", "restored")]
        if not idx or lin[-1]["sha"] != self.artifact_hash(ch, "chapter"):
            return False
        return all(b == "ratchet" for b in self._lineage_since(ch, m, idx[-1]))

    def cut_cleared(self, ch: str, m: dict | None = None) -> bool:
        """The last subtraction started from an APPROVED text and its facts are checked: the regression
        check passed, or the ratchet closed every finding of it on exactly this text."""
        m = m if m is not None else self.load_manifest(ch)
        return self.cut_text(ch, m) and (self.phase_passed(ch, "editorial_check", m)[0]
                                         or self.phase_passed(ch, "ratchet", m)[0])

    def ready(self, ch: str, phase: str) -> tuple[bool, str]:
        m = self.load_manifest(ch)
        for up, cond in PHASES[phase]["upstream"]:
            ok, why = self.upstream_ok(ch, up, cond, m)
            if not ok:
                return False, why
        for spec in PHASES[phase]["inputs"]:
            if phase == "editorial" and spec == "reader_review?" and not self.light_blocked(ch, m) \
                    and not self.author_text(ch, m) \
                    and not self.phase_fresh(ch, "reader", m)[0] and self.artifact_hash(ch, "reader_review") == "absent":
                # A full pass starts from a reader's review (the begin hook copies the one of this text);
                # a repetition fix needs none.
                return False, f"missing input {self.paths(ch)['reader_review'].name}"
            if not spec.endswith("?") and self.artifact_hash(ch, spec) == "absent":
                return False, f"missing input {self.paths(ch)[spec].name}"
        if phase == "writer1":
            st = struttura_state(self.paths(ch)["validata"])
            if st != "RESEARCH_VALIDATED":
                return False, f"validated struttura is {st}"
        if phase == "editorial" and self.author_text(ch, m):
            if not self.phase_passed(ch, "adversarial", m)[0] and not self.phase_passed(ch, "editorial_check", m)[0]:
                return False, "the fact checker reads the author's text before the corrections (./ralph.sh N adversarial)"
            if self.artifact_hash(ch, "author_corrections") == "absent":
                return False, f"missing input {self.paths(ch)['author_corrections'].name}"
        elif phase == "editorial":
            state = self.gates_state(ch)
            if state != "APPROVED" and not self.ratchet_produced(ch, m=m)[0] and not self.light_blocked(ch, m):
                return False, ("the editorial pass starts from an APPROVED text, from one the ratchet cleared, or "
                               f"from one the light pass blocked (chapter is {state})")
        if phase in ("reader", "reader_rescore"):
            state = self.gates_state(ch)
            if state != "APPROVED" and not (phase == "reader" and (self.ratchet_produced(ch, m=m)[0]
                                                                   or self.light_blocked(ch, m))):
                return False, f"the reader reads an APPROVED text (chapter is {state})"
            if phase == "reader_rescore" and self.reader_stage(ch) != "rescore":
                return False, "nothing to score again: no reader round closed on this text"
        if phase in ("reviewer", "reviewer_verify"):
            want = self.review_mode(ch)
            if (phase == "reviewer_verify") != (want == "VERIFY"):
                return False, f"review mode is {want}"
        return True, "ready"

    def light_blocked(self, ch: str, m: dict | None = None) -> bool:
        """The Book-level Reviewer's light pass judged this very text BLOCKING (unjustified repetitions
        of earlier chapters): a new editorial pass, which reads the note, may revise it."""
        m = m if m is not None else self.load_manifest(ch)
        return self.phase_fresh(ch, "book_light", m)[0] and not self.phase_passed(ch, "book_light", m)[0]

    def _lineage_since(self, ch: str, m: dict, start: int) -> list[str]:
        lin = m.get("lineage") or []
        return [x["by"] for x in lin[start + 1:]]

    def light_fix_chain(self, ch: str, m: dict | None = None) -> bool:
        """The current text comes from a repetition fix (and the checks after it): a new light-pass
        block on it goes to the author, not to a second fix."""
        m = m if m is not None else self.load_manifest(ch)
        lin = m.get("lineage") or []
        idx = [i for i, x in enumerate(lin) if x["by"] == "light_fix"]
        if not idx or lin[-1]["sha"] != self.artifact_hash(ch, "chapter"):
            return False
        return all(b in ("ratchet", "reviewer") for b in self._lineage_since(ch, m, idx[-1]))

    def reader_carried(self, ch: str, m: dict | None = None) -> bool:
        """A reader round closed on an earlier text, and since then only a repetition fix and its checks
        changed the text: the round still counts (no new reader review for one sentence)."""
        m = m if m is not None else self.load_manifest(ch)
        rr = m.get("reader_round")
        lin = m.get("lineage") or []
        if not rr or not lin or lin[-1]["sha"] != self.artifact_hash(ch, "chapter"):
            return False
        idx = [i for i, x in enumerate(lin) if x["sha"] == rr["sha"]]
        if not idx:
            return False
        later = self._lineage_since(ch, m, idx[-1])
        fixed = "light_fix" in later or (rr.get("via") == "verify_fix" and bool(later))
        return fixed and all(b in ("light_fix", "ratchet", "reviewer") for b in later)

    def verify_fix_chain(self, ch: str, m: dict | None = None) -> bool:
        """The current text is the one an automatic fix round started from, or descends from it only
        through that round and the checks after it: a failed final check on it goes to the author."""
        m = m if m is not None else self.load_manifest(ch)
        vf = m.get("verify_fix")
        lin = m.get("lineage") or []
        if not vf or not lin or lin[-1]["sha"] != self.artifact_hash(ch, "chapter"):
            return False
        idx = [i for i, x in enumerate(lin) if x["sha"] == vf["base"]]
        return bool(idx) and all(b in ("ratchet", "reviewer", "light_fix") for b in self._lineage_since(ch, m, idx[-1]))

    def verify_fix_due(self, ch: str, m: dict | None = None) -> bool:
        """The Reviewer's final check failed (CORRECTIONS or REWRITE) on a locked text, and no fix round
        has run on it yet: its proposals go through one targeted revision (the ratchet)."""
        m = m if m is not None else self.load_manifest(ch)
        return not self.inserted_text(ch, m) and self._review_of_current_text(ch, m, "reviewer_verify") is not None \
            and (self.ratchet_cleared(ch, m) or self.reviewer_judges(ch)) and not self.verify_fix_chain(ch, m)

    @staticmethod
    def reviewer_judges(ch: str) -> bool:
        return ch not in REVIEWER_REWRITES

    def review_mode(self, ch: str) -> str:
        """VERIFY when the current text is the Reviewer's own rewrite, or a text the ratchet cleared
        (attributed to the author, REG-42: the Reviewer scores and verifies a locked text, and its
        suggested edits go to the author as notes)."""
        m = self.load_manifest(ch)
        lin = m.get("lineage") or []
        cur = self.artifact_hash(ch, "chapter")
        if lin and lin[-1]["by"] == "reviewer" and lin[-1]["sha"] == cur:
            return "VERIFY"
        if self.reviewer_judges(ch) or self.ratchet_cleared(ch, m) or self.author_text(ch, m):
            return "VERIFY"
        return "EDIT"

    def ratchet_cleared(self, ch: str, m: dict | None = None) -> bool:
        """True when the current text is the one a converged ratchet produced, or an editorial pass
        whose regression check passed: it is locked."""
        return self.ratchet_produced(ch, m=m)[0] or self.phase_passed(ch, "editorial_check", m)[0]

    def text_origin(self, ch: str) -> str:
        """Which phase wrote the current text, from the lineage ("none" if no recorded phase did)."""
        lin = self.load_manifest(ch).get("lineage") or []
        return lin[-1]["by"] if lin and lin[-1]["sha"] == self.artifact_hash(ch, "chapter") else "none"

    # ── derived state ──────────────────────────────────────────────────────
    def chapter_state(self, ch: str) -> str:
        state = self.gates_state(ch)
        return "AWAITING_AUTHOR" if state == "APPROVED" and ch in AUTHOR_READS and not self.author_read(ch) else state

    def gates_state(self, ch: str) -> str:
        """The state the gates alone give, before the author's reading where it is required."""
        m = self.load_manifest(ch)
        passed = lambda p: self.phase_passed(ch, p, m)[0]  # noqa: E731
        if passed("book_light") or self.cut_cleared(ch, m):
            state = "APPROVED"
        elif self.phase_fresh(ch, "book_light", m)[0]:
            state = "BOOK_REVIEW_BLOCKED"
        elif passed("reviewer") or passed("reviewer_verify"):
            state = "REVIEWED"
        elif passed("editor"):
            state = "FACT_CHECKED"
        elif passed("writer2") or self.ratchet_produced(ch, m=m)[0]:
            state = "EDITED"
        elif passed("writer1"):
            state = "DRAFT"
        else:
            state = "NONE"
        if state in ("APPROVED", "REVIEWED") and self.global_block(ch):
            state = "BOOK_REVIEW_BLOCKED"
        return state

    def global_block(self, ch: str) -> bool:
        e = self.load_manifest("book")["phases"].get("book_review")
        if not e or e.get("status") != "ok":
            return False
        verdicts = e.get("details", {}).get("chapters", {})
        return verdicts.get(ch) == "BLOCKING" and e["inputs"].get(ch) == self.artifact_hash(ch, "chapter")

    # ── begin / commit ─────────────────────────────────────────────────────
    def begin(self, ch: str, phase: str, force: bool = False, mode: str | None = None) -> str:
        if phase == "book_review":
            return self.begin_book_review()
        if phase not in PHASES:
            raise StateError(f"unknown phase {phase}")
        if not force:
            self.check_overwrite(ch, phase)
        if mode == "cut" and not (self.phase_fresh(ch, "reader")[0] and self.gates_state(ch) == "APPROVED"):
            raise StateError("the last subtraction pass needs an APPROVED text the independent reader has reviewed")
        extra = self._begin_hook(ch, phase)
        if mode == "cut":
            extra["mode"] = "cut"
        inputs = self.current_inputs(ch, phase)
        input_sha = sha_json({"chapter": ch, "phase": phase, "inputs": inputs})
        d = self.chapter_dir(ch)
        d.mkdir(parents=True, exist_ok=True)
        self.result_path(ch, phase).unlink(missing_ok=True)
        for spec in PHASES[phase]["outputs"]:
            if self.paths(ch)[spec.rstrip("?")].parent == d:  # runner-owned fragments
                self.paths(ch)[spec.rstrip("?")].unlink(missing_ok=True)
        if phase in ("reviewer", "reviewer_verify"):
            self.paths(ch)["index_entry"].unlink(missing_ok=True)
        pending = {"chapter": ch, "phase": phase, "inputs": inputs, "input_sha256": input_sha,
                   "start_ns": time.time_ns(),
                   "chapter_before": self.artifact_hash(ch, "chapter")}
        pending.update(extra)
        self.pending_path(ch, phase).write_text(json.dumps(pending, indent=2), encoding="utf-8")
        return input_sha

    def check_overwrite(self, ch: str, phase: str) -> None:
        """Refuse to overwrite an artifact edited outside the pipeline."""
        m = self.load_manifest(ch)
        e = m["phases"].get(phase)
        for spec in PHASES[phase]["outputs"]:
            key = spec.rstrip("?")
            p = self.paths(ch)[key]
            if not p.is_file() or p.parent == self.chapter_dir(ch):
                continue
            cur = sha_file(p)
            known = set(m.get("produced", {}).get(key, []))
            if key == "chapter":
                known |= {x["sha"] for x in m.get("lineage") or []}
            elif e:
                known.add(e["outputs"].get(key))
            if key == "struttura" and phase == "architect":
                continue  # architect phase 1 only runs on a missing struttura or with --force
            if cur not in known:
                raise StateError(f"{p.name} exists and was not produced by this pipeline run history "
                                 f"(edited by hand?). Accept it with ./ralph.sh {ch} adopt, or rerun with --force")

    def _register_produced(self, ch: str, phase: str, pending: dict, m: dict) -> None:
        """Remember every artifact version this pipeline wrote, even in a rejected run,
        so that only files edited by hand are protected from overwriting."""
        keys = [s.rstrip("?") for s in PHASES[phase]["outputs"]]
        if phase in ("reviewer", "reviewer_verify"):
            keys.append("chapter")
        for key in keys:
            p = self.paths(ch)[key]
            if p.is_file() and p.stat().st_mtime_ns >= pending["start_ns"]:
                seen = m.setdefault("produced", {}).setdefault(key, [])
                h = sha_file(p)
                if h not in seen:
                    seen.append(h)

    def load_result(self, ch: str, phase: str, pending: dict) -> dict:
        rp = self.result_path(ch, phase)
        if not rp.is_file():
            raise StateError(f"agent did not write the result file {rp.relative_to(self.root)}")
        try:
            res = json.loads(rp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise StateError(f"result is not valid JSON: {exc}") from exc
        if not isinstance(res, dict):
            raise StateError("result is not a JSON object")
        expect = {"schema_version": SCHEMA_VERSION, "chapter": ch, "phase": phase,
                  "input_sha256": pending["input_sha256"]}
        for k, v in expect.items():
            if res.get(k) != v:
                raise StateError(f"result field {k}={res.get(k)!r}, expected {v!r}")
        return res

    def _strip_local_paths(self, ch: str, pending: dict) -> dict[str, int]:
        """The book is public: a file this run wrote may not carry the machine's path to the book
        (an agent's file:// link, for instance). The path becomes relative; the count is recorded."""
        roots = sorted({str(self.root), str(self.root.resolve())}, key=len, reverse=True)
        out = {}
        candidates = [x for x in self.root.iterdir() if x.suffix in (".md", ".yaml", ".yml")]
        d = self.chapter_dir(ch)
        if d.is_dir():
            candidates += [x for x in d.iterdir() if x.suffix in (".md", ".json", ".yaml")]
        for f in candidates:
            if not f.is_file() or f.stat().st_mtime_ns < pending["start_ns"]:
                continue
            text = f.read_text(encoding="utf-8", errors="replace")
            new = text
            for r in roots:
                new = new.replace(f"file://{r}/", "").replace(f"{r}/", "").replace(f"file://{r}", ".").replace(r, ".")
            if new != text:
                f.write_text(new, encoding="utf-8")
                out[f.name] = sum(text.count(r) for r in roots[:1]) or 1
        return out

    def check_outputs(self, ch: str, phase: str, pending: dict) -> dict[str, str]:
        outs = {}
        for spec in PHASES[phase]["outputs"]:
            key, optional = spec.rstrip("?"), spec.endswith("?")
            p = self.paths(ch)[key]
            if not p.is_file():
                if optional:
                    outs[key] = "absent"
                    continue
                raise StateError(f"expected artifact {p.name} was not written")
            if p.stat().st_size == 0:
                raise StateError(f"artifact {p.name} is empty")
            if p.stat().st_mtime_ns < pending["start_ns"]:
                raise StateError(f"artifact {p.name} is stale (not written by this run)")
            outs[key] = sha_file(p)
        return outs

    def record(self, ch: str, phase: str, status: str, verdict: str | None, inputs: dict,
               outputs: dict, details: dict, m: dict | None = None) -> dict:
        m = m if m is not None else self.load_manifest(ch)
        entry = {"status": status, "verdict": verdict, "inputs": inputs, "outputs": outputs,
                 "details": details, "at": now_iso()}
        m["phases"][phase] = entry
        m.setdefault("history", []).append({"phase": phase, "status": status, "verdict": verdict,
                                            "at": entry["at"], "summary": details.get("summary", "")})
        self.save_manifest(ch, m)
        return m

    def commit(self, ch: str, phase: str, exit_code: int) -> tuple[int, str]:
        if phase == "book_review":
            return self.commit_book_review(exit_code)
        pp = self.pending_path(ch, phase)
        if not pp.is_file():
            raise StateError(f"no pending run for {phase} (begin was not called)")
        pending = json.loads(pp.read_text(encoding="utf-8"))
        pp.unlink()
        m = self.load_manifest(ch)
        self._register_produced(ch, phase, pending, m)
        try:
            if exit_code != 0:
                raise StateError(f"agent exited with code {exit_code}")
            local_paths = self._strip_local_paths(ch, pending)
            res = self.load_result(ch, phase, pending)
            now_inputs = self.current_inputs(ch, phase, strict=False)
            for k, h in pending["inputs"].items():
                if k == "chapter" and phase in ("reviewer", "reviewer_verify"):
                    continue
                if now_inputs.get(k) != h:
                    raise StateError(f"input {self.paths(ch)[k].name} changed during the run")
            outputs = self.check_outputs(ch, phase, pending)
            handler = getattr(self, f"_commit_{phase}", self._commit_producer)
            self._check_attributions(ch, outputs)
            code, verdict, details = handler(ch, phase, res, pending, outputs, m)
            if local_paths:
                details["local_paths_removed"] = local_paths
        except StateError as exc:
            restored = self._restore_approved(ch, pending) if phase in ("editorial", "reviewer_verify") else ""
            self.record(ch, phase, "invalid", None, pending["inputs"], {}, {"summary": str(exc) + restored}, m)
            return EXIT_INVALID, f"{phase.upper()} REJECTED: {exc}{restored}"
        status = {EXIT_REVALIDATE: "revalidate", EXIT_REWRITE: "rewrite"}.get(code, "ok")
        inputs = dict(pending["inputs"])
        m = self.record(ch, phase, status, verdict, inputs, outputs, details, m)
        self._after_commit(ch, phase, code, verdict, outputs, pending, m)
        return code, details.get("summary", f"{phase.upper()} {verdict}")

    # ── register of editorial decisions ────────────────────────────────────
    def register_rows(self) -> list[dict]:
        p = self.root / REGISTER
        if not p.is_file():
            return []
        rows = []
        for line in p.read_text(encoding="utf-8").splitlines():
            if not re.match(r"\|\s*REG", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            keys = ("id", "date", "scope", "decision", "who", "status", "basis", "deviation")
            rows.append(dict(zip(keys, cells), cells=len(cells)))
        return rows

    def register_errors(self) -> list[str]:
        """An approval without the author's words, a date and the question is not an approval."""
        rows, errors, seen = self.register_rows(), [], set()
        if not rows:
            return [f"{REGISTER} is missing or has no rows"]
        for r in rows:
            rid = r["id"]
            if r["cells"] != REGISTER_COLUMNS or not REG_ID_RE.fullmatch(rid):
                errors.append(f"{rid}: the row needs an id REG-nn and {REGISTER_COLUMNS} columns")
                continue
            if rid in seen:
                errors.append(f"{rid}: used twice")
            seen.add(rid)
            if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", r["date"]):
                errors.append(f"{rid}: no date (dd/mm/yyyy)")
            if r["status"] not in REGISTER_STATES:
                errors.append(f"{rid}: unknown status «{r['status']}»")
            if r["status"] == "APPROVATA DALL'AUTORE":
                quote, _, question = r["basis"].partition("Domanda:")
                if not re.search(r"«[^»]{3,}»", quote):
                    errors.append(f"{rid}: approved by the author without their words")
                if not question.strip():
                    errors.append(f"{rid}: approved by the author without the question they were answering")
            if r["status"] == "DELEGATA" and not re.search(r"Mandato: .*REG-\d", r["basis"]):
                errors.append(f"{rid}: delegated without the mandate it relies on")
            if not re.match(r"no$|sì: .", r["deviation"]):
                errors.append(f"{rid}: deviation must be «no» or «sì: ...»")
        return errors

    def uncited_attributions(self, text: str, code: bool = False) -> list[str]:
        """Places that give a decision to the author without a register id (same line; in code, within three)."""
        ids = {r["id"] for r in self.register_rows()}
        lines, out = text.replace("APPROVATA DALL'AUTORE", "").splitlines(), []   # the name of the status
        for k, line in enumerate(lines):
            near = " ".join(lines[max(0, k - 1):k + 3]) if code else line
            hit = ATTRIBUTION_RE.search(re.sub(r"\n\s*#?\s*", " ", "\n".join(lines[k:k + 2]))) if code \
                else ATTRIBUTION_RE.search(line)
            if hit and code and not (ATTRIBUTION_RE.search(line) or not ATTRIBUTION_RE.search("\n".join(lines[k + 1:k + 2]))):
                continue   # the next line holds it whole: reported there
            if hit and not set(REG_ID_RE.findall(near)) & ids:
                out.append(f"line {k + 1}: «{hit.group(0)}»")
        return out

    def _check_attributions(self, ch: str, outputs: dict) -> None:
        for key in outputs:
            if key in ("chapter", "draft", "evidence", "dossier"):
                continue
            p = self.paths(ch)[key]
            if p.is_file() and p.suffix == ".md":
                bad = self.uncited_attributions(p.read_text(encoding="utf-8", errors="replace"))
                if bad:
                    raise StateError(f"{p.name} gives the author a decision without its id in {REGISTER}: " + "; ".join(bad[:5]))

    def register_check(self, deliveries: list[str] = ()) -> list[str]:
        errors = self.register_errors()
        for pattern in REGISTER_SCAN:
            for p in sorted(self.root.glob(pattern)):
                code = p.suffix in (".py", ".sh")
                errors += [f"{p.name}, {x}: no register id"
                           for x in self.uncited_attributions(p.read_text(encoding="utf-8"), code)]
        for d in deliveries:
            text = Path(d).read_text(encoding="utf-8")
            first = re.search(r"^## (.+)$", text, re.M)
            if not first or first.group(1).strip() != "Deviazioni":
                errors.append(f"{Path(d).name}: the first section must be «Deviazioni», even when there is none")
            errors += [f"{Path(d).name}, {x}: no register id" for x in self.uncited_attributions(text)]
        return errors

    def counterfactual_report(self, ch: str) -> str:
        """What the plan decided on the counterfactual, and where the register has it: for the delivery."""
        p = self.paths(ch)["validata"]
        line = next((x for x in p.read_text(encoding="utf-8").splitlines() if COUNTERFACTUAL_RE.match(x)), "") \
            if p.is_file() else ""
        if not line:
            return ""
        ids = [r["id"] for r in self.register_rows()
               if "controfattual" in r.get("decision", "").lower() and re.search(rf"\b{ch}\b", r.get("scope", ""))]
        return f"{line}\nRegistro: {', '.join(ids) if ids else 'manca una riga, da aggiungere prima della consegna'}"

    # ── phase handlers ─────────────────────────────────────────────────────
    def _expect_verdict(self, res: dict, allowed: set[str]) -> str:
        v = res.get("verdict")
        if v not in allowed:
            raise StateError(f"verdict {v!r} not in {sorted(allowed)}")
        return v

    def _no_incomplete(self, path: Path) -> None:
        text = path.read_text(encoding="utf-8", errors="replace")
        for marker in INCOMPLETE_MARKERS:
            if marker in text:
                raise StateError(f"{path.name} contains {marker}...]: incomplete")

    def _commit_producer(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        return EXIT_OK, "DONE", {"summary": f"{phase.upper()} DONE"}

    def _commit_architect(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        st = struttura_state(self.paths(ch)["struttura"])
        if st != "SCAFFOLDED":
            raise StateError(f"phase 1 struttura must be SCAFFOLDED, found {st}")
        return EXIT_OK, "DONE", {"summary": "ARCHITECT DONE (SCAFFOLDED)"}

    def _commit_researcher(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        errors, ids = validate_evidence(self.paths(ch)["evidence"], opened="all")
        if errors:
            raise StateError("evidence ledger invalid: " + "; ".join(errors[:8]))
        # A claim invalidated by the Adversarial Reviewer must not come back
        # unchanged as "verificato": the Researcher corrects it or downgrades it.
        inval = self._invalidated(ch)
        unchanged = [c["claim_id"] for c in load_yaml(self.paths(ch)["evidence"])
                     if c["claim_id"] in inval and c.get("verification_status") == "verificato"
                     and c.get("claim") == inval[c["claim_id"]].get("claim")]
        if unchanged:
            raise StateError("invalidated claims returned unchanged as verificato: " + ", ".join(unchanged))
        return EXIT_OK, "DONE", {"summary": f"RESEARCHER DONE ({len(ids)} claims)", "claims": len(ids)}

    def _invalidated(self, ch) -> dict:
        p = self.paths(ch)["invalidated"]
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}

    def _commit_architect2(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        val = self.paths(ch)["validata"]
        st = struttura_state(val)
        if st != "RESEARCH_VALIDATED":
            raise StateError(f"validated struttura has state {st}, expected RESEARCH_VALIDATED")
        _, ids = validate_evidence(self.paths(ch)["evidence"])
        refs = set(CLAIM_REF_RE.findall(val.read_text(encoding="utf-8")))
        missing = sorted(refs - set(ids))
        if missing:
            raise StateError("claim ids cited by the Architect are not in the evidence ledger: " + ", ".join(missing))
        if not refs:
            raise StateError("validated struttura cites no claim id from the evidence ledger")
        cf = COUNTERFACTUAL_RE.search(val.read_text(encoding="utf-8"))
        if not cf:
            raise StateError("the plan needs one line '**Controfattuale:** INTEGRARE | DOMANDA BREVE | OMETTERE' "
                             "followed by the reason")
        lost = [q for q in COUNTERFACTUAL_QUESTIONS
                if not re.search(rf"^\W*\*\*{q}:?\*\*:?\s*\w", val.read_text(encoding="utf-8"), re.M)]
        if lost:
            raise StateError("the counterfactual analysis answers three separate questions, each on a line of its own that "
                             "starts with its name; missing: " + ", ".join(lost))
        return EXIT_OK, "DONE", {"summary": f"ARCHITECT2 DONE ({len(refs)} claims cited; counterfactual: {cf.group(1)})",
                                 "counterfactual": cf.group(1)}

    def _commit_writer1(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        self._no_incomplete(self.paths(ch)["draft"])
        self._check_prose(self.paths(ch)["draft"].read_text(encoding="utf-8"))
        return EXIT_OK, "DONE", {"summary": "WRITER1 DONE"}

    def _commit_writer2(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        self._no_incomplete(self.paths(ch)["chapter"])
        text = self.paths(ch)["chapter"].read_text(encoding="utf-8")
        self._check_prose(text)
        before = body_words(self.paths(ch)["draft"].read_text(encoding="utf-8"))
        return EXIT_OK, "DONE", {"summary": f"WRITER2 DONE ({before} -> {body_words(text)} words in the text, "
                                            f"{len(note_blocks(split_blocks(text)))} notes)", "cuts": res.get("cuts")}

    @staticmethod
    def _check_prose(text: str) -> None:
        """What the runner can check in a text the Writer hands over: no ledger ids, no phrases about the
        research process, well-formed notes."""
        if CLAIM_REF_RE.search(text):
            raise StateError("the chapter contains a claim id: the ledger ids do not belong in the prose or the notes")
        meta = metadiscourse(text)
        if meta:
            raise StateError(f"{len(meta)} phrases about the research process: "
                             + "; ".join(f"{pid} «{x}»" for pid, x in meta[:8]))
        problems = check_notes(text)
        if problems:
            raise StateError("notes: " + "; ".join(problems[:8]))

    def _commit_adversarial(self, ch, phase, res, pending, outputs, m):
        verdict = self._expect_verdict(res, {"PASS", "BLOCKING"})
        blocking, advisory = res.get("blocking"), res.get("advisory")
        for name, v in (("blocking", blocking), ("advisory", advisory)):
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                raise StateError(f"{name} must be a non-negative integer")
        classes = res.get("findings_by_class")
        if not isinstance(classes, dict) or set(classes) != set(ADVERSARIAL_CLASSES) or \
                any(not isinstance(v, int) or isinstance(v, bool) or v < 0 for v in classes.values()):
            raise StateError("findings_by_class must give a non-negative count for " + ", ".join(ADVERSARIAL_CLASSES))
        inval = res.get("invalidated_claims")
        inacc = res.get("inaccessible_sources")
        checked = res.get("sources_checked")
        if not isinstance(inval, list) or not isinstance(inacc, list) or not isinstance(checked, list):
            raise StateError("invalidated_claims, inaccessible_sources and sources_checked must be lists")
        _, ids = validate_evidence(self.paths(ch)["evidence"])
        for item in inval:
            if not isinstance(item, dict) or item.get("claim_id") not in ids or not item.get("reason"):
                raise StateError("each invalidated claim needs a claim_id from the ledger and a reason")
        computed = "BLOCKING" if blocking > 0 or inval else "PASS"
        if verdict != computed:
            raise StateError(f"contradictory verdict {verdict}: counts imply {computed}")
        if inval and not blocking:
            raise StateError("an invalidated claim the chapter relies on is a BLOCKING finding: blocking is 0")
        findings = validate_findings(res.get("findings"), split_blocks(self.paths(ch)["chapter"].read_text(
            encoding="utf-8")), set(ids), blocking, [i["claim_id"] for i in inval], graded=True)
        details = {"summary": f"ADVERSARIAL {verdict} ({blocking} blocking, {advisory} advisory, "
                              f"{len(inval)} claims invalidated, {len(inacc)} sources inaccessible)",
                   "blocking": blocking, "advisory": advisory, "invalidated": [i["claim_id"] for i in inval],
                   "inaccessible_sources": inacc, "findings": findings}
        if inval:
            ledger = {c.get("claim_id"): c for c in load_yaml(self.paths(ch)["evidence"]) or []}
            cur = self._invalidated(ch)
            for item in inval:
                cur[item["claim_id"]] = {"reason": item["reason"], "claim": ledger[item["claim_id"]].get("claim"),
                                         "at": now_iso()}
            p = self.paths(ch)["invalidated"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(cur, indent=2, ensure_ascii=False), encoding="utf-8")
        return (EXIT_BLOCKING if verdict == "BLOCKING" else EXIT_OK), verdict, details

    def _commit_editor(self, ch, phase, res, pending, outputs, m):
        verdict = self._expect_verdict(res, {"PASS", "FAIL"})
        gates = res.get("factual_gates")
        if not isinstance(gates, dict) or set(gates) != set(EDITOR_GATES) or \
                any(not isinstance(v, int) or isinstance(v, bool) or v < 0 for v in gates.values()):
            raise StateError("factual_gates must give a non-negative integer count for each of " + ", ".join(EDITOR_GATES))
        expected = parse_nufs(self.paths(ch)["validata"])
        if not any(n["blocking"] for n in expected):
            raise StateError("validated struttura defines no blocking NUF")
        got = res.get("nufs")
        if not isinstance(got, list):
            raise StateError("nufs must be a list")
        by_id = {}
        for n in got:
            if not isinstance(n, dict) or "id" not in n:
                raise StateError("each NUF result needs an id")
            if n["id"] in by_id:
                raise StateError(f"NUF {n['id']} scored twice")
            by_id[n["id"]] = n
        if set(by_id) != {n["id"] for n in expected}:
            raise StateError("NUF ids scored " + ",".join(sorted(by_id)) + " differ from the struttura's "
                             + ",".join(n["id"] for n in expected))
        scores = []
        for n in expected:
            r = by_id[n["id"]]
            if r.get("category") != n["category"]:
                raise StateError(f"NUF {n['id']} category {r.get('category')!r}, expected {n['category']!r}")
            if n["blocking"]:
                s = r.get("score")
                if isinstance(s, bool) or s not in (0, 0.5, 1):
                    raise StateError(f"blocking NUF {n['id']} needs a score of 0, 0.5 or 1")
                scores.append(float(s))
            elif r.get("score") is not None:
                raise StateError(f"qualitative NUF {n['id']} must not be scored")
        score = round(10 * sum(scores) / len(scores), 2)
        if not self.phase_fresh(ch, "adversarial", m)[0] and self.phase_fresh(ch, "ratchet", m)[0]:
            adv = m["phases"]["ratchet"].get("details", {}).get("blocking", 0)  # every finding closed
        elif self.phase_fresh(ch, "editorial_check", m)[0]:
            adv = m["phases"]["editorial_check"].get("details", {}).get("blocking", 0)
        else:
            adv = m["phases"].get("adversarial", {}).get("details", {}).get("blocking", 0)
        reasons = []
        if sum(gates.values()):
            reasons.append("factual gates violated: " + ", ".join(f"{k}={v}" for k, v in gates.items() if v))
        if adv and not gates["unresolved_adversarial_blocking"]:
            reasons.append(f"{adv} BLOCKING adversarial findings on this text not counted as unresolved")
        if 0.0 in scores:
            reasons.append("a blocking NUF scored 0")
        meta = metadiscourse(self.paths(ch)["chapter"].read_text(encoding="utf-8"))
        if meta:
            reasons.append(f"{len(meta)} phrases about the research process (runner check): "
                           + "; ".join(f"{pid} «{x}»" for pid, x in meta[:6]))
        computed = "FAIL" if reasons else "PASS"
        if verdict != computed:
            raise StateError(f"contradictory verdict {verdict}: runner computes {computed} "
                             f"({'; '.join(reasons) or 'all gates pass'})")
        details = {"summary": f"EDITOR {verdict} score={score}/10 gates={sum(gates.values())}",
                   "score": score, "gates": gates, "reasons": reasons}
        fb = self.paths(ch)["feedback"]
        if verdict == "FAIL":
            if not fb.is_file() or fb.stat().st_mtime_ns < pending["start_ns"]:
                raise StateError(f"FAIL without a fresh {fb.name}")
            return EXIT_FAIL, verdict, details
        fb.unlink(missing_ok=True)
        return EXIT_OK, verdict, details

    def _commit_reviewer(self, ch, phase, res, pending, outputs, m):
        mode = "VERIFY" if phase == "reviewer_verify" else "EDIT"
        verdict = self._expect_verdict(res, {"PASS", "REWRITE"})
        if res.get("mode") != mode:
            raise StateError(f"result mode {res.get('mode')!r}, expected {mode}")
        criteria = res.get("criteria")
        if not isinstance(criteria, dict) or set(criteria) != set(REVIEW_CRITERIA) or \
                any(v not in CRITERION_VALUES for v in criteria.values()):
            raise StateError("criteria must give one of " + ", ".join(CRITERION_VALUES) + " for each of "
                             + ", ".join(REVIEW_CRITERIA))
        stops = [k for k in BLOCKING_CRITERIA if criteria[k] == "non_soddisfatto"]
        computed = "REWRITE" if stops else "PASS"
        if verdict != computed:
            raise StateError(f"contradictory verdict {verdict}: the criteria imply {computed}"
                             + (f" ({', '.join(stops)} not met)" if stops else ""))
        changed = self.artifact_hash(ch, "chapter") != pending["chapter_before"]
        met = sum(v == "soddisfatto" for v in criteria.values())
        weak = [k for k, v in criteria.items() if v != "soddisfatto" and k not in stops]
        details = {"summary": f"REVIEWER {mode} {verdict} {met}/{len(criteria)} criteria met"
                   + (" (text changed)" if changed else "")
                   + (f"; blocking: {', '.join(stops)}" if stops else "")
                   + (f"; for the last pass: {', '.join(weak)}" if weak else ""),
                   "criteria": criteria, "changed": changed}
        if verdict == "REWRITE":
            if changed:
                raise StateError("REWRITE verdict must not modify the chapter")
            if pending.get("locked"):
                # A text the ratchet cleared is not rewritten: the Reviewer's edits are proposals.
                review = self.paths(ch)["review_verify"]
                if not review.is_file() or review.stat().st_mtime_ns < pending["start_ns"] or \
                        AUTHOR_PROPOSALS not in review.read_text(encoding="utf-8"):
                    raise StateError(f"{verdict} on a locked text needs the section '{AUTHOR_PROPOSALS}' in "
                                     f"{review.name}: the proposed edits go to the author")
                return EXIT_REWRITE, verdict, details
            rp = self.paths(ch)["rewrite_plan"]
            if not rp.is_file() or rp.stat().st_mtime_ns < pending["start_ns"]:
                raise StateError(f"REWRITE without a fresh {rp.name}")
            return EXIT_REWRITE, verdict, details
        if mode == "VERIFY" and changed:
            raise StateError("the chapter was modified in VERIFY mode")
        if changed:
            self._no_incomplete(self.paths(ch)["chapter"])
            return EXIT_REVALIDATE, verdict, details
        idx = self.paths(ch)["index_entry"]
        if not idx.is_file() or idx.stat().st_size == 0:
            raise StateError(f"PASS without the chapter_index fragment {idx.name}")
        return EXIT_OK, verdict, details

    _commit_reviewer_verify = _commit_reviewer

    def _commit_book_light(self, ch, phase, res, pending, outputs, m):
        verdict = self._expect_verdict(res, {"PASS", "BLOCKING"})
        reps = res.get("repetitions")
        if not isinstance(reps, list):
            raise StateError("repetitions must be a list")
        for r in reps:
            if not isinstance(r, dict) or not isinstance(r.get("justified"), bool) or \
                    not r.get("kind") or not r.get("other_chapter"):
                raise StateError("each repetition needs kind, other_chapter and justified (bool)")
            if r["justified"] and not r.get("justification"):
                raise StateError("a justified repetition needs its editorial justification")
        unjustified = [r for r in reps if not r["justified"]]
        computed = "BLOCKING" if unjustified else "PASS"
        if verdict != computed:
            raise StateError(f"contradictory verdict {verdict}: {len(unjustified)} unjustified repetitions imply {computed}")
        ledger = self.paths(ch)["ledger_entry"].read_text(encoding="utf-8")
        if not first_table_row(ledger):
            raise StateError("ledger fragment has no summary row (a line starting with '|')")
        details = {"summary": f"BOOK LIGHT {verdict} ({len(unjustified)} unjustified repetitions)",
                   "unjustified": unjustified}
        return (EXIT_OK if verdict == "PASS" else EXIT_FAIL), verdict, details

    # ── editorial pass ─────────────────────────────────────────────────────
    def _editorial_begin(self, ch: str) -> dict:
        """Record what the approved text was cleared on: the findings the ratchet closed (with the
        accepted wording of their paragraphs) and the claims corrected after an invalidation. The
        editorial pass must keep them; its regression check judges each one."""
        p = self.paths(ch)
        text = p["chapter"].read_text(encoding="utf-8")
        m = self.load_manifest(ch)
        extra = {}
        if self.author_text(ch, m):
            allowed = author_paragraphs(p["author_corrections"].read_text(encoding="utf-8"))
            if not allowed:
                raise StateError(f"{p['author_corrections'].name} names no paragraph (lines like '- **P22**: ...')")
            extra.update(mode="author", allowed=allowed)
            p["paragraphs"].parent.mkdir(parents=True, exist_ok=True)
            p["paragraphs"].write_text(paragraph_view(split_blocks(text)), encoding="utf-8")
        elif self.light_blocked(ch, m):
            # A repetition fix: only the sentences the light pass blocked change; no reader review.
            extra["mode"] = "light"
            r0 = self.ratchet_load(ch)
            if r0 and r0.get("review") == "reader" and r0.get("status") == "converged" \
                    and r0["chapter_sha"] == self.artifact_hash(ch, "chapter"):
                resid = ((m["phases"].get("ratchet") or {}).get("details") or {}).get("residual") or []
                extra["reader_round"] = {"sha": r0["chapter_sha"], "residual": resid, "at": now_iso()}
        elif self.phase_fresh(ch, "reader", m)[0] and p["reader_check"].is_file():
            # The reader's review of this very text becomes the pass's input (a copy: a later
            # reader review must not make the pass stale).
            p["reader_review"].write_text(p["reader_check"].read_text(encoding="utf-8"), encoding="utf-8")
        elif not p["reader_review"].is_file():
            raise StateError(f"the editorial pass needs a reader's review: run ./ralph.sh {ch} reader first")
        return self._snapshot_approved(ch) | extra

    def _snapshot_approved(self, ch: str) -> dict:
        """The text a change starts from and what it was cleared on: the regression check compares with both."""
        p = self.paths(ch)
        text = p["chapter"].read_text(encoding="utf-8")
        r = self.ratchet_load(ch)
        findings = []
        if r and r.get("status") == "converged" and r["chapter_sha"] == self.artifact_hash(ch, "chapter"):
            seg = {s["id"]: s["text"] for s in r["segments"]}
            for f in r["findings"].values():
                if f["status"] == "closed":
                    findings.append({k: f.get(k) for k in ("id", "class", "claim_ids", "quote", "problem", "fix")}
                                    | {"accepted_text": [seg[pid] for pid in f["paragraphs"] if pid in seg]})
        data = {"approved_sha": self.artifact_hash(ch, "chapter"), "approved_words": body_words(text),
                "findings": findings, "invalidated_claims": sorted(self._invalidated(ch))}
        p["locked_findings"].parent.mkdir(parents=True, exist_ok=True)
        p["locked_findings"].write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        p["approved_text"].write_text(text, encoding="utf-8")
        return {"approved_words": data["approved_words"]}

    def _restore_approved(self, ch: str, pending: dict) -> str:
        """A rejected editorial pass, or a Reviewer who touched the text it only judges, leaves the text as it was."""
        snap = self.paths(ch)["reviewed_text" if pending["phase"] == "reviewer_verify" else "approved_text"]
        chapter = self.paths(ch)["chapter"]
        if sha_file(snap) == pending["chapter_before"] and sha_file(chapter) != pending["chapter_before"]:
            chapter.write_text(snap.read_text(encoding="utf-8"), encoding="utf-8")
            return " (approved text restored)"
        return ""

    def _commit_editorial(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        path = self.paths(ch)["chapter"]
        self._no_incomplete(path)
        text = path.read_text(encoding="utf-8")
        self._check_prose(text)
        words, notes = body_words(text), len(note_blocks(split_blocks(text)))
        before = pending["approved_words"]
        changed = []
        if pending.get("mode") == "author":
            changed = changed_paragraphs(self.paths(ch)["approved_text"].read_text(encoding="utf-8"), text)
            outside = [x for x in changed if x not in pending["allowed"]]
            if outside:
                raise StateError("only the paragraphs the author named may change (" + ", ".join(pending["allowed"])
                                 + "); changed too: " + ", ".join(outside))
        what = {"author": f"AUTHOR'S CORRECTIONS DONE (changed {', '.join(changed) or 'nothing'})",
                "light": "REPETITION FIX DONE", "cut": "LAST SUBTRACTION DONE"}.get(pending.get("mode"), "EDITORIAL DONE")
        return EXIT_OK, "DONE", {"summary": f"{what} ({before} -> {words} words in the text, {notes} notes)",
                                 "words_before": before, "words_after": words, "notes": notes,
                                 "mode": pending.get("mode", "full")} | ({"changed": changed} if changed else {}) \
            | ({"cuts": res.get("cuts")} if pending.get("mode") == "cut" else {})

    def _commit_editorial_check(self, ch, phase, res, pending, outputs, m):
        judged = res.get("locked_findings")
        want = pending["locked_ids"]
        if not isinstance(judged, dict) or set(judged) != set(want) or \
                any(v not in EDITORIAL_KEEP for v in judged.values()):
            raise StateError("locked_findings must map exactly " + (", ".join(want) or "no finding")
                             + " to one of " + ", ".join(EDITORIAL_KEEP))
        regressed = sorted(k for k, v in judged.items() if v == "regressed")
        blocking = res.get("blocking")
        if regressed and (not isinstance(blocking, int) or isinstance(blocking, bool) or blocking < len(regressed)):
            raise StateError(f"{len(regressed)} closed findings regressed ({', '.join(regressed)}): each one is a "
                             "BLOCKING finding on the new text")
        code, verdict, details = self._commit_adversarial(ch, phase, res, pending, outputs, m)
        details["summary"] = details["summary"].replace("ADVERSARIAL", "EDITORIAL CHECK", 1) + \
            f"; closed findings kept {sum(v == 'kept' for v in judged.values())}, cut " \
            f"{sum(v == 'cut' for v in judged.values())}, regressed {len(regressed)}"
        details["locked_findings"] = judged
        return code, verdict, details

    # ── reader loop ────────────────────────────────────────────────────────
    def _reader_parse(self, path: Path) -> dict:
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            raise StateError(f"{path.name} is missing or empty: the reader wrote no review")
        data = parse_reader_review(path.read_text(encoding="utf-8"))
        missing = [k for k, _ in READER_SCORES if k not in data["scores"]]
        if missing:
            raise StateError("the reader's review lacks the scores for " + ", ".join(missing))
        return data

    def _commit_reader(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        data = self._reader_parse(self.paths(ch)["reader_check"])
        g = data["gravity"]
        blocking = sum(g[k] for k in READER_BLOCKING)
        verdict = "BLOCKING" if blocking else "PASS"
        by = f"; read by {res['reader']}" if res.get("reader") else ""
        summary = (f"READER {verdict} (overall {fmt_score(data['scores']['complessivo'])}/10; "
                   + ", ".join(f"{g[k]} {k}" for k in READER_GRAVITY) + by + ")")
        return (EXIT_BLOCKING if blocking else EXIT_OK), verdict, {
            "summary": summary, "blocking": blocking, "scores": data["scores"], "gravity": g, "invalidated": []}

    def _commit_reader_rescore(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        data = self._reader_parse(self.paths(ch)["reader_score"])
        before = (m["phases"].get("reader") or {}).get("details", {}).get("scores", {})
        g = data["gravity"]
        was = before.get("complessivo")
        summary = (f"READER RE-SCORE overall {fmt_score(data['scores']['complessivo'])}/10"
                   + (f" (was {fmt_score(was)})" if was is not None else "") + "; "
                   + ", ".join(f"{g[k]} {k}" for k in READER_GRAVITY)
                   + (f"; read by {res['reader']}" if res.get("reader") else ""))
        return EXIT_OK, "DONE", {"summary": summary, "scores": data["scores"], "gravity": g,
                                 "scores_before": before}

    def reader_stage(self, ch: str) -> str:
        """Where the chapter stands in the reader loop: review (no reader review of the approved
        text), cut (the last subtraction pass is due on that review), check (its regression check is
        due), rescore, done; or not-approved. Reader rounds opened through the ratchet before 23
        December 2026 still finish there: ratchet (findings open), verify (the round closed: Editor,
        Reviewer and the light pass approve the text again)."""
        m = self.load_manifest(ch)
        cur = self.artifact_hash(ch, "chapter")
        r = self.ratchet_load(ch)
        reader_round = bool(r) and r.get("review") == "reader" and r["chapter_sha"] == cur
        if r and r.get("review") == "reviewer_verify" and r["chapter_sha"] == cur and r["status"] != "converged":
            return "ratchet"
        if self.cut_text(ch, m):
            if self.cut_cleared(ch, m):
                return "done" if self.phase_fresh(ch, "reader_rescore", m)[0] else "rescore"
            return "ratchet" if r and r["chapter_sha"] == cur and r["status"] in ("open", "stalled") else "check"
        if self.author_text(ch, m) or self.inserted_text(ch, m):
            # The author's text, or approved words: one reading, as a measure.
            if self.gates_state(ch) != "APPROVED":
                return "not-approved"
            return "done" if self.phase_fresh(ch, "reader", m)[0] else "review"
        carried = not reader_round and self.reader_carried(ch, m)
        source, _ = self._blocking_review(ch, m)
        state = self.gates_state(ch)
        if state != "APPROVED" and not reader_round and not carried and source is None \
                and self.ratchet_produced(ch, m=m)[0] and not self.phase_fresh(ch, "reader", m)[0]:
            # A text the ratchet cleared, before the Editor: the reader may read it for an editorial pass.
            return "review"
        if carried:
            if state != "APPROVED":
                return "verify"
            return "done" if self.phase_fresh(ch, "reader_rescore", m)[0] else "rescore"
        if state != "APPROVED":
            if reader_round and r["status"] == "converged":
                return "verify"
            if (reader_round and r["status"] in ("open", "stalled")) or source == "reader":
                return "ratchet"
            return "not-approved"
        if reader_round and r["status"] == "converged":
            return "done" if self.phase_fresh(ch, "reader_rescore", m)[0] else "rescore"
        if self.phase_passed(ch, "reader", m)[0]:
            return "done"
        if source == "reader":
            return "cut"
        return "review"

    def reader_summary(self, ch: str) -> str:
        m = self.load_manifest(ch)
        text = self.paths(ch)["chapter"].read_text(encoding="utf-8")
        out = [f"{body_words(text)} words in the text, {len(note_blocks(split_blocks(text)))} notes"]
        first = (m["phases"].get("reader") or {}).get("details", {}).get("scores", {}).get("complessivo")
        last = (m["phases"].get("reader_rescore") or {}).get("details", {}).get("scores", {}).get("complessivo")
        if self.phase_fresh(ch, "reader_rescore", m)[0] and last is not None:
            out.append(f"reader {fmt_score(first)} -> {fmt_score(last)}/10")
        elif first is not None:
            out.append(f"reader {fmt_score(first)}/10")
        resid = (m["phases"].get("ratchet") or {}).get("details", {}).get("residual") or []
        if self.reader_carried(ch, m):
            resid = m["reader_round"].get("residual") or []
        if resid:
            out.append("residual reader findings " + ", ".join(resid))
        return "; ".join(out)

    def ratchet_source(self, ch: str) -> str:
        """The review the ratchet works from: a BLOCKING review of the current text that no round has
        started from yet, otherwise the one the current round started from."""
        m = self.load_manifest(ch)
        r = self.ratchet_load(ch) or {}
        source, e = self._blocking_review(ch, m)
        if e is not None and e["at"] != r.get("review_at"):
            return source
        return r.get("review", source or "adversarial")

    # ── convergence ratchet ────────────────────────────────────────────────
    def ratchet_load(self, ch: str) -> dict | None:
        p = self.paths(ch)["ratchet_state"]
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None

    def ratchet_save(self, ch: str, r: dict) -> None:
        p = self.paths(ch)["ratchet_state"]
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, p)

    def _review_of_current_text(self, ch: str, m: dict, phase: str = "adversarial") -> dict | None:
        """The adversarial entry, if it is a BLOCKING review of exactly the current files."""
        e = m["phases"].get(phase)
        if not e:
            return None
        if phase == "reviewer_verify":
            # The Reviewer's failed final check: CORRECTIONS (status ok) or REWRITE (status rewrite).
            if e.get("status") not in ("ok", "rewrite") or e.get("verdict") not in ("CORRECTIONS", "REWRITE"):
                return None
        elif e.get("status") != "ok" or e.get("verdict") != "BLOCKING":
            return None
        if any(self.artifact_hash(ch, k) != h for k, h in e["inputs"].items()):
            return None
        return e

    def _blocking_review(self, ch: str, m: dict) -> tuple[str, dict] | tuple[None, None]:
        """The BLOCKING review of the current text the ratchet starts from: the Adversarial Reviewer's,
        or the regression check after an editorial pass, the independent reader's, or the Reviewer's
        failed final check on a locked text (once: a second failure goes to the author)."""
        for phase in ("adversarial", "editorial_check", "reader"):
            e = self._review_of_current_text(ch, m, phase)
            if e is not None:
                return phase, e
        if self.verify_fix_due(ch, m):
            return "reviewer_verify", self._review_of_current_text(ch, m, "reviewer_verify")
        return None, None

    def ratchet_start(self, ch: str) -> str:
        """Return the ratchet state for the current text: open, stalled, converged or extract
        (the review has no structured findings yet). Starts a new round on a BLOCKING review."""
        m = self.load_manifest(ch)
        if self.inserted_text(ch, m):
            raise StateError("approved words are not revised: the findings go to the author")
        cur = self.artifact_hash(ch, "chapter")
        r = self.ratchet_load(ch)
        source, e = self._blocking_review(ch, m)
        if r and r["chapter_sha"] == cur and \
                (r["status"] != "converged" or e is None or e["at"] == r.get("review_at")):
            return r["status"]
        if e is None:
            if self.ratchet_produced(ch, m=m)[0]:
                return "converged"
            raise StateError("nothing to revise: no BLOCKING adversarial review of the current text")
        findings = e.get("details", {}).get("findings")
        if findings is None:
            ok, _ = self.phase_fresh(ch, "findings_extract", m)
            if not ok:
                return "extract"
            findings = json.loads(self.paths(ch)["findings"].read_text(encoding="utf-8"))["findings"]
        blocks = split_blocks(self.paths(ch)["chapter"].read_text(encoding="utf-8"))
        review = self.paths(ch)[source]
        review_text = review.read_text(encoding="utf-8") if review.is_file() else ""
        section = {"reader": reader_section, "reviewer_verify": verify_section}.get(source, review_section)
        if source == "reviewer_verify":
            m["verify_fix"] = {"base": cur, "at": now_iso()}
            if r and r.get("review") == "reader" and r.get("status") == "converged" and r["chapter_sha"] == cur:
                # The reader round closed on this text: it still counts after the fix (no new reader review).
                resid = ((m["phases"].get("ratchet") or {}).get("details") or {}).get("residual") or []
                m["reader_round"] = {"sha": cur, "residual": resid, "at": now_iso(), "via": "verify_fix"}
            self.save_manifest(ch, m)
        touched = {pid for f in findings for pid in f["paragraphs"]}
        r = {"schema_version": SCHEMA_VERSION, "status": "open", "base_chapter": cur, "chapter_sha": cur,
             "review_at": e["at"], "started": now_iso(), "review": source,
             "segments": [{"id": para_id(i), "text": b, "locked": para_id(i) not in touched}
                          for i, b in enumerate(blocks, start=1)],
             "findings": {f["id"]: dict(f, status="open", review_section=section(review_text, f["id"]))
                          for f in findings},
             "invalidated_open": list(e["details"].get("invalidated", [])),
             "iterations": []}
        self.ratchet_save(ch, r)
        locked = sum(s["locked"] for s in r["segments"])
        self.append_shared(self.paths(ch)["ratchet_report"],
                           f"\n## Round started {now_iso()}\n\n"
                           + ("From the regression check after the editorial pass "
                              f"({self.paths(ch)['editorial_check'].name}). " if source == "editorial_check" else "")
                           + ("From the independent reader's review "
                              f"({self.paths(ch)['reader_check'].name}): its findings of high and medium gravity, "
                              f"at most {READER_MAX_ITERATIONS} iterations; the facts stay locked. "
                              if source == "reader" else "")
                           + ("Automatic fix round after the Reviewer's final check on the locked text "
                              f"({self.paths(ch)['review_verify'].name}, {e['verdict']}): its proposals needed for "
                              "approval; a second failure of the final check goes to the author. "
                              if source == "reviewer_verify" else "")
                           + f"{len(findings)} open blocking findings ({', '.join(r['findings'])}); "
                           f"{locked} of {len(blocks)} paragraphs locked (no blocking finding).\n",
                           f"# Targeted revision (ratchet), chapter {ch}\n\nWritten by ralph.sh. Each iteration "
                           "must close at least one blocking finding; a revision that does not close its "
                           "findings, or adds a blocking problem, is discarded and the previous text kept.\n")
        return "open"

    def ratchet_resume(self, ch: str) -> str:
        """Reopen a stalled ratchet, by an explicit request that the report records. Nothing else
        changes: closed findings and their paragraphs stay locked, and the next iteration must
        again close at least one finding or the ratchet stalls again."""
        m = self.load_manifest(ch)
        r = self.ratchet_load(ch)
        if not r or r["chapter_sha"] != self.artifact_hash(ch, "chapter"):
            raise StateError("no ratchet for the current text: nothing to resume")
        if r["status"] != "stalled":
            raise StateError(f"the ratchet is {r['status']}, not stalled: nothing to resume")
        filled = self._ratchet_backfill(ch, r, m)
        n, k = len(r["iterations"]), len(self.open_findings(r))
        r["status"] = "open"
        r.setdefault("resumes", []).append({"at": now_iso(), "after_iteration": n, "open": k})
        self.ratchet_save(ch, r)
        due = self.research_due(r)
        self.append_shared(self.paths(ch)["ratchet_report"],
                           f"\n## Resumed {now_iso()}\n\nReopened by an explicit ./ralph.sh {ch} ratchet --resume "
                           f"after iteration {n} stalled with {k} open blocking findings "
                           f"({', '.join(f['id'] for f in self.open_findings(r))}). Closed findings and their "
                           "paragraphs stay locked. The Writer now reads each finding's full review section and the "
                           "re-review notes that rejected its unit"
                           + (f"; one more research pass is due for {', '.join(due)}" if due else "")
                           + ". The rule is unchanged: the next iteration must close at least one finding, "
                           "otherwise the ratchet stops again."
                           + (f" Recovered from the recorded outputs: {'; '.join(filled)}." if filled else "") + "\n")
        return "open"

    def _ratchet_backfill(self, ch: str, r: dict, m: dict) -> list[str]:
        """Fill what rounds started before these fields existed lack, only from files whose hash
        matches the recorded phase output (so the text is exactly what that phase wrote)."""
        filled = []
        review = self.paths(ch)["adversarial"]
        missing = [f for f in r["findings"].values() if "review_section" not in f]
        if missing and review.is_file() and \
                sha_file(review) == m["phases"].get("adversarial", {}).get("outputs", {}).get("adversarial"):
            text = review.read_text(encoding="utf-8")
            for f in missing:
                f["review_section"] = review_section(text, f["id"])
            filled.append(f"review sections of {len(missing)} findings")
        notes = self.paths(ch)["ratchet_notes"]
        if r["iterations"] and r["iterations"][-1].get("notes") is None and notes.is_file() and \
                sha_file(notes) == m["phases"].get("ratchet_review", {}).get("outputs", {}).get("ratchet_notes"):
            r["iterations"][-1]["notes"] = notes.read_text(encoding="utf-8").strip()
            filled.append(f"re-review notes of iteration {r['iterations'][-1]['n']}")
        return filled

    def ratchet_route_ok(self, ch: str) -> bool:
        """True when the chapter is in (or must enter) the ratchet rather than the full writing chain."""
        m = self.load_manifest(ch)
        r = self.ratchet_load(ch)
        if r and r["chapter_sha"] == self.artifact_hash(ch, "chapter"):
            return True
        return self._blocking_review(ch, m)[1] is not None or self.ratchet_produced(ch, m=m)[0]

    def ratchet_open(self, ch: str) -> dict:
        r = self.ratchet_load(ch)
        if not r or r["status"] != "open" or r["chapter_sha"] != self.artifact_hash(ch, "chapter"):
            raise StateError("no open ratchet for the current text (./ralph.sh N status)")
        return r

    @staticmethod
    def open_findings(r: dict) -> list[dict]:
        return [f for f in r["findings"].values() if f["status"] == "open"]

    def ratchet_needs_research(self, ch: str) -> bool:
        r = self.ratchet_open(ch)
        return bool(r["invalidated_open"]) or bool(self.research_due(r))

    @staticmethod
    def rejected_findings(r: dict, it: dict, x: dict) -> list[str]:
        """Findings of a rejected unit (older records list only paragraphs: the findings on them
        that were still open after that iteration)."""
        if "findings" in x:
            return x["findings"]
        return sorted(f["id"] for f in r["findings"].values() if set(f["paragraphs"]) & set(x["paragraphs"])
                      and (f["status"] == "open" or f.get("closed_in", 0) > it["n"]))

    def left_open(self, r: dict) -> set[str]:
        """Findings whose revision was rejected at least once (left open by an iteration)."""
        return {fid for it in r["iterations"] for x in it["rejected"] for fid in self.rejected_findings(r, it, x)}

    def research_due(self, r: dict) -> list[str]:
        """Open findings owed a research pass: one for a ledger-class finding, and one more for any
        finding a rejected revision left open. Never more: what research cannot fix, the ratchet
        stops on and reports."""
        done, extra = set(r.get("researched", [])), set(r.get("extra_researched", []))
        left = self.left_open(r)
        return [f["id"] for f in self.open_findings(r)
                if f["class"] != "reader" and ((f["class"] in RESEARCH_CLASSES + ("missing_context",)
                                                and f["id"] not in done)
                                               or (f["id"] in left and f["id"] not in extra))]

    def rejections(self, r: dict, fids) -> list[dict]:
        """The re-reviews that rejected a revision of any of these findings, oldest first."""
        out = []
        for it in r["iterations"]:
            hits = [x for x in it["rejected"] if set(self.rejected_findings(r, it, x)) & set(fids)]
            if hits:
                out.append({"iteration": it["n"],
                            "still_open": sorted({f for x in hits for f in x["still_open"]}),
                            "new_blocking": [nb for x in hits for nb in x["new_blocking"]],
                            "notes": it.get("notes")})
        return out

    @staticmethod
    def ratchet_allowed_claims(r: dict) -> set[str]:
        return {c for f in Book.open_findings(r) for c in f["claim_ids"]} | set(r["invalidated_open"])

    def ratchet_units(self, r: dict) -> list[dict]:
        """Open findings grouped by shared paragraphs; a unit is accepted or rejected as a whole."""
        order = {s["id"]: i for i, s in enumerate(r["segments"])}
        groups: list[tuple[set, list]] = []
        for f in self.open_findings(r):
            paras, fs = set(f["paragraphs"]), [f]
            for g in [g for g in groups if g[0] & paras]:
                groups.remove(g)
                paras |= g[0]
                fs = g[1] + fs
            groups.append((paras, fs))
        groups.sort(key=lambda g: min(order[p] for p in g[0]))
        return [{"unit": f"U{n}", "findings": sorted(f["id"] for f in fs),
                 "paragraphs": sorted(paras, key=order.get)} for n, (paras, fs) in enumerate(groups, start=1)]

    def ratchet_brief(self, ch: str) -> str:
        r = self.ratchet_open(ch)
        out = [f"Open blocking findings ({len(self.open_findings(r))}):"]
        for f in self.open_findings(r):
            out.append(f"- {f['id']} [{f['class']}] claims {', '.join(f['claim_ids']) or 'none'}; "
                       f"paragraphs {', '.join(f['paragraphs'])}\n  Quote: {f['quote']}\n  Problem: {f['problem']}"
                       + (f"\n  Minimum correction: {f['fix']}" if f.get("fix") else ""))
            if f.get("review_section"):
                out.append(f"  Full review section of {f['id']} (the summary above may leave details out):\n"
                           + "\n".join("    " + ln for ln in f["review_section"].splitlines()))
        for rej in self.rejections(r, [f["id"] for f in self.open_findings(r)]):
            out.append(f"A revision was rejected in iteration {rej['iteration']} (still open: "
                       f"{', '.join(rej['still_open']) or 'none'}; new blocking problems: {len(rej['new_blocking'])}). "
                       "Re-review notes of that iteration:\n"
                       + "\n".join("    " + ln for ln in (rej["notes"] or (
                           f"(not kept in the state: see Iteration {rej['iteration']} in "
                           f"{self.paths(ch)['ratchet_report'].name})")).splitlines()))
        if r["invalidated_open"]:
            out.append("Claims invalidated against their original source, still to correct: "
                       + ", ".join(r["invalidated_open"]))
        out.append("Claims you may change: " + (", ".join(sorted(self.ratchet_allowed_claims(r))) or "none")
                   + ". Every other claim is locked: keep its ledger item exactly as it is.")
        return "\n".join(out)

    def _begin_hook(self, ch: str, phase: str) -> dict:
        p = self.paths(ch)
        if phase == "reviewer_verify":
            self.paths(ch)["reviewed_text"].write_bytes(self.paths(ch)["chapter"].read_bytes())
            return {"locked": self.reviewer_judges(ch) or self.ratchet_cleared(ch) or self.author_text(ch)}
        if phase == "editorial":
            return self._editorial_begin(ch)
        if phase in ("adversarial", "findings_extract", "editorial_check"):
            blocks = split_blocks(p["chapter"].read_text(encoding="utf-8")) if p["chapter"].is_file() else []
            p["paragraphs"].parent.mkdir(parents=True, exist_ok=True)
            p["paragraphs"].write_text(paragraph_view(blocks), encoding="utf-8")
            if phase == "editorial_check":
                data = json.loads(p["locked_findings"].read_text(encoding="utf-8"))
                return {"locked_ids": [f["id"] for f in data["findings"]]}
            if phase == "findings_extract":
                source, e = self._blocking_review(ch, self.load_manifest(ch))
                if e is None:
                    raise StateError("findings_extract needs a BLOCKING review of the current text")
                return {"expect_findings": None if source == "reviewer_verify" else e["details"]["blocking"],
                        "source": source,
                        "invalidated": e["details"].get("invalidated", [])}
            return {}
        if phase == "ratchet_research":
            self.ratchet_open(ch)
            return {"claims_before": claim_hashes(p["evidence"])}
        if phase in ("ratchet_revise", "ratchet_review"):
            r = self.ratchet_open(ch)
            seg = {s["id"]: s for s in r["segments"]}
            ids = [s["id"] for s in r["segments"]]
            patch = {}
            if phase == "ratchet_review":
                patch = r.get("proposal", {}).get("patch")
                if patch is None or r["proposal"].get("chapter_sha") != r["chapter_sha"]:
                    raise StateError("no revision proposal to review: run ratchet_revise first")
            units = []
            for u in self.ratchet_units(r):
                first, last = ids.index(u["paragraphs"][0]), ids.index(u["paragraphs"][-1])
                ctx = lambda i: {"id": ids[i], "text": seg[ids[i]]["text"]} if 0 <= i < len(ids) else None  # noqa: E731
                item = {"unit": u["unit"],
                        "findings": [{k: r["findings"][fid].get(k) for k in
                                      ("id", "class", "claim_ids", "quote", "problem", "fix", "review_section")}
                                     for fid in u["findings"]],
                        "rejected_before": self.rejections(r, u["findings"]),
                        "paragraphs": [{"id": pid, "current": seg[pid]["text"]} for pid in u["paragraphs"]],
                        "context_before": ctx(first - 1), "context_after": ctx(last + 1)}
                if phase == "ratchet_review":
                    for para in item["paragraphs"]:
                        para["proposed"] = patch.get(para["id"], para["current"])
                units.append(item)
            doc = {"iteration": len(r["iterations"]) + 1, "units": units}
            if phase == "ratchet_review":
                doc["notes_dropped"] = r["proposal"].get("notes_dropped", [])
            p["units"].write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            return {"units": [{"unit": u["unit"], "findings": [f["id"] for f in u["findings"]],
                               "paragraphs": [x["id"] for x in u["paragraphs"]]} for u in units]}
        return {}

    def _commit_findings_extract(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        try:
            data = json.loads(self.paths(ch)["findings"].read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise StateError(f"findings file is not valid JSON: {exc}") from exc
        _, ids = validate_evidence(self.paths(ch)["evidence"])
        reader = pending.get("source") == "reader"
        findings = validate_findings(data.get("findings") if isinstance(data, dict) else None,
                                     split_blocks(self.paths(ch)["chapter"].read_text(encoding="utf-8")),
                                     set(ids), pending["expect_findings"], pending["invalidated"],
                                     classes=("reader",) if reader else VERIFY_FIX_CLASSES
                                     if pending.get("source") == "reviewer_verify" else ADVERSARIAL_CLASSES)
        if reader:
            bad = [f["id"] for f in findings if not re.fullmatch(r"R-\d{2}", f["id"])]
            if bad:
                raise StateError("reader findings take the reader's numbering as R-01, R-02...: " + ", ".join(bad))
        self.paths(ch)["findings"].write_text(json.dumps({"findings": findings}, indent=2, ensure_ascii=False),
                                              encoding="utf-8")
        outputs["findings"] = sha_file(self.paths(ch)["findings"])
        return EXIT_OK, "DONE", {"summary": f"FINDINGS EXTRACTED ({len(findings)} blocking)"}

    def _commit_ratchet_research(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        r = self.ratchet_open(ch)
        before, after = pending["claims_before"], claim_hashes(self.paths(ch)["evidence"])
        changed = {c for c in before if after.get(c) != before[c]}
        added = set(after) - set(before)
        errors, _ = validate_evidence(self.paths(ch)["evidence"], opened=changed | added)
        if errors:
            raise StateError("evidence ledger invalid: " + "; ".join(errors[:8]))
        locked = sorted(changed - self.ratchet_allowed_claims(r))
        if locked:
            raise StateError("locked claims were changed (the Adversarial Reviewer raised no blocking finding "
                             "on them): " + ", ".join(locked))
        inval = self._invalidated(ch)
        unchanged = [c["claim_id"] for c in load_yaml(self.paths(ch)["evidence"])
                     if c["claim_id"] in r["invalidated_open"] and c.get("verification_status") == "verificato"
                     and c.get("claim") == inval.get(c["claim_id"], {}).get("claim")]
        if unchanged:
            raise StateError("invalidated claims returned unchanged as verificato: " + ", ".join(unchanged))
        # The research pass had its chance at every invalidated claim; what it could not fix stays in
        # the open findings that cite the claim (the adversarial commit ties each one to a finding).
        r["invalidated_left"] = [c for c in r["invalidated_open"] if c not in changed]
        r["invalidated_open"] = []
        opened = {f["id"] for f in self.open_findings(r)}
        r["researched"] = sorted(set(r.get("researched", [])) | opened)
        extra = opened & self.left_open(r)
        r["extra_researched"] = sorted(set(r.get("extra_researched", [])) | extra)
        r.setdefault("research", []).append({"iteration": len(r["iterations"]) + 1, "at": now_iso(),
                                             "changed": sorted(changed), "added": sorted(added),
                                             "second_pass": sorted(extra)})
        self.ratchet_save(ch, r)
        for key in ("evidence", "dossier"):
            h = self.artifact_hash(ch, key)
            seen = m.setdefault("produced", {}).setdefault(key, [])
            if h != "absent" and h not in seen:
                seen.append(h)
        return EXIT_OK, "DONE", {"summary": f"RATCHET RESEARCH DONE (changed {', '.join(sorted(changed)) or 'none'}"
                                            f"; added {', '.join(sorted(added)) or 'none'})"}

    def _commit_ratchet_revise(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        r = self.ratchet_open(ch)
        try:
            patch = json.loads(self.paths(ch)["patch"].read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise StateError(f"revision patch is not valid JSON: {exc}") from exc
        if not isinstance(patch, dict):
            raise StateError("revision patch must be a JSON object: paragraph id -> new text")
        open_ids = {pid for u in pending["units"] for pid in u["paragraphs"]}
        seg = {s["id"]: s for s in r["segments"]}
        for pid, text in patch.items():
            if pid not in seg:
                raise StateError(f"revision patch names an unknown paragraph {pid}")
            if pid not in open_ids:
                raise StateError(f"paragraph {pid} is locked (no open blocking finding): it must not change")
            if not isinstance(text, str):
                raise StateError(f"paragraph {pid}: the new text must be a string")
            for marker in INCOMPLETE_MARKERS:
                if marker in text:
                    raise StateError(f"paragraph {pid} contains {marker}...]: incomplete")
            if CLAIM_REF_RE.search(text):
                raise StateError(f"paragraph {pid} contains a claim id: the ledger ids do not belong in the prose")
            added = len(metadiscourse(text)) - len(metadiscourse(seg[pid]["text"]))
            if added > 0:
                raise StateError(f"paragraph {pid}: the revision adds phrases about the research process ("
                                 + "; ".join(f"«{x}»" for _, x in metadiscourse(text)) + ")")
        patch = {pid: "\n\n".join(split_blocks(text)) for pid, text in patch.items()}
        # A cut statement may take its note marker with it: the runner drops the note and renumbers.
        blocks, dropped = normalize_notes([patch.get(s["id"], s["text"]) for s in r["segments"]])
        problems = check_notes("\n\n".join(b for b in blocks if b.strip()))
        if problems:
            raise StateError("the revised text breaks the notes: " + "; ".join(problems[:5]))
        r["proposal"] = {"chapter_sha": r["chapter_sha"], "units": pending["units"], "patch": patch,
                         "notes_dropped": dropped, "at": now_iso()}
        self.ratchet_save(ch, r)
        changed = sorted(pid for pid, text in patch.items() if text != seg[pid]["text"])
        return EXIT_OK, "DONE", {"summary": f"RATCHET REVISE DONE ({len(pending['units'])} units; "
                                            f"paragraphs changed: {', '.join(changed) or 'none'})"}

    def _commit_ratchet_review(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        r = self.ratchet_open(ch)
        patch = r["proposal"]["patch"]
        seg = {s["id"]: s for s in r["segments"]}
        expected = {u["unit"]: u for u in pending["units"]}
        got = res.get("units")
        if not isinstance(got, list) or any(not isinstance(u, dict) for u in got):
            raise StateError("units must be a list of objects")
        by_id = {}
        for u in got:
            if u.get("unit") in by_id:
                raise StateError(f"unit {u.get('unit')} judged twice")
            by_id[u.get("unit")] = u
        if set(by_id) != set(expected):
            raise StateError("units judged " + ", ".join(sorted(map(str, by_id))) + " differ from the units under "
                             "review " + ", ".join(sorted(expected)))
        verdicts = {}
        for uid, exp in expected.items():
            u = by_id[uid]
            fv = u.get("findings")
            if not isinstance(fv, dict) or set(fv) != set(exp["findings"]) or \
                    any(v not in ("closed", "open") for v in fv.values()):
                raise StateError(f"unit {uid}: findings must map exactly {', '.join(exp['findings'])} "
                                 "to closed or open")
            new = u.get("new_blocking")
            if not isinstance(new, list):
                raise StateError(f"unit {uid}: new_blocking must be a list")
            for nb in new:
                if not isinstance(nb, dict) or nb.get("class") not in ADVERSARIAL_CLASSES or \
                        not isinstance(nb.get("problem"), str) or not nb["problem"].strip():
                    raise StateError(f"unit {uid}: each new blocking problem needs a class and a problem")
                paras = nb.get("paragraphs")
                if not isinstance(paras, list) or not paras or any(pid not in exp["paragraphs"] for pid in paras):
                    raise StateError(f"unit {uid}: a new blocking problem must name paragraphs of this unit "
                                     f"({', '.join(exp['paragraphs'])})")
                proposed = "\n\n".join(patch.get(pid, seg[pid]["text"]) for pid in paras)
                if not quote_in(nb.get("quote"), proposed):
                    raise StateError(f"unit {uid}: the quote of a new blocking problem is not in the proposed "
                                     f"text of {', '.join(paras)}")
            verdicts[uid] = (fv, new)
        open_before = len(self.open_findings(r))
        n = len(r["iterations"]) + 1
        accepted, rejected = [], []
        for uid, exp in expected.items():
            fv, new = verdicts[uid]
            if all(v == "closed" for v in fv.values()) and not new:
                for pid in exp["paragraphs"]:
                    seg[pid]["text"] = patch.get(pid, seg[pid]["text"])
                    seg[pid]["locked"] = True
                for fid in exp["findings"]:
                    r["findings"][fid].update(status="closed", closed_in=n)
                accepted.append({"unit": uid, "findings": exp["findings"], "paragraphs": exp["paragraphs"]})
            else:
                rejected.append({"unit": uid, "findings": exp["findings"],
                                 "still_open": sorted(k for k, v in fv.items() if v == "open"),
                                 "new_blocking": new, "paragraphs": exp["paragraphs"]})
        open_after = len(self.open_findings(r))
        blocks, dropped = normalize_notes([s["text"] for s in r["segments"]])
        for s, b in zip(r["segments"], blocks):
            s["text"] = b
        text = "\n\n".join(s["text"] for s in r["segments"] if s["text"].strip()) + "\n"
        chapter = self.paths(ch)["chapter"]
        if text != chapter.read_text(encoding="utf-8"):
            chapter.write_text(text, encoding="utf-8")
        cur = sha_file(chapter)
        lin = m.setdefault("lineage", [])
        if not lin or lin[-1]["sha"] != cur or lin[-1]["by"] != "ratchet":
            lin.append({"sha": cur, "by": "ratchet", "at": now_iso()})
        r["chapter_sha"] = cur
        r.pop("proposal", None)
        notes = self.paths(ch)["ratchet_notes"]
        r["iterations"].append({"n": n, "open_before": open_before, "open_after": open_after,
                                "accepted": accepted, "rejected": rejected, "at": now_iso(),
                                "notes_dropped": dropped,
                                "notes": notes.read_text(encoding="utf-8").strip() if notes.is_file() else None})
        reader = r.get("review") == "reader"
        if open_after == 0:
            r["status"] = "converged"
            outcome = "CONVERGED"
        elif reader and (open_after >= open_before or n >= READER_MAX_ITERATIONS):
            r["status"] = "converged"
            r["residual"] = sorted(f["id"] for f in self.open_findings(r))
            outcome = "CLOSED"
        elif open_after >= open_before:
            r["status"] = "stalled"
            outcome = "STALLED"
        else:
            outcome = "PROGRESS"
        self.ratchet_save(ch, r)
        self._ratchet_report(ch, r, n, outcome)
        details = {"summary": f"RATCHET ITERATION {n} {outcome}: open blocking findings {open_before} -> {open_after} "
                              f"(accepted {', '.join(a['unit'] for a in accepted) or 'none'}, "
                              f"rejected {', '.join(x['unit'] for x in rejected) or 'none'})",
                   "open_before": open_before, "open_after": open_after}
        if outcome in ("CONVERGED", "CLOSED"):
            closed = len(r["findings"]) - len(r.get("residual", []))
            summary = (f"RATCHET PASS: {len(r['findings'])} blocking findings closed in {n} iterations" if not reader
                       else f"RATCHET PASS (reader round): {closed} of {len(r['findings'])} reader findings resolved "
                            f"in {n} iterations" + (f"; residual {', '.join(r['residual'])}" if r.get("residual")
                                                    else ""))
            m["phases"]["ratchet"] = {
                "status": "ok", "verdict": "PASS", "at": now_iso(), "outputs": {"chapter": cur},
                "inputs": {k: self.artifact_hash(ch, k) for k in PHASES["ratchet"]["inputs"]},
                "details": {"summary": summary, "blocking": 0, "iterations": n, "review": r.get("review"),
                            "residual": r.get("residual", [])}}
            m["history"].append({"phase": "ratchet", "status": "ok", "verdict": "PASS", "at": now_iso(),
                                 "summary": m["phases"]["ratchet"]["details"]["summary"]})
        if outcome == "CLOSED":
            details["summary"] += f"; reader round closed, residual {', '.join(r['residual'])}"
        return (EXIT_STALLED if outcome == "STALLED" else EXIT_OK), outcome, details

    def _ratchet_report(self, ch: str, r: dict, n: int, outcome: str) -> None:
        it = r["iterations"][-1]
        lines = [f"\n## Iteration {n} — {it['at']} — {outcome}\n",
                 f"Open blocking findings: {it['open_before']} -> {it['open_after']}."]
        research = [x for x in r.get("research", []) if x["iteration"] == n]
        if research:
            lines.append(f"Ledger: changed {', '.join(research[-1]['changed']) or 'none'}; "
                         f"added {', '.join(research[-1]['added']) or 'none'}."
                         + (f" Second research pass for {', '.join(research[-1]['second_pass'])}, left open by "
                            "a rejected revision." if research[-1].get("second_pass") else ""))
        for a in it["accepted"]:
            lines.append(f"- {a['unit']} accepted: closes {', '.join(a['findings'])} "
                         f"(paragraphs {', '.join(a['paragraphs'])}, now locked).")
        for x in it["rejected"]:
            why = []
            if x["still_open"]:
                why.append("not closed: " + ", ".join(x["still_open"]))
            for nb in x["new_blocking"]:
                why.append(f"new blocking [{nb['class']}] in {', '.join(nb['paragraphs'])}: «{nb.get('quote')}» "
                           f"— {nb['problem']}")
            lines.append(f"- {x['unit']} rejected, previous text kept ({'; '.join(why)}).")
        notes = self.paths(ch)["ratchet_notes"]
        if notes.is_file():
            lines.append("\n### Re-review notes\n\n" + notes.read_text(encoding="utf-8").strip())
        if outcome == "STALLED":
            lines.append("\n**Stopped:** this iteration closed no blocking finding, so the count did not fall. "
                         "The runner does not try again: the open findings below need the author's decision "
                         "(an explicit ./ralph.sh N ratchet --resume reopens the round, under the same rule).")
            for f in self.open_findings(r):
                lines.append(f"- {f['id']} [{f['class']}] {', '.join(f['paragraphs'])}: {f['problem']}")
        elif outcome == "CONVERGED":
            lines.append("\n**Converged:** every blocking finding of the review is closed.")
        elif outcome == "CLOSED":
            lines.append("\n**Reader round closed** (" + ("no further finding closed" if it["open_after"] >=
                         it["open_before"] else f"{READER_MAX_ITERATIONS} iterations") + "). The accepted "
                         "units passed the factual re-review; these reader findings stay open for the author:")
            for f in self.open_findings(r):
                lines.append(f"- {f['id']} {', '.join(f['paragraphs'])}: {f['problem']}")
        self.append_shared(self.paths(ch)["ratchet_report"], "\n".join(lines) + "\n")

    # ── post-commit side effects (shared files, under lock) ────────────────
    def _after_commit(self, ch, phase, code, verdict, outputs, pending, m):
        p = self.paths(ch)
        if phase == "writer2" and code == EXIT_OK:
            m["lineage"] = [{"sha": outputs["chapter"], "by": "writer2", "at": now_iso()}]
            self.save_manifest(ch, m)
            if p["glossary_entry"].is_file():
                self.merge_block(self.root / "NARRATIVE_GLOSSARY.md", f"glossary:chapter_{ch}",
                                 p["glossary_entry"].read_text(encoding="utf-8"),
                                 "# NARRATIVE GLOSSARY\n\nGenerato da ralph.sh dai contributi del Writer fase 2.\n")
        if phase == "editorial" and code == EXIT_OK:
            light = pending.get("mode") == "light"
            by = {"light": "light_fix", "cut": "cut", "author": "corrections"}.get(pending.get("mode"), "editorial")
            m.setdefault("lineage", []).append({"sha": outputs["chapter"], "by": by, "at": now_iso()})
            if light and pending.get("reader_round"):
                m["reader_round"] = pending["reader_round"]
            self.save_manifest(ch, m)
        if phase == "reviewer" and code == EXIT_REVALIDATE:
            m.setdefault("lineage", []).append(
                {"sha": self.artifact_hash(ch, "chapter"), "by": "reviewer", "at": now_iso()})
            self.save_manifest(ch, m)
        if phase in ("reviewer", "reviewer_verify") and code == EXIT_OK:
            self.merge_block(self.root / "chapter_index.md", f"index:chapter_{ch}",
                             p["index_entry"].read_text(encoding="utf-8"),
                             "# CHAPTER INDEX\n\nGenerato da ralph.sh dai contributi del Reviewer.\n")
        if phase == "book_light":
            note = p["book_note"].read_text(encoding="utf-8")
            self.append_shared(self.root / "book_review.md",
                               f"\n## Passaggio leggero — capitolo {ch} — {now_iso()} — {verdict}\n\n{note}\n",
                               "# BOOK REVIEW\n\nRevisione cumulativa del Book-level Reviewer.\n")
            if code == EXIT_OK:
                self.merge_ledger(ch, p["ledger_entry"].read_text(encoding="utf-8"))

    def merge_block(self, path: Path, key: str, content: str, header: str) -> None:
        start, end = f"<!-- ralph:{key} -->", f"<!-- /ralph:{key} -->"
        block = f"{start}\n{content.strip()}\n{end}"
        with self.lock():
            text = path.read_text(encoding="utf-8") if path.is_file() else header
            pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
            text = pat.sub(lambda _: block, text) if pat.search(text) else text.rstrip("\n") + "\n\n" + block + "\n"
            path.write_text(text, encoding="utf-8")

    def append_shared(self, path: Path, content: str, header: str = "") -> None:
        with self.lock():
            text = path.read_text(encoding="utf-8") if path.is_file() else header
            path.write_text(text + content, encoding="utf-8")

    def merge_ledger(self, ch: str, fragment: str) -> None:
        row = first_table_row(fragment)
        body = "\n".join(l for l in fragment.splitlines() if l.strip() != row).strip()
        path = self.root / "NARRATIVE_LEDGER.md"
        rows_path = self.chapter_dir("book") / "ledger_rows.json"
        with self.lock():
            rows_path.parent.mkdir(parents=True, exist_ok=True)
            rows = json.loads(rows_path.read_text(encoding="utf-8")) if rows_path.is_file() else {}
            rows[ch] = row
            rows_path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
            text = path.read_text(encoding="utf-8") if path.is_file() else "# NARRATIVE LEDGER\n"
            text = rebuild_summary_table(text, rows)
            start, end = f"<!-- ralph:ledger:chapter_{ch} -->", f"<!-- /ralph:ledger:chapter_{ch} -->"
            block = f"{start}\n{body}\n{end}"
            pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
            text = pat.sub(lambda _: block, text) if pat.search(text) else text.rstrip("\n") + "\n\n" + block + "\n"
            path.write_text(text, encoding="utf-8")

    # ── book-level global review ───────────────────────────────────────────
    def approved_chapters(self) -> list[str]:
        out = []
        for ch in RELEASE_ORDER:
            if self.paths(ch)["chapter"].is_file() and self.chapter_state(ch) in ("APPROVED", "BOOK_REVIEW_BLOCKED"):
                out.append(ch)
        return out

    def begin_book_review(self) -> str:
        chapters = self.approved_chapters()
        if not chapters:
            raise StateError("no approved chapter to review")
        inputs = {ch: self.artifact_hash(ch, "chapter") for ch in chapters}
        input_sha = sha_json({"chapter": "book", "phase": "book_review", "inputs": inputs})
        d = self.chapter_dir("book")
        d.mkdir(parents=True, exist_ok=True)
        self.result_path("book", "book_review").unlink(missing_ok=True)
        self.paths("book")["global_note"].unlink(missing_ok=True)
        self.pending_path("book", "book_review").write_text(json.dumps(
            {"inputs": inputs, "input_sha256": input_sha, "start_ns": time.time_ns()}, indent=2), encoding="utf-8")
        return input_sha

    def commit_book_review(self, exit_code: int) -> tuple[int, str]:
        pp = self.pending_path("book", "book_review")
        if not pp.is_file():
            raise StateError("no pending book_review run")
        pending = json.loads(pp.read_text(encoding="utf-8"))
        pp.unlink()
        m = self.load_manifest("book")
        try:
            if exit_code != 0:
                raise StateError(f"agent exited with code {exit_code}")
            res = self.load_result("book", "book_review", pending)
            for ch, h in pending["inputs"].items():
                if self.artifact_hash(ch, "chapter") != h:
                    raise StateError(f"chapter_{ch}.md changed during the run")
            verdicts = res.get("chapters")
            if not isinstance(verdicts, dict) or set(verdicts) != set(pending["inputs"]) or \
                    any(v not in ("PASS", "BLOCKING") for v in verdicts.values()):
                raise StateError("chapters must give PASS or BLOCKING for exactly the reviewed chapters: "
                                 + ", ".join(pending["inputs"]))
            note = self.paths("book")["global_note"]
            if not note.is_file() or note.stat().st_size == 0:
                raise StateError("global review note was not written")
        except StateError as exc:
            self.record("book", "book_review", "invalid", None, pending["inputs"], {}, {"summary": str(exc)}, m)
            return EXIT_INVALID, f"BOOK REVIEW REJECTED: {exc}"
        blocked = sorted(ch for ch, v in verdicts.items() if v == "BLOCKING")
        verdict = "BLOCKING" if blocked else "PASS"
        self.record("book", "book_review", "ok", verdict, pending["inputs"], {},
                    {"summary": f"BOOK REVIEW {verdict} (blocked: {', '.join(blocked) or 'none'})",
                     "chapters": verdicts}, m)
        self.append_shared(self.root / "book_review.md",
                           f"\n## Revisione globale — {now_iso()} — {verdict}\n\n"
                           + note.read_text(encoding="utf-8") + "\n",
                           "# BOOK REVIEW\n\nRevisione cumulativa del Book-level Reviewer.\n")
        return (EXIT_FAIL if blocked else EXIT_OK), f"BOOK REVIEW {verdict} (blocked: {', '.join(blocked) or 'none'})"

    # ── human actions ──────────────────────────────────────────────────────
    def adopt(self, ch: str, author: bool = False) -> list[str]:
        """Accept artifacts edited by hand: downstream phases become stale. With author, the chapter is
        the author's own text and stays locked (see author_text)."""
        m = self.load_manifest(ch)
        changed = []
        for phase, e in m["phases"].items():
            if e.get("status") != "ok":
                continue
            for key, h in list(e["outputs"].items()):
                cur = self.artifact_hash(ch, key)
                if key == "chapter" and phase in ("ratchet", "editorial"):
                    continue  # its chapter is tracked by the lineage, like writer2's
                if key == "chapter" and phase == "writer2":
                    lin = m.get("lineage") or []
                    if lin and cur != lin[-1]["sha"] and cur != "absent":
                        self._no_incomplete(self.paths(ch)["chapter"])
                        lin.append({"sha": cur, "by": "author" if author else "adopt", "at": now_iso()})
                        changed.append(self.paths(ch)[key].name)
                    continue
                if cur != h and cur != "absent":
                    if key == "evidence":
                        errors, _ = validate_evidence(self.paths(ch)["evidence"])
                        if errors:
                            raise StateError("evidence ledger invalid: " + "; ".join(errors[:8]))
                    e["outputs"][key] = cur
                    changed.append(self.paths(ch)[key].name)
        for key in ("dossier", "evidence", "validata", "draft", "chapter", "adversarial", "review", "review_verify"):
            cur = self.artifact_hash(ch, key)
            if cur != "absent" and self.paths(ch)[key].name in changed:
                seen = m.setdefault("produced", {}).setdefault(key, [])
                if cur not in seen:
                    seen.append(cur)
        if changed:
            m.setdefault("history", []).append({"phase": "adopt", "status": "ok", "verdict": None,
                                                "at": now_iso(), "summary": "adopted " + ", ".join(changed)})
            self.save_manifest(ch, m)
        return changed

    def insert(self, ch: str) -> str:
        """Put approved words into the chapter, by exact replacement, and their sources into the ledger, in
        one step. Everything is checked before anything is written."""
        p, m = self.paths(ch), self.load_manifest(ch)
        if not p["author_insertions"].is_file():
            raise StateError(f"missing input {p['author_insertions'].name}")
        spec_sha = sha_file(p["author_insertions"])
        if self.inserted_text(ch, m) and m.get("inserted_spec") == spec_sha:
            return "the approved words are already in the text"
        # New approved words may also follow the checks of the last ones, which send their findings to the author.
        if not self.author_text(ch, m) and not self.inserted_text(ch, m) and self.gates_state(ch) != "APPROVED":
            raise StateError(f"an insertion starts from an APPROVED text or the author's own (chapter is {self.gates_state(ch)})")
        spec = load_yaml(p["author_insertions"])
        approved = {r["id"] for r in self.register_rows() if r["status"] == "APPROVATA DALL'AUTORE"}
        new = {k: p[k].read_text(encoding="utf-8") for k in ("chapter", "validata", "evidence")}
        before = body_words(new["chapter"])
        for n, e in enumerate(spec["edits"], 1):
            key = e.get("file", "chapter")
            if key not in ("chapter", "validata"):
                raise StateError(f"edit {n}: file is chapter or validata")
            if e.get("decision") not in approved:
                raise StateError(f"edit {n}: {e.get('decision')} is not APPROVATA DALL'AUTORE in the register")
            if new[key].count(e["find"]) != 1:
                raise StateError(f"edit {n}: the text to find is there {new[key].count(e['find'])} times, not once")
            words = e.get("replace", "")
            if e.get("passage"):
                # The first block of a passage file says where it goes: it is not text.
                words = (self.root / e["passage"]).read_text(encoding="utf-8").split("\n\n", 1)[1].strip()
                if e.get("where") == "after":
                    words = e["find"] + "\n\n" + words
            new[key] = new[key].replace(e["find"], words)
        if spec.get("sources"):
            new["evidence"] = new["evidence"].rstrip("\n") + "\n\n" + (self.root / spec["sources"]).read_text(encoding="utf-8").lstrip()
        self._check_prose(new["chapter"])
        trial = self.chapter_dir(ch) / "evidence_trial.yaml"
        trial.write_text(new["evidence"], encoding="utf-8")
        errors, _ = validate_evidence(trial)
        trial.unlink()
        if errors:
            raise StateError("evidence ledger invalid: " + "; ".join(errors[:8]))
        self._snapshot_approved(ch)
        for key, text in new.items():
            p[key].write_text(text, encoding="utf-8")
            seen = m.setdefault("produced", {}).setdefault(key, [])
            if sha_file(p[key]) not in seen:
                seen.append(sha_file(p[key]))
        for phase, key in (("researcher", "evidence"), ("architect2", "validata")):
            if phase in m["phases"]:
                m["phases"][phase]["outputs"][key] = sha_file(p[key])
        after = body_words(new["chapter"])
        summary = f"INSERTION DONE ({len(spec['edits'])} exact edits; {before} -> {after} words in the text)"
        m["phases"]["editorial"] = {"status": "ok", "verdict": "DONE", "at": now_iso(),
                                    "inputs": self.current_inputs(ch, "editorial"),
                                    "outputs": {"chapter": sha_file(p["chapter"])},
                                    "details": {"summary": summary, "mode": "insert", "words_before": before, "words_after": after}}
        m["inserted_spec"] = spec_sha
        m.setdefault("lineage", []).append({"sha": sha_file(p["chapter"]), "by": "inserted", "at": now_iso()})
        m.setdefault("history", []).append({"phase": "insert", "status": "ok", "verdict": "DONE", "at": now_iso(), "summary": summary})
        self.save_manifest(ch, m)
        return summary

    def restore(self, ch: str) -> str:
        """Put back words an earlier version of this chapter had and a pass cut (author, REG-91). Only words that
        version really has, verbatim: nothing new enters here. Everything is checked before anything is written."""
        p, m = self.paths(ch), self.load_manifest(ch)
        path = self.root / f"restored_{ch}.yaml"
        if not path.is_file():
            raise StateError(f"missing input {path.name}")
        spec_sha = sha_file(path)
        if m.get("restored_spec") == spec_sha:
            return "the passages are already back in the text"
        if self.author_text(ch, m) or self.inserted_text(ch, m):
            raise StateError("the author has worked on this text: what was cut is only proposed to them")
        if self.gates_state(ch) != "APPROVED":
            raise StateError(f"a passage goes back into an APPROVED text (chapter is {self.gates_state(ch)})")
        versions = {"draft": p["draft"], "before_last_pass": p["approved_text"]}
        text = p["chapter"].read_text(encoding="utf-8")
        before, edits = body_words(text), load_yaml(path)["edits"]
        for n, e in enumerate(edits, 1):
            if e.get("from") not in versions:
                raise StateError(f"edit {n}: from is draft or before_last_pass")
            if not str(e.get("why") or "").strip():
                raise StateError(f"edit {n}: say why the page is better with it")
            old = e["old"].strip()
            if old not in versions[e["from"]].read_text(encoding="utf-8"):
                raise StateError(f"edit {n}: these words are not in the earlier version")
            anchor = e.get("after") or e.get("before") or e.get("instead_of") or ""
            if not anchor or text.count(anchor) != 1:
                raise StateError(f"edit {n}: the place is there {text.count(anchor) if anchor else 0} times, not once")
            sep = "\n\n" if e.get("paragraph") else " "
            new = anchor + sep + old if e.get("after") else old + sep + anchor if e.get("before") else old
            text = text.replace(anchor, new)
        self._check_prose(text)
        self._snapshot_approved(ch)
        p["chapter"].write_text(text, encoding="utf-8")
        after = body_words(text)
        summary = f"RESTORED ({len(edits)} passages; {before} -> {after} words in the text)"
        m["phases"]["editorial"] = {"status": "ok", "verdict": "DONE", "at": now_iso(),
                                    "inputs": self.current_inputs(ch, "editorial"),
                                    "outputs": {"chapter": sha_file(p["chapter"])},
                                    "details": {"summary": summary, "mode": "restore", "words_before": before, "words_after": after}}
        m["restored_spec"] = spec_sha
        m.setdefault("lineage", []).append({"sha": sha_file(p["chapter"]), "by": "restored", "at": now_iso()})
        m.setdefault("history", []).append({"phase": "restore", "status": "ok", "verdict": "DONE", "at": now_iso(), "summary": summary})
        self.save_manifest(ch, m)
        return summary

    # ── pilot gate ─────────────────────────────────────────────────────────
    def pilot_check(self, ch: str) -> tuple[bool, str]:
        if ch in PILOT_CHAPTERS:
            return True, "pilot chapter"
        start, scope = CHAPTER_STARTS.get(ch, (None, None))
        if start and any(r["id"] == start and r["status"] == "APPROVATA DALL'AUTORE" and r["scope"] == scope
                         for r in self.register_rows()):
            missing = [str(n) for n in range(1, 16) if not self.paths(str(n))["chapter"].is_file()]
            if ch in LAST_CHAPTERS and missing:
                return False, f"it is written last: no text yet for chapters {', '.join(missing)}"
            return True, f"started by {start}, which approves no text"
        p = self.root / "PILOT_REVIEW.md"
        if not p.is_file():
            return False, "PILOT_REVIEW.md missing: the author's comparative review of the pilot is required"
        text = p.read_text(encoding="utf-8")
        if not re.search(r"^\*\*Esito:\*\*\s*AUTORIZZATO\s*$", text, re.M):
            return False, "PILOT_REVIEW.md does not record **Esito:** AUTORIZZATO"
        for pc in PILOT_CHAPTERS:
            mm = re.search(rf"^- chapter_{pc}\.md:\s*([0-9a-f]{{64}})\s*$", text, re.M)
            if not mm:
                return False, f"PILOT_REVIEW.md does not record the reviewed version of chapter_{pc}.md"
            if mm.group(1) != self.artifact_hash(pc, "chapter"):
                return False, f"chapter_{pc}.md changed after the pilot review: the author must review it again"
            if self.chapter_state(pc) != "APPROVED":
                return False, f"pilot chapter {pc} is {self.chapter_state(pc)}, not APPROVED"
        return True, "pilot authorised by the author"

    # ── release gate (publish.sh --release) ────────────────────────────────
    def open_corrections(self) -> list[str]:
        """Findings nobody has applied or rejected yet, and rows that do not say it clearly."""
        path = self.root / CORRECTIONS
        if not path.is_file():
            return [f"missing {CORRECTIONS}"]
        out = []
        for m in CORRECTION_ROW_RE.finditer(path.read_text(encoding="utf-8")):
            quote, outcome = m.group(0).split("|")[2].strip(), m.group(2)
            if re.match(r"(APPLICATA|RESPINTA)\b\W+\w", outcome):
                continue
            what = "is still open" if outcome == "APERTA" else f"has no valid outcome ({outcome or 'empty'})"
            out.append(f"{CORRECTIONS}: chapter {m.group(1)}, {quote} {what}")
        return out

    def release_problems(self) -> list[str]:
        problems = self.open_corrections()
        for ch in RELEASE_ORDER:
            path = self.paths(ch)["chapter"]
            if not path.is_file():
                problems.append(f"missing {path.name}")
                continue
            st = self.chapter_state(ch)
            if st != "APPROVED":
                problems.append(f"{path.name} is {st}, not APPROVED")
            text = path.read_text(encoding="utf-8", errors="replace")
            for marker in INCOMPLETE_MARKERS:
                if marker in text:
                    problems.append(f"{path.name} contains an unresolved {marker}...]")
        bib = self.root / "bibliografia.md"
        if not bib.is_file() or bib.stat().st_size == 0:
            problems.append("missing bibliografia.md")
        e = self.load_manifest("book")["phases"].get("book_review")
        if not e or e.get("status") != "ok":
            problems.append("no valid global Book-level review (./ralph.sh book_review)")
        else:
            if set(e["inputs"]) != set(RELEASE_ORDER):
                problems.append("the last global review did not cover all 18 manuscripts")
            stale = [ch for ch, h in e["inputs"].items() if self.artifact_hash(ch, "chapter") != h]
            if stale:
                problems.append("global review is stale for: " + ", ".join(stale))
            if e.get("verdict") != "PASS":
                problems.append("the last global review is " + str(e.get("verdict")))
        return problems


# ── helpers ────────────────────────────────────────────────────────────────
def author_paragraphs(text: str) -> list[str]:
    """The paragraphs the author's note allows to change: list items that start with their id."""
    return sorted(set(re.findall(r"^\s*(?:[-*]|\d+[.)])\s*\**(P\d{2,})\b", text, re.M)), key=lambda x: int(x[1:]))


def changed_paragraphs(before: str, after: str) -> list[str]:
    """Ids (in the text before) of the running-text paragraphs whose words changed. Note markers do not count:
    notes may be added. A paragraph added or removed shifts the rest and shows as a change."""
    def body(text):
        return [" ".join(NOTE_REF_RE.sub("", b).split()) for b in split_blocks(text) if not NOTE_DEF_RE.match(b)]
    a, b = body(before), body(after)
    return [para_id(i + 1) for i in range(max(len(a), len(b))) if (a[i:i + 1] or [None]) != (b[i:i + 1] or [None])]


def struttura_state(path: Path) -> str:
    if not path.is_file():
        return "MISSING"
    m = re.search(r"\*\*Stato struttura:\*\*\s*(SCAFFOLDED|RESEARCH_VALIDATED)", path.read_text(encoding="utf-8"))
    return m.group(1) if m else "UNKNOWN"


def parse_nufs(path: Path) -> list[dict]:
    if not path.is_file():
        raise StateError(f"missing {path.name}")
    out = []
    for i, mm in enumerate(NUF_RE.finditer(path.read_text(encoding="utf-8")), start=1):
        cat, kind = mm.group(1), mm.group(2)
        blocking = kind == "BLOCCANTE"
        if blocking == (cat == "narrative"):
            raise StateError(f"NUF N{i}: category {cat} cannot be {kind}")
        out.append({"id": f"N{i}", "category": cat, "blocking": blocking})
    return out


def split_blocks(text: str) -> list[str]:
    """Paragraphs: blocks of non-blank lines (headings are blocks too), trailing spaces dropped."""
    blocks, cur = [], []
    for line in text.splitlines():
        if line.strip():
            cur.append(line.rstrip())
        elif cur:
            blocks.append("\n".join(cur))
            cur = []
    if cur:
        blocks.append("\n".join(cur))
    return blocks


def note_blocks(blocks: list[str]) -> list[str]:
    return [b for b in blocks if NOTE_DEF_RE.match(b)]


def body_words(text: str) -> int:
    """Words of the running text: headings included, footnote definitions excluded."""
    return sum(len(b.split()) for b in split_blocks(text) if not NOTE_DEF_RE.match(b))


def metadiscourse(text: str) -> list[tuple[str, str]]:
    """Phrases about the research process, with the paragraph (P01...) they are in."""
    return [(para_id(i), mm.group(0)) for i, b in enumerate(split_blocks(text), start=1)
            for mm in METADISCOURSE_RE.finditer(b)]


def normalize_notes(blocks: list[str]) -> tuple[list[str], list[str]]:
    """The chapter's blocks in order (a removed block is ""): drop the note definitions no marker refers
    to any more and renumber markers and definitions 1, 2, 3... in order of first use. A mechanical step
    after a targeted revision that cut a statement with its marker (the definitions are locked). Returns
    the new blocks and the dropped definitions. Non-numeric labels leave everything unchanged."""
    first_def = next((i for i, b in enumerate(blocks) if NOTE_DEF_RE.match(b)), len(blocks))
    refs = []
    for b in blocks[:first_def]:
        for x in NOTE_REF_RE.findall(b):
            if x not in refs:
                refs.append(x)
    if not all(x.isdigit() for x in refs):
        return list(blocks), []
    new = {old: str(i) for i, old in enumerate(refs, start=1)}
    out, dropped = [], []
    for i, b in enumerate(blocks):
        if i < first_def:
            out.append(NOTE_REF_RE.sub(lambda mm: f"[^{new.get(mm.group(1), mm.group(1))}]", b))
            continue
        mm = NOTE_DEF_RE.match(b)
        if mm and mm.group(1) not in new:
            dropped.append(b)
            out.append("")
        elif mm:
            out.append(f"[^{new[mm.group(1)]}]" + b[len(f"[^{mm.group(1)}]"):])
        else:
            out.append(b)
    return out, dropped


def check_notes(text: str) -> list[str]:
    """Footnotes: markers [^1], [^2]... numbered in order of first use; one definition per marker,
    each a single paragraph, all of them after the running text, none unused."""
    blocks = split_blocks(text)
    problems, refs = [], []
    first_def = next((i for i, b in enumerate(blocks) if NOTE_DEF_RE.match(b)), len(blocks))
    for x in NOTE_REF_RE.findall("\n\n".join(blocks[:first_def])):
        if x not in refs:
            refs.append(x)
    defs = [NOTE_DEF_RE.match(b).group(1) for b in blocks[first_def:] if NOTE_DEF_RE.match(b)]
    if len(defs) != len(blocks) - first_def:
        problems.append("only note definitions may follow the first note definition (one paragraph per note)")
    if any(NOTE_REF_RE.search(b.split(":", 1)[1]) for b in blocks[first_def:] if NOTE_DEF_RE.match(b)):
        problems.append("a note must not contain another note marker")
    if any(not x.isdigit() for x in refs + defs):
        problems.append("note markers must be numbers ([^1], [^2]...)")
    elif refs != [str(n) for n in range(1, len(refs) + 1)]:
        problems.append("note markers must be numbered 1, 2, 3... in order of first use: found " + ", ".join(refs))
    dup = sorted({d for d in defs if defs.count(d) > 1})
    if dup:
        problems.append("notes defined twice: " + ", ".join(dup))
    if set(refs) - set(defs):
        problems.append("markers without a note: " + ", ".join(sorted(set(refs) - set(defs), key=str)))
    if set(defs) - set(refs):
        problems.append("notes never referenced in the text: " + ", ".join(sorted(set(defs) - set(refs), key=str)))
    return problems


def review_section(text: str, fid: str) -> str | None:
    """The section of a review whose heading names the finding id (e.g. "### B-05 · C05 · ..."), up to
    the next heading of the same or a higher level; None if no heading names it."""
    head = re.compile(r"^(#{2,6})\s+(?:.*?\W)?" + re.escape(fid) + r"(?:\W.*)?$")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        mm = head.match(line)
        if mm:
            level, out = len(mm.group(1)), [line]
            for nxt in lines[i + 1:]:
                h = re.match(r"^(#{1,6})\s", nxt)
                if h and len(h.group(1)) <= level:
                    break
                out.append(nxt)
            return "\n".join(out).strip()
    return None


VERIFY_ID_RE = re.compile(r"^(?:- )?\*\*([A-Z]{1,2}\d+)\b")


def verify_section(text: str, fid: str) -> str | None:
    """Every entry of the Reviewer's final check that names the finding id ("**A1.**" in the proposals,
    "- **A1 [nuova].**" among the findings), each up to a blank line, a heading or the next id."""
    out, cur = [], None
    for line in text.splitlines():
        mm = VERIFY_ID_RE.match(line)
        if mm or not line.strip() or line.startswith("#"):
            if cur:
                out.append("\n".join(cur))
            cur = [line] if mm and mm.group(1) == fid else None
        elif cur is not None:
            cur.append(line)
    if cur:
        out.append("\n".join(cur))
    return "\n\n".join(out).strip() or None


def fmt_score(x) -> str:
    return (f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",")) if isinstance(x, (int, float)) else "?"


def _reader_sections(text: str) -> list[tuple[int, str]]:
    """The numbered findings of a reader's review: (number, text) under the findings heading."""
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if re.match(r"^#{1,6}\s.*rilievi", ln, re.I)), None)
    if start is None:
        return []
    out, cur = [], None
    for ln in lines[start + 1:]:
        if re.match(r"^#{1,6}\s", ln):
            break
        mm = re.match(r"^\s{0,3}(\d{1,2})\.\s", ln)
        if mm:
            cur = [int(mm.group(1)), [ln]]
            out.append(cur)
        elif cur is not None:
            cur[1].append(ln)
    return [(n, "\n".join(body).strip()) for n, body in out]


def reader_section(text: str, fid: str) -> str | None:
    """The reader's finding R-05 is the review's fifth numbered finding."""
    mm = re.fullmatch(r"R-(\d+)", fid)
    if not mm:
        return None
    return next((body for n, body in _reader_sections(text) if n == int(mm.group(1))), None)


def parse_reader_review(text: str) -> dict:
    """Scores (0-10) and the gravity of each finding, read from the reader's review."""
    scores = {}
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if re.match(r"^#{1,6}\s.*punteggi", ln, re.I)), None)
    if start is not None:
        for ln in lines[start + 1:]:
            if re.match(r"^#{1,6}\s", ln):
                break
            mm = re.search(r"(\d{1,2}(?:[.,]\d)?)\s*/\s*10\b", ln)
            if not mm:
                continue
            low = ln.lower()
            for key, pat in READER_SCORES:
                if key not in scores and re.search(pat, low):
                    scores[key] = float(mm.group(1).replace(",", "."))
                    break
    gravity = {k: 0 for k in READER_GRAVITY}
    for _, body in _reader_sections(text):
        mm = re.search(r"gravit\w*\W+\s*(alta|media|bassa)", body, re.I)
        if mm:
            gravity[mm.group(1).lower()] += 1
    return {"scores": scores, "gravity": gravity}


def para_id(i: int) -> str:
    return f"P{i:02d}"


def paragraph_view(blocks: list[str]) -> str:
    return ("# Chapter split into numbered paragraphs (written by ralph.sh; read only)\n\n"
            + "\n\n".join(f"[{para_id(i)}]\n{b}" for i, b in enumerate(blocks, start=1)) + "\n")


_QUOTE_MAP = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "«": '"',
                            "»": '"', "–": "-", "—": "-", " ": " ", "*": None, "_": None})


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.translate(_QUOTE_MAP)).strip()


def quote_in(quote, text: str) -> bool:
    """True if the quote, normalised (spaces, quote marks, dashes, emphasis), occurs in the text.
    An ellipsis ("...", "…", "[...]") may stand for omitted words: the parts must occur in order."""
    if not isinstance(quote, str):
        return False
    parts = [x.strip(" \"'.,;:") for x in re.split(r"\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…", _norm(quote))]
    parts = [x for x in parts if x]
    if not parts or sum(len(x) for x in parts) < 10:
        return False
    hay, pos = _norm(text), 0
    for x in parts:
        k = hay.find(x, pos)
        if k < 0:
            return False
        pos = k + len(x)
    return True


def validate_findings(findings, blocks: list[str], ledger_ids: set, expect: int, invalidated: list,
                      classes: tuple = None, graded: bool = False) -> list[dict]:
    """BLOCKING findings tied to paragraphs: the ratchet revises exactly these paragraphs."""
    if not isinstance(findings, list):
        if expect == 0:
            return []
        raise StateError("findings must list every BLOCKING finding with its paragraphs and quote")
    if expect is None:
        # The Reviewer's proposals: no count in its result, but at least one.
        if not findings:
            raise StateError("findings must list the Reviewer's proposals needed for approval (at least one)")
    elif len(findings) != expect:
        raise StateError(f"findings lists {len(findings)} items, but blocking is {expect}")
    valid = {para_id(i): b for i, b in enumerate(blocks, start=1)}
    out, seen = [], set()
    for f in findings:
        if not isinstance(f, dict) or not isinstance(f.get("id"), str) or not f["id"].strip():
            raise StateError("each finding needs an id (e.g. B-01)")
        fid = f["id"].strip()
        if fid in seen:
            raise StateError(f"finding {fid} listed twice")
        seen.add(fid)
        classes = classes or ADVERSARIAL_CLASSES
        if f.get("class") not in classes:
            raise StateError(f"finding {fid}: class {f.get('class')!r} not in {', '.join(classes)}")
        claims = f.get("claim_ids")
        if not isinstance(claims, list) or any(c not in ledger_ids for c in claims):
            raise StateError(f"finding {fid}: claim_ids must be ids from the evidence ledger")
        paras = f.get("paragraphs")
        if not isinstance(paras, list) or not paras or any(pid not in valid for pid in paras):
            raise StateError(f"finding {fid}: paragraphs must name paragraphs of the chapter (P01-"
                             f"{para_id(len(blocks))})")
        if not quote_in(f.get("quote"), "\n\n".join(valid[pid] for pid in paras)):
            raise StateError(f"finding {fid}: the quote is not in paragraphs {', '.join(paras)} of the chapter")
        if not isinstance(f.get("problem"), str) or not f["problem"].strip():
            raise StateError(f"finding {fid}: problem missing")
        if graded and (f.get("kind") not in FINDING_KINDS or f.get("severity") != BLOCKING_SEVERITY):
            raise StateError(f"finding {fid}: a blocking finding needs severity {BLOCKING_SEVERITY} and a kind among "
                             f"{', '.join(FINDING_KINDS)}; a lesser one is ADVISORY and stays in the review")
        fix = f.get("fix")
        if fix is not None and not isinstance(fix, str):
            raise StateError(f"finding {fid}: fix must be text")
        out.append({"id": fid, "class": f["class"], "claim_ids": list(claims),
                    "paragraphs": sorted(set(paras), key=lambda x: int(x[1:])), "quote": f["quote"],
                    "problem": f["problem"].strip(), "fix": (fix or "").strip(),
                    **{k: f[k] for k in ("kind", "severity") if isinstance(f.get(k), str)}})
    missing = sorted(set(invalidated) - {c for f in out for c in f["claim_ids"]})
    if missing:
        raise StateError("invalidated claims not tied to any blocking finding: " + ", ".join(missing))
    return out


def claim_hashes(path: Path) -> dict[str, str]:
    data = load_yaml(path) if path.is_file() else []
    return {c["claim_id"]: sha_json(c) for c in data or [] if isinstance(c, dict) and "claim_id" in c}


def load_yaml(path: Path):
    if yaml is None:
        raise StateError("PyYAML is required (pip install pyyaml)")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def validate_evidence(path: Path, opened=()) -> tuple[list[str], list[str]]:
    """opened: the claims that must say, for each source, whether it was opened ("all", or their ids). The ledgers written before
    25 December 2026 do not say it, and stay valid as they are."""
    if not path.is_file():
        return [f"missing {path.name}"], []
    try:
        data = load_yaml(path)
    except yaml.YAMLError as exc:  # type: ignore[union-attr]
        return [f"invalid YAML: {str(exc).splitlines()[0]}"], []
    if not isinstance(data, list) or not data:
        return ["the ledger must be a non-empty YAML list of claims"], []
    errors, ids = [], []
    for n, item in enumerate(data, start=1):
        where = f"item {n}"
        if not isinstance(item, dict):
            errors.append(f"{where}: not a mapping")
            continue
        cid = item.get("claim_id")
        where = f"{cid or where}"
        if not isinstance(cid, str) or not CLAIM_ID_RE.match(cid):
            errors.append(f"{where}: claim_id must look like C01")
        elif cid in ids:
            errors.append(f"{where}: duplicate claim_id")
        else:
            ids.append(cid)
        for f in EVIDENCE_TEXT_FIELDS:
            if not isinstance(item.get(f), str) or not item[f].strip():
                errors.append(f"{where}: {f} missing or empty")
        for f, allowed in EVIDENCE_ENUMS.items():
            if item.get(f) not in allowed:
                errors.append(f"{where}: {f}={item.get(f)!r} not in {sorted(allowed)}")
        for f in EVIDENCE_LIST_FIELDS:
            v = item.get(f)
            if not isinstance(v, list) or any(not isinstance(x, str) for x in v):
                errors.append(f"{where}: {f} must be a list of hypothesis ids")
        sources = item.get("sources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{where}: sources must be a non-empty list")
            continue
        for k, s in enumerate(sources, start=1):
            if not isinstance(s, dict):
                errors.append(f"{where} source {k}: not a mapping")
                continue
            for f in SOURCE_TEXT_FIELDS:
                if not isinstance(s.get(f), str) or not s[f].strip():
                    errors.append(f"{where} source {k}: {f} missing or empty")
            if s.get("type") not in SOURCE_TYPES:
                errors.append(f"{where} source {k}: type={s.get('type')!r} not in {sorted(SOURCE_TYPES)}")
            if s.get("access") not in SOURCE_ACCESS and ("access" in s or opened == "all" or cid in opened):
                errors.append(f"{where} source {k}: access={s.get('access')!r} not in {sorted(SOURCE_ACCESS)}")
        if (opened == "all" or cid in opened) and item.get("verification_status") == "verificato" \
                and not any(isinstance(s, dict) and s.get("access") == "aperta" for s in sources):
            errors.append(f"{where}: verificato, but none of its sources was opened")
    return errors, ids


def first_table_row(text: str) -> str | None:
    for line in text.splitlines():
        if line.strip().startswith("|") and not re.match(r"^\|\s*-", line.strip()):
            return line.strip()
    return None


def rebuild_summary_table(text: str, rows: dict[str, str]) -> str:
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith("## Riepilogo"))
    except StopIteration:
        return text
    i = start + 1
    while i < len(lines) and not lines[i].startswith("|"):
        i += 1
    if i + 1 >= len(lines):
        return text
    header_end = i + 2  # header + separator
    j = header_end
    while j < len(lines) and lines[j].startswith("|"):
        j += 1
    ordered = [rows[ch] for ch in RELEASE_ORDER if ch in rows]
    return "\n".join(lines[:header_end] + ordered + lines[j:]) + "\n"


# ── result contracts (appended to the prompts by ralph.sh) ─────────────────
def contract(book: Book, ch: str, phase: str, input_sha: str) -> str:
    rp = book.result_path(ch, phase)
    base = {"schema_version": SCHEMA_VERSION, "chapter": ch, "phase": phase, "input_sha256": input_sha}
    p = book.paths(ch)
    extra = ""
    if phase in ("architect", "researcher", "architect2", "writer1", "writer2"):
        example = dict(base, verdict="DONE")
        if phase == "architect2":
            extra = ("The runner rejects a plan without one line '**Controfattuale:** INTEGRARE | DOMANDA BREVE | OMETTERE "
                     "— reason' (one of the three words, then the reason), or without the lines '**Sopravvivenza:** ...', "
                     "'**Sostituibilità:** ...' and '**Specificità:** ...' in the section on the world without the person.\n")
        if phase in ("writer1", "writer2"):
            extra = ("The runner rejects a text that contains a claim id, a phrase about the research process ("
                     + METADISCOURSE_READABLE + "), or notes that break the format: markers numbered in order of "
                     "first use, one definition per marker, each a single paragraph, all after the running text.\n")
        if phase == "writer2":
            extra += (f"Write new central concepts for the glossary, if any, to {p['glossary_entry']} "
                     "(one line per term). Do not edit NARRATIVE_GLOSSARY.md yourself.\n")
    elif phase == "adversarial":
        example = dict(base, verdict="PASS or BLOCKING", blocking=0, advisory=0,
                       findings_by_class={c: 0 for c in ADVERSARIAL_CLASSES},
                       sources_checked=["C01: what you checked in the original source"],
                       inaccessible_sources=["C02: source not accessible, so not verified"],
                       invalidated_claims=[{"claim_id": "C03", "reason": "the original source says otherwise"}],
                       findings=[{"id": "B-01", "kind": "FACT", "severity": "P0",
                                  "class": "dossier_misreading", "claim_ids": ["C03"],
                                  "paragraphs": ["P07", "P12"], "quote": "the exact sentence, copied from the chapter",
                                  "problem": "what is wrong, against which source",
                                  "fix": "the minimum correction"}])
        extra = ("verdict is BLOCKING if blocking > 0 or invalidated_claims is not empty, otherwise PASS. "
                 "invalidated_claims lists only claims whose original source contradicts the ledger; "
                 "inaccessible sources are never counted as verified. An invalidated claim the chapter relies on "
                 "is a BLOCKING finding.\n"
                 f"findings lists every BLOCKING finding, as many items as blocking, in the order of your review, "
                 f"with the ids it has there. paragraphs uses the numbering of {p['paragraphs']}: the paragraph "
                 "you quote and every other paragraph that states or rests on the same problem (for an invalidated "
                 "claim, every paragraph that rests on it). Only those paragraphs will be revised; the others are "
                 "locked. quote is copied exactly from the chapter. Every invalidated claim must appear in the "
                 "claim_ids of a finding. Only P0 findings go here (kind: " + ", ".join(FINDING_KINDS) + "); P1, P2 and "
                 "P3 are ADVISORY and stay in the review file only. findings_by_class counts every finding.\n")
    elif phase == "editorial":
        example = dict(base, verdict="DONE")
        pend = json.loads(book.pending_path(ch, phase).read_text(encoding="utf-8"))
        if pend.get("mode") == "cut":
            example["outcomes"] = {"A-01": "accettato | respinto: reason | autore: reason"}
            example["cuts"] = CUTS_EXAMPLE
        locked_line = ("Only these paragraphs may change, by the numbering of " + str(p["paragraphs"]) + ": "
                       + ", ".join(pend["allowed"]) + ". Every other one must keep every word (a note marker may be "
                       "added): the runner compares them.\n") if pend.get("mode") == "author" else ""
        extra = (locked_line + f"Edit {p['chapter']} in place. The runner rejects the result if the text contains a claim id, "
                 "a phrase about the research process (" + METADISCOURSE_READABLE + "), or notes that break "
                 "the format: markers [^1], [^2]... numbered in order of first use, one definition per marker, "
                 "each definition a single paragraph starting with its marker ([^1]: ...), all definitions after "
                 "the running text, none unused.\n")
    elif phase == "editorial_check":
        pending = json.loads(book.pending_path(ch, phase).read_text(encoding="utf-8"))
        example = dict(base, verdict="PASS or BLOCKING", blocking=0, advisory=0,
                       findings_by_class={c: 0 for c in ADVERSARIAL_CLASSES},
                       sources_checked=["C01: what you checked"], inaccessible_sources=[], invalidated_claims=[],
                       locked_findings={f: "kept | cut | regressed" for f in pending["locked_ids"]},
                       findings=[{"id": "B-01", "kind": "FACT", "severity": "P0",
                                  "class": "manuscript_error", "claim_ids": ["C03"],
                                  "paragraphs": ["P07"], "quote": "the exact sentence, copied from the new text",
                                  "problem": "what regressed against the approved text or the ledger",
                                  "fix": "the minimum correction"}])
        extra = ("locked_findings judges every finding the targeted revision closed on the approved text: kept (the "
                 "correction is still there, in the text or in a note), cut (the statement is gone altogether, which "
                 "is not a regression) or regressed (the problem is back). Each regressed finding is also a BLOCKING "
                 "finding. verdict is BLOCKING if blocking > 0 or invalidated_claims is not empty, otherwise PASS. "
                 "findings lists only the BLOCKING findings, as many as blocking, [] when there are none: P1, P2 and P3 are "
                 "ADVISORY and stay in the review file only. "
                 f"paragraphs uses the numbering of {p['paragraphs']} (notes are paragraphs too); quote is copied "
                 "exactly from the new text. Only the paragraphs your findings name will be revised.\n")
    elif phase == "findings_extract":
        pending = json.loads(book.pending_path(ch, phase).read_text(encoding="utf-8"))
        example = dict(base, verdict="DONE")
        if pending.get("source") == "reader":
            shape = {"findings": [{"id": "R-01", "class": "reader", "claim_ids": [], "paragraphs": ["P05"],
                                   "quote": "the passage the reader points to, copied exactly from the chapter",
                                   "problem": "what the reader experiences, from the review",
                                   "fix": "the reader's proposed action, then what must be preserved"}]}
            extra = (f"Write the findings to {p['findings']}, shaped as:\n{json.dumps(shape, indent=2, ensure_ascii=False)}\n"
                     f"It must hold exactly {pending['expect_findings']} items: the reader's findings of gravity alta "
                     "and media, no more and no fewer, none of gravity bassa. Keep the reader's numbering as the id "
                     "(finding 5 is R-05). class is always reader; claim_ids lists ledger ids only when the finding "
                     "is about a fact, otherwise it is empty. Each quote must be found, after normalising spaces and "
                     "quote marks, in the paragraphs you name.\n")
        elif pending.get("source") == "reviewer_verify":
            shape = {"findings": [{"id": "A1", "class": "missing_context", "claim_ids": [], "paragraphs": ["P05"],
                                   "quote": "the sentence the Reviewer quotes, copied exactly from the chapter",
                                   "problem": "what the reader lacks or what is wrong, from the review",
                                   "fix": "the Reviewer's proposed wording, then its reason"}]}
            extra = (f"Write the findings to {p['findings']}, shaped as:\n{json.dumps(shape, indent=2, ensure_ascii=False)}\n"
                     "One item per proposal needed for approval, with the Reviewer's id (A1, F2, L1...). class is "
                     "missing_context when the proposal adds information the reader lacks, otherwise the class of the "
                     "error: " + ", ".join(ADVERSARIAL_CLASSES) + ". claim_ids lists the ledger ids the proposal "
                     "names or rests on (empty if the claim it needs is not in the ledger yet). Each quote must be "
                     "found, after normalising spaces and quote marks, in the paragraphs you name.\n")
        else:
            shape = {"findings": [{"id": "B-01", "class": "manuscript_error", "claim_ids": ["C02"],
                                   "paragraphs": ["P05"],
                                   "quote": "the sentence the review quotes, copied exactly from the chapter",
                                   "problem": "the review's problem, in one or two sentences",
                                   "fix": "the review's minimum correction"}]}
            extra = (f"Write the findings to {p['findings']}, shaped as:\n{json.dumps(shape, indent=2, ensure_ascii=False)}\n"
                     f"It must hold exactly {pending['expect_findings']} items, the review's BLOCKING findings, no more "
                     "and no fewer. Each quote must be found, after normalising spaces and quote marks, in the "
                     "paragraphs you name; every invalidated claim ("
                     + (", ".join(pending["invalidated"]) or "none") + ") must appear in a finding's claim_ids.\n")
    elif phase == "ratchet_research":
        example = dict(base, verdict="DONE")
        extra = ("The runner compares every ledger item before and after your run: a change to a locked claim "
                 "rejects the phase. New claims get new ids.\n")
    elif phase == "ratchet_revise":
        example = dict(base, verdict="DONE")
        extra = (f"Write the revision to {p['patch']}: one JSON object mapping a paragraph id to the full new text "
                 'of that paragraph, e.g. {"P07": "new text of the paragraph"}. Leave out a paragraph you do not '
                 "change; an empty string deletes it; a blank line inside the text splits it in two. Only "
                 f"paragraphs listed in {p['units']} may appear: any other paragraph is locked and rejects the "
                 "revision. Claim ids (C01...) never appear in the prose.\n")
    elif phase == "ratchet_review":
        pending = json.loads(book.pending_path(ch, phase).read_text(encoding="utf-8"))
        example = dict(base, verdict="DONE", units=[
            {"unit": u["unit"], "findings": {f: "closed or open" for f in u["findings"]},
             "new_blocking": [{"paragraphs": u["paragraphs"][:1], "quote": "exact sentence of the proposed text",
                               "class": "manuscript_error", "claim_ids": ["C01"],
                               "problem": "what is wrong, against which source"}]} for u in pending["units"]])
        extra = (f"Judge every unit of {p['units']}. findings: closed only if the proposed text resolves the finding, "
                 "otherwise open. new_blocking: every BLOCKING problem in the proposed text of that unit (empty list "
                 "if none), quoting the proposed text exactly. Write your notes, unit by unit, to "
                 f"{p['ratchet_notes']}.\n")
    elif phase == "editor":
        nufs = parse_nufs(p["validata"])
        example = dict(base, verdict="PASS or FAIL", factual_gates={g: 0 for g in EDITOR_GATES},
                       nufs=[{"id": n["id"], "category": n["category"],
                              "score": "0 | 0.5 | 1" if n["blocking"] else None, "note": "reason"} for n in nufs])
        listing = "\n".join(f"- {n['id']}: utility({n['category']}) "
                            f"{'[BLOCCANTE]' if n['blocking'] else '[QUALITATIVO] (score null)'}" for n in nufs)
        meta = metadiscourse(p["chapter"].read_text(encoding="utf-8"))
        meta_line = (f"The runner found {len(meta)} phrases about the research process in the chapter ("
                     + "; ".join(f"{pid} «{x}»" for pid, x in meta) + "): they make the verdict FAIL; list them "
                     "in the feedback.\n") if meta else ""
        extra = (f"The NUFs of the validated struttura, in order of appearance, have these ids:\n{listing}\n"
                 f"Judge every one. The runner applies: PASS if every factual gate is 0 and no blocking NUF is 0. "
                 f"A verdict that contradicts these numbers is rejected. On FAIL also write {p['feedback']}.\n"
                 + meta_line)
    elif phase in ("reviewer", "reviewer_verify"):
        mode = "VERIFY" if phase == "reviewer_verify" else "EDIT"
        example = dict(base, mode=mode, verdict="PASS | REWRITE",
                       criteria={k: " | ".join(CRITERION_VALUES) for k in REVIEW_CRITERIA})
        extra = (f"The runner computes: REWRITE if {' or '.join(BLOCKING_CRITERIA)} is non_soddisfatto (a P0 finding), "
                 "otherwise PASS. A contradictory verdict is rejected. On PASS write the chapter_index entry for this chapter to "
                 f"{p['index_entry']} (Termini canonici, Claim centrali with claim ids, Posizioni narrative prese); "
                 f"do not edit chapter_index.md yourself. On REWRITE do not touch the chapter; "
                 f"in EDIT mode also write {p['rewrite_plan']}.\n")
    elif phase == "book_light":
        example = dict(base, verdict="PASS or BLOCKING",
                       repetitions=[{"kind": "opening | structure | ending | metaphor | device | explanation",
                                     "other_chapter": "6", "justified": True,
                                     "justification": "deliberate echo because ..."}])
        extra = (f"Write the ledger entry for this chapter to {p['ledger_entry']}: first line the summary row "
                 "('| N | architettura | apertura | struttura temporale | scala | chiusura | APPROVATO |'), then the "
                 f"block from the template in NARRATIVE_LEDGER.md. Write your note to {p['book_note']}. "
                 "Do not edit NARRATIVE_LEDGER.md or book_review.md yourself: the runner merges your fragments, "
                 "the ledger only on PASS. List every significant repetition; verdict is BLOCKING if any is not "
                 "justified editorially, otherwise PASS.\n")
    elif phase == "book_review":
        pending = json.loads(book.pending_path("book", "book_review").read_text(encoding="utf-8"))
        example = {"schema_version": SCHEMA_VERSION, "chapter": "book", "phase": "book_review",
                   "input_sha256": input_sha, "chapters": {c: "PASS or BLOCKING" for c in pending["inputs"]}}
        extra = (f"Write your dated findings to {book.paths('book')['global_note']}; the runner appends them to "
                 "book_review.md. BLOCKING demotes an approved chapter.\n")
    else:
        raise StateError(f"no contract for {phase}")
    return (
        "\n## Result contract (read by the runner, not by people)\n"
        f"When you have finished, write exactly one JSON object to {rp}.\n"
        "The runner, not you, decides the state transition from it. Copy schema_version, chapter, phase and "
        "input_sha256 exactly as below. input_sha256 identifies this run: copy it verbatim, it is not the hash of "
        "any file and you must not compute it. Anything missing, invalid or contradictory is rejected.\n"
        "A decision is the author's only if REGISTRO_DECISIONI.md has it: name its id (REG-nn) on the same line, or say who "
        "really decided. An instruction in a prompt, a plan or a note is not a decision of the author, and never becomes one "
        "because you followed it. A file that breaks this is rejected.\n"
        f"{extra}Shape:\n{json.dumps(example, indent=2, ensure_ascii=False)}\n"
    )


# ── CLI ────────────────────────────────────────────────────────────────────
def status_report(book: Book, ch: str) -> str:
    m = book.load_manifest(ch)
    lines = [f"Stato struttura (fase 1): {struttura_state(book.paths(ch)['struttura'])}",
             f"Stato struttura validata: {struttura_state(book.paths(ch)['validata'])}"]
    for phase in TRACKED_ORDER:
        e = m["phases"].get(phase)
        if not e:
            lines.append(f"  {phase:<16} never run")
            continue
        fresh, why = book.phase_fresh(ch, phase, m)
        mark = "fresh" if fresh else f"STALE ({why})"
        lines.append(f"  {phase:<16} {e.get('status')}/{e.get('verdict')} — {mark} — {e.get('details', {}).get('summary', '')}")
    r = book.ratchet_load(ch)
    if r:
        current = r["chapter_sha"] == book.artifact_hash(ch, "chapter")
        trail = " -> ".join([str(r["iterations"][0]["open_before"])] + [str(i["open_after"]) for i in r["iterations"]]) \
            if r["iterations"] else str(len(r["findings"]))
        lines.append(f"Ratchet: {r['status']}{'' if current else ' (for an earlier text)'} — open blocking findings "
                     f"{trail} — report {book.paths(ch)['ratchet_report'].name}")
    lines.append(f"Chapter state: {book.chapter_state(ch)}")
    cf = book.counterfactual_report(ch)
    if cf:
        lines.append(cf)
    ok, why = book.pilot_check(ch)
    lines.append(f"Pilot gate: {'open' if ok else 'CLOSED'} — {why}")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.environ.get("BOOK_DIR") or os.path.dirname(os.path.abspath(__file__)))
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("adopt")
    s.add_argument("chapter")
    s.add_argument("--author", action="store_true")
    for name in ("state", "status", "mode", "pilot-check", "nufs", "author-text", "author-ok", "insert", "restore", "add-sources"):
        sub.add_parser(name).add_argument("chapter")
    for name in ("fresh", "passed", "ready", "result-path"):
        s = sub.add_parser(name)
        s.add_argument("chapter")
        s.add_argument("phase")
    s = sub.add_parser("begin")
    s.add_argument("chapter")
    s.add_argument("phase")
    s.add_argument("--force", action="store_true")
    s.add_argument("--mode", choices=["cut"])
    s = sub.add_parser("contract")
    s.add_argument("chapter")
    s.add_argument("phase")
    s.add_argument("input_sha")
    s = sub.add_parser("commit")
    s.add_argument("chapter")
    s.add_argument("phase")
    s.add_argument("exit_code", type=int)
    s = sub.add_parser("validate-evidence")
    s.add_argument("path")
    s = sub.add_parser("claim-clashes")
    s.add_argument("path")
    s.add_argument("other")
    s = sub.add_parser("append-shared")
    s.add_argument("path")
    for name in ("route", "ratchet-start", "ratchet-resume", "ratchet-needs-research", "ratchet-brief",
                 "ratchet-cleared", "text-origin", "lint", "editorial-done", "light-blocked", "light-fix-chain", "verify-fix-due", "verify-fix-chain", "verify-failed", "ratchet-source", "reader-stage",
                 "ledger-cleared", "reader-summary"):
        sub.add_parser(name).add_argument("chapter")
    s = sub.add_parser("reader-finish")
    s.add_argument("chapter")
    s.add_argument("--by", default="")
    sub.add_parser("release-check")
    s = sub.add_parser("review-judges")
    s.add_argument("chapter")
    sub.add_parser("open-corrections")
    sub.add_parser("register-check").add_argument("deliveries", nargs="*")
    sub.add_parser("pilot-status")
    sub.add_parser("approved")
    sub.add_parser("sha").add_argument("path")
    a = ap.parse_args(argv)
    book = Book(a.root)
    ch = getattr(a, "chapter", None)
    if ch is not None and ch != "book" and not CHAPTER_ID_RE.match(ch):
        print(f"invalid chapter id {ch!r}", file=sys.stderr)
        return 1
    try:
        if a.cmd == "state":
            print(book.chapter_state(ch))
        elif a.cmd == "status":
            print(status_report(book, ch))
        elif a.cmd == "mode":
            print(book.review_mode(ch))
        elif a.cmd in ("fresh", "passed", "ready"):
            fn = {"fresh": book.phase_fresh, "passed": book.phase_passed, "ready": book.ready}[a.cmd]
            ok, why = fn(ch, a.phase)
            if not ok:
                print(f"{a.phase}: {why}", file=sys.stderr)
            return 0 if ok else 1
        elif a.cmd == "result-path":
            print(book.result_path(ch, a.phase))
        elif a.cmd == "begin":
            print(book.begin(ch, a.phase, a.force, a.mode))
        elif a.cmd == "contract":
            print(contract(book, ch, a.phase, a.input_sha))
        elif a.cmd == "commit":
            code, summary = book.commit(ch, a.phase, a.exit_code)
            print(summary)
            return code
        elif a.cmd == "pilot-check":
            ok, why = book.pilot_check(ch)
            if not ok:
                print(f"pilot gate closed for chapter {ch}: {why}", file=sys.stderr)
            return 0 if ok else 1
        elif a.cmd == "pilot-status":
            for pc in PILOT_CHAPTERS:
                print(f"- chapter_{pc}.md: {book.artifact_hash(pc, 'chapter')}  ({book.chapter_state(pc)})")
            ok, why = book.pilot_check("3")
            print(f"Other chapters: {'authorised' if ok else 'blocked'} — {why}")
        elif a.cmd == "adopt":
            changed = book.adopt(ch, a.author)
            print("adopted: " + (", ".join(changed) if changed else "nothing changed"))
        elif a.cmd == "nufs":
            for n in parse_nufs(book.paths(ch)["validata"]):
                print(n["id"], n["category"], "BLOCCANTE" if n["blocking"] else "QUALITATIVO")
        elif a.cmd == "validate-evidence":
            errors, ids = validate_evidence(Path(a.path))
            for e in errors:
                print(e, file=sys.stderr)
            if not errors:
                print(f"{len(ids)} claims valid")
            return 1 if errors else 0
        elif a.cmd == "claim-clashes":
            # Ids both files use for different entries; the same entry in both is not one.
            held = {c.get("claim_id"): c for c in load_yaml(Path(a.path)) or []} if Path(a.path).is_file() else {}
            print(" ".join(c["claim_id"] for c in load_yaml(Path(a.other)) or []
                           if c["claim_id"] in held and held[c["claim_id"]] != c))
        elif a.cmd == "append-shared":
            book.append_shared(Path(a.path), sys.stdin.read())
        elif a.cmd == "route":
            try:
                print("ratchet" if book.ratchet_route_ok(ch) else "full")
            except StateError:
                print("full")
        elif a.cmd == "ratchet-start":
            print(book.ratchet_start(ch))
        elif a.cmd == "add-sources":
            print(book.add_sources(ch))
        elif a.cmd == "restore":
            print(book.restore(a.chapter))
        elif a.cmd == "insert":
            print(book.insert(ch))
        elif a.cmd == "text-origin":
            print(book.text_origin(ch))
        elif a.cmd == "editorial-done":
            return 0 if any(x["by"] == "editorial" for x in book.load_manifest(ch).get("lineage") or []) else 1
        elif a.cmd == "light-blocked":
            return 0 if book.light_blocked(ch) else 1
        elif a.cmd == "light-fix-chain":
            return 0 if book.light_fix_chain(ch) else 1
        elif a.cmd == "verify-fix-due":
            return 0 if book.verify_fix_due(ch) else 1
        elif a.cmd == "verify-fix-chain":
            return 0 if book.verify_fix_chain(ch) else 1
        elif a.cmd == "verify-failed":
            m = book.load_manifest(ch)
            return 0 if book._review_of_current_text(ch, m, "reviewer_verify") is not None \
                and book.verify_fix_chain(ch, m) else 1
        elif a.cmd == "ratchet-source":
            print(book.ratchet_source(ch))
        elif a.cmd == "reader-stage":
            print(book.reader_stage(ch))
        elif a.cmd == "reader-summary":
            print(book.reader_summary(ch))
        elif a.cmd == "reader-finish":
            # The reader runs outside the book with only the chapter and the reader profile: the
            # runner writes its result file; the verdict comes from parsing the review.
            for phase in ("reader", "reader_rescore"):
                pp = book.pending_path(ch, phase)
                if pp.is_file():
                    pending = json.loads(pp.read_text(encoding="utf-8"))
                    book.result_path(ch, phase).write_text(json.dumps(
                        {"schema_version": SCHEMA_VERSION, "chapter": ch, "phase": phase,
                         "input_sha256": pending["input_sha256"], "verdict": "DONE", "reader": a.by}),
                        encoding="utf-8")
                    print(phase)
                    break
            else:
                raise StateError("no reader run in progress")
        elif a.cmd == "lint":
            text = book.paths(ch)["chapter"].read_text(encoding="utf-8")
            meta, notes = metadiscourse(text), check_notes(text)
            for pid, x in meta:
                print(f"{pid}: research-process phrase «{x}»")
            for x in notes:
                print(f"notes: {x}")
            print(f"{body_words(text)} words in the text, {len(note_blocks(split_blocks(text)))} notes")
            return 1 if meta or notes else 0
        elif a.cmd == "author-text":
            return 0 if book.author_text(ch) else 1
        elif a.cmd == "author-ok":
            print(book.author_ok(ch))
        elif a.cmd == "ledger-cleared":
            return 0 if book.ledger_cleared(ch)[0] else 1
        elif a.cmd == "ratchet-cleared":
            return 0 if book.ratchet_cleared(ch) else 1
        elif a.cmd == "ratchet-resume":
            print(book.ratchet_resume(ch))
        elif a.cmd == "ratchet-needs-research":
            return 0 if book.ratchet_needs_research(ch) else 1
        elif a.cmd == "ratchet-brief":
            print(book.ratchet_brief(ch))
        elif a.cmd == "register-check":
            problems = book.register_check(a.deliveries)
            for x in problems:
                print(x, file=sys.stderr)
            if not problems:
                print(f"{REGISTER}: {len(book.register_rows())} decisions, no approval without the author's words")
            return 1 if problems else 0
        elif a.cmd == "review-judges":
            return 0 if book.reviewer_judges(a.chapter) else 1
        elif a.cmd == "open-corrections":
            print("\n".join(book.open_corrections()))
        elif a.cmd == "release-check":
            problems = book.release_problems()
            for p in problems:
                print(p, file=sys.stderr)
            return 1 if problems else 0
        elif a.cmd == "approved":
            print(" ".join(book.approved_chapters()))
        elif a.cmd == "sha":
            print(sha_file(Path(a.path)) or "absent")
    except StateError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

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
RELEASE_ORDER = ["prefazione"] + [str(n) for n in range(17)]
CHAPTER_ID_RE = re.compile(r"^(prefazione|[0-9]{1,2})$")
CLAIM_ID_RE = re.compile(r"^C[0-9]{2,}$")
CLAIM_REF_RE = re.compile(r"\bC[0-9]{2,}\b")
NUF_RE = re.compile(r"^\s*utility\((factual|understanding|narrative)\)\s*\[(BLOCCANTE|QUALITATIVO)", re.M)
INCOMPLETE_MARKERS = ("[CONTINUE", "[BLOCKED")

EDITOR_THRESHOLD = 8.5
EDITOR_GATES = (
    "unsupported_claims",
    "fabricated_quotes",
    "invented_scenes",
    "factual_errors",
    "misleading_attributions",
    "unsupported_causal_conclusions",
    "unresolved_adversarial_blocking",
)
REVIEW_DIMENSIONS = {  # name -> minimum
    "narrative_structure": 7,
    "language_voice": 7,
    "factual_accuracy": 9,
    "reader_alignment": 7,
    "concreteness_integrity": 7,
    "originality_contribution": 7,
}
REVIEW_PASS_TOTAL = 48
REVIEW_REWRITE_TOTAL = 36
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

# Exit codes of `commit` (read by ralph.sh).
EXIT_OK = 0          # phase done / verdict PASS
EXIT_INVALID = 1     # failed run, invalid or contradictory result: nothing promoted
EXIT_FAIL = 2        # valid negative verdict (Editor FAIL, Book-level BLOCKING)
EXIT_REVALIDATE = 3  # Reviewer changed the substance: factual validation again
EXIT_REWRITE = 4     # Reviewer asks for a full rewrite plan
EXIT_CLAIMS = 5      # Adversarial Reviewer invalidated evidence: research again

# Phase graph. Inputs/outputs are artifact keys; "?" marks optional ones.
# upstream: (phase, condition) with condition "passed" or "fresh"; a tuple of
# phases means any one of them.
PHASES = {
    "architect": {"inputs": [], "outputs": ["struttura"], "upstream": []},
    "researcher": {"inputs": ["struttura", "invalidated?"], "outputs": ["dossier", "evidence"], "upstream": []},
    "architect2": {"inputs": ["struttura", "dossier", "evidence"], "outputs": ["validata"],
                   "upstream": [("researcher", "passed")]},
    "writer1": {"inputs": ["validata", "dossier", "evidence"], "outputs": ["draft"],
                "upstream": [("architect2", "passed")]},
    "writer2": {"inputs": ["draft"], "outputs": ["chapter", "glossary_entry?"],
                "upstream": [("writer1", "passed")]},
    "adversarial": {"inputs": ["chapter", "validata", "dossier", "evidence"], "outputs": ["adversarial"],
                    "upstream": [("writer2", "passed")]},
    "editor": {"inputs": ["chapter", "validata", "dossier", "evidence", "adversarial"], "outputs": [],
               "upstream": [("adversarial", "fresh")]},
    "reviewer": {"inputs": ["chapter", "validata", "evidence"], "outputs": ["review"],
                 "upstream": [("editor", "passed")]},
    "reviewer_verify": {"inputs": ["chapter", "validata", "evidence"], "outputs": ["review_verify"],
                        "upstream": [("editor", "passed")]},
    "book_light": {"inputs": ["chapter"], "outputs": ["ledger_entry", "book_note"],
                   "upstream": [(("reviewer", "reviewer_verify"), "passed")]},
}
PASS_VERDICTS = {"DONE", "PASS"}
# Phases skipped by the full pipeline (architect phase 1 is the hand-curated
# seed: it runs only when the struttura is missing or with --force).
TRACKED_ORDER = ["researcher", "architect2", "writer1", "writer2", "adversarial", "editor",
                 "reviewer", "reviewer_verify", "book_light"]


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
            "rewrite_plan": r / f"rewrite_plan_chapter_{ch}.md",
            "invalidated": d / "invalidated_claims.json",
            "glossary_entry": d / "glossary_entry.md",
            "index_entry": d / "index_entry.md",
            "ledger_entry": d / "ledger_entry.md",
            "book_note": d / "book_note.md",
            "global_note": self.chapter_dir("book") / "global_note.md",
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
        for name in names:
            ok, why = (self.phase_passed if cond == "passed" else self.phase_fresh)(ch, name, m)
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

    def ready(self, ch: str, phase: str) -> tuple[bool, str]:
        m = self.load_manifest(ch)
        for up, cond in PHASES[phase]["upstream"]:
            ok, why = self.upstream_ok(ch, up, cond, m)
            if not ok:
                return False, why
        for spec in PHASES[phase]["inputs"]:
            if not spec.endswith("?") and self.artifact_hash(ch, spec) == "absent":
                return False, f"missing input {self.paths(ch)[spec].name}"
        if phase == "writer1":
            st = struttura_state(self.paths(ch)["validata"])
            if st != "RESEARCH_VALIDATED":
                return False, f"validated struttura is {st}"
        if phase in ("reviewer", "reviewer_verify"):
            want = self.review_mode(ch)
            if (phase == "reviewer_verify") != (want == "VERIFY"):
                return False, f"review mode is {want}"
        return True, "ready"

    def review_mode(self, ch: str) -> str:
        """VERIFY when the current text is the Reviewer's own rewrite."""
        lin = self.load_manifest(ch).get("lineage") or []
        cur = self.artifact_hash(ch, "chapter")
        if lin and lin[-1]["by"] == "reviewer" and lin[-1]["sha"] == cur:
            return "VERIFY"
        return "EDIT"

    # ── derived state ──────────────────────────────────────────────────────
    def chapter_state(self, ch: str) -> str:
        m = self.load_manifest(ch)
        passed = lambda p: self.phase_passed(ch, p, m)[0]  # noqa: E731
        if passed("book_light"):
            state = "APPROVED"
        elif self.phase_fresh(ch, "book_light", m)[0]:
            state = "BOOK_REVIEW_BLOCKED"
        elif passed("reviewer") or passed("reviewer_verify"):
            state = "REVIEWED"
        elif passed("editor"):
            state = "FACT_CHECKED"
        elif passed("writer2"):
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
    def begin(self, ch: str, phase: str, force: bool = False) -> str:
        if phase == "book_review":
            return self.begin_book_review()
        if phase not in PHASES:
            raise StateError(f"unknown phase {phase}")
        if not force:
            self.check_overwrite(ch, phase)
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
            res = self.load_result(ch, phase, pending)
            now_inputs = self.current_inputs(ch, phase, strict=False)
            for k, h in pending["inputs"].items():
                if k == "chapter" and phase in ("reviewer", "reviewer_verify"):
                    continue
                if now_inputs.get(k) != h:
                    raise StateError(f"input {self.paths(ch)[k].name} changed during the run")
            outputs = self.check_outputs(ch, phase, pending)
            handler = getattr(self, f"_commit_{phase}", self._commit_producer)
            code, verdict, details = handler(ch, phase, res, pending, outputs, m)
        except StateError as exc:
            self.record(ch, phase, "invalid", None, pending["inputs"], {}, {"summary": str(exc)}, m)
            return EXIT_INVALID, f"{phase.upper()} REJECTED: {exc}"
        status = {EXIT_REVALIDATE: "revalidate", EXIT_REWRITE: "rewrite"}.get(code, "ok")
        inputs = dict(pending["inputs"])
        m = self.record(ch, phase, status, verdict, inputs, outputs, details, m)
        self._after_commit(ch, phase, code, verdict, outputs, pending, m)
        return code, details.get("summary", f"{phase.upper()} {verdict}")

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
        errors, ids = validate_evidence(self.paths(ch)["evidence"])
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
        return EXIT_OK, "DONE", {"summary": f"ARCHITECT2 DONE ({len(refs)} claims cited)"}

    def _commit_writer1(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        self._no_incomplete(self.paths(ch)["draft"])
        return EXIT_OK, "DONE", {"summary": "WRITER1 DONE"}

    def _commit_writer2(self, ch, phase, res, pending, outputs, m):
        self._expect_verdict(res, {"DONE"})
        self._no_incomplete(self.paths(ch)["chapter"])
        return EXIT_OK, "DONE", {"summary": "WRITER2 DONE"}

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
        details = {"summary": f"ADVERSARIAL {verdict} ({blocking} blocking, {advisory} advisory, "
                              f"{len(inval)} claims invalidated, {len(inacc)} sources inaccessible)",
                   "blocking": blocking, "advisory": advisory, "invalidated": [i["claim_id"] for i in inval],
                   "inaccessible_sources": inacc}
        if inval:
            ledger = {c.get("claim_id"): c for c in load_yaml(self.paths(ch)["evidence"]) or []}
            cur = self._invalidated(ch)
            for item in inval:
                cur[item["claim_id"]] = {"reason": item["reason"], "claim": ledger[item["claim_id"]].get("claim"),
                                         "at": now_iso()}
            p = self.paths(ch)["invalidated"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(cur, indent=2, ensure_ascii=False), encoding="utf-8")
            return EXIT_CLAIMS, verdict, details
        return EXIT_OK, verdict, details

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
        adv = m["phases"].get("adversarial", {}).get("details", {}).get("blocking", 0)
        reasons = []
        if sum(gates.values()):
            reasons.append("factual gates violated: " + ", ".join(f"{k}={v}" for k, v in gates.items() if v))
        if adv and not gates["unresolved_adversarial_blocking"]:
            reasons.append(f"{adv} BLOCKING adversarial findings on this text not counted as unresolved")
        if 0.0 in scores:
            reasons.append("a blocking NUF scored 0")
        if score < EDITOR_THRESHOLD:
            reasons.append(f"score {score} < {EDITOR_THRESHOLD}")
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
        verdict = self._expect_verdict(res, {"PASS", "CORRECTIONS", "REWRITE"})
        if res.get("mode") != mode:
            raise StateError(f"result mode {res.get('mode')!r}, expected {mode}")
        scores = res.get("scores")
        if not isinstance(scores, dict) or set(scores) != set(REVIEW_DIMENSIONS) or any(
                not isinstance(v, int) or isinstance(v, bool) or not 0 <= v <= 10 for v in scores.values()):
            raise StateError("scores must give an integer 0-10 for each of " + ", ".join(REVIEW_DIMENSIONS))
        total = sum(scores.values())
        below = [k for k, mn in REVIEW_DIMENSIONS.items() if scores[k] < mn]
        if total < REVIEW_REWRITE_TOTAL or scores["factual_accuracy"] < REVIEW_DIMENSIONS["factual_accuracy"]:
            computed = "REWRITE"
        elif total >= REVIEW_PASS_TOTAL and not below:
            computed = "PASS"
        else:
            computed = "CORRECTIONS"
        if verdict != computed:
            raise StateError(f"contradictory verdict {verdict}: scores {total}/60 (below minimum: "
                             f"{', '.join(below) or 'none'}) imply {computed}")
        changed = self.artifact_hash(ch, "chapter") != pending["chapter_before"]
        details = {"summary": f"REVIEWER {mode} {verdict} {total}/60" + (" (text changed)" if changed else ""),
                   "scores": scores, "total": total, "changed": changed}
        if verdict == "REWRITE":
            if changed:
                raise StateError("REWRITE verdict must not modify the chapter")
            rp = self.paths(ch)["rewrite_plan"]
            if not rp.is_file() or rp.stat().st_mtime_ns < pending["start_ns"]:
                raise StateError(f"REWRITE without a fresh {rp.name}")
            return EXIT_REWRITE, verdict, details
        if mode == "VERIFY":
            if changed:
                raise StateError("the chapter was modified in VERIFY mode")
            if verdict != "PASS":
                raise StateError(f"VERIFY mode accepts only PASS, got {verdict}")
        if changed:
            self._no_incomplete(self.paths(ch)["chapter"])
            return EXIT_REVALIDATE, verdict, details
        if verdict != "PASS":
            raise StateError(f"{verdict} without any change to the chapter: nothing to promote")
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
    def adopt(self, ch: str) -> list[str]:
        """Accept artifacts edited by hand: downstream phases become stale."""
        m = self.load_manifest(ch)
        changed = []
        for phase, e in m["phases"].items():
            if e.get("status") != "ok":
                continue
            for key, h in list(e["outputs"].items()):
                cur = self.artifact_hash(ch, key)
                if key == "chapter" and phase == "writer2":
                    lin = m.get("lineage") or []
                    if lin and cur != lin[-1]["sha"] and cur != "absent":
                        self._no_incomplete(self.paths(ch)["chapter"])
                        lin.append({"sha": cur, "by": "adopt", "at": now_iso()})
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

    # ── pilot gate ─────────────────────────────────────────────────────────
    def pilot_check(self, ch: str) -> tuple[bool, str]:
        if ch in PILOT_CHAPTERS:
            return True, "pilot chapter"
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
    def release_problems(self) -> list[str]:
        problems = []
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


def load_yaml(path: Path):
    if yaml is None:
        raise StateError("PyYAML is required (pip install pyyaml)")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def validate_evidence(path: Path) -> tuple[list[str], list[str]]:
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
        if phase == "writer2":
            extra = (f"Write new central concepts for the glossary, if any, to {p['glossary_entry']} "
                     "(one line per term). Do not edit NARRATIVE_GLOSSARY.md yourself.\n")
    elif phase == "adversarial":
        example = dict(base, verdict="PASS or BLOCKING", blocking=0, advisory=0,
                       findings_by_class={c: 0 for c in ADVERSARIAL_CLASSES},
                       sources_checked=["C01: what you checked in the original source"],
                       inaccessible_sources=["C02: source not accessible, so not verified"],
                       invalidated_claims=[{"claim_id": "C03", "reason": "the original source says otherwise"}])
        extra = ("verdict is BLOCKING if blocking > 0 or invalidated_claims is not empty, otherwise PASS. "
                 "invalidated_claims lists only claims whose original source contradicts the ledger; "
                 "inaccessible sources are never counted as verified.\n")
    elif phase == "editor":
        nufs = parse_nufs(p["validata"])
        example = dict(base, verdict="PASS or FAIL", factual_gates={g: 0 for g in EDITOR_GATES},
                       nufs=[{"id": n["id"], "category": n["category"],
                              "score": "0 | 0.5 | 1" if n["blocking"] else None, "note": "reason"} for n in nufs])
        listing = "\n".join(f"- {n['id']}: utility({n['category']}) "
                            f"{'[BLOCCANTE]' if n['blocking'] else '[QUALITATIVO] (score null)'}" for n in nufs)
        extra = (f"The NUFs of the validated struttura, in order of appearance, have these ids:\n{listing}\n"
                 f"Score every one. The runner recomputes score = 10 x sum / count of blocking NUFs and applies: "
                 f"PASS only if every factual gate is 0, no blocking NUF is 0 and score >= {EDITOR_THRESHOLD}. "
                 f"A verdict that contradicts these numbers is rejected. On FAIL also write {p['feedback']}.\n")
    elif phase in ("reviewer", "reviewer_verify"):
        mode = "VERIFY" if phase == "reviewer_verify" else "EDIT"
        example = dict(base, mode=mode, verdict="PASS | CORRECTIONS | REWRITE",
                       scores={k: 0 for k in REVIEW_DIMENSIONS})
        extra = ("Minimums: " + ", ".join(f"{k} >= {v}" for k, v in REVIEW_DIMENSIONS.items())
                 + f". The runner computes: REWRITE if total < {REVIEW_REWRITE_TOTAL} or factual_accuracy < 9; "
                 f"PASS if total >= {REVIEW_PASS_TOTAL} and every minimum is met; otherwise CORRECTIONS. "
                 f"A contradictory verdict is rejected. On PASS write the chapter_index entry for this chapter to "
                 f"{p['index_entry']} (Termini canonici, Claim centrali with claim ids, Posizioni narrative prese); "
                 f"do not edit chapter_index.md yourself. On REWRITE write {p['rewrite_plan']} and do not touch the chapter.\n")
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
    lines.append(f"Chapter state: {book.chapter_state(ch)}")
    ok, why = book.pilot_check(ch)
    lines.append(f"Pilot gate: {'open' if ok else 'CLOSED'} — {why}")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.environ.get("BOOK_DIR") or os.path.dirname(os.path.abspath(__file__)))
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("state", "status", "mode", "pilot-check", "adopt", "nufs"):
        sub.add_parser(name).add_argument("chapter")
    for name in ("fresh", "passed", "ready", "result-path"):
        s = sub.add_parser(name)
        s.add_argument("chapter")
        s.add_argument("phase")
    s = sub.add_parser("begin")
    s.add_argument("chapter")
    s.add_argument("phase")
    s.add_argument("--force", action="store_true")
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
    s = sub.add_parser("append-shared")
    s.add_argument("path")
    sub.add_parser("release-check")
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
            print(book.begin(ch, a.phase, a.force))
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
            ok, why = book.pilot_check("2")
            print(f"Other chapters: {'authorised' if ok else 'blocked'} — {why}")
        elif a.cmd == "adopt":
            changed = book.adopt(ch)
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
        elif a.cmd == "append-shared":
            book.append_shared(Path(a.path), sys.stdin.read())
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

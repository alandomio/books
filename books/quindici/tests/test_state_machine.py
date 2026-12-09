"""Deterministic tests of the Quindici pipeline state machine.

ralph.sh runs for real against a scratch copy of the book; only the model CLI
is replaced by tests/mock_agent.py. No model, no network.

Run from the book folder:
    python3 -m unittest discover -s tests -v
Requires Python 3.9+ and PyYAML; bash 4+.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BOOK_SRC = Path(__file__).resolve().parent.parent
MOCK = Path(__file__).resolve().parent / "mock_agent.py"
COPY = ["ralph.sh", "ralph_state.py", "publish.sh", "PRD.md", "INSTRUCTION.md", "STYLE_BIBLE.md",
        "BOOK_ARCHITECTURE.md", "NARRATIVE_LEDGER.md", "PUBLISH_CONFIG.md", "PILOT_REVIEW.md"]
STRUTTURE = ["prefazione", "1", "2", "6", "13"]
ANSI = re.compile(r"\x1b\[[0-9;]*m")

sys.path.insert(0, str(BOOK_SRC))
import ralph_state as rs  # noqa: E402

GOOD_SCORES_44 = {"narrative_structure": 7, "language_voice": 7, "factual_accuracy": 9,
                  "reader_alignment": 7, "concreteness_integrity": 7, "originality_contribution": 7}


class Pipeline(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="quindici-test-"))
        for name in COPY:
            shutil.copy(BOOK_SRC / name, self.dir / name)
        for ch in STRUTTURE:
            shutil.copy(BOOK_SRC / f"chapter_{ch}_struttura.md", self.dir / f"chapter_{ch}_struttura.md")
        self.scenario = self.dir / "scenario.json"
        self.set_scenario({})
        os.chmod(MOCK, 0o755)

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    # ── helpers ────────────────────────────────────────────────────────────
    def set_scenario(self, scen):
        # The call log stays cumulative within a test: list steps are indexed by call count.
        self.scenario.write_text(json.dumps(scen), encoding="utf-8")

    def env(self, **extra):
        env = dict(os.environ, BOOK_DIR=str(self.dir), RALPH_AGENT_MOCK=str(MOCK),
                   RALPH_MOCK_SCENARIO=str(self.scenario), RALPH_MAX_RETRIES="3")
        env.update({k: str(v) for k, v in extra.items()})
        return env

    def ralph(self, *args, **extra):
        p = subprocess.run(["bash", str(self.dir / "ralph.sh"), *args], cwd=self.dir, env=self.env(**extra),
                           capture_output=True, text=True, timeout=300)
        p.out = ANSI.sub("", p.stdout + p.stderr)
        return p

    def popen(self, *args, **extra):
        return subprocess.Popen(["bash", str(self.dir / "ralph.sh"), *args], cwd=self.dir, env=self.env(**extra),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    def state(self, ch):
        return rs.Book(self.dir).chapter_state(ch)

    def calls(self, phase, ch="1"):
        log = Path(str(self.scenario) + ".calls.jsonl")
        if not log.is_file():
            return []
        return [c for c in map(json.loads, log.read_text().splitlines()) if c["phase"] == phase and c["chapter"] == ch]

    def approve(self, ch="1"):
        p = self.ralph(ch)
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state(ch), "APPROVED")
        return p

    def file(self, name):
        return self.dir / name

    # ── happy path and idempotence ─────────────────────────────────────────
    def test_full_pipeline_approves_and_reruns_nothing(self):
        self.approve()
        self.assertIn("<!-- ralph:ledger:chapter_1 -->", self.file("NARRATIVE_LEDGER.md").read_text())
        self.assertIn("<!-- ralph:index:chapter_1 -->", self.file("chapter_index.md").read_text())
        p = self.ralph("1")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(len(self.calls("writer1")), 1, "a current phase must be skipped")
        self.assertEqual(len(self.calls("editor")), 1)

    # ── model routing ───────────────────────────────────────────────────────
    def test_researcher_routes_to_agy_gemini_4_hydrogen(self):
        p = self.ralph("1", "researcher", "--dry-run")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("Would invoke agy with Gemini 4 Hydrogen (medium) as gemini-4-hydrogen-medium", p.out)
        p = self.ralph("1", "researcher", "--dry-run", "--phase-model", "researcher=gemini-4-hydrogen:xhigh")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("as gemini-4-hydrogen-xhigh", p.out, "Gemini 4 has an xhigh tier: no fallback to high")

    # ── P0.3 / structure states ────────────────────────────────────────────
    def test_scaffolded_structure_blocks_writer(self):
        p = self.ralph("1", "writer1")
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.ralph("1", "researcher").returncode, 0)
        p = self.ralph("1", "writer1")
        self.assertNotEqual(p.returncode, 0, p.out)
        self.assertIn("architect2", p.out)
        self.assertFalse(self.file("draft_prose_1.md").exists())

    def test_new_dossier_invalidates_structure_and_derived_artifacts(self):
        self.set_scenario({"researcher": [{}, {"files": {"dossier": "# Dossier 1\n\nNuovo documento: C01.\n"}}]})
        self.approve()
        p = self.ralph("1", "researcher", "--force")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("1"), "NONE")
        status = self.ralph("1", "status").out
        self.assertRegex(status, r"architect2\s+ok/DONE — STALE")
        p = self.ralph("1", "writer1")
        self.assertNotEqual(p.returncode, 0, "writer must not run on a structure validated against an old dossier")
        self.approve()
        self.assertEqual(len(self.calls("architect2")), 2)
        self.assertEqual(len(self.calls("writer1")), 2)
        self.assertEqual(len(self.calls("reviewer")), 2)

    # ── P0.1 exact fingerprint ─────────────────────────────────────────────
    def test_sign_change_forces_revalidation(self):
        self.approve()
        ch = self.file("chapter_1.md")
        ch.write_text(ch.read_text().replace("-10", "+10"))
        self.assertNotIn(self.state("1"), ("APPROVED", "REVIEWED", "FACT_CHECKED"))
        p = self.ralph("1", "reviewer")
        self.assertNotEqual(p.returncode, 0)
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0, "a hand-edited chapter must not be overwritten silently")
        self.assertIn("adopt", p.out)
        self.assertIn("+10", ch.read_text())
        self.assertEqual(self.ralph("1", "adopt").returncode, 0)
        self.assertEqual(self.state("1"), "EDITED")
        self.approve()
        self.assertEqual(len(self.calls("adversarial")), 2)
        self.assertEqual(len(self.calls("editor")), 2)
        self.assertIn("+10", ch.read_text())

    def test_fingerprint_is_exact(self):
        a, b = self.file("a.md"), self.file("b.md")
        for x, y in (("-10", "+10"), ("1,5%", "15%"), ("100 €", "100 $"), ("1914–18", "191418")):
            a.write_text(x)
            b.write_text(y)
            self.assertNotEqual(rs.sha_file(a), rs.sha_file(b), (x, y))

    # ── P0.2 Editor verdict ────────────────────────────────────────────────
    def test_editor_pass_with_low_score_rejected(self):
        self.set_scenario({"editor": {"nuf_scores": [0.5, 0.5, 0.5, 0.5, 0.5], "result": {"verdict": "PASS"}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("contradictory verdict PASS", p.out)
        self.assertEqual(self.state("1"), "EDITED")

    def test_editor_pass_with_failed_gate_rejected(self):
        self.set_scenario({"editor": {"result": {"verdict": "PASS", "factual_gates": {"invented_scenes": 1}}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("invented_scenes=1", p.out)
        self.assertEqual(self.state("1"), "EDITED")

    def test_editor_unscored_nuf_rejected(self):
        self.set_scenario({"editor": {"result": {"nufs": [{"id": "N1", "category": "factual", "score": 1}]}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("differ from the struttura", p.out)

    def test_nonzero_exit_rejected(self):
        self.set_scenario({"editor": {"exit": 1}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("exited with code 1", p.out)
        self.assertEqual(self.state("1"), "EDITED")

    def test_editor_fail_rewrites_then_passes(self):
        self.set_scenario({"editor": [{"nuf_scores": [0.5], "result": {"verdict": "FAIL"}}, {}]})
        self.approve()
        self.assertEqual(len(self.calls("writer1")), 2)
        self.assertIn("feedback_chapter_1.md", self.calls("writer1")[1]["prompt"])
        self.assertFalse(self.file("feedback_chapter_1.md").exists())

    # ── P0.6 artifacts ─────────────────────────────────────────────────────
    def test_claimed_but_unwritten_or_stale_artifact_rejected(self):
        self.set_scenario({"writer1": {"files": {"draft": None}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("was not written", p.out)
        self.set_scenario({})
        self.approve()
        self.set_scenario({"writer1": {"files": {"draft": None}}})
        p = self.ralph("1", "writer1", "--force")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("stale", p.out)

    def test_malformed_evidence_ledger_blocks(self):
        for bad in ("- claim_id: C01\n  claim: solo questo\n",
                    "- [unbalanced\n",
                    MOCK.read_text().split('EVIDENCE = """')[1].split('"""')[0].replace("C02", "C01")):
            self.set_scenario({"researcher": {"files": {"evidence": bad}}})
            p = self.ralph("1", "researcher", "--force")
            self.assertNotEqual(p.returncode, 0, bad)
            self.assertIn("evidence ledger invalid", p.out)
            self.assertNotEqual(self.ralph("1", "architect2").returncode, 0)
        self.assertEqual(self.calls("architect2"), [])

    def test_architect_claim_ids_must_resolve(self):
        self.set_scenario({"architect2": {"files": {"validata":
                           "**Stato struttura:** RESEARCH_VALIDATED\nutility(factual) [BLOCCANTE]: C99\n"}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("C99", p.out)

    def test_writer_continue_marker_is_incomplete(self):
        self.set_scenario({"writer1": {"files": {"draft": "Inizio del capitolo.\n[CONTINUE: beat 4]\n"}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("incomplete", p.out)
        self.assertEqual(self.calls("writer2"), [])

    # ── P0.3 Reviewer ──────────────────────────────────────────────────────
    def test_unknown_reviewer_output_does_not_promote(self):
        self.set_scenario({"reviewer": {"result": {"verdict": "REVIEW INCOMPLETE"}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.state("1"), "FACT_CHECKED")
        self.set_scenario({"reviewer": {"result": None}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.state("1"), "FACT_CHECKED")

    def test_reviewer_rewrite_triggers_factual_validation_then_verify(self):
        self.set_scenario({"reviewer": {"modify_chapter": "Capitolo 1. Testo corretto dal Reviewer.\n",
                                        "result": {"verdict": "CORRECTIONS", "scores": GOOD_SCORES_44}}})
        self.approve()
        self.assertEqual(len(self.calls("adversarial")), 2)
        self.assertEqual(len(self.calls("editor")), 2)
        self.assertEqual(len(self.calls("reviewer_verify")), 1)
        self.assertIn("corretto dal Reviewer", self.file("chapter_1.md").read_text())

    def test_verify_with_corrections_is_not_approved(self):
        self.set_scenario({
            "reviewer": {"modify_chapter": "Capitolo 1. Testo corretto dal Reviewer.\n",
                         "result": {"verdict": "CORRECTIONS", "scores": GOOD_SCORES_44}},
            "reviewer_verify": {"result": {"verdict": "CORRECTIONS", "scores": GOOD_SCORES_44}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("VERIFY mode accepts only PASS", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")

    def test_verify_that_changes_text_is_rejected(self):
        self.set_scenario({
            "reviewer": {"modify_chapter": "Capitolo 1. Testo corretto dal Reviewer.\n",
                         "result": {"verdict": "CORRECTIONS", "scores": GOOD_SCORES_44}},
            "reviewer_verify": {"modify_chapter": "Capitolo 1. Altra riscrittura.\n"}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("modified in VERIFY mode", p.out)
        self.assertNotIn(self.state("1"), ("REVIEWED", "APPROVED"))

    def test_reviewer_pass_below_accuracy_minimum_rejected(self):
        scores = dict(GOOD_SCORES_44, narrative_structure=10, language_voice=10, factual_accuracy=8)
        self.set_scenario({"reviewer": {"result": {"verdict": "PASS", "scores": scores}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("imply REWRITE", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")

    # ── P0.5 isolation ─────────────────────────────────────────────────────
    def test_two_chapters_concurrently_have_isolated_feedback(self):
        self.set_scenario({"editor": {"sleep": 0.5, "nuf_scores": [0.5], "result": {"verdict": "FAIL"}}})
        procs = [self.popen(ch, RALPH_MAX_RETRIES=1) for ch in ("1", "6")]
        outs = [p.communicate(timeout=300)[0] for p in procs]
        for p, out in zip(procs, outs):
            self.assertEqual(p.returncode, 2, ANSI.sub("", out))
        for ch in ("1", "6"):
            fb = self.file(f"feedback_chapter_{ch}.md").read_text()
            self.assertIn(f"chapter {ch}", fb)
            self.assertEqual(self.state(ch), "EDITED")
        self.assertFalse(self.file("feedback_loop.md").exists())
        activity = self.file("activity.md").read_text()
        self.assertIn("Chapter 1", activity)
        self.assertIn("Chapter 6", activity)

    # ── P1.9 Book-level Reviewer ───────────────────────────────────────────
    def test_book_light_blocking_prevents_approval(self):
        rep = [{"kind": "opening", "other_chapter": "6", "justified": False}]
        self.set_scenario({"book_light": {"result": {"verdict": "BLOCKING", "repetitions": rep}}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertEqual(self.state("1"), "BOOK_REVIEW_BLOCKED")
        self.assertNotIn("ralph:ledger:chapter_1", self.file("NARRATIVE_LEDGER.md").read_text())
        self.assertIn("BLOCKING", self.file("book_review.md").read_text())
        self.set_scenario({"book_light": {"result": {"verdict": "PASS", "repetitions": rep}}})
        p = self.ralph("1", "book_light", "--force")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("contradictory verdict PASS", p.out)

    def test_justified_repetition_is_allowed(self):
        rep = [{"kind": "ending", "other_chapter": "6", "justified": True, "justification": "eco voluta"}]
        self.set_scenario({"book_light": {"result": {"repetitions": rep}}})
        self.approve()

    def test_global_review_demotes_approved_chapter(self):
        self.approve()
        self.set_scenario({"book_review": {"result": {"chapters": {"1": "BLOCKING"}}}})
        p = self.ralph("book_review")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertEqual(self.state("1"), "BOOK_REVIEW_BLOCKED")

    # ── P1.10 Adversarial invalidation ─────────────────────────────────────
    def test_invalidated_claim_reruns_research(self):
        corrected = MOCK.read_text().split('EVIDENCE = """')[1].split('"""')[0].replace(
            "circa 175 atmosfere", "circa 200 atmosfere")
        self.set_scenario({
            "adversarial": [{"result": {"verdict": "BLOCKING", "blocking": 1,
                                        "invalidated_claims": [{"claim_id": "C01", "reason": "la fonte dice 200"}]}},
                            {}],
            "researcher": [{}, {}, {"files": {"evidence": corrected}}]})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 5, p.out)
        self.assertNotEqual(self.ralph("1", "editor").returncode, 0)
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0, "an invalidated claim must not come back unchanged")
        self.assertIn("returned unchanged", p.out)
        self.approve()
        self.assertEqual(len(self.calls("researcher")), 3)

    # ── P1.11 preface voice, P1.12 pilot gate ──────────────────────────────
    def test_pilot_gate_and_preface_voice(self):
        p = self.ralph("2", "researcher")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("pilot", p.out)
        for ch in rs.PILOT_CHAPTERS:
            self.approve(ch)
        self.assertNotEqual(self.ralph("2", "researcher").returncode, 0, "approval alone does not authorise")
        hashes = self.ralph("pilot_status").out
        lines = [l for l in hashes.splitlines() if l.startswith("- chapter_")]
        review = self.file("PILOT_REVIEW.md")
        text = review.read_text().replace("**Esito:** IN ATTESA", "**Esito:** AUTORIZZATO")
        text = re.sub(r"^- chapter_(1|6|13)\.md:.*$", lambda m: next(l.split("  (")[0] for l in lines
                      if l.startswith(f"- chapter_{m.group(1)}.md")), text, flags=re.M)
        review.write_text(text)
        self.assertEqual(self.ralph("2", "researcher").returncode, 0, self.ralph("2", "status").out)
        self.approve("prefazione")
        prompt = self.calls("writer1", "prefazione")[0]["prompt"]
        self.assertIn("preface exception", prompt)
        self.assertNotIn('persona "Lo storico narratore" of', prompt)
        self.assertIn('persona "Lo storico narratore" of', self.calls("writer1", "1")[0]["prompt"])
        g = self.file("chapter_6.md")
        g.write_text(g.read_text() + "\nModifica.\n")
        p = self.ralph("2", "architect2")
        self.assertNotEqual(p.returncode, 0, "a pilot changed after the review closes the gate again")

    # ── P0.7 release ───────────────────────────────────────────────────────
    def test_release_publish_blocked_when_incomplete(self):
        self.approve()
        p = subprocess.run(["bash", str(self.dir / "publish.sh"), "--release"], cwd=self.dir, env=self.env(),
                           capture_output=True, text=True, timeout=120)
        self.assertNotEqual(p.returncode, 0)
        for needle in ("missing chapter_prefazione.md", "missing chapter_0.md", "missing bibliografia.md",
                       "no valid global Book-level review", "Release blocked"):
            self.assertIn(needle, p.stdout + p.stderr)
        self.assertFalse((self.dir / "dist" / "book.epub").exists())


if __name__ == "__main__":
    unittest.main()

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
        "BOOK_ARCHITECTURE.md", "NARRATIVE_LEDGER.md", "PUBLISH_CONFIG.md", "PILOT_REVIEW.md",
        "REGISTRO_DECISIONI.md", "CORREZIONI_APERTE.md"]
STRUTTURE = ["prefazione", "1", "2", "3", "6", "13"]
ANSI = re.compile(r"\x1b\[[0-9;]*m")

sys.path.insert(0, str(BOOK_SRC))
import ralph_state as rs  # noqa: E402

BAD_FACTS = {"fatti": "non_soddisfatto"}


class Pipeline(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="quindici-test-"))
        for name in COPY:
            shutil.copy(BOOK_SRC / name, self.dir / name)
        # The book's real ledger records the chapters approved so far: start from the template.
        ledger = self.dir / "NARRATIVE_LEDGER.md"
        ledger.write_text(re.sub(r"\n*<!-- ralph:ledger:(\S+) -->.*?<!-- /ralph:ledger:\1 -->", "",
                                 ledger.read_text(encoding="utf-8"), flags=re.S), encoding="utf-8")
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

    # ── the author's own text, and the author's reading ─────────────────────
    AUTHOR = "Prima scena del capitolo.\n\nSeconda scena, da correggere.\n\nUltima riga.\n"

    def author_text(self):
        self.approve()
        self.file("chapter_1.md").write_text(self.AUTHOR)
        p = self.ralph("1", "adopt", "--author")
        self.assertEqual(p.returncode, 0, p.out)

    def test_only_the_named_paragraphs_of_the_authors_text_may_change(self):
        self.author_text()
        self.file("author_corrections_1.md").write_text("# Correzioni\n\n- **P02**: la scena.\n")
        p = self.ralph("1", "corrections")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("the fact checker reads the author's text before the corrections", p.out)
        self.assertEqual(self.ralph("1", "adversarial").returncode, 0)
        fixed = self.AUTHOR.replace("da correggere", "corretta")
        self.set_scenario({"editorial": [
            {"editorial": fixed.replace("Ultima riga.", "Ultima riga, limata.")},
            {"editorial": fixed.replace("Ultima riga.", "Ultima riga.[^1]") + "\n[^1]: Dal registro.\n"}],
            "reader": {"gravity": ["alta"]}})
        p = self.ralph("1", "corrections")
        self.assertNotEqual(p.returncode, 0, p.out)
        self.assertIn("changed too: P03", p.out)
        self.assertEqual(self.file("chapter_1.md").read_text(), self.AUTHOR, "the author's text is restored")
        p = self.ralph("1", "corrections")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.manifest()["phases"]["editorial"]["details"]["changed"], ["P02"])
        rounds = len(self.calls("editorial"))
        self.assertIn("already in the text", self.ralph("1", "corrections").out)
        self.assertEqual(len(self.calls("editorial")), rounds, "a second round only with --force")
        writers = len(self.calls("writer1"))
        p = self.approve()
        self.assertEqual(len(self.calls("writer1")), writers, "no writing phase touches the author's text")
        self.assertEqual(self.manifest()["lineage"][-1]["by"], "corrections", "the reader opens no last pass")
        self.assertEqual(len(self.calls("reader")), 1 + 1, "one reading of the new text, as a measure")
        self.assertEqual(len(self.calls("reader_rescore")), 0)
        p = self.ralph("1", "editorial")
        self.assertIn("is the author's own text", p.out)
        self.assertNotEqual(p.returncode, 0)

    def test_trial_passages_leave_the_chapter_alone(self):
        self.author_text()
        p = self.ralph("1", "passages")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Missing author_passages_1.md", p.out)
        self.file("author_passages_1.md").write_text("# Due versioni\n")
        manifest = self.file(".ralph/chapter_1/manifest.json").read_text()
        folder = self.file(".ralph/chapter_1/passages")
        self.set_scenario({"passages_analysis": {"silent": True}})
        self.assertIn("no version without it", self.ralph("1", "passages").out)
        self.assertEqual(self.calls("passages_write"), [], "the analysis comes before the prose")
        self.set_scenario({"passages_check": [{"check": ""}, {"check": "BLOCKING: 1\n"}, {"check": "BLOCKING: 0\n"}]})
        self.assertIn("gave no verdict", self.ralph("1", "passages").out)
        p = self.ralph("1", "passages", "--force")
        self.assertEqual(p.returncode, 5, p.out)
        self.assertIn("1 blocking error(s)", p.out)
        p = self.ralph("1", "passages", "--force")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("Repair what it found", self.calls("passages_write")[-1]["prompt"])
        self.assertTrue((folder / "A.md").is_file())
        self.ralph("1", "passages")
        self.assertEqual(len(self.calls("passages_write")), 3, "written once: again only with --force")
        self.assertEqual(self.file("chapter_1.md").read_text(), self.AUTHOR)
        self.assertEqual(self.file(".ralph/chapter_1/manifest.json").read_text(), manifest)
        self.set_scenario({"passages_write": {"touch_chapter": True}})
        self.assertIn("changed chapter_1.md", self.ralph("1", "passages", "--force").out)

    def test_one_run_at_a_time(self):
        import fcntl
        import unittest.mock
        logs = self.file(".ralph_logs")
        logs.mkdir(exist_ok=True)
        with open(logs / ".run.lock", "a") as held:
            fcntl.flock(held, fcntl.LOCK_EX)
            with unittest.mock.patch.dict(os.environ, {"RALPH_LOCK_WAIT": "1"}):
                p = self.ralph("1", "researcher")
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("Another run", p.out)
            self.assertEqual(self.calls("researcher"), [])
            self.assertEqual(self.ralph("1", "status").returncode, 0, "reading the state needs no lock")
        self.assertEqual(self.ralph("1", "researcher").returncode, 0)

    def test_a_clarification_needs_no_counterfactual_analysis(self):
        self.author_text()
        self.file("author_passages_1.md").write_text("# Un paragrafo\n\n**Tipo:** CHIARIMENTO\n")
        p = self.ralph("1", "passages")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.calls("passages_analysis"), [])
        for phase in ("passages_sources", "passages_write", "passages_check"):
            prompt = self.calls(phase)[-1]["prompt"]
            self.assertNotIn("analysis.md", prompt, phase)
            self.assertNotIn("counterfactual analysis", prompt, phase)
            self.assertNotIn("three questions", prompt, phase)
        self.assertIn("keep every other word", self.calls("passages_write")[-1]["prompt"])
        self.assertEqual(self.file("chapter_1.md").read_text(), self.AUTHOR)

    def test_the_sources_of_a_trial_passage_stay_out_of_the_ledger(self):
        self.author_text()
        self.file("author_passages_1.md").write_text("# Una versione\n")
        ledger = self.file("evidence_chapter_1.yaml").read_text()
        self.set_scenario({"passages_sources": [{"claim": "C01", "fields": {"claim": "Un'altra cosa."}},
                                                {"claim": "C90", "fields": {"limitations": ""}},
                                                {"touch_ledger": True}, {"claim": "C90"}]})
        self.assertIn("takes ids the ledger already has", self.ralph("1", "passages").out)
        self.assertIn("not in the format of the ledger", self.ralph("1", "passages").out)
        self.assertIn("changed evidence_chapter_1.yaml", self.ralph("1", "passages").out)
        self.assertEqual(self.calls("passages_write"), [], "no prose on sources that do not hold")
        self.file("evidence_chapter_1.yaml").write_text(ledger)
        p = self.ralph("1", "passages")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertTrue(self.file(".ralph/chapter_1/passages/claims.yaml").is_file())
        self.assertEqual(self.file("evidence_chapter_1.yaml").read_text(), ledger)

    def test_a_passage_already_in_the_chapter_can_be_reworded_with_the_same_sources(self):
        self.author_text()
        self.file("author_passages_1.md").write_text("# Una versione\n")
        self.set_scenario({"passages_sources": [{"claim": "C90"}]})
        self.assertEqual(self.ralph("1", "passages").returncode, 0)
        claims = self.file(".ralph/chapter_1/passages/claims.yaml").read_text()
        ledger = self.file("evidence_chapter_1.yaml")
        ledger.write_text(ledger.read_text().rstrip("\n") + "\n\n" + claims)
        p = self.ralph("1", "passages", "--force")
        self.assertEqual(p.returncode, 0, p.out)
        written = len(self.calls("passages_write"))
        self.set_scenario({"passages_sources": [{"claim": "C90", "fields": {"claim": "Un'altra cosa."}}]})
        self.assertIn("takes ids the ledger already has: C90", self.ralph("1", "passages", "--force").out)
        self.assertEqual(len(self.calls("passages_write")), written, "the same id for something else still stops")

    def insertion(self, ch, find, replace, decision="REG-01", **spec):
        self.file(f"author_insertions_{ch}.yaml").write_text(json.dumps(
            {"edits": [{"find": find, "replace": replace, "decision": decision}], **spec}))
        return self.ralph(ch, "insert")

    def test_approved_words_enter_exactly_with_their_sources(self):
        self.approve("6")
        text = self.file("chapter_6.md").read_text()
        line = [x for x in text.split("\n\n") if not x.startswith(("#", "[^"))][0].strip()
        ledger = self.file("evidence_chapter_6.yaml").read_text()
        for args, why in (((line, "Nuovo.", "REG-20"), "is not APPROVATA"),
                          (("Parole che non ci sono.", "Nuovo."), "0 times, not once")):
            p = self.insertion("6", *args)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(why, p.out)
            self.assertEqual(self.file("chapter_6.md").read_text(), text)
        claims = rs.yaml.safe_load(ledger)
        self.file("nuove.yaml").write_text(rs.yaml.safe_dump([claims[0]], allow_unicode=True))
        self.assertIn("evidence ledger invalid", self.insertion("6", line, "Nuovo.", sources="nuove.yaml").out)
        self.assertEqual(self.file("evidence_chapter_6.yaml").read_text(), ledger, "all or nothing")
        self.file("nuove.yaml").write_text(rs.yaml.safe_dump([claims[0] | {"claim_id": "C90"}], allow_unicode=True))
        readings, drafts = len(self.calls("reader", "6")), len(self.calls("writer1", "6")) + len(self.calls("editorial", "6"))
        p = self.insertion("6", line, "Parole approvate.", sources="nuove.yaml")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.file("chapter_6.md").read_text(), text.replace(line, "Parole approvate."))
        self.assertIn("C90", self.file("evidence_chapter_6.yaml").read_text())
        self.assertIn("lists only the BLOCKING findings", self.calls("editorial_check", "6")[-1]["prompt"])
        self.assertNotEqual(self.state("6"), "APPROVED", "the checks start again on the new text")
        for phase in ("editor", "reviewer", "book_light", "reader"):
            p = self.ralph("6", phase)
            self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("6"), "APPROVED")
        self.assertEqual(len(self.calls("reader", "6")), readings + 1, "one reading, as a measure")
        self.assertEqual(len(self.calls("writer1", "6")) + len(self.calls("editorial", "6")), drafts, "no model writes")

    def test_a_finding_on_approved_words_goes_to_the_author(self):
        self.approve("6")
        line = [x for x in self.file("chapter_6.md").read_text().split("\n\n") if not x.startswith(("#", "[^"))][0].strip()
        revised = len(self.calls("ratchet_revise", "6"))
        self.set_scenario({"adversarial": {"result": {"verdict": "BLOCKING", "blocking": 1}}})
        self.assertNotEqual(self.insertion("6", line, "Parole approvate.").returncode, 0)
        self.assertIn("Parole approvate.", self.file("chapter_6.md").read_text())
        self.assertIn("the findings go to the author", self.ralph("6", "ratchet").out)
        self.assertEqual(len(self.calls("ratchet_revise", "6")), revised)
        self.set_scenario({})
        p = self.insertion("6", "Parole approvate.", "Parole corrette.")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("Parole corrette.", self.file("chapter_6.md").read_text())
        checks = len(self.calls("adversarial", "6"))
        self.assertIn("already in the text", self.ralph("6", "insert").out)
        self.assertEqual(len(self.calls("adversarial", "6")), checks)

    # ── register of editorial decisions (REG-19) ──────────────────────────────
    def test_no_approval_without_the_authors_words(self):
        reg = self.file("REGISTRO_DECISIONI.md")
        good = reg.read_text()
        self.assertEqual(self.ralph("registro").returncode, 0, self.ralph("registro").out)
        row = "| REG-999 | {} | Libro | Prova. | Autore | {} | {} | no |\n"
        said = "«sì». Domanda: va bene?"
        for date, status, basis, why in (
                ("23/12/2026", "APPROVATA DALL'AUTORE", "Lo ha detto. Domanda: va bene?", "without their words"),
                ("dicembre", "APPROVATA DALL'AUTORE", "«certo che sì». Domanda: va bene?", "no date"),
                ("23/12/2026", "APPROVATA DALL'AUTORE", "«certo che sì».", "without the question"),
                ("23/12/2026", "DELEGATA", "Sembrava giusto.", "without the mandate"),
                ("23/12/2026", "APPROVATA", said, "unknown status")):
            reg.write_text(good + row.format(date, status, basis))
            p = self.ralph("registro")
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("REG-999", p.out)
            self.assertIn(why, p.out)
        self.assertNotEqual(self.ralph("1", "researcher").returncode, 0, "nothing runs on a register out of order")
        self.assertEqual(self.calls("researcher"), [])
        reg.write_text(good)
        rules = self.file("STYLE_BIBLE.md")
        text = rules.read_text()
        rules.write_text(text + "\nNiente rime, per decisione dell'autore.\n")
        self.assertIn("no register id", self.ralph("registro").out)
        rules.write_text(text + "\nNiente rime, per decisione dell'autore (REG-998).\n")
        self.assertIn("no register id", self.ralph("registro").out, "an id the register does not have is no id")
        rules.write_text(text + "\nNiente rime, per decisione dell'autore (REG-08). Il resto è a scelta dell'autore.\n")
        self.assertEqual(self.ralph("registro").returncode, 0)

    def test_a_phase_may_not_invent_a_decision_of_the_author(self):
        plan = self.file("chapter_1_struttura.md").read_text().replace(
            "**Stato struttura:** SCAFFOLDED", "**Stato struttura:** RESEARCH_VALIDATED") + "\nC01.\n"
        lines = "**Sopravvivenza:** sì.\n**Sostituibilità:** forse.\n**Specificità:** niente che si possa dimostrare.\n\n**Controfattuale:** OMETTERE — {}\n"
        self.assertEqual(self.ralph("1", "researcher").returncode, 0)
        self.set_scenario({"architect2": [
            {"files": {"validata": plan + lines.format("l'autore lo lascia fuori.")}},
            {"files": {"validata": plan + "**Controfattuale:** OMETTERE — ipotesi sterile.\n"}},
            {"files": {"validata": plan + lines.format("ipotesi sterile.")}}]})
        p = self.ralph("1", "architect2")
        self.assertIn("gives the author a decision without its id", p.out)
        p = self.ralph("1", "architect2")
        self.assertIn("missing: Sopravvivenza, Sostituibilità, Specificità", p.out)
        p = self.ralph("1", "architect2")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("ipotesi sterile", self.ralph("1", "status").out, "the reason is shown for the delivery")

    def test_a_delivery_note_opens_with_the_deviations(self):
        note = self.file("consegna.md")
        for text, ok in (("# Consegna\n\n## Testo\n", False), ("# Consegna\n\n## Deviazioni\n\nNessuna deviazione.\n", True)):
            note.write_text(text)
            self.assertEqual(rs.Book(self.dir).register_check([str(note)]) == [], ok)

    def test_the_authors_text_goes_to_the_author_when_a_repetition_is_found(self):
        self.author_text()
        rep = [{"kind": "opening", "other_chapter": "6", "justified": False}]
        self.set_scenario({"book_light": {"result": {"verdict": "BLOCKING", "repetitions": rep}}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("the author decides", p.out)
        self.assertEqual(self.file("chapter_1.md").read_text(), self.AUTHOR)

    def test_a_delicate_chapter_waits_for_the_authors_reading(self):
        p = self.ralph("13")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("13"), "AWAITING_AUTHOR")
        self.assertIn("STRICTER GATE FOR THIS CHAPTER", self.calls("writer1", "13")[0]["prompt"])
        self.assertIn("STRICTER GATE FOR THIS CHAPTER", self.calls("adversarial", "13")[0]["prompt"])
        self.assertIn("chapter_13.md is AWAITING_AUTHOR, not APPROVED", rs.Book(self.dir).release_problems())
        self.assertEqual(self.ralph("13", "author_ok").returncode, 0)
        self.assertEqual(self.state("13"), "APPROVED")
        self.file("chapter_13.md").write_text("Un altro testo.\n")
        self.assertNotEqual(self.state("13"), "APPROVED", "the reading counts for that text only")

    def test_author_ok_needs_every_gate(self):
        p = self.ralph("13", "author_ok")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("has not passed every gate yet", p.out)

    # ── happy path and idempotence ─────────────────────────────────────────
    def test_full_pipeline_approves_and_reruns_nothing(self):
        self.approve()
        for phase in ("writer1", "writer2", "reviewer"):
            self.assertIn("one short dry quip that makes it explicit is welcome", self.calls(phase)[0]["prompt"], phase)
        self.assertIn("<!-- ralph:ledger:chapter_1 -->", self.file("NARRATIVE_LEDGER.md").read_text())
        self.assertIn("<!-- ralph:index:chapter_1 -->", self.file("chapter_index.md").read_text())
        p = self.ralph("1")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(len(self.calls("writer1")), 1, "a current phase must be skipped")
        self.assertEqual(len(self.calls("editor")), 1)

    # ── model routing ───────────────────────────────────────────────────────
    def test_researcher_and_fact_checker_are_separate_opus_sessions(self):
        opus = "Would invoke claude with Opus 5.6 (high) as claude-opus-5-6"
        out = self.ralph("1", "researcher", "--dry-run").out
        self.assertIn(opus, out)
        self.assertNotIn("isolated", out, "the Researcher needs the notebook skill and the document server")
        out = self.ralph("1", "adversarial", "--dry-run").out
        self.assertIn(opus + ", isolated: --setting-sources project,local --strict-mcp-config --no-session-persistence", out)
        out = self.ralph("1", "ratchet", "--dry-run", "--phase-model", "researcher=opus:medium",
                         "--phase-model", "adversarial=opus:xhigh").out
        self.assertIn("Opus 5.6 (medium)", out)
        self.assertRegex(out, r"Opus 5\.6 \(xhigh\) as claude-opus-5-6, isolated", "the targeted re-review is isolated too")
        for phase in ("researcher", "adversarial", "sources"):
            self.assertNotIn("agy", self.ralph("1", phase, "--dry-run").out, phase)

    def test_the_real_command_isolates_only_the_fact_checker(self):
        bin_dir = self.dir / "bin"
        bin_dir.mkdir(exist_ok=True)
        fake = bin_dir / "claude"   # stands in for the CLI: writes its arguments, runs no model
        fake.write_text('#!/usr/bin/env bash\nshift 2\nprintf "%s\\n" "$*" >> "$FAKE_CLAUDE_LOG"\n')
        fake.chmod(0o755)
        seen = self.dir / "claude_args.txt"
        env = {"PATH": f"{bin_dir}:{os.environ['PATH']}", "FAKE_CLAUDE_LOG": str(seen), "RALPH_AGENT_MOCK": ""}
        for phase in ("researcher", "architect2", "writer"):   # with the mock: a text to check
            self.assertEqual(self.ralph("1", phase).returncode, 0, phase)
        self.ralph("1", "adversarial", **env)
        self.ralph("1", "researcher", "--force", **env)
        checker, researcher = seen.read_text().splitlines()[:2]
        self.assertIn("--setting-sources project,local --strict-mcp-config --no-session-persistence", checker)
        self.assertNotIn("--strict-mcp-config", researcher)
        for args in (checker, researcher):
            self.assertIn("--model claude-opus-5-6 --effort high", args)

    def test_the_fact_checker_never_gets_the_researchers_reasoning(self):
        self.approve()
        prompt = self.calls("adversarial")[0]["prompt"]
        self.assertIn("agreeing with it proves nothing", prompt)
        self.assertRegex(prompt, r"do not read \S*dossier_chapter_1\.md")
        self.assertEqual(prompt.count("dossier_chapter_1.md"), 1, "named only to forbid it")
        for p in (prompt, self.calls("researcher")[0]["prompt"]):
            self.assertIn("OPENING A SOURCE means", p)

    def test_a_verified_claim_needs_a_source_really_opened(self):
        path = self.dir / "evidence_chapter_1.yaml"
        good = re.search(r'EVIDENCE = """(.*?)"""', MOCK.read_text(encoding="utf-8"), re.S).group(1)
        for bad, why in ((good.replace("      access: aperta\n", ""), "access=None"),
                         (good.replace("access: aperta", "access: forse"), "access='forse'"),
                         (good.replace("access: aperta", "access: non_aperta"), "none of its sources was opened")):
            self.set_scenario({"researcher": {"files": {"evidence": bad}}})
            p = self.ralph("1", "researcher", "--force")
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(why, p.out)
        path.write_text(good.replace("      access: aperta\n", "").replace("      access: non_aperta\n", ""))
        self.assertEqual(rs.validate_evidence(path)[0], [], "the ledgers of before the rule stay valid")
        self.assertEqual(rs.validate_evidence(path, opened={"C02"})[0],
                         ["C02 source 1: access=None not in ['aperta', 'non_aperta']"], "only the entries now written")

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
    def test_editor_has_no_minimum_score(self):
        # REG-21: acceptance criteria, not a minimum score.
        self.set_scenario({"editor": {"nuf_scores": [0.5]}})
        self.approve()

    def test_editor_pass_with_a_missed_need_rejected(self):
        self.set_scenario({"editor": {"nuf_scores": [1, 0, 1, 1, 1], "result": {"verdict": "PASS"}}})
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
        self.set_scenario({"editor": [{"nuf_scores": [0], "result": {"verdict": "FAIL"}}, {}]})
        self.approve()
        self.assertEqual(len(self.calls("writer1")), 2)
        self.assertIn("feedback_chapter_1.md", self.calls("writer1")[1]["prompt"])
        self.assertFalse(self.file("feedback_chapter_1.md").exists())

    def test_a_new_fact_check_reads_the_editors_objections(self):
        self.approve()
        self.assertNotIn("feedback_chapter_1.md", self.calls("adversarial")[0]["prompt"])
        self.file("feedback_chapter_1.md").write_text("# Feedback\n\nUna frase falsa.\n")
        p = self.ralph("1", "adversarial", "--force")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertIn("feedback_chapter_1.md", self.calls("adversarial")[-1]["prompt"])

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
                                        "result": {"verdict": "PASS", "criteria": {}}}})
        self.approve()
        self.assertEqual(len(self.calls("adversarial")), 2)
        self.assertEqual(len(self.calls("editor")), 2)
        self.assertEqual(len(self.calls("reviewer_verify")), 1)
        self.assertIn("corretto dal Reviewer", self.file("chapter_1.md").read_text())

    def test_from_chapter_2_on_the_reviewer_judges_and_does_not_write(self):
        self.assertIn("Would invoke codex with GPT 6.3 Astra (low)", self.ralph("6", "reviewer", "--dry-run").out)
        self.assertIn("reviewer=Opus 5.6 / xhigh", self.ralph("1", "status").out)
        self.set_scenario({"reviewer_verify": [{"modify_chapter": "Capitolo 6. Riscritto dal Reviewer.\n"}, {}]})
        p = self.ralph("6")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("modified in VERIFY mode", p.out)
        self.assertNotIn("Riscritto", self.file("chapter_6.md").read_text(), "the text is put back")
        self.approve("6")
        self.assertEqual(self.calls("reviewer", "6"), [])
        self.assertIn("YOU JUDGE, YOU DO NOT REWRITE", self.calls("reviewer_verify", "6")[-1]["prompt"])

    def test_a_judging_reviewer_sends_a_factual_error_to_one_fix_round(self):
        self.set_scenario({"reviewer_verify": {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS},
                                               "files": {"review_verify": "# Verifica\n\n## Proposte per l'autore\n\nT1.\n"}}})
        p = self.ralph("6")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("one automatic fix round", p.out)
        self.assertNotIn(self.state("6"), ("REVIEWED", "APPROVED"))

    def test_verify_with_a_factual_error_is_not_approved(self):
        self.set_scenario({
            "reviewer": {"modify_chapter": "Capitolo 1. Testo corretto dal Reviewer.\n"},
            "reviewer_verify": {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS},
                                "files": {"rewrite_plan_chapter_1.md": "# Piano\n"}}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("the author decides", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")

    def test_reviewer_blocks_only_for_facts(self):
        # REG-21: a low reading score is recorded, it does not stop the text.
        low = {"arco": "non_soddisfatto", "ironia": "in_parte", "fatti": "in_parte"}
        self.set_scenario({"reviewer": {"result": {"verdict": "PASS", "criteria": low}}})
        self.approve()
        d = self.manifest()["phases"]["reviewer"]["details"]
        self.assertEqual(d["criteria"]["arco"], "non_soddisfatto")
        self.assertIn("8/11 criteria met; for the last pass: arco, ironia, fatti", d["summary"])
        for phase in ("adversarial", "editor", "reviewer"):
            self.assertIn("WHAT MAY BLOCK", self.calls(phase)[0]["prompt"], phase)
        for phase in ("architect2", "writer1", "writer2"):
            self.assertIn("CONTRACT WITH THE READER", self.calls(phase)[0]["prompt"], phase)

    def test_verify_that_changes_text_is_rejected(self):
        self.set_scenario({
            "reviewer": {"modify_chapter": "Capitolo 1. Testo corretto dal Reviewer.\n",
                         "result": {"verdict": "PASS", "criteria": {}}},
            "reviewer_verify": {"modify_chapter": "Capitolo 1. Altra riscrittura.\n"}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("modified in VERIFY mode", p.out)
        self.assertNotIn(self.state("1"), ("REVIEWED", "APPROVED"))

    def test_reviewer_pass_with_a_factual_error_rejected(self):
        self.set_scenario({"reviewer": {"result": {"verdict": "PASS", "criteria": BAD_FACTS}}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("the criteria imply REWRITE (fatti not met)", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")

    # ── P0.5 isolation ─────────────────────────────────────────────────────
    def test_two_chapters_concurrently_have_isolated_feedback(self):
        self.set_scenario({"editor": {"sleep": 0.5, "nuf_scores": [0], "result": {"verdict": "FAIL"}}})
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
        self.assertNotIn("<!-- ralph:ledger:chapter_1 -->", self.file("NARRATIVE_LEDGER.md").read_text())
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

    # ── P1.10 Adversarial findings: the convergence ratchet ────────────────
    DRAFT = ("Capitolo 1. Nel 1909 la pressione dell'apparato era di circa 175 atmosfere.\n\n"
             "La tradizione attribuisce la scelta alla persona, e il capitolo lo dice.\n\n"
             "Un paragrafo che la revisione avversaria non contesta e che resta com'è.\n\n"
             "L'ultimo paragrafo parla della memoria, con un errore da correggere.\n")
    FINDINGS = [
        {"id": "B-01", "kind": "FACT", "severity": "P0", "class": "dossier_misreading", "claim_ids": ["C01"], "paragraphs": ["P01"],
         "quote": "la pressione dell'apparato era di circa 175 atmosfere", "problem": "la fonte dice 200",
         "fix": "scrivere 200"},
        {"id": "B-02", "kind": "FACT", "severity": "P0", "class": "manuscript_error", "claim_ids": ["C02"], "paragraphs": ["P04"],
         "quote": "L'ultimo paragrafo parla della memoria", "problem": "errore nel testo", "fix": "correggere"}]

    def blocking_review(self, **over):
        corrected = MOCK.read_text().split('EVIDENCE = """')[1].split('"""')[0].replace(
            "circa 175 atmosfere", "circa 200 atmosfere")
        scen = {"writer1": {"files": {"draft": self.DRAFT}},
                "adversarial": [{"result": {"verdict": "BLOCKING", "blocking": 2,
                                            "invalidated_claims": [{"claim_id": "C01", "reason": "la fonte dice 200"}]},
                                 "findings": self.FINDINGS}, {}],
                "ratchet_research": {"files": {"evidence": corrected}}}
        scen.update(over)
        self.set_scenario(scen)

    def test_only_a_p0_finding_blocks(self):
        lesser = [dict(self.FINDINGS[0], severity="P1", kind="CAUSALITY"), self.FINDINGS[1]]
        self.blocking_review(adversarial=[{"result": {"verdict": "BLOCKING", "blocking": 2}, "findings": lesser},
                                          {"result": {"advisory": 3}}])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("a blocking finding needs severity P0", p.out)
        self.assertNotEqual(self.state("1"), "FACT_CHECKED")
        self.approve()
        self.assertEqual(self.calls("ratchet_revise"), [], "P1-P3 findings do not open the ratchet")

    def test_the_plan_must_decide_on_the_counterfactual(self):
        plan = self.file("chapter_1_struttura.md").read_text().replace("SCAFFOLDED", "RESEARCH_VALIDATED") + "\nC01\n"
        self.set_scenario({"architect2": [{"files": {"validata": plan}},
                                          {"files": {"validata": plan + "\n**Sopravvivenza:** sì.\n**Sostituibilità:** forse.\n**Specificità:** no.\n\n"
                                                                 "**Controfattuale:** DOMANDA BREVE — prima della tomba.\n"}}]})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("INTEGRARE | DOMANDA BREVE | OMETTERE", p.out)
        self.approve()
        self.assertEqual(self.manifest()["phases"]["architect2"]["details"]["counterfactual"], "DOMANDA BREVE")

    def paragraphs(self):
        return rs.split_blocks(self.file("chapter_1.md").read_text())

    def ratchet(self):
        return json.loads((self.dir / ".ralph" / "chapter_1" / "ratchet.json").read_text())

    def test_ratchet_accepts_targeted_revision_and_keeps_the_rest_verbatim(self):
        self.blocking_review()
        self.approve()
        base = rs.split_blocks(self.DRAFT)
        now = self.paragraphs()
        self.assertEqual(now[1:3], base[1:3], "paragraphs without a blocking finding are locked")
        self.assertEqual(now[0], base[0] + " (rivisto)")
        self.assertEqual(now[3], base[3] + " (rivisto)")
        self.assertEqual(len(self.calls("writer1")), 1, "no rewrite of the whole chapter")
        self.assertEqual(len(self.calls("researcher")), 1, "no full research again")
        self.assertEqual(len(self.calls("ratchet_research")), 1)
        self.assertEqual(len(self.calls("adversarial")), 1, "the converged ratchet clears the text")
        its = self.ratchet()["iterations"]
        self.assertEqual([(i["open_before"], i["open_after"]) for i in its], [(2, 0)])
        self.assertIn("Converged", self.file("ratchet_report_1.md").read_text())
        self.assertIn("200 atmosfere", self.file("evidence_chapter_1.yaml").read_text())

    def test_ratchet_rejects_a_revision_that_adds_a_blocking_problem(self):
        self.blocking_review(ratchet_review=[{"review_units": {"U1": {"new_blocking": True}}}, {}])
        self.approve()
        base = rs.split_blocks(self.DRAFT)
        now = self.paragraphs()
        self.assertEqual(now[0], base[0] + " (rivisto)", "the rejected text was discarded, not built upon")
        self.assertEqual(now[3], base[3] + " (rivisto)", "an accepted paragraph is locked and not revised again")
        its = self.ratchet()["iterations"]
        self.assertEqual([(i["open_before"], i["open_after"]) for i in its], [(2, 1), (1, 0)])
        self.assertEqual([x["unit"] for x in its[0]["rejected"]], ["U1"])
        self.assertTrue(its[0]["rejected"][0]["new_blocking"])
        self.assertEqual(len(self.calls("ratchet_revise")), 2)
        self.assertEqual(len(self.calls("ratchet_research")), 2, "one more research pass for the finding left open")
        self.assertEqual(self.ratchet()["extra_researched"], ["B-01"])

    def test_ratchet_stops_when_an_iteration_closes_nothing(self):
        self.blocking_review(ratchet_review={"review_units": {"U1": {"open": ["B-01"]}, "U2": {"open": ["B-02"]}}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 6, p.out)
        self.assertEqual(self.paragraphs(), rs.split_blocks(self.DRAFT), "no regression: the previous text stays")
        self.assertEqual(self.ratchet()["status"], "stalled")
        report = self.file("ratchet_report_1.md").read_text()
        self.assertIn("Stopped", report)
        self.assertIn("B-01", report)
        self.assertNotIn(self.state("1"), ("FACT_CHECKED", "REVIEWED", "APPROVED"))
        p = self.ralph("1")
        self.assertEqual(p.returncode, 6, "a stalled ratchet does not loop")
        self.assertEqual(len(self.calls("ratchet_revise")), 1)
        self.assertEqual(self.calls("editor"), [])

    def test_ratchet_revision_reads_the_full_review_section_and_the_rejecting_notes(self):
        self.blocking_review(ratchet_review=[{"review_units": {"U1": {"open": ["B-01"]}}}, {}])
        self.approve()
        units = json.loads((self.dir / ".ralph" / "chapter_1" / "ratchet_units.json").read_text())["units"]
        self.assertEqual(len(units), 1)
        finding = units[0]["findings"][0]
        self.assertEqual(finding["id"], "B-01")
        self.assertTrue(finding["review_section"].startswith("### B-01 · C01"))
        self.assertIn("Dettaglio completo di B-01 che il sommario omette", finding["review_section"])
        self.assertNotIn("B-02", finding["review_section"], "the section ends at the next finding")
        rej = units[0]["rejected_before"]
        self.assertEqual([(x["iteration"], x["still_open"]) for x in rej], [(1, ["B-01"])])
        self.assertIn("U1: B-01 resta aperto", rej[0]["notes"])
        second = self.calls("ratchet_research")[1]["prompt"]
        self.assertIn("Full review section of B-01", second)
        self.assertIn("Dettaglio completo di B-01", second)
        self.assertIn("Re-review notes of that iteration", second)
        self.assertIn("U1: B-01 resta aperto", second)

    def test_stalled_ratchet_resumes_only_on_explicit_request(self):
        still_open = {"review_units": {"U1": {"open": ["B-01"]}}}
        self.blocking_review(ratchet_review=[still_open, still_open, {}])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 6, p.out)
        r = self.ratchet()
        self.assertEqual([(i["open_before"], i["open_after"]) for i in r["iterations"]], [(2, 1), (1, 1)])
        self.assertEqual(len(self.calls("ratchet_research")), 2, "first pass, then one more for B-01 left open")
        after_first = self.paragraphs()
        # a round written before these fields existed: the resume recovers them from the recorded outputs
        for f in r["findings"].values():
            f.pop("review_section")
        for it in r["iterations"]:
            it.pop("notes")
            for x in it["rejected"]:
                x.pop("findings")
        (self.dir / ".ralph" / "chapter_1" / "ratchet.json").write_text(json.dumps(r))
        self.assertEqual(self.ralph("1").returncode, 6, "no resume without the explicit request")
        self.assertEqual(self.ralph("1", "ratchet").returncode, 6)
        p = self.ralph("1", "status", "--resume")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertEqual(len(self.calls("ratchet_revise")), 2)
        p = self.ralph("1", "ratchet", "--resume")
        self.assertEqual(p.returncode, 0, p.out)
        r = self.ratchet()
        self.assertEqual(r["status"], "converged")
        self.assertEqual([x["after_iteration"] for x in r["resumes"]], [2])
        self.assertEqual(len(self.calls("ratchet_research")), 2, "the extra research pass is not repeated")
        report = self.file("ratchet_report_1.md").read_text()
        self.assertIn("Resumed", report)
        self.assertIn("ratchet --resume after iteration 2", report)
        self.assertIn("Recovered from the recorded outputs: review sections of 2 findings; re-review notes of "
                      "iteration 2", report)
        units = json.loads((self.dir / ".ralph" / "chapter_1" / "ratchet_units.json").read_text())["units"]
        self.assertIn("Dettaglio completo di B-01", units[0]["findings"][0]["review_section"])
        self.assertEqual([x["iteration"] for x in units[0]["rejected_before"]], [1, 2])
        self.assertIn("U1: B-01 resta aperto", units[0]["rejected_before"][1]["notes"])
        now = self.paragraphs()
        self.assertEqual(now[1:], after_first[1:], "closed findings and their paragraphs stay locked")
        p = self.ralph("1", "ratchet", "--resume")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("not stalled", p.out)
        self.approve()

    def test_resumed_ratchet_stops_again_on_no_progress(self):
        still_open = {"review_units": {"U1": {"open": ["B-01"]}}}
        self.blocking_review(ratchet_review=[still_open, still_open, still_open])
        self.assertEqual(self.ralph("1").returncode, 6)
        p = self.ralph("1", "ratchet", "--resume")
        self.assertEqual(p.returncode, 6, p.out)
        r = self.ratchet()
        self.assertEqual(r["status"], "stalled")
        self.assertEqual([(i["open_before"], i["open_after"]) for i in r["iterations"]], [(2, 1), (1, 1), (1, 1)])
        self.assertEqual(self.ralph("1").returncode, 6, "stalled again: nothing runs until another explicit request")
        self.assertEqual(len(self.calls("ratchet_revise")), 3)
        self.assertEqual(self.calls("editor"), [])

    def test_reviewer_only_verifies_a_text_the_ratchet_cleared(self):
        self.blocking_review()
        self.approve()
        cleared = self.file("chapter_1.md").read_text()
        self.assertEqual(self.calls("reviewer"), [], "no edit pass on a locked text")
        self.assertEqual(len(self.calls("reviewer_verify")), 1)
        self.assertIn("LOCKED TEXT", self.calls("reviewer_verify")[0]["prompt"])
        self.assertIn("Proposte per l'autore", self.calls("reviewer_verify")[0]["prompt"])
        self.assertEqual(len(self.calls("adversarial")), 1, "no new full review: the text did not change")
        self.assertEqual(self.file("chapter_1.md").read_text(), cleared)
        self.assertEqual(rs.Book(self.dir).review_mode("1"), "VERIFY")
        ok, why = rs.Book(self.dir).ready("1", "reviewer")
        self.assertFalse(ok)
        self.assertIn("review mode is VERIFY", why)

    def test_reviewer_cannot_rewrite_a_text_the_ratchet_cleared(self):
        self.blocking_review(reviewer_verify={"modify_chapter": "Capitolo 1. Riscritto dal Reviewer.\n"})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("modified in VERIFY mode", p.out)
        self.assertNotIn(self.state("1"), ("REVIEWED", "APPROVED"))
        self.assertEqual(self.calls("reviewer"), [])

    def test_reviewer_corrections_on_a_locked_text_go_to_the_author(self):
        self.blocking_review(reviewer_verify=[
            {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS}, "proposals": False},
            {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS}}])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("needs the section 'Proposte per l'autore'", p.out)
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("the author decides", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")
        self.assertIn("Proposte per l'autore", self.file("review_chapter_1_verifica.md").read_text())
        self.assertEqual(self.calls("book_light"), [])

    # ── editorial pass on an approved chapter (REG-43) ──
    READER_REVIEW = "# Revisione del lettore\n\n1. Troppi dati prima della posta in gioco: spostarli in nota.\n"

    def editorial_ready(self, **over):
        self.blocking_review(**over)
        self.approve()
        self.file("reader_review_1.md").write_text(self.READER_REVIEW)
        return self.file("chapter_1.md").read_text()

    def manifest(self, ch="1"):
        return json.loads((self.dir / ".ralph" / f"chapter_{ch}" / "manifest.json").read_text())

    def test_editorial_pass_rewrites_an_approved_chapter_and_approves_it_again(self):
        approved = self.editorial_ready()
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("1"), "APPROVED")
        text = self.file("chapter_1.md").read_text()
        self.assertNotEqual(text, approved)
        self.assertIn("[^1]: ", text)
        m = self.manifest()
        self.assertEqual(m["lineage"][-1]["by"], "editorial")
        self.assertEqual(m["phases"]["editorial"]["details"]["words_before"], rs.body_words(approved))
        self.assertEqual(m["phases"]["editorial"]["details"]["notes"], 1)
        locked = json.loads((self.dir / ".ralph" / "chapter_1" / "locked_findings.json").read_text())
        self.assertEqual([f["id"] for f in locked["findings"]], ["B-01", "B-02"])
        self.assertTrue(all(f["accepted_text"] for f in locked["findings"]))
        self.assertIn("reader_review_1.md", self.calls("editorial")[0]["prompt"])
        self.assertEqual(len(self.calls("editorial_check")), 1)
        self.assertIn("approved_text.md", self.calls("editorial_check")[0]["prompt"])
        self.assertEqual(len(self.calls("adversarial")), 1, "no new full review: only the regression check")
        self.assertEqual(self.calls("reviewer"), [], "the Reviewer only verifies the checked text")
        self.assertIn("LOCKED TEXT", self.calls("reviewer_verify")[-1]["prompt"])
        self.assertEqual(len(self.calls("book_light")), 2)
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(len(self.calls("editorial")), 1, "one pass: a rerun only resumes its checks")
        self.assertEqual(len(self.calls("editorial_check")), 1)

    def test_editorial_pass_needs_an_approved_chapter_and_a_reader_review(self):
        self.blocking_review(reader={"exit": 3})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 7, p.out)
        self.assertEqual(self.state("1"), "APPROVED")
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 7, p.out)
        self.assertIn("no other reviewer stands in", p.out)
        self.assertEqual(self.calls("editorial"), [])
        self.file("reader_review_1.md").write_text(self.READER_REVIEW)
        self.file("chapter_1.md").write_text(self.file("chapter_1.md").read_text() + "\nAggiunta a mano.\n")
        ok, why = rs.Book(self.dir).ready("1", "editorial")
        self.assertFalse(ok)
        self.assertIn("starts from an APPROVED text", why)
        self.assertEqual(self.calls("editorial"), [])

    def test_editorial_output_with_research_process_phrases_or_broken_notes_is_rejected(self):
        approved = self.editorial_ready(editorial=[
            {"editorial": "Come vedremo, il capitolo racconta la pressione.\n"},
            {"editorial": "La pressione era alta.[^2]\n\n[^2]: Nota numerata male.\n"},
            {"editorial": "La pressione era alta.[^1]\n\n[^1]: Nota.\n\nUn paragrafo dopo le note.\n"}])
        for needle in ("research process", "numbered 1, 2, 3", "only note definitions may follow"):
            p = self.ralph("1", "editorial")
            self.assertEqual(p.returncode, 1, p.out)
            self.assertIn(needle, p.out)
            self.assertIn("approved text restored", p.out)
            self.assertEqual(self.file("chapter_1.md").read_text(), approved)
            self.assertEqual(self.state("1"), "APPROVED", "a rejected pass leaves the approved chapter as it was")
        self.assertEqual(self.calls("editorial_check"), [])

    def test_editorial_regression_goes_through_the_ratchet(self):
        self.editorial_ready(editorial_check={"result": {"verdict": "BLOCKING", "blocking": 1},
                                              "locked": {"B-01": "regressed"}})
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("1"), "APPROVED")
        r = self.ratchet()
        self.assertEqual(r["review"], "editorial_check")
        self.assertEqual([(i["open_before"], i["open_after"]) for i in r["iterations"]], [(1, 0)])
        self.assertEqual(r["findings"]["B-01"]["review_section"].splitlines()[0], "### B-01 · manuscript_error · BLOCKING")
        self.assertIn("editorial_check_1.md", self.calls("ratchet_review")[-1]["prompt"])
        self.assertIn("regression check after the editorial pass", self.file("ratchet_report_1.md").read_text())
        self.assertEqual(self.manifest()["lineage"][-1]["by"], "ratchet")
        self.assertEqual(len(self.calls("adversarial")), 1)

    def test_editorial_check_must_judge_every_closed_finding(self):
        self.editorial_ready(editorial_check=[{"locked": {"B-01": "forse"}},
                                              {"locked": {"B-02": "regressed"}}])
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("locked_findings must map exactly B-01, B-02", p.out)
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("each one is a BLOCKING finding", p.out)
        self.assertEqual(len(self.calls("editorial")), 1)
        self.assertNotEqual(self.state("1"), "APPROVED")

    def test_writer_output_with_research_process_phrases_or_broken_notes_is_rejected(self):
        self.set_scenario({"writer1": [
            {"files": {"draft": self.DRAFT + "\nResta fuori da questo capitolo la guerra.\n"}},
            {"files": {"draft": "La pressione era alta.[^2]\n\n[^2]: Nota numerata male.\n"}}, {}]})
        for needle in ("«Resta fuori»", "numbered 1, 2, 3"):
            p = self.ralph("1")
            self.assertEqual(p.returncode, 1, p.out)
            self.assertIn(needle, p.out)
        self.assertEqual(self.calls("writer2"), [])
        self.approve()

    def test_editor_fails_on_research_process_phrases(self):
        self.set_scenario({"reviewer": {"modify_chapter": "Capitolo 1. Resta fuori da questo capitolo la guerra.\n"}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("phrases about the research process (runner check)", p.out)
        self.assertIn("«Resta fuori»", self.calls("editor")[1]["prompt"])
        self.assertEqual(self.state("1"), "EDITED")

    def test_ratchet_revision_cannot_add_research_process_phrases(self):
        self.blocking_review(ratchet_revise={"patch": {
            "P01": "Come vedremo, nel 1909 la pressione dell'apparato era di circa 200 atmosfere."}})
        p = self.ralph("1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("adds phrases about the research process", p.out)

    # ── reader loop (REG-05) ─────────────────────────
    def reader_manifest(self):
        return self.manifest()["phases"]

    READER = {"gravity": ["alta", "media", "bassa"], "overall": 6}

    def test_the_last_cut_answers_the_reader_and_only_facts_are_checked_after_it(self):
        # REG-24: the subtraction pass has the last word on rhythm.
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER})
        p = self.approve()
        ph, m = self.reader_manifest(), self.manifest()
        self.assertEqual(ph["reader"]["verdict"], "BLOCKING")
        self.assertEqual(ph["reader"]["details"]["scores"]["complessivo"], 6)
        self.assertEqual(ph["editorial"]["details"]["mode"], "cut")
        self.assertLess(ph["editorial"]["details"]["words_after"], ph["editorial"]["details"]["words_before"])
        self.assertEqual(m["lineage"][-1]["by"], "cut")
        self.assertEqual(ph["reader_rescore"]["details"]["scores"]["complessivo"], 8)
        cut = self.calls("editorial")
        self.assertEqual(len(cut), 1)
        self.assertIn("the style and final edit", cut[0]["prompt"])
        self.assertIn("last word on rhythm", cut[0]["prompt"])
        self.assertEqual(self.file("reader_review_1.md").read_text(), self.file("reader_check_1.md").read_text())
        self.assertEqual(self.calls("findings_extract"), [], "the reader's findings are the cut's brief, not a ratchet round")
        counts = {x: len(self.calls(x)) for x in ("adversarial", "editorial_check", "editor", "reviewer",
                                                  "reviewer_verify", "book_light", "reader", "reader_rescore")}
        self.assertEqual(counts, {"adversarial": 1, "editorial_check": 1, "editor": 1, "reviewer": 1,
                                  "reviewer_verify": 0, "book_light": 1, "reader": 1, "reader_rescore": 1})
        self.assertIn("WHAT MAY BLOCK", self.calls("editorial_check")[0]["prompt"])
        # The reader saw only the chapter and the reader profile, and its greeting is gone.
        review = self.file("reader_check_1.md").read_text()
        self.assertNotIn("Capitano", review)
        self.assertIn("Il capitolo si legge.", review)
        self.assertIn("Address no one", self.calls("reader")[0]["prompt"])
        self.assertIn("read by GPT 6.2 Sol", p.out)
        self.assertIn("reader 6 -> 8/10", p.out)
        p = self.ralph("1")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual({x: len(self.calls(x)) for x in counts}, counts, "nothing reruns")

    def test_length_is_never_a_gate(self):
        # Author, REG-91: no word is cut or added to reach a number.
        longer = self.DRAFT + "\nUna frase che al lettore serviva.\n"
        cuts = [{"quote": "Una", "reason": "ripetizione", "loss": "niente"}]
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER,
                           "editorial": {"editorial": longer, "result": {"cuts": cuts}}})
        self.approve()
        self.assertEqual(self.file("chapter_1.md").read_text(), longer)
        d = self.manifest()["phases"]["editorial"]["details"]
        self.assertGreater(d["words_after"], d["words_before"])
        self.assertEqual(d["cuts"], cuts, "what was removed, and why, is on record")
        for phase in ("writer2", "editorial"):
            self.assertIn("field cuts", self.calls(phase)[0]["prompt"])
            self.assertIn("Length is never a reason", self.calls(phase)[0]["prompt"])
        reader = self.calls("reader")[0]["prompt"]
        self.assertIn("length is not yours to judge", reader)
        self.assertNotIn("target in words", reader)
        for phase in ("adversarial", "editor", "reviewer"):
            self.assertIn("the length\n  of the chapter", self.calls(phase)[0]["prompt"], "not a finding")

    def test_only_words_an_earlier_version_had_go_back(self):
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER})
        self.approve()
        text, old = self.file("chapter_1.md").read_text(), rs.split_blocks(self.DRAFT)[-1].strip()
        self.assertNotIn(old, text)
        first = rs.split_blocks(text)[0].strip()
        edit = {"from": "before_last_pass", "old": old, "after": first, "paragraph": True, "why": "regge la chiusa"}

        def restore(**over):
            self.file("restored_1.yaml").write_text(json.dumps({"edits": [{**edit, **over}]}))
            return self.ralph("1", "restore")
        for over, why in (({"old": "Parole nuove."}, "not in the earlier version"), ({"why": ""}, "say why"),
                          ({"after": "Non c'è."}, "0 times, not once"), ({"from": "altro"}, "from is draft")):
            p = restore(**over)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(why, p.out)
            self.assertEqual(self.file("chapter_1.md").read_text(), text)
        writers = len(self.calls("editorial"))
        p = restore()
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.file("chapter_1.md").read_text(), text.replace(first, first + "\n\n" + old))
        self.assertIn("check each one as a new statement", self.calls("editorial_check")[-1]["prompt"])
        self.assertEqual(len(self.calls("editorial")), writers, "no model writes")
        self.assertEqual(self.state("1"), "APPROVED", "its facts are checked")
        checks = len(self.calls("editorial_check"))
        self.assertIn("already back", self.ralph("1", "restore").out)
        self.assertEqual(len(self.calls("editorial_check")), checks)

    def test_a_text_the_author_worked_on_gets_only_proposals(self):
        self.approve("6")
        line = [x for x in self.file("chapter_6.md").read_text().split("\n\n") if not x.startswith(("#", "[^"))][0].strip()
        self.insertion("6", line, "Parole approvate.")
        self.file("restored_6.yaml").write_text(json.dumps({"edits": [
            {"from": "draft", "old": line, "after": "Parole approvate.", "why": "prova"}]}))
        p = self.ralph("6", "restore")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("only proposed to them", p.out)

    def test_a_regression_of_the_last_cut_goes_through_the_ratchet(self):
        block = {"result": {"verdict": "BLOCKING", "blocking": 1}}
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER, "editorial_check": block})
        self.approve()
        self.assertEqual(self.ratchet()["review"], "editorial_check")
        self.assertEqual([x["by"] for x in self.manifest()["lineage"]][-2:], ["cut", "ratchet"])
        self.assertIn("not the most cautious", self.calls("ratchet_revise")[0]["prompt"])
        self.assertEqual(len(self.calls("editor")), 1, "no gate but the factual one after the cut")
        self.assertEqual(len(self.calls("reader_rescore")), 1)

    def test_an_unresolved_regression_of_the_last_cut_stops_and_is_not_retried(self):
        block = {"result": {"verdict": "BLOCKING", "blocking": 1}}
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER, "editorial_check": block,
                           "ratchet_review": {"review_units": {"U1": {"open": ["B-01"]}}}})
        for _ in range(2):
            p = self.ralph("1")
            self.assertEqual(p.returncode, 6, p.out)
            self.assertNotEqual(self.state("1"), "APPROVED")
        self.assertEqual(len(self.calls("editorial_check")), 1)
        self.assertEqual(len(self.calls("ratchet_review")), 1)
        self.assertEqual(self.calls("reader_rescore"), [])

    def test_an_approved_chapter_is_rewritten_from_a_new_structure_on_the_cleared_ledger(self):
        self.blocking_review()
        self.approve()
        n = len(self.calls("researcher"))
        plan = self.file("chapter_1_struttura_validata.md").read_text()
        self.set_scenario({"architect2": {"files": {"validata": plan + "\nUna sola domanda centrale.\n"}},
                           "writer1": {"files": {"draft": self.DRAFT + "\nUn finale nuovo.\n"}}})
        for step in (("architect2", "--force"), ("writer1",), ("writer2",)):
            p = self.ralph("1", *step)
            self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("1"), "EDITED")
        self.approve()
        self.assertEqual(len(self.calls("researcher")), n, "the ratchet corrected and cleared the ledger")
        self.assertEqual(len(self.calls("writer1")), 2)
        self.assertEqual(len(self.calls("adversarial")), 2, "a new text gets a full review")
        self.file("dossier_chapter_1.md").write_text("# Dossier 1\n\nA mano: C01.\n")
        self.assertFalse(rs.Book(self.dir).ledger_cleared("1")[0])

    def old_reader_round(self, **over):
        """A reader round opened through the ratchet, as before 23 December 2026 (chapter 9 holds one)."""
        self.set_scenario({"writer1": {"files": {"draft": self.DRAFT}}, "reader": self.READER,
                           "editorial": [{"exit": 1}, {}], **over})
        self.assertEqual(self.ralph("1").returncode, 1)
        p = self.ralph("1", "ratchet")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.ratchet()["review"], "reader")
        self.assertEqual(sorted(self.ratchet()["findings"]), ["R-01", "R-02"])

    def test_an_open_reader_round_still_closes_with_residual_findings(self):
        self.old_reader_round(ratchet_review=[{"review_units": {"U2": {"open": ["R-02"]}}},
                                              {"review_units": {"U1": {"open": ["R-02"]}}}])
        self.approve()
        ph = self.reader_manifest()
        self.assertEqual(ph["ratchet"]["details"]["residual"], ["R-02"])
        self.assertIn("Reader round closed", self.file("ratchet_report_1.md").read_text())
        self.assertEqual(ph["reader_rescore"]["verdict"], "DONE")

    def test_reader_failure_stops_and_resumes_later(self):
        self.set_scenario({"reader": [{"exit": 3, "error": "ERROR: stream disconnected"}, {"gravity": ["bassa"]}]})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 7, p.out)
        self.assertEqual(self.state("1"), "APPROVED")
        self.assertEqual(self.reader_manifest()["reader"]["status"], "invalid")
        p = self.ralph("1", "reader")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.reader_manifest()["reader"]["verdict"], "PASS")
        self.assertNotIn("reader_rescore", self.reader_manifest())

    def test_opus_reads_when_codex_is_out_of_quota(self):
        self.set_scenario({"reader": [{"exit": 3}, {"gravity": ["bassa"]}]})
        p = self.approve()
        self.assertIn("Codex is out of quota: Opus 5.6 reads", p.out)
        self.assertIn("read by Opus 5.6", self.reader_manifest()["reader"]["details"]["summary"])

    def test_editorial_pass_on_a_cleared_text_the_editor_failed(self):
        # Chapter 1 of the pilot: the ratchet cleared the facts, the Editor failed the reading.
        self.blocking_review(editor=[{"nuf_scores": [0], "result": {"verdict": "FAIL"}}, {}],
                             reader={"gravity": ["alta", "media"]})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("the author decides", p.out)
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.state("1"), "APPROVED")
        self.assertEqual(len(self.calls("reader")), 1)
        self.assertEqual(self.file("reader_review_1.md").read_text(), self.file("reader_check_1.md").read_text())
        self.assertEqual(len(self.calls("editorial_check")), 1)

    def test_a_rewrite_verdict_on_a_cleared_text_goes_to_the_author(self):
        # Chapter 3: the Reviewer found accuracy below 9 on a text the ratchet cleared; after the fix
        # round it still does, so the author decides.
        self.blocking_review(reviewer_verify={"result": {"verdict": "REWRITE", "criteria": BAD_FACTS},
                                              "files": {"rewrite_plan_chapter_1.md": "# Piano\n- F1: cifra.\n"}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("one automatic fix round", p.out)
        self.assertIn("failed again after the automatic fix round", p.out)
        self.assertIn("the author decides", p.out)
        self.assertNotEqual(self.state("1"), "APPROVED")

    # ── automatic fix round after the final check (REG-45) ──
    def test_a_failed_final_check_takes_one_automatic_fix_round(self):
        # The final check found a factual error on a locked text.
        self.blocking_review(reviewer_verify=[{"result": {"verdict": "REWRITE", "criteria": BAD_FACTS}}, {}])
        p = self.approve()
        self.assertIn("one automatic fix round", p.out)
        r = self.ratchet()
        self.assertEqual(r["review"], "reviewer_verify")
        self.assertEqual(sorted(r["findings"]), ["A1", "F1"])
        self.assertEqual(r["findings"]["A1"]["class"], "missing_context")
        self.assertIn("chi era la persona", r["findings"]["A1"]["review_section"])
        extract = self.calls("findings_extract")[-1]["prompt"]
        self.assertIn("review_chapter_1_verifica.md", extract)
        self.assertIn("needed for approval", extract)
        self.assertIn("missing_context", self.calls("ratchet_research")[-1]["prompt"])
        self.assertIn("Reviewer's final-check findings", self.calls("ratchet_research")[-1]["prompt"])
        self.assertIn("automatic fix round", self.calls("ratchet_revise")[-1]["prompt"])
        self.assertIn("automatic fix round", self.calls("ratchet_review")[-1]["prompt"])
        self.assertEqual(len(self.calls("reviewer_verify")), 2)
        self.assertEqual(len(self.calls("editor")), 2, "the Editor checks the fixed text")
        self.assertIn("Automatic fix round", self.file("ratchet_report_1.md").read_text())
        self.assertEqual(self.manifest()["lineage"][-1]["by"], "ratchet")
        n = len(self.calls("reviewer_verify"))
        p = self.ralph("1")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(len(self.calls("reviewer_verify")), n, "nothing reruns")

    def test_a_second_final_check_failure_goes_to_the_author(self):
        fail = {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS}}
        self.blocking_review(reviewer_verify=[fail, fail])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("failed again after the automatic fix round", p.out)
        self.assertEqual(self.state("1"), "FACT_CHECKED")
        self.assertTrue(rs.Book(self.dir).verify_fix_chain("1"))
        self.assertFalse(rs.Book(self.dir).verify_fix_due("1"))
        n = {ph: len(self.calls(ph)) for ph in ("findings_extract", "ratchet_revise", "reviewer_verify")}
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("the author decides", p.out)
        self.assertEqual({ph: len(self.calls(ph)) for ph in n}, n, "no second fix round, no new check")

    def test_a_fix_round_after_the_reader_round_keeps_the_round(self):
        fail = {"result": {"verdict": "REWRITE", "criteria": BAD_FACTS}}
        self.old_reader_round(reviewer_verify=[fail, {}])
        p = self.approve()
        self.assertEqual(len(self.calls("reader")), 1, "no new reader review after the fix")
        self.assertEqual(len(self.calls("reader_rescore")), 1)
        self.assertEqual(self.ratchet()["review"], "reviewer_verify")
        self.assertEqual(self.manifest()["reader_round"]["via"], "verify_fix")
        self.assertIn("reader 6 -> 8/10", p.out)
        self.assertEqual(rs.Book(self.dir).reader_stage("1"), "done")

    def test_editorial_pass_starts_from_the_readers_review(self):
        self.blocking_review()
        self.approve()
        p = self.ralph("1", "editorial")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(self.file("reader_review_1.md").read_text(), self.file("reader_check_1.md").read_text())
        self.assertEqual(self.state("1"), "APPROVED")
        self.assertEqual(rs.Book(self.dir).reader_stage("1"), "review")

    def test_light_pass_block_takes_one_repetition_fix(self):
        # Chapter 6 of the pilot: a repetition of an earlier chapter blocks the text; one targeted fix.
        rep = [{"kind": "opening", "other_chapter": "6", "justified": False}]
        self.set_scenario({"book_light": [{"result": {"verdict": "BLOCKING", "repetitions": rep}}, {}]})
        p = self.approve()
        self.assertIn("REPETITION FIX", p.out)
        fix = self.calls("editorial")
        self.assertEqual(len(fix), 1)
        self.assertIn("book_note.md", fix[0]["prompt"])
        self.assertIn("byte for byte", fix[0]["prompt"])
        self.assertEqual(len(self.calls("editorial_check")), 1)
        self.assertEqual(len(self.calls("book_light")), 2)
        lin = self.manifest()["lineage"]
        self.assertEqual(lin[-1]["by"], "light_fix")
        # The reader reads the fixed, approved text once.
        self.assertEqual(len(self.calls("reader")), 1)
        self.assertEqual(rs.Book(self.dir).reader_stage("1"), "done")

    def test_a_second_light_pass_block_goes_to_the_author(self):
        rep = [{"kind": "ending", "other_chapter": "6", "justified": False}]
        block = {"result": {"verdict": "BLOCKING", "repetitions": rep}}
        self.set_scenario({"book_light": [block, block]})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertIn("again after a repetition fix", p.out)
        self.assertEqual(self.state("1"), "BOOK_REVIEW_BLOCKED")
        self.assertEqual(len(self.calls("editorial")), 1)
        p = self.ralph("1")
        self.assertEqual(p.returncode, 2, p.out)
        self.assertEqual(len(self.calls("editorial")), 1, "no second fix")

    def test_a_repetition_fix_after_the_reader_round_keeps_the_round(self):
        rep = [{"kind": "ending", "other_chapter": "6", "justified": False}]
        self.old_reader_round(book_light=[{}, {"result": {"verdict": "BLOCKING", "repetitions": rep}}, {}])
        p = self.approve()
        self.assertEqual(len(self.calls("reader")), 1, "no new reader review after the fix")
        self.assertEqual(len(self.calls("reader_rescore")), 1)
        self.assertEqual(len(self.calls("editorial")), 2, "the cut that failed, then the repetition fix")
        self.assertEqual(len(self.calls("book_light")), 3)
        self.assertEqual(self.manifest()["reader_round"]["sha"], self.manifest()["lineage"][-2]["sha"])
        self.assertIn("reader 6 -> 8/10", p.out)
        self.assertEqual(rs.Book(self.dir).reader_stage("1"), "done")
        p = self.ralph("1")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertEqual(len(self.calls("reader")) + len(self.calls("reader_rescore")), 2, "nothing reruns")

    def test_parse_reader_review(self):
        colon = ("## Punteggi qualitativi\n\n| Aspetto | Voto |\n|---|---|\n| Incipit e domanda centrale | 6/10 |\n"
                 "| Struttura e orientamento | 5,5/10 |\n| Densità e selezione | 5 / 10 |\n| Ritmo | 6/10 |\n"
                 "| Chiarezza per il non specialista | 7/10 |\n| Voce e prosa | 8/10 |\n| Presenza della persona | 7/10 |\n"
                 "| Conclusione | 6/10 |\n| Complessivo | 6,5/10 |\n\n## Rilievi strutturati\n\n"
                 "1. **Dove** — Incipit, «Il quarto giorno».  \n   **Gravità** — alta.  \n\n"
                 "2. **Dove:** «Altro».  \n   **Gravità:** bassa.\n\n## Da non toccare\n\n1. Gravità: alta\n")
        d = rs.parse_reader_review(colon)
        self.assertEqual(d["scores"]["struttura"], 5.5)
        self.assertEqual(d["scores"]["complessivo"], 6.5)
        self.assertEqual(len(d["scores"]), 9)
        self.assertEqual(d["gravity"], {"alta": 1, "media": 0, "bassa": 1})
        self.assertIn("Il quarto giorno", rs.reader_section(colon, "R-01"))
        self.assertIsNone(rs.reader_section(colon, "R-03"))

    def test_local_paths_are_removed_from_agent_outputs(self):
        def dossier(root):
            return f"# Dossier\n\nOgni affermazione rinvia a [`evidence`](file://{root}/evidence_chapter_1.yaml).\n\n[PUBLIC]\nC01, C02.\n"
        self.set_scenario({"researcher": {"files": {"dossier": dossier(self.dir)}}})
        self.approve()
        text = self.file("dossier_chapter_1.md").read_text()
        self.assertNotIn(str(self.dir), text)
        self.assertIn("](evidence_chapter_1.yaml)", text)
        self.assertEqual(self.manifest()["phases"]["researcher"]["details"]["local_paths_removed"],
                         {"dossier_chapter_1.md": 1})

    def test_a_dropped_note_marker_drops_the_note_and_renumbers(self):
        blocks = ["Uno.[^1] Due.[^2]", "Tre.[^3] Uno ancora.[^1]", "", "[^1]: Nota uno.", "[^2]: Nota due.",
                  "[^3]: Nota tre."]
        blocks[0] = "Uno.[^1] Due, senza nota."
        out, dropped = rs.normalize_notes(blocks)
        self.assertEqual(dropped, ["[^2]: Nota due."])
        self.assertEqual(out[:2], ["Uno.[^1] Due, senza nota.", "Tre.[^2] Uno ancora.[^1]"])
        self.assertEqual(out[3:], ["[^1]: Nota uno.", "", "[^2]: Nota tre."])
        self.assertEqual(rs.check_notes("\n\n".join(b for b in out if b)), [])
        same, none = rs.normalize_notes(["A.[^1]", "[^1]: Nota."])
        self.assertEqual((same, none), (["A.[^1]", "[^1]: Nota."], []))

    def test_notes_check(self):
        self.assertEqual(rs.check_notes("Testo.[^1] Altro.[^2] Ancora.[^1]\n\n[^1]: Uno.\n\n[^2]: Due.\n"), [])
        self.assertEqual(rs.check_notes("Nessuna nota.\n"), [])
        self.assertTrue(rs.check_notes("Testo.[^1]\n"))
        self.assertTrue(rs.check_notes("Testo.\n\n[^1]: Mai citata.\n"))
        self.assertTrue(rs.check_notes("Testo.[^a]\n\n[^a]: Etichetta.\n"))
        self.assertTrue(rs.check_notes("Testo.[^1]\n\n[^1]: Uno.\n\n[^1]: Di nuovo.\n"))
        self.assertTrue(rs.check_notes("Testo.[^1]\n\n[^1]: Uno.[^2]\n"))
        self.assertEqual(rs.body_words("Due parole.[^1]\n\n[^1]: Nota di quattro parole.\n"), 2)
        self.assertEqual([x for _, x in rs.metadiscourse("Le fonti di questo capitolo. Restano fuori i Ming.")],
                         ["questo capitolo", "Restano fuori"])

    def test_ratchet_revision_cannot_touch_a_locked_paragraph(self):
        self.blocking_review(ratchet_revise={"patch": {"P01": "Nel 1909 la pressione era di circa 200 atmosfere.",
                                                       "P02": "Riscritto."}})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("P02 is locked", p.out)
        self.assertEqual(self.paragraphs(), rs.split_blocks(self.DRAFT))

    def test_ratchet_research_cannot_change_a_locked_claim(self):
        bad = MOCK.read_text().split('EVIDENCE = """')[1].split('"""')[0].replace(
            "circa 175 atmosfere", "circa 200 atmosfere").replace("fonte tarda", "fonte tarda e incerta")
        self.blocking_review(ratchet_research={"files": {"evidence": bad}},
                             adversarial=[{"result": {"verdict": "BLOCKING", "blocking": 1, "invalidated_claims": [
                                 {"claim_id": "C01", "reason": "la fonte dice 200"}]}, "findings": self.FINDINGS[:1]}])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("locked claims were changed", p.out)
        self.assertIn("C02", p.out)

    def test_invalidated_claim_must_be_corrected_in_the_ratchet(self):
        self.blocking_review(ratchet_research=[{}, {"files": {"evidence": MOCK.read_text().split(
            'EVIDENCE = """')[1].split('"""')[0].replace("circa 175 atmosfere", "circa 200 atmosfere")}}])
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("returned unchanged", p.out)
        self.approve()
        self.assertEqual(len(self.calls("ratchet_research")), 2)

    def test_findings_must_quote_the_chapter(self):
        wrong = [dict(self.FINDINGS[0], quote="una frase che nel capitolo non esiste affatto"), self.FINDINGS[1]]
        self.blocking_review(adversarial={"result": {"verdict": "BLOCKING", "blocking": 2, "invalidated_claims": [
            {"claim_id": "C01", "reason": "la fonte dice 200"}]}, "findings": wrong})
        p = self.ralph("1")
        self.assertEqual(p.returncode, 1, p.out)
        self.assertIn("quote is not in paragraphs P01", p.out)
        self.assertEqual(self.calls("ratchet_revise"), [])

    def test_prose_review_without_findings_is_extracted_first(self):
        self.blocking_review()
        for phase in ("researcher", "architect2", "writer"):
            self.assertEqual(self.ralph("1", phase).returncode, 0)
        p = self.ralph("1", "adversarial")
        self.assertEqual(p.returncode, 5, p.out)
        manifest = self.dir / ".ralph" / "chapter_1" / "manifest.json"
        m = json.loads(manifest.read_text())
        del m["phases"]["adversarial"]["details"]["findings"]  # a review written before structured findings
        manifest.write_text(json.dumps(m))
        self.approve()
        self.assertEqual(len(self.calls("findings_extract")), 1)
        self.assertEqual(len(self.calls("writer1")), 1)

    # ── P1.11 preface voice, P1.12 pilot gate ──────────────────────────────
    def without_the_start_of_the_others(self):
        reg = self.file("REGISTRO_DECISIONI.md")
        reg.write_text("\n".join(x for x in reg.read_text().split("\n") if not x.startswith("| REG-69 ")))

    def test_pilot_gate_and_preface_voice(self):
        self.without_the_start_of_the_others()
        p = self.ralph("3", "researcher")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("pilot", p.out)
        for ch in ("1", "6"):
            self.approve(ch)
        self.assertEqual(self.ralph("13").returncode, 0)
        self.assertEqual(self.ralph("13", "author_ok").returncode, 0)
        self.assertNotEqual(self.ralph("3", "researcher").returncode, 0, "approval alone does not authorise")
        hashes = self.ralph("pilot_status").out
        lines = [l for l in hashes.splitlines() if l.startswith("- chapter_")]
        review = self.file("PILOT_REVIEW.md")
        text = review.read_text().replace("**Esito:** IN ATTESA", "**Esito:** AUTORIZZATO")
        text = re.sub(r"^- chapter_(1|6|13)\.md:.*$", lambda m: next(l.split("  (")[0] for l in lines
                      if l.startswith(f"- chapter_{m.group(1)}.md")), text, flags=re.M)
        review.write_text(text)
        self.assertEqual(self.ralph("3", "researcher").returncode, 0, self.ralph("3", "status").out)
        self.approve("prefazione")
        prompt = self.calls("writer1", "prefazione")[0]["prompt"]
        log = Path(str(self.scenario) + ".calls.jsonl").read_text().splitlines()
        steps = [x for x in map(json.loads, log) if x["chapter"] == "prefazione" and not x["phase"].startswith("reader")]
        self.assertGreater(len(steps), 5)
        for x in steps:
            self.assertIn("THIS TEXT IS THE PREFACE", x["prompt"], x["phase"])
        self.assertNotIn("THIS TEXT IS THE PREFACE", self.calls("writer1", "1")[0]["prompt"])
        self.assertIn("preface exception", prompt)
        self.assertNotIn('persona "Lo storico narratore" of', prompt)
        self.assertIn('persona "Lo storico narratore" of', self.calls("writer1", "1")[0]["prompt"])
        g = self.file("chapter_6.md")
        g.write_text(g.read_text() + "\nModifica.\n")
        p = self.ralph("3", "architect2")
        self.assertNotEqual(p.returncode, 0, "a pilot changed after the review closes the gate again")

    def test_a_plan_adds_the_sources_it_needs_and_changes_no_other(self):
        self.assertEqual(self.ralph("1", "researcher").returncode, 0)
        plan = self.file("chapter_1_struttura.md").read_text().replace(
            "**Stato struttura:** SCAFFOLDED", "**Stato struttura:** RESEARCH_VALIDATED") + (
            "\n- Una palla di bronzo ◊ (C01).\n\n**Sopravvivenza:** sì.\n**Sostituibilità:** no.\n**Specificità:** niente.\n\n"
            "**Controfattuale:** OMETTERE — sterile.\n")
        self.set_scenario({"architect2": {"files": {"validata": plan}},
                           "plan_sources": [{"leave_marks": True}, {"claim": "C01"}, {}]})
        self.assertEqual(self.ralph("1", "architect2").returncode, 0)
        ledger, saved = self.file("evidence_chapter_1.yaml").read_text(), self.file("chapter_1_struttura_validata.md").read_text()
        for why in ("still has details marked", "evidence ledger invalid"):
            p = self.ralph("1", "sources")
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(why, p.out)
            self.assertEqual(self.file("evidence_chapter_1.yaml").read_text(), ledger)
            self.assertEqual(self.file("chapter_1_struttura_validata.md").read_text(), saved)
        p = self.ralph("1", "sources")
        self.assertEqual(p.returncode, 0, p.out)
        self.assertTrue(self.file("evidence_chapter_1.yaml").read_text().startswith(ledger.rstrip("\n")), "additions only")
        self.assertIn("C90", self.file("evidence_chapter_1.yaml").read_text())
        plans = len(self.calls("architect2"))
        self.approve()
        self.assertEqual(len(self.calls("architect2")), plans, "the plan stays current")
        self.assertIn("no detail outside", self.ralph("1", "sources").out)

    def test_a_chapter_the_author_started_opens_alone(self):
        book = rs.Book(self.dir)
        for ch in ("2", "3", "4", "5", "15"):
            self.assertTrue(book.pilot_check(ch)[0], ch)
        for ch in ("0", "16", "prefazione"):
            self.assertIn("written last", book.pilot_check(ch)[1])
        for n in range(1, 16):
            self.file(f"chapter_{n}.md").write_text("Testo.\n")
        self.assertTrue(book.pilot_check("0")[0])
        self.without_the_start_of_the_others()
        self.assertTrue(book.pilot_check("2")[0])
        for ch in ("3", "4", "5", "0", "prefazione"):
            self.assertFalse(book.pilot_check(ch)[0], ch)
        self.assertEqual(self.ralph("2", "researcher").returncode, 0)
        reg = self.file("REGISTRO_DECISIONI.md")
        text = reg.read_text()
        row = next(x for x in text.splitlines() if x.startswith("| REG-64 "))
        for other in ("", row.replace("APPROVATA DALL'AUTORE", "DELEGATA"), row.replace("| Capitolo 2 |", "| Libro |")):
            reg.write_text(text.replace(row, other))
            self.assertFalse(book.pilot_check("2")[0], other[:60])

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

    def test_known_corrections_close_before_a_release(self):
        path = self.file("CORREZIONI_APERTE.md")
        row = "| 1 | «testo» | proposta | perché | {} |\n"
        book = rs.Book(self.dir)
        for outcome, said in (("APERTA", "is still open"), ("", "no valid outcome"), ("RESPINTA", "no valid outcome"),
                              ("RESPINTA: è la data tradizionale", None), ("APPLICATA: 24/12/2026", None)):
            path.write_text("| Capitolo | Testo | Proposta | Perché | Esito |\n|---|---|---|---|---|\n" + row.format(outcome))
            left = book.open_corrections()
            self.assertEqual(len(left), 1 if said else 0, outcome)
            self.assertEqual([x for x in left if x not in book.release_problems()], [])
            if said:
                self.assertIn(said, left[0])
        path.unlink()
        self.assertIn("missing CORREZIONI_APERTE.md", book.release_problems())


if __name__ == "__main__":
    unittest.main()

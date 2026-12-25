#!/usr/bin/env python3
"""Mock agent for the ralph.sh tests: no model, no network.

ralph.sh calls this instead of a model CLI when RALPH_AGENT_MOCK points here.
By default it behaves like a well-behaved agent: it writes every artifact the
phase needs and a valid JSON result. A scenario file (RALPH_MOCK_SCENARIO)
overrides behaviour per phase, one step per call:

    {"editor": [{"result": {"verdict": "PASS"}, "nuf_scores": [0.5]}, {}],
     "1:reviewer": {"modify_chapter": "new text", "result": {...}}}

Step keys:
    exit            exit code of the agent (default 0)
    error           reader: what a failing reader prints (default: a usage limit, which Opus covers for)
    files           {artifact_key: content or null}; null means "do not write it"
    result          dict merged into the default result (one level deep); null = no result file
    nuf_scores      scores given to the blocking NUFs, cycled (editor)
    modify_chapter  new content written to chapter_<id>.md (reviewer)
    findings        BLOCKING findings of the adversarial result (default: one per blocking count,
                    on paragraphs P01, P02..., tying the invalidated claims to the first)
    patch           ratchet_revise: {paragraph id: new text}; default appends " (rivisto)" to every
                    paragraph of every unit
    review_units    ratchet_review: {unit id: {"open": [finding ids], "new_blocking": true}};
                    default closes every finding with no new blocking problem
    proposals       reviewer: false = no «Proposte per l'autore» section in the review (default: present)
    editorial       editorial: new chapter text (default: the approved text, shortened, with one footnote;
                    in the last subtraction pass, the text without its last paragraph)
    locked          editorial_check: {finding id: kept | cut | regressed} (default: every one kept)
    sleep           seconds to wait before acting
Every call is appended to <scenario>.calls.jsonl with the prompt text.
"""
import fcntl
import json
import os
import re
import sys
import time
from pathlib import Path

BOOK = Path(os.environ["RALPH_BOOK_DIR"])
sys.path.insert(0, str(BOOK))
import ralph_state as rs  # noqa: E402

PHASE = os.environ["RALPH_PHASE"]
CH = os.environ["RALPH_CHAPTER"]
RESULT = Path(os.environ["RALPH_RESULT_FILE"])
INPUT_SHA = os.environ["RALPH_INPUT_SHA"]
SCENARIO = os.environ.get("RALPH_MOCK_SCENARIO", "")

EVIDENCE = """- claim_id: C01
  claim: "Nel 1909 la pressione dell'apparato era di circa 175 atmosfere."
  claim_type: numero
  sources:
    - ref: "Fonte primaria di prova, 1909"
      type: primaria
      temporal_proximity: coeva
      independence: indipendente
      locator: "p. 1"
      access: aperta
  confidence: alta
  historiographical_status: consenso
  narrative_label: documentato
  narrative_usage: "come fatto"
  limitations: "nessuna"
  supports_hypotheses: [H1]
  challenges_hypotheses: []
  verification_status: verificato
- claim_id: C02
  claim: "La tradizione attribuisce la scelta alla persona."
  claim_type: attribuzione
  sources:
    - ref: "Cronaca di prova, due secoli dopo"
      type: secondaria
      temporal_proximity: "200 anni dopo"
      independence: indipendente
      locator: "cap. 2"
      access: non_aperta
  confidence: media
  historiographical_status: contesa
  narrative_label: tradizione
  narrative_usage: "solo come tradizione dichiarata"
  limitations: "fonte tarda"
  supports_hypotheses: []
  challenges_hypotheses: [H1]
  verification_status: da_verificare
"""


def next_step():
    if not SCENARIO:
        return {}, []
    scen = json.loads(Path(SCENARIO).read_text(encoding="utf-8"))
    key = f"{CH}:{PHASE}" if f"{CH}:{PHASE}" in scen else PHASE
    with open(SCENARIO + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        log = Path(SCENARIO + ".calls.jsonl")
        calls = [json.loads(l) for l in log.read_text().splitlines()] if log.is_file() else []
        n = sum(1 for c in calls if c["key"] == key)
        prompt = Path(os.environ["RALPH_PROMPT_FILE"]).read_text(encoding="utf-8")
        with log.open("a") as f:
            f.write(json.dumps({"key": key, "chapter": CH, "phase": PHASE, "prompt": prompt}) + "\n")
    steps = scen.get(key, {})
    if isinstance(steps, list):
        step = steps[n] if n < len(steps) else (steps[-1] if steps else {})
    else:
        step = steps
    return step, calls


def default_findings(p, count, invalidated):
    blocks = rs.split_blocks(p["chapter"].read_text(encoding="utf-8"))
    out = []
    for k in range(count):
        pid = rs.para_id(k % len(blocks) + 1)
        out.append({"id": f"B-{k + 1:02d}", "kind": "FACT", "severity": "P0", "class": "manuscript_error",
                    "claim_ids": list(invalidated) if k == 0 else [], "paragraphs": [pid],
                    "quote": blocks[k % len(blocks)][:30], "problem": "rilievo di prova", "fix": "correzione minima"})
    return out


def reader_review(gravities, overall):
    """A reader's review in the shape the independent reader writes (numbered findings)."""
    text = Path(os.environ["RALPH_READER_DIR"], "capitolo.md").read_text(encoding="utf-8")
    blocks = [b for b in rs.split_blocks(text) if not b.startswith("#") and not b.startswith("[^")]
    names = ["Incipit e domanda centrale", "Struttura e orientamento", "Densità e selezione delle informazioni",
             "Ritmo", "Chiarezza per il non specialista", "Voce e prosa", "Presenza della persona", "Conclusione",
             "Complessivo"]
    out = ["## Giudizio d'insieme", "", "Capitano, il capitolo si legge.", "", "## Punteggi qualitativi", ""]
    out += [f"- **{n} — {overall}/10.** Motivo." for n in names]
    out += ["", "## Rilievi strutturati", ""]
    for k, g in enumerate(gravities, start=1):
        b = blocks[(k - 1) % len(blocks)]
        out += [f"{k}. **Dove:** sezione, «{b[:25]}».  ", f"   **Gravità:** {g}.  ",
                "   **Problema per il lettore:** si perde.  ", "   **Azione proposta:** spostare in nota.  ",
                "   **Da preservare:** il fatto.", ""]
    out += ["## Da non toccare", "", "- «la prima frase».", "", "## Lunghezza", "", "Circa 100 parole."]
    return "\n".join(out) + "\n"


def merge(base, over):
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k] = dict(base[k], **v)
        else:
            base[k] = v
    return base


def main():
    step, _ = next_step()
    time.sleep(step.get("sleep", 0))
    book = rs.Book(BOOK)
    p = book.paths(CH)
    files, result = {}, {"schema_version": 1, "chapter": CH, "phase": PHASE, "input_sha256": INPUT_SHA}

    if PHASE in ("reader", "reader_rescore"):
        if step.get("exit"):
            print(step.get("error", "ERROR: You've hit your usage limit."))
            return step["exit"]
        default = ["bassa"]
        Path(os.environ["RALPH_READER_OUT"]).write_text(
            reader_review(step.get("gravity", default), step.get("overall", 7 if PHASE == "reader" else 8)),
            encoding="utf-8")
        print(f"mock {PHASE} chapter {CH} done")
        return 0

    if PHASE == "plan_sources":   # new entries for the marked details of the plan
        item = dict(rs.yaml.safe_load(p["evidence"].read_text(encoding="utf-8"))[0], claim_id=step.get("claim", "C90"))
        p["plan_claims"].write_text(rs.yaml.safe_dump([item], allow_unicode=True), encoding="utf-8")
        plan = p["validata"].read_text(encoding="utf-8")
        p["validata"].write_text(plan if step.get("leave_marks") else plan.replace("◊", "(C90)"), encoding="utf-8")
        return 0

    if PHASE.startswith("passages_"):   # trial passages: plain files, no tracked result
        folder = BOOK / ".ralph" / f"chapter_{CH}" / "passages"
        if PHASE == "passages_analysis":
            if not step.get("silent"):
                (folder / "analysis.md").write_text("Un'analisi.\n", encoding="utf-8")
        elif PHASE == "passages_sources":
            if "claim" in step:   # one more entry in the format of the ledger, under the id the scenario gives
                item = dict(rs.yaml.safe_load(p["evidence"].read_text(encoding="utf-8"))[0], claim_id=step["claim"])
                item.update(step.get("fields", {}))
                (folder / "claims.yaml").write_text(rs.yaml.safe_dump([item], allow_unicode=True), encoding="utf-8")
            if step.get("touch_ledger"):
                p["evidence"].write_text(p["evidence"].read_text(encoding="utf-8") + "# altro\n", encoding="utf-8")
        elif PHASE == "passages_write":
            (folder / "A.md").write_text("AFTER: P01\nSEAM: none\n\nUna prova.\n", encoding="utf-8")
        else:
            (folder / "check.md").write_text(step.get("check", "BLOCKING: 0\n"), encoding="utf-8")
        if step.get("touch_chapter"):
            p["chapter"].write_text("altro\n", encoding="utf-8")
        return 0

    if PHASE == "architect":
        files["struttura"] = (f"# Struttura {CH}\n\n**Stato struttura:** SCAFFOLDED\n\n"
                              "utility(factual) [BLOCCANTE]: fatto\nutility(understanding) [BLOCCANTE]: capire\n"
                              "utility(narrative) [QUALITATIVO, non bloccante]: tono\n")
        result["verdict"] = "DONE"
    elif PHASE == "researcher":
        files["dossier"] = f"# Dossier {CH}\n\n[PUBLIC]\nC01, C02.\n"
        files["evidence"] = EVIDENCE
        result["verdict"] = "DONE"
    elif PHASE == "architect2":
        text = p["struttura"].read_text(encoding="utf-8").replace(
            "**Stato struttura:** SCAFFOLDED", "**Stato struttura:** RESEARCH_VALIDATED")
        files["validata"] = text + "\n## Revisione dopo la ricerca\n- H1 diventa FINDING (C01, C02).\n\n**Sopravvivenza:** sì, lo dicono i documenti.\n**Sostituibilità:** non si può sapere.\n**Specificità:** niente che si possa dimostrare.\n\n**Controfattuale:** OMETTERE — ipotesi sterile.\n"
        result["verdict"] = "DONE"
    elif PHASE == "writer1":
        dossier_line = re.sub(r"C(\d\d)", r"prova \1", p["dossier"].read_text(encoding="utf-8").splitlines()[-1])
        files["draft"] = (f"Capitolo {CH}. Nel 1909 la variazione fu di -10 per cento rispetto all'anno prima.\n"
                          f"Dal dossier: {dossier_line}\n")
        result["verdict"] = "DONE"
    elif PHASE == "writer2":
        files["chapter"] = p["draft"].read_text(encoding="utf-8")
        files["glossary_entry"] = f"**linea** — termine del capitolo {CH}."
        result["verdict"] = "DONE"
    elif PHASE == "adversarial":
        files["adversarial"] = f"# Revisione avversaria {CH}\n\nNessun rilievo.\n"
        result.update(verdict="PASS", blocking=0, advisory=0,
                      findings_by_class={c: 0 for c in rs.ADVERSARIAL_CLASSES},
                      sources_checked=["C01"], inaccessible_sources=[], invalidated_claims=[])
        over = step.get("result") or {}
        if over.get("blocking") and "findings" not in over:
            step.setdefault("result", {})["findings"] = step.get("findings") or default_findings(
                p, over["blocking"], [i["claim_id"] for i in over.get("invalidated_claims", [])])
        fs = (step.get("result") or {}).get("findings") or []
        if fs:  # the prose review: one section per finding, with a detail the summary leaves out
            files["adversarial"] = f"# Revisione avversaria {CH}\n\n## Rilievi BLOCKING\n\n" + "".join(
                f"### {f['id']} · {', '.join(f['claim_ids'])} · {f['class']} · BLOCKING\n\n**Problema.** "
                f"{f['problem']}. Dettaglio completo di {f['id']} che il sommario omette.\n\n" for f in fs) + \
                "## Rilievi ADVISORY\n\nNessuno.\n"
    elif PHASE == "editorial":
        blocks = rs.split_blocks(p["chapter"].read_text(encoding="utf-8"))
        mode = json.loads(book.pending_path(CH, PHASE).read_text(encoding="utf-8")).get("mode")
        half = " ".join(blocks[0].split()[:len(blocks[0].split()) // 2]) + ".\n"
        files["chapter"] = step.get("editorial") or (
            ("\n\n".join(blocks[:-1]) + "\n" if len(blocks) > 1 else half) if mode == "cut" else
            "## Una sezione titolata\n\n" + "\n\n".join(b.split(". ")[0] + "." for b in blocks)
            + "[^1]\n\n[^1]: Il dettaglio spostato in nota, dal registro.\n")
        result["verdict"] = "DONE"
    elif PHASE == "editorial_check":
        locked = json.loads(p["locked_findings"].read_text(encoding="utf-8"))
        judged = {f["id"]: (step.get("locked") or {}).get(f["id"], "kept") for f in locked["findings"]}
        files["editorial_check"] = f"# Controllo delle regressioni {CH}\n\nNessuna regressione.\n"
        result.update(verdict="PASS", blocking=0, advisory=0, locked_findings=judged,
                      findings_by_class={c: 0 for c in rs.ADVERSARIAL_CLASSES},
                      sources_checked=["C01"], inaccessible_sources=[], invalidated_claims=[])
        over = step.get("result") or {}
        if over.get("blocking") and "findings" not in over:
            fs = step.get("findings") or default_findings(p, over["blocking"], [])
            step.setdefault("result", {})["findings"] = fs
            files["editorial_check"] = f"# Controllo delle regressioni {CH}\n\n" + "".join(
                f"### {f['id']} · {f['class']} · BLOCKING\n\n**Problema.** {f['problem']}. Regressione di "
                f"{f['id']} rispetto al testo approvato.\n\n" for f in fs)
    elif PHASE == "findings_extract":
        pending = json.loads(book.pending_path(CH, PHASE).read_text(encoding="utf-8"))
        count = pending["expect_findings"] if pending["expect_findings"] is not None else 2
        fs = step.get("findings") or default_findings(p, count, pending["invalidated"])
        if pending.get("source") == "reader" and not step.get("findings"):
            for k, f in enumerate(fs, start=1):
                f.update(id=f"R-{k:02d}", **{"class": "reader"})
        if pending.get("source") == "reviewer_verify" and not step.get("findings"):
            for f, (fid, cls) in zip(fs, [("A1", "missing_context"), ("F1", "manuscript_error")]):
                f.update(id=fid, **{"class": cls})
        files["findings"] = json.dumps({"findings": fs})
        result["verdict"] = "DONE"
    elif PHASE == "ratchet_research":
        result["verdict"] = "DONE"
    elif PHASE == "ratchet_revise":
        units = json.loads(p["units"].read_text(encoding="utf-8"))["units"]
        files["patch"] = json.dumps(step.get("patch") or {
            para["id"]: para["current"] + " (rivisto)" for u in units for para in u["paragraphs"]})
        result["verdict"] = "DONE"
    elif PHASE == "ratchet_review":
        units = json.loads(p["units"].read_text(encoding="utf-8"))["units"]
        plan = step.get("review_units", {})
        out = []
        for u in units:
            how = plan.get(u["unit"], {})
            new = []
            if how.get("new_blocking"):
                para = u["paragraphs"][0]
                new.append({"paragraphs": [para["id"]], "quote": para["proposed"][:30], "class": "manuscript_error",
                            "claim_ids": [], "problem": "nuovo errore introdotto dalla revisione"})
            out.append({"unit": u["unit"], "new_blocking": new,
                        "findings": {f["id"]: "open" if f["id"] in how.get("open", []) else "closed"
                                     for f in u["findings"]}})
        files["ratchet_notes"] = f"Rilettura mirata del capitolo {CH}.\n" + "".join(
            f"{u['unit']}: {fid} resta aperto, perché manca il punto preciso indicato dalla rilettura.\n"
            for u in units for fid in plan.get(u["unit"], {}).get("open", []))
        result.update(verdict="DONE", units=out)
    elif PHASE == "editor":
        nufs = rs.parse_nufs(p["validata"])
        scores = step.get("nuf_scores", [1])
        out, k = [], 0
        for n in nufs:
            if n["blocking"]:
                out.append({"id": n["id"], "category": n["category"], "score": scores[k % len(scores)], "note": "ok"})
                k += 1
            else:
                out.append({"id": n["id"], "category": n["category"], "score": None, "note": "ok"})
        result.update(verdict="PASS", factual_gates={g: 0 for g in rs.EDITOR_GATES}, nufs=out)
    elif PHASE in ("reviewer", "reviewer_verify"):
        files["review_verify" if PHASE == "reviewer_verify" else "review"] = f"# Review {CH}\n" + (
            "\n## Proposte per l'autore\n\n- «una frase» -> «un'altra frase»: più chiara.\n\n"
            "**A1.** (serve un claim)\n- **Testo:** «una frase»\n- **Proposta:** «chi era la persona»\n"
            if step.get("proposals", True) else "")
        files["index_entry"] = f"### Capitolo {CH}\n- Claim centrali: C01\n"
        result.update(mode="VERIFY" if PHASE == "reviewer_verify" else "EDIT", verdict="PASS",
                      criteria={k: "soddisfatto" for k in rs.REVIEW_CRITERIA})
    elif PHASE == "book_light":
        files["ledger_entry"] = (f"| {CH} | inchiesta | documento | cronologica | una vita | documento | APPROVATO |\n"
                                 f"## Capitolo {CH}\n- **Architettura usata:** inchiesta\n")
        files["book_note"] = f"Nota sul capitolo {CH}.\n"
        result.update(verdict="PASS", repetitions=[])
    elif PHASE == "book_review":
        pending = json.loads(book.pending_path("book", "book_review").read_text(encoding="utf-8"))
        files["global_note"] = "Revisione globale di prova.\n"
        result["chapters"] = {c: "PASS" for c in pending["inputs"]}
    write_result = not ("result" in step and step["result"] is None)
    if write_result:
        merge(result, step.get("result", {}))
    if PHASE == "editor" and result.get("verdict") == "FAIL":
        files["feedback"] = f"Feedback for chapter {CH}: fix the gates.\n"

    files.update(step.get("files", {}))
    if "modify_chapter" in step:
        files["chapter"] = step["modify_chapter"]
    for key, content in files.items():
        if content is None:
            continue
        target = p[key] if key in p else BOOK / key
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    if write_result:
        RESULT.parent.mkdir(parents=True, exist_ok=True)
        RESULT.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    print(f"mock {PHASE} chapter {CH} done")
    return step.get("exit", 0)


if __name__ == "__main__":
    sys.exit(main())

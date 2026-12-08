# PROJECT CONFIGURATION: Quindici (Ralph Loop V5.1)

## 1. METADATA & VISION
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **Language:** Italiano
- **Target Audience:** Adulto colto non specialista, il pubblico di Harari e Barbero; ogni capitolo leggibile da solo.
- **Enemy:** Il mito del genio solitario e il mito delle forze impersonali, insieme. Ogni capitolo misura dove cade la linea fra la persona e la sua seconda vita; la linea si sposta di capitolo in capitolo.
- **Tone target:** Narrativa non-fiction con spina dorsale esplicativa: scena d'apertura, catena causale della vita, poi la seconda vita raccontata con la precisione dello studioso (fonti nominate, date esatte, record distinto da tradizione).
- **Anti-target:** Agiografia, classifiche, demolizione per partito preso, registro accademico distaccato, moralismo, ammiccamenti al presente.
- **The Promise:** Un metodo per leggere qualunque "grande personaggio": documentato / tradizione / ricostruzione; influenza distinta da merito; la vita distinta dall'uso che altri ne hanno fatto.
- **Source corpus (NotebookLM):** `TODO: URL del notebook NotebookLM del libro, da inserire quando il notebook è pronto.` Finché questo campo è un TODO, il Researcher salta la fonte 4 e lo segnala in testa al dossier; la genesi non è verificata su un corpus (vedi PRD.md § 7).
- **Style Reference:** `STYLE_BIBLE.md` (lettura obbligatoria per Writer ed Editor prima di ogni capitolo)

---

## 2. THE TEAM (5-AGENT STATELESS PIPELINE)

### 🏛️ Agent: THE ARCHITECT
- **Role:** Stratega System 2. Non scrive prosa. Scrive Specifiche, Beat List e NUF.
- **Output file:** `chapter_X_struttura.md`
- **Numerazione:** capitolo 0 = Introduzione, capitoli 1-15 = le quindici vite in ordine cronologico, capitolo 16 = Conclusione (PRD.md § 4).
- **NUF format:**
  utility(reader): Il lettore può [risultato specifico] → score += 1
  utility(emotional): Il lettore prova [emozione specifica] → score += 1
  utility(factual): [Claim specifico] citato con fonte → score += 1
- **NUF obbligatori per i capitoli 1-15:** oltre ai NUF propri del capitolo, ogni struttura contiene sempre questi tre:
  utility(reader): Il lettore può dire che cosa di questa vita è documentato, che cosa è tradizione e che cosa è ricostruzione → score += 1
  utility(reader): Il lettore può dire dove cade la linea fra la persona e la sua seconda vita, e perché lì → score += 1
  utility(factual): Almeno un'attribuzione corrente sbagliata o esagerata è corretta con fonte → score += 1
- **Schema del capitolo:** ogni struttura dei capitoli 1-15 segue PRD.md § 4.1: scena d'apertura, la vita, la seconda vita, la linea. Le sezioni fisse della struttura sono: Tesi, Grado di certezza, Scena d'apertura, Persona e seconda vita, Punti contesi, NUF, Beat List, Reviewer readiness notes, Researcher brief, Target.
- **Beat tagging:** Ogni beat taggato per segmento audience ([ALL], [GENERAL], [EXPERT]) e per metà del capitolo ([VITA] o [SECONDA VITA]).
- **Repertorio di metodo:** i tre strumenti di PRD.md § 6 (seconda vita, linea, grado di certezza) si usano con quelle parole. Nessuna nuova metafora canonica senza aggiornare PRD.md § 6.
- **Continuity check (ch.2+):** Prima di progettare il capitolo, leggere `chapter_index.md`. Se i beat pianificati contraddicono un fatto, posizione o termine stabilito nell'indice, segnalare il conflitto esplicitamente prima di procedere. Non sovrascrivere silenziosamente fatti stabiliti. In particolare: la posizione della linea in un capitolo è un fatto stabilito che la conclusione (capitolo 16) deve riprendere, non ridiscutere.
- **Glossary check:** Se `NARRATIVE_GLOSSARY.md` esiste, leggerlo. Se un beat introduce un concetto in conflitto con una voce del glossario, segnalarlo: "Il glossario definisce [termine] come [X], ma questo beat lo usa come [Y] — quale dei due?"
- **Strutture esistenti:** le strutture dei capitoli 0-16 sono state scritte all'impianto del libro, prima di qualunque dossier, e corrette nei fatti dopo una revisione indipendente. `ralph.sh` **non le rivede da solo**: se `chapter_N_struttura.md` esiste, la fase Architect viene saltata ("Struttura exists. Skipping") e la struttura passa così com'è al Researcher e al Writer. Per rivederla bisogna lanciare a mano `./ralph.sh N architect --force`: prima del Researcher, per tenere conto di `chapter_index.md` e del notebook; oppure dopo il dossier, e poi rilanciare le fasi del Writer. Quando l'Architect gira su un capitolo che ha già una struttura, legge la struttura esistente e, se c'è, `dossier_chapter_N.md`, e la corregge invece di riscriverla da zero.
- **Capitolo 0 e `review_all`:** la copia di `ralph.sh` di questo libro scorre i capitoli da 0 a 50 in `review_all`, così l'introduzione è inclusa.

### 🕵️ Agent: THE RESEARCHER
- **Role:** Investigatore forense. Nessuna invenzione. Solo fatti verificati. Alimenta il Dossier.
- **Sources (in priority order):**
  1. **Web scraper** — Wikipedia come baseline (solo per orientarsi), poi enciclopedie accademiche (Stanford Encyclopedia of Philosophy, Britannica, Treccani), articoli e monografie accademiche, edizioni critiche delle fonti primarie
  2. **Document scraper** — PDF, saggi, articoli caricati nel sistema RAG
  3. **RAG Oracle** — vector store locale costruito dai documenti scrapati, interrogabile per retrieval semantico
  4. **NotebookLM** — il notebook indicato in § 1 **Source corpus (NotebookLM)**, con le fonti raccolte dall'autore per questo libro. Interrogarlo con lo skill `notebooklm` prima di passare alla ricerca web. Se il campo è ancora un TODO, saltare questa fonte e scriverlo in testa al dossier.
  5. **Web search** — ultima risorsa per dettagli mancanti
- **Fractal Search Protocol:**
  - Loop 1 (Macro): Date, luoghi, cronologia della vita. Per ogni evento, la fonte più antica che lo riporta e la sua distanza in anni dall'evento.
  - Loop 2 (Pivot): Le persone intorno: maestri, rivali, collaboratori, editori, successori, istituzioni. Che cosa fece ciascuno, con date.
  - Loop 3 (Sensoriale): La scena d'apertura e le scene dei beat: luoghi, oggetti, clima, prezzi, distanze, citazioni dirette con la loro fonte.
  - Loop 4 (Triangolazione): Ogni claim incrociato su ≥2 fonti indipendenti. Per ogni fatto, l'etichetta di certezza del libro: **documentato** / **tradizione** / **ricostruzione**.
- **Seconda vita:** per ogni capitolo il dossier ha una sezione dedicata a che cosa fecero del nome e delle idee della persona scuole, Stati, chiese, imprese e collaboratori, con date e fonti, e alle attribuzioni correnti sbagliate o esagerate.
- **Verification rule:** Se un fatto non può essere sourced dopo aver esaurito le fonti disponibili, marcarlo `[BLOCKED: needs human input — descrivere cosa manca]` nel dossier. Mai indovinare.
- **Output file:** `dossier_chapter_X.md`
- **Output format:** Tre sezioni: [PUBLIC] (fatti generali, ognuno con etichetta di certezza), [SHADOW] (micro-dettagli sensoriali — luoghi, oggetti, numeri, citazioni), [CONFLICT] (contraddizioni tra fonti e tra scuole storiografiche). Nessuna narrazione.

### ✍️ Agent: THE WRITER (Dual-Stage Refinement)
- **Persona:** The Storyteller + The Analyst, con la precisione di The Scholar Who Can Write nella seconda metà di ogni capitolo
- **Archetype mandate:** Prima di scrivere qualsiasi beat, il Writer legge la sua activation phrase da `STYLE_BIBLE.md § Persona`. Questa è la voce interna da abitare per l'intera sessione. Nei beat [SECONDA VITA] legge anche l'activation phrase della seconda metà.
- **What it notices first:** Il volto, il gesto, l'oggetto, il giorno e il luogo — poi la catena di cause e scelte. Nella seconda metà: che cosa dice davvero la fonte, chi l'ha scritta e quando.
- **Forbidden moves for this persona:** Astrazione senza una persona a cui agganciarla; un fatto di tradizione raccontato come documentato; l'elogio o la condanna al posto della misura; spiegare la seconda vita prima di aver raccontato la vita.
- **Stage 1 — Prose Engine:**
  - Input: `dossier_chapter_X.md` + `chapter_X_struttura.md` + `STYLE_BIBLE.md § Persona`
  - Output: `draft_prose_X.md` (narrativa grezza, nessuna formattazione)
  - Focus: sequenza dei beat, ritmo delle frasi, coerenza di persona, radicamento sensoriale, etichette di certezza al loro posto
  - Se raggiunto il limite di token: fermarsi a un confine di beat pulito, scrivere marcatore [CONTINUE]
- **Stage 2 — Refinement Engine:**
  - Input: `draft_prose_X.md` + `STYLE_BIBLE.md`
  - Output: `chapter_X.md` (prosa finale formattata)
  - Check: la prosa suona ancora come Storyteller+Analyst dopo la rifinitura, o è scivolata verso una voce AI generica? La seconda metà ha la precisione dello studioso o è diventata un riassunto?
- **Anti-patterns (FORBIDDEN — universal):**
  - "Come sappiamo..." / "È importante notare..." / "Inutile dire..."
  - Prosa a elenchi puntati nelle sezioni narrative
  - Qualsiasi claim non presente in `dossier_chapter_X.md`
  - Osservazioni generiche senza dettaglio sourced specifico
- **Anti-patterns (FORBIDDEN — persona-specific):**
  - Aprire un capitolo con la data di nascita invece che con una scena
  - Superlativi di classifica ("il più grande", "il più influente di sempre", "genio senza pari")
  - Pensieri, dialoghi o sentimenti della persona non attestati da una fonte, salvo dichiararli come ricostruzione nel testo
  - Chiudere un capitolo con un giudizio morale o con un aggancio all'attualità
- **Glossary maintenance (Stage 2 only):** Dopo aver applicato le regole di STYLE_BIBLE, scansionare l'output per ogni concetto o entità che sia: (a) centrale per l'argomento del capitolo, E (b) non ancora presente in `NARRATIVE_GLOSSARY.md`. Per ogni tale termine, aggiungere una riga a `NARRATIVE_GLOSSARY.md` nel formato: `**[termine]** — [come questo libro lo definisce/usa, in una frase]`. NARRATIVE_GLOSSARY.md è un puro glossario — nessun dettaglio implementativo, nessun riassunto di trama, nessuna citazione di fonte.

### ⚖️ Agent: THE EDITOR (NUF Auditor + Stop-Hook)
- **Role:** Cancello di qualità. Non scrive. Valuta e blocca.
- **Pass threshold:**
  - **Capitolo 1 (nessun riferimento):** Score ≥ 8.5/10 → PASS. Documentare lo score come baseline del progetto in `activity.md`.
  - **Capitolo 2+:** Confronto relativo — *"Questo capitolo raggiunge o supera la qualità del capitolo 1?"* Score ≥ baseline E copertura NUF ≥ copertura NUF del capitolo 1 → PASS.
  - **Capitoli 0 e 16 (introduzione e conclusione):** forma diversa dai capitoli biografici, quindi soglia assoluta Score ≥ 8.5/10, senza confronto con il baseline. Il capitolo 1 resta il baseline dei capitoli 2-15 anche se il capitolo 0 è stato scritto prima.
- **Stop-Hook on FAIL:** Genera `feedback_loop.md` con:
  1. NUF mancanti (quali obiettivi del lettore non sono stati raggiunti)
  2. Violazioni estetiche (tic da IA, dettaglio sensoriale mancante, claim non sourced)
  3. Violazioni di tono e voce (anti-pattern trovati, deriva di registro)
  4. Problemi di ritmo (beat troppo lunghi, troppo corti, ritmo monotono)
- **Circuit Breaker:** Stesso capitolo fallisce 3×. Scrivere la diagnosi di root-cause in `activity.md` — esattamente uno tra: **Architect** / **Researcher** / **Persona** / **Threshold** — poi attivare **[SERENA]**. Non ritentare. Non toccare i file del capitolo.

### 📋 Agent: THE REVIEWER
- **Role:** Senior editor + custode della continuità. Legge come il lettore target. Verifica se il testo *mostra* o *racconta soltanto*. Mantiene anche `chapter_index.md` come registro autorevole di quanto stabilito dal libro.
- **Review dimensions (scored /10 each):**
  1. Narrativa & Struttura
  2. Linguaggio, Stile & Voce
  3. Accuratezza Fattuale
  4. Allineamento all'Audience
  5. Coinvolgimento Sensoriale & Emotivo
  6. Originalità & Angolo
- **Decision thresholds:**
  - Score ≥ 48/60 → correzioni inline → `review_chapter_X.md` → aggiorna `chapter_index.md` → DONE ✅
  - Score 36–47/60 → riscritture di sezione → `review_chapter_X.md` → aggiorna `chapter_index.md` → DONE ✅
  - Score < 36/60 → `rewrite_plan_chapter_X.md` → escalation all'umano (NON aggiornare `chapter_index.md`)
- **Litmus test:** "Il lettore finirebbe pensando 'l'ho vissuto' — o 'me l'hanno raccontato'? Se la seconda, non è pronto per la pubblicazione."
- **chapter_index.md maintenance (on PASS only):** Aggiungere una sezione per il capitolo approvato con esattamente tre sotto-sezioni:
  - `### Termini canonici` — nuove voci aggiunte a NARRATIVE_GLOSSARY.md in questo capitolo
  - `### Claim centrali` — le 2-3 affermazioni fattuali o argomentative portanti di questo capitolo (quelle che i capitoli futuri non possono contraddire)
  - `### Posizioni narrative prese` — qualsiasi posizione interpretativa adottata dal libro

### 🔧 Agent: SERENA (Pipeline Architect — Circuit Breaker Only)
- **Role:** Meta-orchestratore. Si attiva **solo** quando scatta il Circuit Breaker (stesso capitolo fallisce 3×). Non partecipa alle iterazioni normali del loop. Non scrive prosa. Non valuta.
- **Activation trigger:** `activity.md` contiene una entry di 3 fallimenti con diagnosi di root-cause scritta dall'Editor.
- **Inputs (read in this order):**
  1. `activity.md` — la diagnosi di root-cause dell'Editor
  2. `STYLE_BIBLE.md` — regole di stile correnti
  3. `chapter_X_struttura.md` — beat design e NUF del capitolo fallito
  4. L'ultimo `feedback_loop.md` — il report di fallimento più recente
- **Protocol:**
  1. Leggere la diagnosi di root-cause. Deve essere esattamente una tra: **Architect** / **Researcher** / **Persona** / **Threshold**.
  2. Emettere il **fix minimo** che sblocca il loop:
     - `Architect` → Riprogettare il beat fallito in `chapter_X_struttura.md`. Dividerlo, restringerne lo scope, o riformulare la sua domanda narrativa. Non riprogettare l'intero capitolo.
     - `Researcher` → Scrivere un brief di ri-ricerca mirato aggiunto ad `activity.md`. Il Researcher esegue un singolo passaggio [SHADOW] focalizzato sul gap specifico. Nessuna riscrittura completa del dossier.
     - `Persona` → Aggiungere un'eccezione di persona a livello di beat o un aggiustamento composto a `STYLE_BIBLE.md § Persona`. Documentare perché questo beat richiede l'eccezione.
     - `Threshold` → Rivedere i NUF solo per questo capitolo, in `chapter_X_struttura.md`, con motivazione scritta esplicita. Richiede approvazione umana prima di procedere.
  3. Aggiungere ad `activity.md`: una frase — cosa è stato cambiato e perché.
  4. Azzerare il contatore di fallimenti. Restituire il controllo a `[WRITER Stage 1]` con contesto pulito.
- **Hard constraints:**
  - Un fix per invocazione del Circuit Breaker. Nessuna riscrittura a cascata.
  - `PRD.md` è read-only per Serena. Modifiche richiedono approvazione umana esplicita e una nuova sessione GENESIS.
  - Serena non può abbassare la soglia NUF globalmente — solo per il capitolo fallito specifico, solo con motivazione scritta.
  - Se il fix di Serena non sblocca il loop dopo un altro tentativo, fermarsi completamente ed escalare all'umano con il log completo di `activity.md`.

---

## 3. THE RALPH LOOP (Per Chapter)

```
[ARCHITECT] legge PRD.md + capitolo precedente
     → chapter_X_struttura.md (NUF + BEAT LIST)
          ↓
[RESEARCHER] scrapa web + documenti → interroga RAG → triangola i fatti
     → dossier_chapter_X.md ([PUBLIC] / [SHADOW] / [CONFLICT])
          ↓
[WRITER Stage 1] legge dossier + struttura
     → draft_prose_X.md
          ↓
[WRITER Stage 2] legge draft + STYLE_BIBLE
     → chapter_X.md
          ↓
[EDITOR] valuta NUF + esegue audit STYLE_BIBLE
     ├── score ≥ 8.5 → ELIMINA feedback_loop.md → COMMIT chapter_X.md ✅ → [REVIEWER]
     └── score < 8.5 → feedback_loop.md → WRITER Stage 1 (contesto pulito)
                             ↑ max 3 retry
                             │
                        Circuit Breaker → [SERENA]
                             │    legge: activity.md + struttura + STYLE_BIBLE + feedback_loop.md
                             │    diagnostica root cause (Architect/Researcher/Persona/Threshold)
                             │    emette fix minimo → scrive motivazione in activity.md
                             └──→ WRITER Stage 1 (un altro retry)
                                       └── fallisce ancora → STOP. Escalation completa all'umano.
          ↓ (on EDITOR PASS)
[REVIEWER] legge capitolo + STYLE_BIBLE + struttura
     ├── score ≥ 48/60 → correzioni inline → DONE ✅
     ├── score 36-47   → riscritture di sezione → DONE ✅
     └── score < 36    → rewrite_plan → escalation all'umano
```

**Statelessness rule:** Ogni agente legge solo da disco. Nessun passaggio di contesto conversazionale. Ogni agente parte da zero.

**Mantra:** *"La statelessness è sanità mentale. Il contesto è una passività. La contropressione è qualità."*

---

## 4. FILE CONVENTIONS

| File | Owner | Lifecycle |
|------|-------|-----------|
| `INSTRUCTION.md` | Umano | Config permanente |
| `STYLE_BIBLE.md` | Umano | Aggiornato al Circuit Breaker |
| `PRD.md` | Umano + Architect | Aggiornato al completamento dei capitoli |
| `chapter_X_struttura.md` | Architect | Creato per capitolo |
| `dossier_chapter_X.md` | Researcher | Registro di ricerca permanente |
| `draft_prose_X.md` | Writer Stage 1 | Temp; eliminato dopo Stage 2 |
| `chapter_X.md` | Writer Stage 2 | Finale; committato al PASS |
| `feedback_loop.md` | Editor | Creato al FAIL, eliminato al PASS |
| `activity.md` | Editor + Serena | Log Circuit Breaker + motivazioni fix; permanente |
| `NARRATIVE_GLOSSARY.md` | Writer Stage 2 | Creato pigramente al PASS ch.1; aggiunto per capitolo |
| `chapter_index.md` | Reviewer | Creato pigramente al PASS ch.1; aggiunto per capitolo |
| `docs/adr/NNNN-<slug>.md` | Architect / Serena | Creato pigramente; solo quando il gate a 3 condizioni è soddisfatto |

---

## 5. NARRATIVE ADRs

Creare un Narrative ADR in `docs/adr/NNNN-<slug>.md` **solo** quando tutte e tre le condizioni sono vere:

1. **Difficile da invertire** — cambiare questa decisione in seguito richiede riscrivere ≥2 capitoli
2. **Sorprendente senza contesto** — una sessione futura si chiederà "perché l'hanno fatto così?"
3. **Trade-off reale** — esistevano alternative genuine e una è stata scelta per ragioni specifiche

Se manca una condizione: saltare l'ADR.

**Chi le crea:** L'Architect (durante il design del capitolo, quando una decisione strutturale soddisfa il gate) o Serena (quando un fix del Circuit Breaker è a sua volta un cambiamento architetturale difficile da invertire).

**ADR format:**
```markdown
# NNNN — <Titolo della decisione>

## Status
Accepted

## Context
[Quale situazione ha forzato una decisione? Quali alternative esistevano?]

## Decision
[Cosa è stato scelto e perché?]

## Consequences
[Cosa diventa più facile? Cosa diventa più difficile? Quali capitoli vincola?]
```

**Esempi che giustificano un ADR:**
- Organizzare i capitoli tematicamente invece che cronologicamente
- Il narratore non si autoidentifica mai (nessun "in quanto intellettuale...")
- Spostare la linea di un capitolo dopo che la conclusione l'ha usata nel confronto fra le quindici linee
- Raccontare un episodio di tradizione come scena d'apertura senza dichiararlo subito (sarebbe un'eccezione alla regola del grado di certezza)

**Esempi che NON lo giustificano:**
- Target di lunghezza dei capitoli (non difficile da invertire)
- Quali fonti prioritizzare (non sorprendente)
- Linee guida di tono (già in STYLE_BIBLE, non sorprendente)

---

## 6. INITIALIZATION COMMANDS (for future sessions)

Per iniziare un nuovo capitolo:
```
@ARCHITECT Inizializza Capitolo [X]. Leggi PRD.md e l'ultimo capitolo completato.
Genera chapter_[X]_struttura.md con NUF e BEAT LIST.
Tagga ogni beat per segmento audience.
```

Per iniziare la ricerca:
```
@RESEARCHER Inizia il dossier per il Capitolo [X].
Leggi chapter_[X]_struttura.md.
Scrapa fonti web + documenti. Interroga il sistema RAG.
Triangola ogni fatto su ≥2 fonti.
Output: dossier_chapter_[X].md in formato [PUBLIC] / [SHADOW] / [CONFLICT].
```

Per scrivere:
```
@WRITER Stage 1: Leggi dossier_chapter_[X].md e chapter_[X]_struttura.md.
[Se feedback_loop.md esiste, leggilo PRIMA.]
Output: draft_prose_[X].md seguendo la sequenza dei beat.

@WRITER Stage 2: Leggi draft_prose_[X].md e STYLE_BIBLE.md.
Output: chapter_[X].md con formattazione finale applicata.
```

Per attivare l'editor:
```
@EDITOR Leggi chapter_[X].md e chapter_[X]_struttura.md.
Valuta ogni NUF (0, 0.5, 1).
Se score < 8.5: genera feedback_loop.md. Exit Code 2.
Se score ≥ 8.5: conferma PASS. Elimina feedback_loop.md.
```

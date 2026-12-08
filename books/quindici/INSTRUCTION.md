# PROJECT CONFIGURATION: Quindici (Ralph Loop V6 — copia locale del libro)

> Principio: **standardizzare il rigore, non la narrazione.** Il contratto epistemico (fonti, prove, cancelli fattuali) è rigido e verificabile; il contratto narrativo (forma, ordine, apertura, chiusura, ritmo) è adattivo e nasce dal materiale di ogni capitolo. La copia di `ralph.sh` di questo libro implementa la pipeline descritta qui; il runner canonico `scripts/ralph.sh` del repository non è stato modificato.

## 0. ORDINE DI LAVORO E PILOTA

1. **Pilota:** prima Confucio (capitolo 1, prova epistemica), Gutenberg (capitolo 6, prova tecnica ed economica) e Haber (capitolo 13, prova morale e causale). Sono il banco di prova editoriale.
2. Dopo il pilota: revisione globale del Book-level Reviewer (`./ralph.sh book_review`) e decisione dell'autore prima di autorizzare gli altri dodici capitoli biografici.
3. Gli altri dodici capitoli biografici.
4. Per ultime: introduzione (capitolo 0), conclusione (capitolo 16) e prefazione (`prefazione`), che raccontano ciò che i capitoli hanno davvero trovato e come il libro è stato fatto.

## 1. METADATA & VISION
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **Language:** Italiano
- **Target Audience:** Adulto colto non specialista, il pubblico di Harari e Barbero; ogni capitolo leggibile da solo.
- **Enemy:** Il mito del genio solitario e il mito delle forze impersonali, insieme. Ogni capitolo misura con la ricerca dove cade la linea fra la persona e gli altri; la linea si sposta di capitolo in capitolo.
- **Tone target:** Una sola voce, "Lo storico narratore" (`STYLE_BIBLE.md`), che modula il registro; la forma di ogni capitolo nasce dal suo materiale (`BOOK_ARCHITECTURE.md`).
- **Anti-target:** Agiografia, classifiche, demolizione per partito preso, registro accademico distaccato, moralismo, ammiccamenti al presente, lo stesso schema ripetuto per quindici capitoli.
- **The Promise:** Un metodo per leggere qualunque "grande personaggio": documentato / tradizione / ricostruzione; influenza, merito, contributo causale e responsabilità tenuti distinti (`PRD.md` § 7).
- **Source corpus (NotebookLM):** `TODO: URL del notebook NotebookLM del libro, da inserire quando il notebook è pronto.` Finché questo campo è un TODO, il Researcher salta la fonte 4 e lo segnala in testa al dossier; la genesi non è verificata su un corpus (`PRD.md` § 8).
- **Style Reference:** `STYLE_BIBLE.md` (lettura obbligatoria per Writer, Editor e Reviewer)
- **Book architecture:** `BOOK_ARCHITECTURE.md` (funzione e architettura suggerita di ogni capitolo: suggerimenti, non schemi)
- **Narrative ledger:** `NARRATIVE_LEDGER.md` (ciò che è stato davvero scritto, capitolo per capitolo)

---

## 2. LA PIPELINE

```
Book Architect (BOOK_ARCHITECTURE.md, una volta per il libro, aggiornato dall'autore)
  → Chapter Architect fase 1   domanda, ipotesi, piano di ricerca     → chapter_X_struttura.md  [SCAFFOLDED]
  → Researcher                 fonti, prove, conflitti                 → dossier_chapter_X.md + evidence_chapter_X.yaml
  → Chapter Architect fase 2   rivede tesi e disegno dal dossier       → chapter_X_struttura.md  [RESEARCH_VALIDATED]
  → Writer fase 1              prosa dal dossier e dalla struttura     → draft_prose_X.md        [DRAFT]
  → Writer fase 2              passaggio di sottrazione                → chapter_X.md            [EDITED]
  → Adversarial Reviewer       inferenze causali, interpretazioni, attribuzioni → adversarial_review_X.md
  → Editor                     cancelli fattuali + NUF                 → [FACT_CHECKED] o feedback_loop.md
  → Reviewer                   revisione editoriale (6 dimensioni)     → review_chapter_X.md     [REVIEWED]
  → Book-level Reviewer        passaggio leggero, NARRATIVE_LEDGER.md  → book_review.md          [APPROVED]
SERENA: solo circuit breaker (stesso capitolo bocciato 3 volte dall'Editor).
```

Non si moltiplicano gli agenti oltre questi.

### 2.1 Stati

- **Struttura** (riga `**Stato struttura:**` in `chapter_X_struttura.md`):
  - `SCAFFOLDED` — scritta prima della ricerca (fase 1, o all'impianto del libro). Tutto ciò che contiene è ipotesi.
  - `RESEARCH_VALIDATED` — rivista dall'Architect fase 2 sul dossier e sul registro delle prove. Solo da questo stato il Writer può partire.
  - `ralph.sh` torna a far girare la fase 2 se il dossier o il registro delle prove sono più recenti della struttura validata.
- **Ipotesi, prove, risultati** (etichette dentro struttura e dossier): `HYPOTHESIS` (attesa prima della ricerca) → `EVIDENCE` (ciò che le fonti mostrano, nel registro delle prove) → `FINDING` (conclusione della fase 2, con i claim che la sostengono). La posizione della linea è un `FINDING`, mai un'ipotesi data per buona. Il Researcher può smentire la tesi dell'Architect, e la fase 2 deve tenerne conto.
- **Capitolo** (file `chapter_X.state`, scritto da `ralph.sh`): `DRAFT` → `EDITED` → `FACT_CHECKED` → `REVIEWED` → `APPROVED`.
  - Ogni modifica sostanziale dopo `FACT_CHECKED` invalida i controlli: lo stato torna `EDITED` e servono di nuovo Adversarial Reviewer ed Editor. Le correzioni solo tipografiche (punteggiatura, spazi, maiuscole) non invalidano: `ralph.sh` lo verifica confrontando un'impronta del testo senza punteggiatura, spazi e maiuscole.
  - **Il Reviewer non approva le proprie riscritture:** se cambia la sostanza, il capitolo torna all'Editor e poi a un secondo passaggio del Reviewer in sola verifica, senza modifiche.

---

## 3. GLI AGENTI

### 🏛️ Book Architect
- Mantiene `BOOK_ARCHITECTURE.md`: funzione di ogni capitolo nel libro, architettura suggerita, target indicativo, varietà da proteggere. È curato dall'autore; un Architect lo aggiorna solo quando l'autore lo chiede.

### 🏛️ Chapter Architect — fase 1 (prima della ricerca)
- **Output:** `chapter_X_struttura.md` con `**Stato struttura:** SCAFFOLDED`.
- **Contenuto:** ipotesi di lavoro (`HYPOTHESIS`) con la domanda di ricerca e che cosa la smentirebbe; grado di certezza atteso; aperture possibili; ipotesi sulla linea con le sei dimensioni (origine, realizzazione, diffusione, controllo, conseguenze, memoria; `PRD.md` § 6); punti contesi; NUF; beat list come proposta coerente con l'architettura suggerita; brief per il Researcher.
- **Non** scrive conclusioni come fatti e **non** impone uno schema: numero, ordine e proporzione dei beat sono proposte.
- **Strutture d'impianto:** le strutture dei capitoli 0-16 e della prefazione esistono già (`SCAFFOLDED`, 8 dicembre 2026): la fase 1 le salta. Per rifarle si usa `./ralph.sh N architect --force`.
- **Prima di progettare:** legge `BOOK_ARCHITECTURE.md`, `NARRATIVE_LEDGER.md` (ciò che è già stato scritto e spiegato) e, se esistono, `chapter_index.md` e `NARRATIVE_GLOSSARY.md`; segnala conflitti invece di sovrascriverli.
- **Funzioni di paragrafo** (Hook, Establish, Complicate, Resolve, Pivot, Land): strumento di progettazione dell'Architect, non regola per il Writer.

### 🕵️ Researcher
- **Role:** Investigatore forense. Nessuna invenzione. Può smentire le ipotesi della struttura, e deve dirlo.
- **Sources (in priority order):**
  1. **Web scraper** — Wikipedia solo per orientarsi; enciclopedie accademiche (Stanford Encyclopedia of Philosophy, Britannica, Treccani), articoli e monografie accademiche, edizioni critiche delle fonti primarie
  2. **Document scraper** — PDF, saggi, articoli caricati nel sistema RAG
  3. **RAG Oracle** — vector store locale costruito dai documenti scrapati
  4. **NotebookLM** — il notebook indicato in § 1, interrogato con lo skill `notebooklm` prima della ricerca web. Se il campo è ancora un TODO, saltare questa fonte e scriverlo in testa al dossier.
  5. **Web search** — ultima risorsa
- **Triangolazione per adeguatezza, non per numero:** due libri moderni che citano la stessa cronaca non sono due fonti indipendenti; un atto notarile autentico può bastare da solo. Per ogni claim conta il tipo di fonte, la sua distanza dai fatti e la sua indipendenza.
- **Output 1:** `dossier_chapter_X.md` con tre sezioni: [PUBLIC] (fatti, ognuno con etichetta di certezza per il lettore), [SHADOW] (dettagli concreti attestati: luoghi, oggetti, numeri, citazioni), [CONFLICT] (contraddizioni fra fonti e fra scuole storiografiche). Una sezione finale **Ipotesi della struttura** dice, per ciascuna ipotesi, se le prove la sostengono, la correggono o la smentiscono. Nessuna narrazione.
- **Output 2:** `evidence_chapter_X.yaml`, il registro delle prove, un elemento per claim materiale:
  ```yaml
  - claim_id: C01
    claim: "Testo del claim"
    claim_type: fatto | data | numero | citazione | attribuzione | causalità | interpretazione
    sources:
      - ref: "Autore, titolo, anno"
        type: primaria | secondaria | terziaria
        temporal_proximity: "coeva | N anni dopo"
        independence: "indipendente | deriva da <ref>"
        locator: "pagina, sezione, URL"
    confidence: alta | media | bassa
    historiographical_status: consenso | maggioritaria | contesa | minoritaria
    narrative_label: documentato | tradizione | ricostruzione
    narrative_usage: "come il testo può usarlo (es. solo come tradizione dichiarata)"
    limitations: "che cosa la fonte non dice"
    supports_hypotheses: [H1]
    challenges_hypotheses: []
    verification_status: verificato | da_verificare | bloccato
  ```
- **Verification rule:** se un fatto non si può verificare, `verification_status: bloccato` e `[BLOCKED: needs human input — che cosa manca]` nel dossier. Mai indovinare.

### 🏛️ Chapter Architect — fase 2 (dopo la ricerca)
- **Input:** struttura `SCAFFOLDED`, `dossier_chapter_X.md`, `evidence_chapter_X.yaml`, `BOOK_ARCHITECTURE.md`, `NARRATIVE_LEDGER.md`.
- **Compito:** trasforma le ipotesi in `FINDING` o le abbandona, citando i `claim_id`; colloca la linea per ciascuna dimensione sulla base delle prove; conferma o cambia l'architettura suggerita (e scrive perché); ridisegna i beat in base a ciò che il materiale permette davvero (nessuna scena che il dossier non sostiene); aggiorna i NUF fattuali con i claim verificati.
- **Output:** la stessa `chapter_X_struttura.md`, con `**Stato struttura:** RESEARCH_VALIDATED` e una sezione `## Revisione dopo la ricerca` che elenca che cosa è cambiato rispetto all'ipotesi.

### ✍️ Writer fase 1 — prosa
- **Persona:** "Lo storico narratore" (`STYLE_BIBLE.md § Persona`): legge l'activation phrase prima di scrivere.
- **Input:** struttura `RESEARCH_VALIDATED`, dossier, registro delle prove, `STYLE_BIBLE.md`, `NARRATIVE_LEDGER.md`.
- **Regole:** ogni claim materiale viene dal registro delle prove, con l'etichetta di certezza che il registro gli dà; nessuna scena, dialogo, pensiero, gesto o ambientazione senza base documentaria; segue il disegno della struttura, non un ordine meccanico; nessuna frequenza prescritta di scene, dettagli sensoriali, stacchi o frasi brevi.
- **Output:** `draft_prose_X.md`. Se il limite di token arriva, si ferma a un confine pulito con `[CONTINUE]`.

### ✂️ Writer fase 2 — passaggio di sottrazione
- **Compito:** togliere, non aggiungere. Elimina formule superflue, voce esibita, transizioni inutili, chiusure sentenziose, dimostrazioni ridondanti, ripetizioni di ciò che il lettore sa già (`NARRATIVE_LEDGER.md`). Preserva la variazione naturale delle frasi. Non introduce fatti nuovi né cambia le etichette di certezza.
- **Output:** `chapter_X.md` (stato `EDITED`).
- **Glossario (solo qui):** aggiunge a `NARRATIVE_GLOSSARY.md` una riga per ogni concetto centrale nuovo: `**[termine]** — [come questo libro lo usa, in una frase]`.

### 🗡️ Adversarial Reviewer
- **Compito:** non giudica la prosa. Attacca le **inferenze causali**, le **interpretazioni concorrenti** trascurate e le **attribuzioni** (alla persona, a predecessori, collaboratori, successori), confrontando `chapter_X.md` con dossier e registro delle prove.
- **Output:** `adversarial_review_X.md`, con ogni rilievo marcato `BLOCKING` (claim materiale non sostenuto, citazione inventata, scena inventata, errore fattuale materiale, attribuzione fuorviante, conclusione causale non sostenuta) o `ADVISORY` (interpretazione alternativa da considerare). Non modifica il capitolo.

### ⚖️ Editor (cancello fattuale ed editoriale)
- **Cancelli fattuali, indipendenti da ogni punteggio.** Il capitolo è bocciato se contiene anche uno solo di:
  1. claim materiali non sostenuti dal registro delle prove;
  2. citazioni inventate o attribuite senza fonte;
  3. scene, dialoghi, pensieri o dettagli inventati;
  4. errori fattuali materiali;
  5. attribuzioni fuorvianti;
  6. conclusioni causali non sostenute dalle prove;
  7. un rilievo `BLOCKING` dell'Adversarial Reviewer non risolto.
- **NUF:** tre categorie.
  - `utility(factual) [BLOCCANTE]` e `utility(understanding) [BLOCCANTE]`: ciascuno vale 0, 0.5 o 1. Un NUF bloccante a 0 boccia il capitolo qualunque sia il punteggio.
  - `utility(narrative) [QUALITATIVO]`: giudizio motivato, nessun punteggio, non boccia.
  - **Normalizzazione:** punteggio = 10 × (somma dei NUF bloccanti) / (numero dei NUF bloccanti).
- **Soglia unica e assoluta per tutti i capitoli:** punteggio ≥ 8.5/10, nessun cancello fattuale violato, nessun NUF bloccante a 0. Il capitolo 1 **non** è un riferimento relativo per gli altri.
- **Criteri specifici del capitolo:** i NUF della struttura validata.
- **Controllo di varietà narrativa (separato, non bloccante):** confronto con `NARRATIVE_LEDGER.md`; le ripetizioni vanno nel feedback come avvisi.
- **Checklist editoriale:** le 15 domande di `STYLE_BIBLE.md`, con giudizio motivato.
- **PASS:** stampa `EDITOR PASS ✓ Score: X.X/10 | GATES: PASS`; `ralph.sh` scrive lo stato `FACT_CHECKED` e l'impronta del testo.
- **FAIL:** stampa `EDITOR FAIL ✗ Score: X.X/10 | GATES: <PASS|FAIL>` e scrive `feedback_loop.md` (cancelli violati con citazione, NUF mancanti, avvisi di varietà, istruzioni di riparazione). `ralph.sh` rimanda al Writer fase 1, al massimo 3 volte; poi circuit breaker.

### 📋 Reviewer (revisione editoriale)
- **Dimensioni (/10 ciascuna, 60 in tutto), con minimi per dimensione:**
  1. Narrativa e struttura (minimo 7) — la forma è adatta al materiale?
  2. Lingua, stile e voce (minimo 7) — è "Lo storico narratore", senza effetti?
  3. **Accuratezza fattuale (minimo 9)** — un aggregato alto non compensa un 3 sui fatti
  4. Allineamento al lettore (minimo 7)
  5. Concretezza e integrità documentale (minimo 7) — persone, oggetti, documenti concreti; nessuna scena oltre le fonti; le lacune raccontate invece di riempite
  6. Originalità e contributo al libro (minimo 7) — il capitolo aggiunge qualcosa che gli altri non hanno?
- **Soglie:** ≥ 48/60 **e** tutti i minimi rispettati → correzioni puntuali; 36-47/60 o un minimo mancato (esclusa l'accuratezza) → riscrittura di sezioni; < 36/60 o accuratezza < 9 → `rewrite_plan_chapter_X.md`, nessuna modifica al capitolo, escalation all'autore.
- **Niente auto-approvazione:** se le correzioni del Reviewer cambiano la sostanza, `ralph.sh` riporta il capitolo a `EDITED`, rifà Adversarial Reviewer ed Editor e poi chiede al Reviewer un secondo passaggio **in sola verifica** (nessuna modifica). Solo allora lo stato diventa `REVIEWED`.
- **Litmus test:** il lettore capisce la persona, ciò che le appartiene e ciò che appartiene ad altri, e quanto possiamo saperne, senza che il capitolo glielo spieghi come un metodo?
- **chapter_index.md (al PASS):** per il capitolo approvato tre sotto-sezioni: `### Termini canonici`, `### Claim centrali` (2-3, quelli che i capitoli futuri non possono contraddire, con i `claim_id`), `### Posizioni narrative prese` (compresa la posizione della linea per dimensione).

### 📚 Book-level Reviewer
- **Passaggio leggero, dopo ogni capitolo `REVIEWED`:** aggiorna `NARRATIVE_LEDGER.md` con ciò che è stato davvero scritto (architettura, apertura, struttura temporale, scala, chiusura, metafore ed espedienti ricorrenti, costruzioni abusate, concetti e fatti già spiegati, fonti, contributo al libro, collegamenti, domande aperte, storia delle revisioni) e aggiunge una nota in `book_review.md`. Se non trova ripetizioni bloccanti fra capitoli, `ralph.sh` porta il capitolo ad `APPROVED`; altrimenti resta `REVIEWED` con le indicazioni.
- **Passaggio globale, ogni 3-4 capitoli approvati e dopo il pilota** (`./ralph.sh book_review`): legge `NARRATIVE_LEDGER.md` e il testo reale dei capitoli approvati, cerca ripetizioni fra capitoli ed espedienti abusati, e scrive una sezione datata in `book_review.md` con le correzioni proposte.

### 🔧 SERENA (solo circuit breaker)
- Si attiva solo quando lo stesso capitolo è bocciato 3 volte dall'Editor. Legge `activity.md`, `STYLE_BIBLE.md`, la struttura e l'ultimo `feedback_loop.md`; diagnosi esattamente una fra **Architect** / **Researcher** / **Persona** / **Threshold**; applica un solo fix minimo e lo scrive in `activity.md`.
- Non può abbassare i cancelli fattuali né la soglia; `PRD.md` è in sola lettura.

---

## 4. FILE CONVENTIONS

| File | Owner | Lifecycle |
|------|-------|-----------|
| `INSTRUCTION.md`, `PRD.md`, `STYLE_BIBLE.md` | Autore | Config permanente |
| `BOOK_ARCHITECTURE.md` | Autore + Book Architect | Suggerimenti per capitolo |
| `NARRATIVE_LEDGER.md` | Book-level Reviewer | Aggiornato a ogni capitolo `REVIEWED` |
| `book_review.md` | Book-level Reviewer | Creato al primo passaggio; cumulativo |
| `chapter_X_struttura.md` | Architect fase 1 e 2 | `SCAFFOLDED` → `RESEARCH_VALIDATED` |
| `dossier_chapter_X.md` | Researcher | Registro di ricerca |
| `evidence_chapter_X.yaml` | Researcher | Registro delle prove per claim |
| `draft_prose_X.md` | Writer fase 1 | Temporaneo |
| `chapter_X.md` | Writer fase 2 (+ correzioni del Reviewer) | Prosa del capitolo |
| `chapter_X.state` | `ralph.sh` | Stato del capitolo e impronta del testo |
| `adversarial_review_X.md` | Adversarial Reviewer | Rilievi BLOCKING / ADVISORY |
| `feedback_loop.md` | Editor | Creato al FAIL, eliminato al PASS |
| `review_chapter_X.md` | Reviewer | Revisione editoriale |
| `activity.md` | Editor + Serena | Log circuit breaker |
| `NARRATIVE_GLOSSARY.md`, `chapter_index.md` | Writer fase 2, Reviewer | Creati al primo capitolo approvato |
| `docs/adr/NNNN-<slug>.md` | Architect / Serena | Solo quando il gate a 3 condizioni è soddisfatto |

I capitoli si chiamano `chapter_N` (0 = introduzione, 1-15 = le vite, 16 = conclusione) e `chapter_prefazione` per la prefazione, che `publish.sh` mette davanti a tutto.

---

## 5. NARRATIVE ADRs

Un Narrative ADR in `docs/adr/NNNN-<slug>.md` **solo** quando tutte e tre le condizioni sono vere: (1) difficile da invertire (cambiarla richiede riscrivere ≥2 capitoli); (2) sorprendente senza contesto; (3) trade-off reale fra alternative genuine. Formato: Status / Context / Decision / Consequences.

Esempi che lo giustificano: abbandonare l'architettura suggerita di un capitolo pilota per una diversa; spostare la linea di un capitolo dopo che la conclusione l'ha usata. Esempi che non lo giustificano: lunghezze (indicative), scelta delle fonti, regole di tono.

---

## 6. COMANDI

```bash
./ralph.sh 1                 # pipeline completa del capitolo 1 (salta le fasi già fatte)
./ralph.sh 1 status          # stato: struttura, prove, stato del capitolo
./ralph.sh 1 researcher      # solo ricerca (dossier + registro delle prove)
./ralph.sh 1 architect2      # Architect fase 2: valida la struttura sul dossier
./ralph.sh 1 writer          # Writer fase 1 + sottrazione
./ralph.sh 1 adversarial     # Adversarial Reviewer
./ralph.sh 1 editor          # cancelli fattuali + NUF (con retry)
./ralph.sh 1 reviewer        # revisione editoriale (con rivalidazione se cambia la sostanza)
./ralph.sh 1 book_light      # passaggio leggero del Book-level Reviewer
./ralph.sh book_review       # passaggio globale del Book-level Reviewer
./ralph.sh review_all        # Reviewer su tutti i capitoli esistenti (0-50)
./ralph.sh prefazione status # la prefazione usa lo stesso flusso con l'id "prefazione"
./ralph.sh 1 all --dry-run   # mostra che cosa girerebbe, senza chiamare modelli
```

# PROJECT CONFIGURATION: Quindici (Ralph Loop V6 — copia locale del libro)

> Principio: **standardizzare il rigore, non la narrazione.** Il contratto epistemico (fonti, prove, cancelli fattuali) è rigido e verificabile; il contratto narrativo (forma, ordine, apertura, chiusura, ritmo) è adattivo e nasce dal materiale di ogni capitolo. **Gli agenti sono liberi nelle scelte narrative, non nel decidere se hanno rispettato un contratto verificabile:** quello lo decide il programma. La copia di `ralph.sh` di questo libro, con `ralph_state.py`, implementa la pipeline descritta qui; il runner canonico `scripts/ralph.sh` del repository non è stato modificato.

## 0. ORDINE DI LAVORO E PILOTA

1. **Pilota:** prima Confucio (capitolo 1, prova epistemica), Gutenberg (capitolo 6, prova tecnica ed economica) e Haber (capitolo 13, prova morale e causale). Sono il banco di prova editoriale.
2. Dopo il pilota: revisione globale del Book-level Reviewer (`./ralph.sh book_review`) e **revisione comparativa dell'autore** registrata in `PILOT_REVIEW.md`. `ralph.sh` blocca ogni fase dei capitoli diversi da 1, 6 e 13 finché quel file non riporta `**Esito:** AUTORIZZATO` con le impronte (`./ralph.sh pilot_status`) delle versioni approvate e lette. Nessuna autorizzazione automatica. I criteri del pilota sono qualitativi (`PILOT_REVIEW.md`) e non diventano nuove regole di stile universali: prima del pilota non si aggiungono regole di stile. Unica eccezione, per decisione dell'autore dell'11 dicembre 2026 dopo le revisioni indipendenti dei tre capitoli pilota: la nuova voce (`STYLE_BIBLE.md` § Persona, § Ironia, § Principi editoriali, § Forma), le note a piè di pagina e il controllo delle frasi sul processo di ricerca, provati con un passaggio editoriale sul solo capitolo 13.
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
- **Source corpus (NotebookLM):** https://notebook.google.com/notebook/1c039c1f-2c47-4c23-a5ca-9adaed4a8670 — 141 fonti, con un prefisso di capitolo da C1 a C15 nel titolo (il prefisso indica il capitolo e non è un `claim_id` del registro delle prove). **Copertura debole per i capitoli 2 (Aristotele), 4 (Maometto), 5 (Gengis Khan) e 8 (Newton):** per questi il Researcher integra con fonti web (fonti 1 e 5) e lo dichiara in testa al dossier. La genesi non è stata verificata sul corpus (`PRD.md` § 8).
- **Style Reference:** `STYLE_BIBLE.md` (lettura obbligatoria per Writer, Editor e Reviewer)
- **Book architecture:** `BOOK_ARCHITECTURE.md` (funzione e architettura suggerita di ogni capitolo: suggerimenti, non schemi)
- **Narrative ledger:** `NARRATIVE_LEDGER.md` (ciò che è stato davvero scritto, capitolo per capitolo)

---

## 2. LA PIPELINE

```
Book Architect (BOOK_ARCHITECTURE.md, una volta per il libro, aggiornato dall'autore)
  → Chapter Architect fase 1   domanda, ipotesi, piano di ricerca     → chapter_X_struttura.md  [SCAFFOLDED]
  → Researcher                 fonti, prove, conflitti                 → dossier_chapter_X.md + evidence_chapter_X.yaml
  → Chapter Architect fase 2   rivede tesi e disegno dal dossier       → chapter_X_struttura_validata.md [RESEARCH_VALIDATED]
  → Writer fase 1              prosa dal dossier e dalla struttura     → draft_prose_X.md        [DRAFT]
  → Writer fase 2              passaggio di sottrazione                → chapter_X.md            [EDITED]
  → Adversarial Reviewer       inferenze causali, interpretazioni, attribuzioni → adversarial_review_X.md
      se BLOCKING: revisione mirata a cricchetto (sotto) → ratchet_report_X.md
  → Editor                     cancelli fattuali + NUF                 → [FACT_CHECKED] o feedback_chapter_X.md
  → Reviewer                   revisione editoriale (6 dimensioni)     → review_chapter_X.md     [REVIEWED]
  → Book-level Reviewer        passaggio leggero, NARRATIVE_LEDGER.md  → book_review.md          [APPROVED o BOOK_REVIEW_BLOCKED]
  → Lettore indipendente       Codex, solo capitolo e profilo del lettore → reader_check_X.md
      se rilievi di gravità alta o media:
      → Writer fase 2, di nuovo e per ultima, sulla revisione del lettore (solo tagli)
      → Adversarial Reviewer, solo regressioni; se BLOCKING, cricchetto [APPROVED]
      → nuovo punteggio del lettore                                    → reader_score_X.md
Passaggio editoriale (facoltativo, su un capitolo APPROVED, da reader_review_X.md):
  Writer (riscrittura per il lettore, note) → Adversarial Reviewer (solo regressioni) → editorial_check_X.md
      se BLOCKING: cricchetto sulle regressioni
  → Editor → Reviewer in sola verifica → Book-level Reviewer, passaggio leggero      [APPROVED]
SERENA: solo circuit breaker (stesso capitolo bocciato 3 volte dall'Editor).
```

Non si moltiplicano gli agenti oltre questi.

### 2.1 Stati

- **Struttura:** due file distinti.
  - `chapter_X_struttura.md`, `SCAFFOLDED` — scritta prima della ricerca (fase 1, o all'impianto del libro). Tutto ciò che contiene è ipotesi; resta come registro delle ipotesi.
  - `chapter_X_struttura_validata.md`, `RESEARCH_VALIDATED` — scritta dall'Architect fase 2 sul dossier e sul registro delle prove. Solo da qui il Writer può partire, e solo se è aggiornata rispetto alla ricerca: se dossier o registro delle prove cambiano, la fase 2 torna a girare e con lei tutte le fasi successive.
- **Ipotesi, prove, risultati** (etichette dentro struttura e dossier): `HYPOTHESIS` (attesa prima della ricerca) → `EVIDENCE` (ciò che le fonti mostrano, nel registro delle prove) → `FINDING` (conclusione della fase 2, con i claim che la sostengono). La posizione della linea è un `FINDING`, mai un'ipotesi data per buona. Il Researcher può smentire la tesi dell'Architect, e la fase 2 deve tenerne conto.
- **Capitolo:** `NONE` → `DRAFT` → `EDITED` → `FACT_CHECKED` → `REVIEWED` → `APPROVED`, oppure `BOOK_REVIEW_BLOCKED`. Lo stato non è scritto da un agente: `ralph_state.py` lo **ricava** dai manifest (§ 2.2) ogni volta che serve.
  - **Impronta esatta.** Ogni file è identificato dallo SHA-256 dei suoi byte. Qualunque modifica al capitolo dopo `FACT_CHECKED`, anche di un solo segno ("-10" e "+10", "1,5%" e "15%"), invalida Adversarial Reviewer, Editor, Reviewer e Book-level Reviewer. Non c'è esenzione tipografica: ricontrollare un refuso costa meno che lasciar passare un numero sbagliato.
  - **Modifiche a mano.** `ralph.sh` non sovrascrive mai un file che non ha prodotto lui: chiede `./ralph.sh N adopt`, che accetta le modifiche dell'autore (per esempio un dossier completato dove il Researcher aveva scritto `[BLOCKED]`) e rende obsolete le fasi successive, oppure `--force`.
  - **Il Reviewer non approva le proprie riscritture:** se cambia il testo, il capitolo torna ad Adversarial Reviewer ed Editor e poi a un secondo passaggio del Reviewer in sola verifica, che può solo dare PASS senza toccare il testo.

### 2.2 Manifest, risultati strutturati, transizioni

- **Manifest.** Per ogni fase `ralph_state.py` registra in `.ralph/chapter_X/manifest.json` l'impronta di ogni input e di ogni output, l'esito e il verdetto. Una fase si salta solo se l'ultima esecuzione è riuscita, gli output hanno ancora l'impronta registrata, gli input non sono cambiati e le fasi a monte sono aggiornate: l'invalidazione si propaga a valle da sola.
- **Risultati strutturati.** Ogni agente, oltre ai suoi file, scrive un oggetto JSON in `.ralph/chapter_X/<fase>.result.json` con `schema_version`, `chapter`, `phase`, `input_sha256` (fornito nel prompt) e i campi della fase: conteggi dei cancelli fattuali e punteggio di ogni NUF per l'Editor, punteggi delle sei dimensioni per il Reviewer, conteggi e classi dei rilievi per l'Adversarial Reviewer, ripetizioni con giustificazione per il Book-level Reviewer. Il runner valida lo schema, ricalcola aggregati e soglie e decide la transizione. La riga di stato dell'agente non decide nulla.
- **Fail closed.** Codice d'uscita diverso da zero, risultato assente, non valido, incompleto o in contraddizione con i propri numeri (per esempio PASS con 3/10, o PASS con un cancello violato), artefatto non scritto, vuoto o vecchio (non scritto in questa esecuzione), `[CONTINUE` o `[BLOCKED` nel testo: la fase è respinta e nessuno stato avanza.
- **File condivisi.** `NARRATIVE_LEDGER.md`, `chapter_index.md`, `NARRATIVE_GLOSSARY.md`, `book_review.md` e `activity.md` li scrive solo `ralph_state.py`, sotto lock, dai contributi per capitolo che gli agenti scrivono in `.ralph/chapter_X/`. Due capitoli possono girare in parallelo: feedback, manifest e contributi sono per capitolo.
- **Test.** `python3 -m unittest discover -s tests -v` dalla cartella del libro fa girare `ralph.sh` vero con un agente finto (`tests/mock_agent.py`): nessun modello, nessuna rete.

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
  4. **NotebookLM** — il notebook indicato in § 1, interrogato con lo skill `notebooklm` prima della ricerca web, partendo dalle fonti con il prefisso del capitolo. Per i capitoli 2, 4, 5 e 8 il corpus non basta: integrare con fonti web e dirlo nel dossier. Una fonte del notebook entra nel registro delle prove con il suo riferimento bibliografico, non come "NotebookLM".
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
    narrative_usage: "fin dove possono spingersi testo e nota insieme (es. tradizione: la nota lo dice)"
    limitations: "che cosa la fonte non dice"
    supports_hypotheses: [H1]
    challenges_hypotheses: []
    verification_status: verificato | da_verificare | bloccato
  ```
- **Verification rule:** se un fatto non si può verificare, `verification_status: bloccato` e `[BLOCKED: needs human input — che cosa manca]` nel dossier. Mai indovinare.

### 🏛️ Chapter Architect — fase 2 (dopo la ricerca)
- **Input:** struttura `SCAFFOLDED`, `dossier_chapter_X.md`, `evidence_chapter_X.yaml`, `BOOK_ARCHITECTURE.md`, `NARRATIVE_LEDGER.md`.
- **Compito:** trasforma le ipotesi in `FINDING` o le abbandona, citando i `claim_id`; colloca la linea per ciascuna dimensione sulla base delle prove; conferma o cambia l'architettura suggerita (e scrive perché); ridisegna i beat in base a ciò che il materiale permette davvero (nessuna scena che il dossier non sostiene), come passi di una storia con la domanda centrale nella prima pagina, e dice per ognuno che cosa si racconta, che cosa va in nota e che cosa si taglia (`STYLE_BIBLE.md` § Patto con il lettore); aggiorna i NUF fattuali con i claim verificati.
- **Output:** `chapter_X_struttura_validata.md` (la struttura `SCAFFOLDED` resta intatta come registro delle ipotesi), con `**Stato struttura:** RESEARCH_VALIDATED` e una sezione `## Revisione dopo la ricerca` che elenca che cosa è cambiato rispetto all'ipotesi. Ogni `claim_id` citato deve esistere nel registro delle prove: `ralph_state.py` lo controlla. Se ripete l'architettura, l'apertura o la chiusura di un capitolo già scritto, lo giustifica.

### ✍️ Writer fase 1 — prosa
- **Persona:** "Lo storico narratore" (`STYLE_BIBLE.md § Persona`): legge l'activation phrase prima di scrivere.
- **Eccezione: la prefazione.** Non la scrive "Lo storico narratore": è il resoconto in prima persona dell'autore umano (quello indicato in `PUBLISH_CONFIG.md`), e `ralph.sh` le dà un prompt di voce proprio (Writer fasi 1 e 2, Reviewer). Non celebra la tecnologia. Dice chi è responsabile delle conclusioni del libro (l'autore), come e da chi sono state controllate le fonti e con quali limiti, che cosa gli strumenti non possono garantire, che cosa l'autore ha deciso e fatto a ogni passaggio. Racconta ciò che è successo davvero, dai registri, non ciò che era soltanto previsto; si scrive per ultima. Le regole di integrità documentale valgono anche qui.
- **Input:** `chapter_X_struttura_validata.md`, dossier, registro delle prove, `STYLE_BIBLE.md`, `NARRATIVE_LEDGER.md`.
- **Regole:** ogni claim materiale viene dal registro delle prove; il testo racconta, le note dicono quanto è solido e chi lo dice (`STYLE_BIBLE.md` § Patto con il lettore); nessuna scena, dialogo, pensiero, gesto o ambientazione senza base documentaria; segue il disegno della struttura, non un ordine meccanico; nessuna frequenza prescritta di scene, dettagli sensoriali, stacchi o frasi brevi.
- **Output:** `draft_prose_X.md`. Se il limite di token arriva, si ferma a un confine pulito con `[CONTINUE]`: un testo con `[CONTINUE` è incompleto e la fase è respinta.

### ✂️ Writer fase 2 — passaggio di sottrazione
- **Compito:** togliere, non aggiungere. Elimina i fatti che non muovono la storia, i dubbi ripetuti, le fonti nominate senza che siano personaggi, le formule superflue, voce esibita, transizioni inutili, chiusure sentenziose, dimostrazioni ridondanti, ripetizioni di ciò che il lettore sa già (`NARRATIVE_LEDGER.md`). Preserva la variazione naturale delle frasi. Non introduce fatti nuovi; testo e note insieme non dicono mai più di prima. Dopo la revisione del lettore torna per ultima (§ Lettore indipendente).
- **Output:** `chapter_X.md` (stato `EDITED`).
- **Glossario (solo qui):** scrive in `.ralph/chapter_X/glossary_entry.md` una riga per ogni concetto centrale nuovo: `**[termine]** — [come questo libro lo usa, in una frase]`; `ralph_state.py` la riporta in `NARRATIVE_GLOSSARY.md`.

### 🗡️ Adversarial Reviewer
- **Compito:** non giudica la prosa. Attacca le **inferenze causali**, le **interpretazioni concorrenti** trascurate e le **attribuzioni** (alla persona, a predecessori, collaboratori, successori), confrontando `chapter_X.md` con dossier e registro delle prove.
- **Che cosa può bloccare** (decisione dell'autore, 23 dicembre 2026; vale per ogni revisore): solo un errore di fatto, o un'affermazione più forte di quanto il registro permette **dopo aver letto insieme testo e nota**. Una cautela che sta nella nota c'è. Nessun revisore chiede al testo più cautele, più nomi o più versioni.
- **Verifica indipendente delle prove.** La presenza nel registro delle prove non è una prova. Per i claim centrali l'Adversarial Reviewer apre, quando sono accessibili, le fonti originali citate nel registro e le controlla da sé: citazioni letterali decisive; claim da cui dipende l'interpretazione; attribuzioni di responsabilità individuale; conclusioni causali contese; dati quantitativi che sostengono un'interpretazione; claim in contrasto con la storiografia consolidata.
- **Classi dei rilievi:** errore del manoscritto (il capitolo travisa il registro); errore di lettura del dossier (il registro travisa la fonte); fonte inadeguata (la fonte non regge il claim); fonte inaccessibile (dichiarata, mai contata come verificata); interpretazione legittimamente contesa.
- **Fonte che smentisce il registro:** il claim è invalidato (`invalidated_claims` nel risultato) ed è sempre legato a un rilievo `BLOCKING`. Il Researcher deve correggerlo o declassarlo nella revisione mirata: non può riproporlo identico come `verificato`.
- **Rilievi strutturati.** Nel risultato JSON ogni rilievo `BLOCKING` ha un id (B-01…), la classe, i claim, i paragrafi del capitolo che riguarda (numerati in `.ralph/chapter_X/paragraphs.md`: quello citato e ogni altro che afferma lo stesso fatto o poggia sul claim invalidato) e la frase citata alla lettera. `ralph_state.py` controlla che la citazione si trovi in quei paragrafi e che i rilievi siano tanti quanti i `BLOCKING`.
- **Output:** `adversarial_review_X.md`, con ogni rilievo marcato `BLOCKING` (errore di fatto, citazione o scena inventata, affermazione, attribuzione o causa più forte di quanto il registro permette, letti insieme testo e nota) o `ADVISORY` (interpretazione alternativa da considerare), con la sua classe. Non modifica il capitolo.

### 🔩 Revisione mirata a cricchetto (dopo un esito BLOCKING)
Decisione dell'autore (10 dicembre 2026): le correzioni devono far convergere la qualità del testo, non riscriverlo sperando che vada meglio. Un esito `BLOCKING` non fa più rifare ricerca, struttura e capitolo da capo.
- **Blocco.** I paragrafi su cui la revisione avversaria non ha rilievi `BLOCKING` e i claim che nessun rilievo aperto cita sono bloccati: non cambiano più.
- **Iterazione.** I rilievi aperti che condividono paragrafi formano un'unità. Se un rilievo riguarda il registro (claim invalidato, errore di lettura del dossier, fonte inadeguata o inaccessibile), il Researcher corregge solo quei claim, una volta per rilievo, più una seconda volta per un rilievo che una revisione respinta ha lasciato aperto; poi il Writer propone il nuovo testo dei soli paragrafi delle unità (`revision_patch.json`), leggendo per ogni rilievo la sua sezione completa della revisione (non solo il riassunto) e, per un'unità già respinta, le note della rilettura che l'hanno respinta; l'Adversarial Reviewer rilegge solo quei paragrafi, dicendo per ogni rilievo se è chiuso e se il nuovo testo ha un nuovo problema `BLOCKING`.
- **Note.** La definizione di una nota cambia solo se il suo paragrafo è fra quelli del rilievo: una cautela, un nome o una versione che mancano vanno lì, non nel testo.
- **Nessuna regressione.** Un'unità è accettata solo se chiude tutti i suoi rilievi senza un nuovo problema `BLOCKING`: allora i suoi paragrafi entrano nel capitolo e si bloccano. Altrimenti resta il testo precedente.
- **Convergenza.** `ralph_state.py` registra per ogni iterazione il numero di rilievi aperti, che deve scendere. Se un'iterazione non ne chiude nessuno, il runner si ferma con un rapporto (`ratchet_report_X.md`, codice 6) invece di riprovare: i rilievi rimasti vanno all'autore. Solo una richiesta esplicita (`./ralph.sh X ratchet --resume`), annotata nel rapporto, riapre un cricchetto fermo: i rilievi chiusi e i loro paragrafi restano bloccati e vale la stessa regola, quindi un'altra iterazione senza progressi lo ferma di nuovo. A zero rilievi aperti il cricchetto vale come esito dell'Adversarial Reviewer sul testo risultante e il capitolo va all'Editor; un FAIL dell'Editor su quel testo si ferma senza riscrittura da capo.
- Una revisione scritta in prosa prima dei rilievi strutturati viene prima ricopiata in rilievi strutturati da un agente che non giudica (`findings_extract`), con gli stessi controlli sulle citazioni.

### ✍️ Passaggio editoriale (su un capitolo APPROVED)
Decisione dell'autore (11 dicembre 2026): i tre capitoli pilota sono risultati rigorosi ma troppo densi per un lettore indipendente, e nessuna fase della pipeline misurava la lettura. Il passaggio editoriale cambia come il capitolo si legge senza rimettere in gioco i fatti.
- **Ingresso.** Un capitolo `APPROVED`, oppure un testo che il cricchetto ha chiuso e che l'Editor non ha ancora approvato (il caso del capitolo 1 del pilota: fatti chiusi, lettura bocciata), e la revisione del lettore indipendente su quel testo (`reader_check_X.md`, che il runner copia in `reader_review_X.md`; se manca, il lettore la scrive prima del passaggio). Il runner registra in `.ralph/chapter_X/locked_findings.json` i rilievi bloccanti che il cricchetto ha chiuso sul testo approvato, con la formulazione accettata, e conserva il testo approvato (`approved_text.md`).
- **Writer** (`./ralph.sh X editorial`): riscrive il capitolo nella voce di `STYLE_BIBLE.md`, seguendo la revisione del lettore: prima la posta in gioco, il dettaglio secondario in nota o tagliato, la persona in scena, la chiusa che risponde all'apertura, sezioni titolate. Testo e note insieme non dicono più di prima, e non aggiunge fatti che il registro non porta. Il runner respinge un testo con id di claim, con frasi sul processo di ricerca o con note malformate, e in quel caso rimette il testo approvato.
- **Adversarial Reviewer, solo regressioni** (`editorial_check_X.md`): confronta il nuovo testo, note comprese, con il testo approvato e il registro. Dice per ogni rilievo chiuso se la correzione resta (`kept`), se l'affermazione è stata tagliata del tutto (`cut`, non è una regressione) o se il problema è tornato (`regressed`, che è anche un rilievo `BLOCKING`). È `BLOCKING` ogni affermazione che, letti insieme testo e nota, ora dice più di quanto il registro permette o dice altro; un fatto o un numero non nel registro, una scena inventata, un'ironia sulle vittime o che deforma un fatto. Ciò che il testo approvato diceva già parola per parola non si rimette in discussione.
- **Regressioni.** Un esito `BLOCKING` apre il cricchetto sui soli paragrafi dei rilievi, con le stesse regole; il resto del testo editoriale è bloccato.
- **Approvazione.** Poi Editor, Reviewer in sola verifica (il testo è bloccato come quello chiuso dal cricchetto) e passaggio leggero del Book-level Reviewer. Il passaggio si fa una volta: rilanciare il comando riprende i controlli, `--force` ne chiede uno nuovo.

### 📖 Lettore indipendente (su ogni capitolo APPROVED)
Decisione dell'autore (11 dicembre 2026): ogni capitolo passa per un lettore indipendente, che misura ciò che le altre fasi non misurano, cioè come il capitolo si legge.
- **Lettore** (`./ralph.sh X reader`, e alla fine della pipeline completa): Codex (GPT 6.2 Sol, ragionamento high), in una cartella a parte, in sola lettura, con due soli file: il capitolo e il profilo del lettore del PRD (§ 2). Non vede fonti, registro, revisioni né la pipeline. Scrive `reader_check_X.md`: giudizio, nove punteggi da 0 a 10, rilievi numerati (dove, gravità, problema, azione proposta, cosa preservare), cose da non toccare, lunghezza. Il runner legge punteggi e gravità dal testo. Codex si usa solo qui, al massimo due volte per testo. Se ha finito la quota legge Opus 5.6 e il manifest lo dice (decisione dell'autore, 23 dicembre 2026); per ogni altro errore il runner esce con codice 7 e il comando si rilancia.
- **Ultimo taglio** (decisione dell'autore, 23 dicembre 2026). Con almeno un rilievo di gravità alta o media, la fase 2 del Writer torna per ultima con la revisione del lettore come istruzione, e ha l'ultima parola sul ritmo: taglia, accorcia, unisce, sposta in nota; il testo deve uscirne più corto (lo controlla il runner). Sostituisce il cricchetto per il lettore; un giro già aperto con quello si chiude con le regole di prima.
- **Controllo e nuovo punteggio.** Dopo il taglio c'è solo il controllo delle regressioni sui fatti (`editorial_check_X.md`), con il cricchetto se è `BLOCKING`; superato quello, il testo conserva l'approvazione e il lettore lo valuta di nuovo con lo stesso prompt (`reader_score_X.md`). Il giro si fa una volta per testo: il secondo punteggio è la misura, non l'inizio di un altro giro.

### 📝 Note e frasi sul processo di ricerca (controlli del runner)
- **Note a piè di pagina** in Markdown dentro `chapter_X.md`: richiami `[^1]`, `[^2]`… numerati nell'ordine del primo uso, definizioni dopo il testo, una per paragrafo. `ralph_state.py` controlla numerazione, corrispondenza fra richiami e note e posizione delle definizioni nel passaggio editoriale e in ogni revisione del cricchetto; `publish.sh` (pandoc) le rende come note. Il conteggio delle parole del testo esclude le note.
- **Frasi sul processo di ricerca** («questo capitolo», «nei testi letti», «resta fuori», «conviene guardare», «qui se ne dice», «come vedremo», «ed è un'ipotesi»…, elenco in `ralph_state.py`): il passaggio editoriale non le ammette, una revisione del cricchetto non può aggiungerne, e per l'Editor ogni occorrenza è un FAIL deciso dal runner. Non è la lista chiusa delle frasi vietate di `STYLE_BIBLE.md`, che non cresce. `./ralph.sh X lint` mostra le occorrenze, lo stato delle note e le parole del testo.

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
- **Controllo di varietà narrativa (separato, non bloccante):** confronto con `NARRATIVE_LEDGER.md`; le ripetizioni significative vanno nel feedback come avvisi, con la richiesta di giustificarle (un'eco voluta è ammessa).
- **Checklist editoriale:** le 15 domande di `STYLE_BIBLE.md`, con giudizio motivato.
- **Controllo del runner:** una frase sul processo di ricerca nel capitolo (sopra) fa fallire l'Editor qualunque sia il punteggio; il prompt gliele elenca.
- **Risultato:** conteggio per ciascuno dei sette cancelli e punteggio di ogni NUF con l'id che il prompt gli assegna (N1, N2, … nell'ordine della struttura validata). `ralph_state.py` ricalcola il punteggio e applica la soglia; un verdetto in contraddizione con i numeri, un NUF non valutato o un `BLOCKING` dell'Adversarial Reviewer non contato fanno respingere il risultato. Al PASS il capitolo è `FACT_CHECKED`.
- **FAIL:** scrive `feedback_chapter_X.md` (cancelli violati con citazione, NUF mancanti, avvisi di varietà, istruzioni di riparazione). `ralph.sh` rimanda al Writer fase 1, al massimo 3 volte; poi circuit breaker.

### 📋 Reviewer (revisione editoriale)
- **Dimensioni (/10 ciascuna, 60 in tutto); il minimo segnala, solo quello dell'accuratezza blocca:**
  1. Narrativa e struttura (minimo 7) — la forma è adatta al materiale?
  2. Lingua, stile e voce (minimo 7) — è "Lo storico narratore", senza effetti?
  3. **Accuratezza fattuale (minimo 9)** — un aggregato alto non compensa un 3 sui fatti
  4. Allineamento al lettore (minimo 7)
  5. Concretezza e integrità documentale (minimo 7) — persone e oggetti concreti; nessuna scena oltre le fonti
  6. Originalità e contributo al libro (minimo 7) — il capitolo aggiunge qualcosa che gli altri non hanno?
- **Verdetto (lo calcola `ralph_state.py`; decisione dell'autore, 23 dicembre 2026):** accuratezza < 9 → REWRITE; altrimenti PASS. Gli altri punteggi si registrano e non fermano il capitolo: come si legge lo giudica il lettore indipendente e lo corregge l'ultimo taglio. Su un testo ancora aperto REWRITE scrive `rewrite_plan_chapter_X.md`, non tocca il capitolo e passa all'autore.
- **Promozione solo con un PASS valido.** Un risultato assente, sconosciuto, incompleto o in contraddizione con i punteggi non promuove mai.
- **Niente auto-approvazione:** se il Reviewer modifica il testo, `ralph.sh` rifà Adversarial Reviewer ed Editor sul nuovo testo e poi chiede un secondo passaggio **in sola verifica** (`review_chapter_X_verifica.md`): accetta solo PASS e nessuna modifica, nemmeno di un byte. Solo allora il capitolo è `REVIEWED`.
- **Testo chiuso dal cricchetto** (decisione dell'autore, 10 dicembre 2026): su un testo che il cricchetto ha portato a zero rilievi il Reviewer non riscrive. Dà i punteggi e verifica in sola lettura (`review_chapter_X_verifica.md`); le modifiche che suggerisce vanno in una sezione «Proposte per l'autore», con la citazione esatta, la nuova formulazione e il motivo. PASS approva il testo così com'è; REWRITE manda al giro di correzione qui sotto le proposte sui fatti. Senza quella sezione il risultato è respinto.
- **Giro di correzione automatico** (decisione dell'autore, 12 dicembre 2026): se il controllo finale dà REWRITE su un testo chiuso, le sue proposte sui fatti passano una volta dal cricchetto. Un impiegato le copia in rilievi strutturati; lo Scrittore riscrive solo i paragrafi toccati; il Revisore avversario controlla ogni paragrafo cambiato. Poi l'Editor e di nuovo il controllo finale. Se il controllo fallisce ancora, o se il cricchetto si ferma, il capitolo passa all'autore come prima (codice 2 o 6). Un giro di lettura già chiuso resta valido dopo la correzione.
- **Litmus test:** il lettore capisce la persona, ciò che le appartiene e ciò che appartiene ad altri, e quanto possiamo saperne, senza che il capitolo glielo spieghi come un metodo?
- **chapter_index.md (al PASS):** il Reviewer scrive in `.ralph/chapter_X/index_entry.md`, e `ralph_state.py` riporta in `chapter_index.md`, tre sotto-sezioni: `### Termini canonici`, `### Claim centrali` (2-3, quelli che i capitoli futuri non possono contraddire, con i `claim_id`), `### Posizioni narrative prese` (compresa la posizione della linea per dimensione).

### 📚 Book-level Reviewer
- **Passaggio leggero, dopo ogni capitolo `REVIEWED`:** descrive ciò che è stato davvero scritto (architettura, apertura, struttura temporale, scala, chiusura, metafore ed espedienti ricorrenti, costruzioni abusate, concetti e fatti già spiegati, fonti, contributo al libro, collegamenti, domande aperte, storia delle revisioni) in `.ralph/chapter_X/ledger_entry.md` e scrive una nota in `.ralph/chapter_X/book_note.md`. Elenca ogni ripetizione significativa di un capitolo precedente e dice se è giustificata editorialmente: un'eco voluta e motivata è ammessa, una ripetizione non esaminata no.
  - Verdetto `PASS` → il capitolo è `APPROVED` e solo allora `ralph_state.py` aggiorna `NARRATIVE_LEDGER.md`.
  - Verdetto `BLOCKING` (almeno una ripetizione non giustificata) → `BOOK_REVIEW_BLOCKED`: il registro non viene aggiornato e la pipeline si ferma con errore. La nota va comunque in `book_review.md`.
  - Un capitolo bloccato così riceve una sola **correzione delle ripetizioni** (`ralph.sh` la avvia da sé; a mano `./ralph.sh N editorial`): il Writer cambia solo le frasi che la nota del passaggio leggero giudica non giustificate, seguendo la sua via per sbloccare (di norma una proposta del Reviewer), e lascia identico il resto. Poi il testo ripassa dal controllo delle regressioni, dall'Editor, dal Reviewer in sola verifica e dal passaggio leggero. Se il lettore indipendente aveva già chiuso il suo giro, il giro resta valido e segue solo la nuova valutazione. Un secondo blocco sul testo corretto va all'autore. Il passaggio editoriale e la revisione per il lettore leggono sempre anche `book_review.md`: una condizione che una nota precedente pone sul capitolo fa parte del loro piano.
- **Passaggio globale, ogni 3-4 capitoli approvati e dopo il pilota** (`./ralph.sh book_review`): legge `NARRATIVE_LEDGER.md` e il testo reale dei soli capitoli approvati, cerca ripetizioni fra capitoli ed espedienti abusati, scrive una sezione datata in `book_review.md` e dà a ogni capitolo `PASS` o `BLOCKING`. Un capitolo `APPROVED` giudicato `BLOCKING` è davvero retrocesso a `BOOK_REVIEW_BLOCKED` finché non viene rivisto e riapprovato.

### 🔧 SERENA (solo circuit breaker)
- Si attiva solo quando lo stesso capitolo è bocciato 3 volte dall'Editor. Legge `activity.md`, `STYLE_BIBLE.md`, la struttura e l'ultimo `feedback_chapter_X.md`; diagnosi esattamente una fra **Architect** / **Researcher** / **Persona** / **Threshold**; applica un solo fix minimo e lo scrive in `activity.md`.
- Non può abbassare i cancelli fattuali né la soglia; `PRD.md` è in sola lettura.

---

## 4. FILE CONVENTIONS

| File | Owner | Lifecycle |
|------|-------|-----------|
| `INSTRUCTION.md`, `PRD.md`, `STYLE_BIBLE.md` | Autore | Config permanente |
| `BOOK_ARCHITECTURE.md` | Autore + Book Architect | Suggerimenti per capitolo |
| `NARRATIVE_LEDGER.md` | `ralph_state.py` dai contributi del Book-level Reviewer | Aggiornato a ogni capitolo `APPROVED` |
| `book_review.md` | `ralph_state.py` dalle note del Book-level Reviewer | Cumulativo |
| `PILOT_REVIEW.md` | Autore | Revisione comparativa del pilota; sblocca gli altri capitoli |
| `chapter_X_struttura.md` | Architect fase 1 | `SCAFFOLDED`: registro delle ipotesi |
| `chapter_X_struttura_validata.md` | Architect fase 2 | `RESEARCH_VALIDATED` |
| `dossier_chapter_X.md` | Researcher | Registro di ricerca |
| `evidence_chapter_X.yaml` | Researcher | Registro delle prove per claim, validato da `ralph_state.py` |
| `draft_prose_X.md` | Writer fase 1 | Temporaneo |
| `chapter_X.md` | Writer fase 2 (+ correzioni del Reviewer, o dell'autore con `adopt`) | Prosa del capitolo |
| `adversarial_review_X.md` | Adversarial Reviewer | Rilievi BLOCKING / ADVISORY con classe |
| `ratchet_report_X.md` | `ralph_state.py` | Revisione mirata: rilievi aperti per iterazione, unità accettate e respinte, note della rilettura |
| `reader_review_X.md` | Runner (copia di `reader_check_X.md`) | Ingresso del passaggio editoriale |
| `reader_check_X.md` | Lettore indipendente (Codex) | Revisione del lettore sul testo APPROVED: punteggi e rilievi per il cricchetto |
| `reader_score_X.md` | Lettore indipendente (Codex) | Nuovo punteggio dopo l'ultimo taglio |
| `editorial_check_X.md` | Adversarial Reviewer | Controllo delle regressioni dopo il passaggio editoriale |
| `feedback_chapter_X.md` | Editor | Creato al FAIL, eliminato al PASS |
| `review_chapter_X.md`, `review_chapter_X_verifica.md` | Reviewer | Revisione editoriale e passaggio in sola verifica |
| `activity.md` | `ralph_state.py` (circuit breaker) + Serena | Log circuit breaker |
| `NARRATIVE_GLOSSARY.md`, `chapter_index.md` | `ralph_state.py` dai contributi di Writer fase 2 e Reviewer | Blocchi per capitolo |
| `.ralph/chapter_X/` | `ralph_state.py` | Manifest, risultati JSON, contributi per capitolo, claim invalidati |
| `.ralph/book/` | `ralph_state.py` | Manifest della revisione globale, righe del riepilogo del registro |
| `ralph_state.py`, `tests/` | Pipeline | Macchina a stati e test senza modelli |
| `docs/adr/NNNN-<slug>.md` | Architect / Serena | Solo quando il gate a 3 condizioni è soddisfatto |

I capitoli si chiamano `chapter_N` (0 = introduzione, 1-15 = le vite, 16 = conclusione) e `chapter_prefazione` per la prefazione, che `publish.sh` mette davanti a tutto.

**Pubblicazione.** `./publish.sh --draft` (predefinito) costruisce `dist/book-draft.*` con i manoscritti presenti e avvisa per quelli mancanti o non approvati. `./publish.sh --release` costruisce `dist/book.*` solo se i 18 manoscritti attesi (prefazione, introduzione, quindici vite, conclusione) esistono, sono `APPROVED` per il testo attuale e non contengono `[CONTINUE]` o `[BLOCKED]`, se c'è `bibliografia.md` e se l'ultima revisione globale copre tutti e 18 i testi attuali con esito PASS.

---

## 5. NARRATIVE ADRs

Un Narrative ADR in `docs/adr/NNNN-<slug>.md` **solo** quando tutte e tre le condizioni sono vere: (1) difficile da invertire (cambiarla richiede riscrivere ≥2 capitoli); (2) sorprendente senza contesto; (3) trade-off reale fra alternative genuine. Formato: Status / Context / Decision / Consequences.

Esempi che lo giustificano: abbandonare l'architettura suggerita di un capitolo pilota per una diversa; spostare la linea di un capitolo dopo che la conclusione l'ha usata. Esempi che non lo giustificano: lunghezze (indicative), scelta delle fonti, regole di tono.

---

## 6. COMANDI

```bash
./ralph.sh 1                 # pipeline completa del capitolo 1 (salta solo le fasi aggiornate)
./ralph.sh 1 status          # stato ricavato dai manifest: fasi aggiornate o obsolete e perché
./ralph.sh 1 researcher      # solo ricerca (dossier + registro delle prove)
./ralph.sh 1 architect2      # Architect fase 2: valida la struttura sul dossier
./ralph.sh 1 writer          # Writer fase 1 + sottrazione
./ralph.sh 1 adversarial     # Adversarial Reviewer
./ralph.sh 1 ratchet         # revisione mirata a cricchetto dopo un esito BLOCKING
./ralph.sh 1 ratchet --resume  # riapre, per richiesta esplicita, un cricchetto fermo per mancanza di progressi
./ralph.sh 13 editorial      # passaggio editoriale su un capitolo APPROVED, dalla revisione del lettore
./ralph.sh 13 reader         # lettore indipendente, ultimo taglio, controllo dei fatti, nuovo punteggio
./ralph.sh 13 lint           # frasi sul processo di ricerca, formato delle note, parole del testo
./ralph.sh 1 editor          # cancelli fattuali + NUF (con retry)
./ralph.sh 1 reviewer        # revisione editoriale (con rivalidazione e verifica se cambia il testo)
./ralph.sh 1 adopt           # accetta le modifiche a mano dell'autore; le fasi successive diventano obsolete
./ralph.sh 1 book_light      # passaggio leggero del Book-level Reviewer
./ralph.sh book_review       # passaggio globale del Book-level Reviewer
./ralph.sh review_all        # Reviewer sui capitoli che hanno passato l'Editor
./ralph.sh pilot_status      # impronte dei capitoli pilota e stato dell'autorizzazione
./ralph.sh prefazione status # la prefazione usa lo stesso flusso con l'id "prefazione"
./ralph.sh 1 all --dry-run   # mostra che cosa girerebbe, senza chiamare modelli
./publish.sh --draft         # bozza con i manoscritti presenti
./publish.sh --release       # edizione finale, solo se il controllo di release passa
python3 -m unittest discover -s tests -v   # test della macchina a stati, senza modelli né rete
```

# PROJECT CONFIGURATION: Quindici (Ralph Loop V6 — copia locale del libro)

> **Rigoroso nei fatti essenziali, libero nelle interpretazioni.** La pipeline sa distinguere una violazione storica da una scelta letteraria: protegge la voce, blocca solo il falso. Se una fase è valida lo decide il programma, non l'agente. Riscritto il 23 dicembre 2026 (contratto in `STYLE_BIBLE.md`).

## 0. ORDINE DI LAVORO

1. Confucio (1) è il testo che l'autore ha fatto revisionare e ha adottato (REG-13). Gutenberg (6) è il primo capitolo rifatto nella nuova voce. Aristotele (2) è scritto (REG-64). Seguono Gesù (3) e Haber (13), poi i dieci mai scritti nell'ordine del libro (REG-69, REG-70); introduzione, conclusione e prefazione per ultime.
2. La ricerca già fatta resta valida: si rifà la struttura dal registro delle prove, non il registro.
3. `ralph.sh` apre un capitolo diverso da 1, 6 e 13 solo su una decisione dell'autore nel registro (REG-64 per il 2, REG-69 per gli altri), oppure su `PILOT_REVIEW.md` con le impronte (`./ralph.sh pilot_status`) dei testi attuali. Aprire non vuol dire approvare: l'autore legge dopo. Introduzione, conclusione e prefazione aspettano che gli altri quindici abbiano un testo.

## 1. METADATA & VISION
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **Language:** Italiano
- **Target Audience:** Un adulto curioso, anche non specialista, che legge per piacere (`PRD.md` § 2); ogni capitolo leggibile da solo.
- **Enemy:** Il mito del genio solitario e il mito delle forze impersonali.
- **Tone target:** Lo storico narratore di `STYLE_BIBLE.md`.
- **Source corpus (NotebookLM):** https://notebook.google.com/notebook/1c039c1f-2c47-4c23-a5ca-9adaed4a8670 — 141 fonti, con un prefisso di capitolo da C1 a C15 nel titolo (il prefisso indica il capitolo e non è un `claim_id` del registro delle prove). **Copertura debole per i capitoli 2 (Aristotele), 4 (Maometto), 5 (Gengis Khan) e 8 (Newton):** per questi il Researcher integra con fonti web (fonti 1 e 5) e lo dichiara in testa al dossier. La genesi non è stata verificata sul corpus (`PRD.md` § 8).

## 2. LA PIPELINE

```
Chapter Architect fase 1   domande e ipotesi                        → chapter_X_struttura.md  [SCAFFOLDED]
Researcher                 fatti, tradizioni, alternative coeve     → dossier_chapter_X.md + evidence_chapter_X.yaml
Chapter Architect fase 2   storia, scene, motivi, controfattuale    → chapter_X_struttura_validata.md [RESEARCH_VALIDATED]
Writer fase 1              prosa                                    → draft_prose_X.md        [DRAFT]
Writer fase 2              toglie il ridondante                     → chapter_X.md            [EDITED]
Adversarial Reviewer       controllo dei fatti                      → adversarial_review_X.md
    se P0: revisione mirata a cricchetto                            → ratchet_report_X.md
Editor                     cancelli e NUF                           → [FACT_CHECKED] o feedback_chapter_X.md
Reviewer                   criteri di accettazione                  → review_chapter_X.md     [REVIEWED]
Book-level Reviewer        somiglianze fra capitoli                 → book_review.md
Lettore indipendente       solo capitolo e profilo                  → reader_check_X.md
    se rilievi di gravità alta o media: Writer fase 2, ultima mano
    → controllo delle regressioni; se P0, cricchetto                → editorial_check_X.md
    → nuova lettura                                                 → reader_score_X.md       [APPROVED]
```

Non si aggiungono fasi se una esistente può prendersi la responsabilità.

### 2.1 Stati

- **Struttura:** due file distinti.
  - `chapter_X_struttura.md`, `SCAFFOLDED` — scritta prima della ricerca (fase 1, o all'impianto del libro). Tutto ciò che contiene è ipotesi; resta come registro delle ipotesi.
  - `chapter_X_struttura_validata.md`, `RESEARCH_VALIDATED` — scritta dall'Architect fase 2 sul dossier e sul registro delle prove. Solo da qui il Writer può partire, e solo se è aggiornata rispetto alla ricerca: se dossier o registro delle prove cambiano, la fase 2 torna a girare e con lei tutte le fasi successive.
- **Ipotesi, prove, risultati** (etichette dentro struttura e dossier): `HYPOTHESIS` (attesa prima della ricerca) → `EVIDENCE` (ciò che le fonti mostrano, nel registro delle prove) → `FINDING` (conclusione della fase 2, con i claim che la sostengono). La posizione della linea è un `FINDING`, mai un'ipotesi data per buona. Il Researcher può smentire la tesi dell'Architect, e la fase 2 deve tenerne conto.
- **Capitolo:** `NONE` → `DRAFT` → `EDITED` → `FACT_CHECKED` → `REVIEWED` → `APPROVED`, oppure `BOOK_REVIEW_BLOCKED`. Lo stato non è scritto da un agente: `ralph_state.py` lo **ricava** dai manifest (§ 2.2) ogni volta che serve.
  - **Impronta esatta.** Ogni file è identificato dallo SHA-256 dei suoi byte. Qualunque modifica al capitolo dopo `FACT_CHECKED`, anche di un solo segno ("-10" e "+10", "1,5%" e "15%"), invalida Adversarial Reviewer, Editor, Reviewer e Book-level Reviewer. Non c'è esenzione tipografica: ricontrollare un refuso costa meno che lasciar passare un numero sbagliato.
  - **Modifiche a mano.** `ralph.sh` non sovrascrive mai un file che non ha prodotto lui: chiede `./ralph.sh N adopt`, che accetta le modifiche dell'autore (per esempio un dossier completato dove il Researcher aveva scritto `[BLOCKED]`) e rende obsolete le fasi successive, oppure `--force`.
  - **Il Reviewer giudica e propone, non riscrive** (REG-59). Se tocca il testo, il programma respinge la revisione e rimette il testo di prima. Le sue proposte vanno all'ultima mano; un P0 va a una sola revisione mirata. Solo nel capitolo 1 vale ancora la regola vecchia, che però non si applica a un testo dell'autore.

- **`APPROVED` vuol dire che il capitolo ha superato i controlli.** È un nome interno del programma, non un'approvazione dell'autore: quella esiste solo nel registro delle decisioni (§ 2.3). In tutto ciò che l'autore legge si scrive «ha superato i controlli».
- **Lettura dell'autore.** I capitoli 3, 4, 13 e 14 (REG-23), superati tutti i controlli, sono `AWAITING_AUTHOR`. Diventano `APPROVED` solo con `./ralph.sh N author_ok`, che si lancia su parola dell'autore dopo che ha letto quel testo esatto.

### 2.2 Manifest, risultati strutturati, transizioni

- **Manifest.** Per ogni fase `ralph_state.py` registra in `.ralph/chapter_X/manifest.json` l'impronta di ogni input e di ogni output, l'esito e il verdetto. Una fase si salta solo se l'ultima esecuzione è riuscita, gli output hanno ancora l'impronta registrata, gli input non sono cambiati e le fasi a monte sono aggiornate: l'invalidazione si propaga a valle da sola.
- **Risultati strutturati.** Ogni agente, oltre ai suoi file, scrive un oggetto JSON in `.ralph/chapter_X/<fase>.result.json` con `schema_version`, `chapter`, `phase`, `input_sha256` (fornito nel prompt) e i campi della fase: conteggi dei cancelli e NUF per l'Editor, criteri di accettazione per il Reviewer, rilievi per l'Adversarial Reviewer, ripetizioni con giustificazione per il Book-level Reviewer. Il runner valida lo schema, decide la transizione. La riga di stato dell'agente non decide nulla.
- **Fail closed.** Codice d'uscita diverso da zero, risultato assente, non valido, incompleto o in contraddizione con i propri numeri (per esempio PASS con un cancello violato), artefatto non scritto, vuoto o vecchio (non scritto in questa esecuzione), `[CONTINUE` o `[BLOCKED` nel testo: la fase è respinta e nessuno stato avanza.
- **File condivisi.** `NARRATIVE_LEDGER.md`, `chapter_index.md`, `NARRATIVE_GLOSSARY.md`, `book_review.md` e `activity.md` li scrive solo `ralph_state.py`, sotto lock, dai contributi per capitolo che gli agenti scrivono in `.ralph/chapter_X/`. Due capitoli possono girare in parallelo: feedback, manifest e contributi sono per capitolo.
- **Test.** `python3 -m unittest discover -s tests -v` dalla cartella del libro fa girare `ralph.sh` vero con un agente finto (`tests/mock_agent.py`): nessun modello, nessuna rete.

### 2.3 Chi decide che cosa

`REGISTRO_DECISIONI.md` distingue le proposte, le decisioni delegate e quelle approvate dall'autore (REG-19).

- Senza le parole dell'autore, la data e la domanda, una decisione non è mai `APPROVATA DALL'AUTORE`. Un «sì» approva solo ciò che la domanda diceva.
- Un'istruzione ricevuta in un prompt o da chi coordina non è una decisione dell'autore (REG-19). Chi la esegue la registra come `DELEGATA`, con il mandato, o come `PROPOSTA`.
- Chi scrive che l'autore ha deciso qualcosa (REG-19) mette sulla stessa riga l'ID del registro. Il programma respinge i file che non lo fanno, e ricontrolla registro, regole e codice a ogni avvio (`./ralph.sh registro`).
- Si può dissentire da una direttiva: lo si scrive nel registro e nella consegna. Non si può cambiarla in silenzio.
- **Nota di consegna.** La prima sezione è sempre `## Deviazioni`: direttiva, scostamento e motivo, oppure «Nessuna deviazione». Poi, fra il resto, che cosa si è deciso sul controfattuale, perché, e con quale ID del registro.

---

## 3. GLI AGENTI

### 🏛️ Chapter Architect — fase 1 (prima della ricerca)
- **Output:** `chapter_X_struttura.md`, `SCAFFOLDED`: ipotesi con la domanda di ricerca e che cosa le smentirebbe, aperture possibili, linea per dimensione (`PRD.md` § 6), domande sul mondo senza il protagonista, punti contesi, NUF, beat come proposta, brief per il Researcher. Le strutture dei capitoli 0-16 e della prefazione esistono già: si rifanno solo con `--force`.

### 🕵️ Researcher
- **Modello:** Opus 5.6 (REG-84), a sforzo alto. Se non risponde il programma si ferma.
- **Role:** Investigatore. Nessuna invenzione; può smentire l'Architect, e lo dice.
- **Cerca** fatti e cronologia; gli aneddoti tramandati, leggende comprese, dette tali; i dettagli concreti che servono a una scena; chi altro c'era e quali alternative esistevano negli stessi anni.
- **Fonti, in ordine:** enciclopedie accademiche, monografie, articoli, edizioni critiche; documenti nel RAG; il notebook del § 1, interrogato con lo skill `notebooklm` prima del web; ricerca web. Wikipedia solo per orientarsi. Una fonte del notebook entra con il suo riferimento bibliografico, non come "NotebookLM".
- **Adeguatezza, non numero:** due libri che citano la stessa cronaca non sono due fonti; un atto autentico può bastare da solo.
- **Output 1:** `dossier_chapter_X.md`: [PUBLIC] fatti e tradizioni, [SHADOW] dettagli concreti, [CONFLICT] contraddizioni, **Ipotesi della struttura**.
- **Output 2:** `evidence_chapter_X.yaml`, il registro delle prove. Resta dietro il testo.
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
        access: aperta | non_aperta
    confidence: alta | media | bassa
    historiographical_status: consenso | maggioritaria | contesa | minoritaria
    narrative_label: documentato | tradizione | ricostruzione
    narrative_usage: "quanto è solido e come si può raccontare (es. come tradizione)"
    limitations: "che cosa la fonte non dice"
    supports_hypotheses: [H1]
    challenges_hypotheses: []
    verification_status: verificato | da_verificare | bloccato
  ```
- **Fonte aperta** (REG-84, REG-85): vuol dire averne letto il testo in questa sessione, non un sommario, un risultato di ricerca o un ricordo. Ogni fonte dice in `access` se è stata aperta. Un claim `verificato` ne ha almeno una aperta, altrimenti il runner lo respinge. I registri scritti prima del 25 dicembre non hanno il campo e restano validi.
- **Verification rule:** se un fatto non si può verificare, `verification_status: bloccato` e `[BLOCKED: needs human input — che cosa manca]` nel dossier. Mai indovinare.

### 🏛️ Chapter Architect — fase 2 (dopo la ricerca)
- **Compito:** trasforma le ipotesi in `FINDING` o le abbandona, citando i `claim_id`; disegna una storia: di che cosa parla in una frase, scena d'apertura, poche scene, arco, climax, motivi che tornano, chiusa. Per ogni beat: chi vuole che cosa, che cosa cambia, su quali claim poggia, che cosa si può ricostruire, che cosa resta fuori. La forma è di questo capitolo e di nessun altro.
- **Il mondo senza di lui** (REG-16, REG-55). L'analisi si scrive per ogni capitolo, senza una conclusione decisa prima (REG-17). Tiene separate tre domande, ciascuna su una riga sua:
  - `**Sopravvivenza:**` una volta nata, la cosa è andata avanti senza di lui? È storia: rispondono i documenti.
  - `**Sostituibilità:**` sarebbe venuta lo stesso, da altri o in un altro modo, se lui non fosse mai nato? È un'ipotesi: si dice quanto è solida.
  - `**Specificità:**` che cosa è cambiato proprio per come l'ha fatto lui? «Niente che si possa dimostrare» e «non si può separare da chi gli stava intorno» sono risposte buone.
- **Si parte da alternative vere** (REG-55). Prima di immaginare un altro al suo posto si cerca chi ci stava provando davvero. Di ognuno si dice che cosa cercava di preciso, che può non essere la stessa cosa; se poteva sapere di lui, o lui di lei, perché vivere negli stessi anni non vuol dire essere indipendenti; chi ce lo racconta, e con quale interesse. Se non se ne trova nessuno, lo si scrive: non prova che la persona fosse insostituibile.
- **Un rivale non è obbligatorio** (REG-55). Nel testo entra solo se serve alla storia. Se due capitoli ne hanno già uno, il terzo ha bisogno di un motivo in più.
- **L'analisi si contraddice da sola.** Porta le prove contro la propria risposta. Nessun punto decisivo poggia su un sommario o su una fonte letta solo attraverso altri. Un documento e la convinzione dello studioso che lo interpreta si riportano separati.
- **Nel testo solo se serve.** Una riga `**Controfattuale:** INTEGRARE | DOMANDA BREVE | OMETTERE — motivo`: forma, lunghezza e luogo dipendono dal racconto, nessuna sezione è dovuta. Il motivo arriva sempre all'autore, con il suo posto nel registro. Se l'autore vuole leggere delle versioni prima di scegliere, si descrivono in `author_passages_X.md`: `./ralph.sh X passages` scrive l'analisi, apre le fonti che mancano al registro (`claims.yaml`, da unire al registro delle prove quando l'autore sceglie), scrive le versioni e controlla i fatti, senza toccare il capitolo. Le versioni scelte entrano con `./ralph.sh X insert`, parola per parola (REG-63): da lì in poi le cambia solo l'autore.
- **Output:** `chapter_X_struttura_validata.md`, `RESEARCH_VALIDATED`, con `## Revisione dopo la ricerca`. Ogni `claim_id` citato esiste nel registro. Se il registro è quello che un cricchetto ha corretto e chiuso, la fase 2 riparte da lì senza nuova ricerca.

### ✍️ Writer fase 1 — prosa
- **Input:** struttura validata, registro, dossier, `STYLE_BIBLE.md`, `NARRATIVE_LEDGER.md`. **Output:** `draft_prose_X.md`. Se il limite di token arriva, `[CONTINUE]`: il testo è incompleto e la fase è respinta.
- **Eccezione: la prefazione.** È il resoconto in prima persona dell'autore umano, con un prompt di voce proprio. Niente ricostruzioni: racconta ciò che è successo davvero, chi risponde delle conclusioni, come sono state controllate le fonti e con quali limiti. Si scrive per ultima.

### ✂️ Writer fase 2 — prima e ultima mano
- **Prima mano:** toglie il ridondante e il prevedibile; non neutralizza la voce. Scrive in `.ralph/chapter_X/glossary_entry.md` i concetti nuovi.
- **Ultima mano**, dopo il lettore indipendente: revisione locale e conservativa. Ripara i P1 rimasti con il minimo cambiamento, risponde al lettore, ha l'ultima parola sul ritmo. Se al lettore manca una parola per seguire, la aggiunge. Per ogni rilievo dice l'esito: accettato, respinto con il motivo, o all'autore.
- **La lunghezza non è mai un motivo (REG-91).** Nessuna parola si toglie o si aggiunge per arrivare a un numero. Un taglio è ammesso solo se la pagina ne esce migliore, e il motivo sta nel testo: una ripetizione, una digressione che perde il lettore, una battuta spiegata. Di ogni taglio si scrive che cosa si toglie, perché, e che cosa il lettore perde. Nel dubbio le parole restano.
- **Rimettere un taglio:** `./ralph.sh X restore` riporta nel testo, parola per parola, passaggi che una versione precedente aveva, elencati con il motivo in `restored_X.yaml`; poi controlla i fatti. Su un testo che l'autore ha già lavorato si può solo proporre.
- **In entrambe:** una qualificazione essenziale non si toglie per il ritmo; si cerca una frase migliore.

### 🗡️ Adversarial Reviewer (controllo dei fatti)
- **Modello:** Opus 5.6 (REG-84), lo stesso del Researcher e del Writer. Per questo lavora in una sessione nuova e isolata, senza plugin, memoria condivisa o altri strumenti dell'utente (REG-85). Non legge il dossier né i registri di lavorazione del Researcher: vede solo i claim e le loro fonti. Riapre le fonti dei fatti centrali, le elenca una per una, dice quali non ha potuto aprire e quante smentiscono il registro. Se conferma e basta, chi consegna lo scrive.
- **Distingue, per sé, i cinque tipi F/T/R/I/C** di `STYLE_BIBLE.md` e apre le fonti originali dei fatti centrali: essere nel registro non è una prova, non esserci non è un errore.
- **Rilievi.** Id stabile, paragrafo e citazione minima; tipo (FACT, CAUSALITY, TRADITION, COUNTERFACTUAL, VOICE, RHYTHM, STRUCTURE, COPY); gravità; prova e grado di certezza; conseguenza sul lettore; intervento minimo e il suo costo; esito.
- **Gravità.** **P0:** falso sostanziale o grave violazione del contratto. **P1:** problema significativo (una causa suggerita come unica, una precisione che le fonti non hanno, una parola che manca). **P2:** miglioramento. **P3:** preferenza. **Solo un P0 blocca**, e il runner respinge un rilievo bloccante che non lo sia.
- **Non è l'arbitro del racconto:** non chiede cautele, nomi, versioni o note, e non tocca le metafore. Quando fatto e frase si scontrano, propone la frase vera più efficace.
- **Origine dell'errore** (serve al runner per sapere chi corregge): capitolo che travisa il registro, registro che travisa la fonte, fonte inadeguata, fonte inaccessibile, interpretazione contesa. Un claim smentito dalla fonte va in `invalidated_claims` e si corregge nel registro.

### 🔩 Revisione mirata a cricchetto (dopo un P0)
- Cambiano solo i paragrafi dei rilievi; tutto il resto è bloccato. Se serve, il Researcher corregge prima i soli claim colpiti.
- Una revisione è accettata solo se chiude i suoi rilievi senza un nuovo P0; altrimenti resta il testo di prima.
- I rilievi aperti devono scendere a ogni iterazione. Se nessuno si chiude il runner si ferma (codice 6, `ratchet_report_X.md`) e decide l'autore; `--resume` solo su richiesta esplicita.

### ✍️ Passaggio editoriale (facoltativo, `./ralph.sh X editorial`)
- Il Writer riscrive un capitolo `APPROVED` seguendo la revisione del lettore. Poi il controllo delle regressioni confronta il nuovo testo con quello di partenza: è una regressione solo un P0 che prima non c'era. Un taglio non lo è. Seguono Editor, Reviewer in sola verifica e Book-level Reviewer.

### 📖 Lettore indipendente
- GPT 6.2 Sol tramite Codex (REG-05), in una cartella con due soli file: il capitolo e il profilo del lettore (`PRD.md` § 2). Dice come si legge, non se è vero. Non giudica la lunghezza: ogni taglio che propone indica il passaggio e che cosa costa al lettore tenerlo, altrimenti non conta (REG-91). **Codex si usa solo per due revisioni**, questa e quella del Reviewer. Qui al massimo due volte per testo: la revisione e la nuova lettura dopo l'ultima mano. Chi consegna riporta i token di ogni chiamata. Se ha finito la quota legge Opus 5.6 e il manifest lo dice; per ogni altro errore il runner esce con codice 7.
- Rilievi di gravità alta o media → ultima mano → controllo delle regressioni → nuova lettura. Un giro solo. I voti del lettore sono una misura, non una soglia.

### ⚖️ Editor (cancelli)
- **Cancelli (contano solo i P0):** fatti essenziali smentiti o inventati; virgolette su parole mai attestate; eventi decisivi inventati, ricostruzioni spacciate per attestate, personaggi immaginari non dichiarati; errori di fatto; attribuzioni fuorvianti; cause false; rilievi bloccanti non risolti.
- **NUF:** che cosa il lettore porta via (1 sì, 0.5 in parte, 0 niente). Boccia solo uno 0. **Nessun punteggio minimo.**
- **Runner:** una frase sul processo di ricerca nel testo è un FAIL.
- **FAIL:** `feedback_chapter_X.md` e ritorno al Writer fase 1, al massimo 3 tentativi, poi circuit breaker.

### 📋 Reviewer
- **Modello:** GPT 6.3 Astra tramite Codex, a sforzo basso, dal capitolo 2 in poi (REG-59). Se Codex non risponde il programma si ferma.
- **Criteri di accettazione, senza voti** (`soddisfatto`, `in_parte`, `non_soddisfatto`): identità del capitolo in una frase; apertura; protagonista umano; arco, motivi e chiusa; ironia utile e varia; dialoghi e ricostruzioni nel contratto; nessun errore essenziale; concetti necessari senza lezioni; controfattuale ancorato, o assente con un motivo interno; voce, ritmo e finale non peggiorati; note discrete.
- **Fermano il capitolo solo `fatti` e `contratto`,** e solo per un P0. Il resto diventa lavoro per l'ultima mano. Una scelta di poetica aperta va all'autore.
- **Non tocca il testo** (REG-59): propone in «Proposte per l'autore», con citazione, parole nuove, gravità e motivo. Le legge l'ultima mano, che accetta o respinge ciascuna con un motivo.
- **REWRITE:** le sole proposte P0 passano una volta dal cricchetto; se fallisce ancora decide l'autore.
- **Al PASS** scrive `.ralph/chapter_X/index_entry.md` (Termini canonici, Claim centrali, Posizioni narrative prese).

### 📚 Book-level Reviewer
- **Passaggio leggero:** descrive per il registro ciò che il capitolo fa ed elenca le somiglianze con gli altri. La voce comune non è una ripetizione; la stessa forma, apertura, battuta o chiusa sì. `BLOCKING` se una non è giustificata: una sola correzione automatica delle ripetizioni, poi l'autore.
- **Passaggio globale** (`./ralph.sh book_review`), ogni 3-4 capitoli che hanno superato i controlli: può retrocedere un capitolo.

### 🔧 SERENA (solo circuit breaker)
- Dopo 3 bocciature dell'Editor diagnostica una causa fra **Architect**, **Researcher**, **Persona** e applica un solo rimedio minimo, scritto in `activity.md`. Non abbassa i cancelli sui fatti; `PRD.md` è in sola lettura.

---

## 4. FILE CONVENTIONS

| File | Owner | Lifecycle |
|------|-------|-----------|
| `INSTRUCTION.md`, `PRD.md`, `STYLE_BIBLE.md` | Autore | Config permanente |
| `BOOK_ARCHITECTURE.md` | Autore | Suggerimenti per capitolo |
| `NARRATIVE_LEDGER.md` | `ralph_state.py` dai contributi del Book-level Reviewer | Aggiornato a ogni capitolo `APPROVED` |
| `book_review.md` | `ralph_state.py` dalle note del Book-level Reviewer | Cumulativo |
| `REGISTRO_DECISIONI.md` | Autore e chi coordina | Chi ha deciso che cosa, con le parole dell'autore |
| `CORREZIONI_APERTE.md` | Chi consegna il capitolo | Rilievi rimasti aperti; bloccano la pubblicazione |
| `PILOT_REVIEW.md` | Autore | Revisione comparativa del pilota; sblocca gli altri capitoli |
| `chapter_X_struttura.md` | Architect fase 1 | `SCAFFOLDED`: registro delle ipotesi |
| `chapter_X_struttura_validata.md` | Architect fase 2 | `RESEARCH_VALIDATED` |
| `dossier_chapter_X.md` | Researcher | Registro di ricerca |
| `evidence_chapter_X.yaml` | Researcher | Registro delle prove per claim, validato da `ralph_state.py` |
| `draft_prose_X.md` | Writer fase 1 | Temporaneo |
| `chapter_X.md` | Writer fase 2 (+ correzioni del Reviewer, o dell'autore con `adopt`) | Prosa del capitolo |
| `adversarial_review_X.md` | Adversarial Reviewer | Controllo dei fatti: rilievi P0-P3 |
| `ratchet_report_X.md` | `ralph_state.py` | Revisione mirata: rilievi aperti per iterazione, unità accettate e respinte, note della rilettura |
| `reader_review_X.md` | Runner (copia di `reader_check_X.md`) | Ingresso del passaggio editoriale |
| `reader_check_X.md` | Lettore indipendente (Codex) | Come si legge il capitolo |
| `reader_score_X.md` | Lettore indipendente (Codex) | Nuova lettura dopo l'ultima mano |
| `editorial_check_X.md` | Adversarial Reviewer | Controllo delle regressioni dopo il passaggio editoriale |
| `feedback_chapter_X.md` | Editor | Creato al FAIL, eliminato al PASS |
| `review_chapter_X.md`, `review_chapter_X_verifica.md` | Reviewer | Criteri di accettazione; passaggio in sola verifica |
| `activity.md` | `ralph_state.py` (circuit breaker) + Serena | Log circuit breaker |
| `NARRATIVE_GLOSSARY.md`, `chapter_index.md` | `ralph_state.py` dai contributi di Writer fase 2 e Reviewer | Blocchi per capitolo |
| `.ralph/chapter_X/` | `ralph_state.py` | Manifest, risultati JSON, contributi per capitolo, claim invalidati |
| `.ralph/book/` | `ralph_state.py` | Manifest della revisione globale, righe del riepilogo del registro |
| `ralph_state.py`, `tests/` | Pipeline | Macchina a stati e test senza modelli |
| `docs/adr/NNNN-<slug>.md` | Architect / Serena | Solo quando il gate a 3 condizioni è soddisfatto |

I capitoli si chiamano `chapter_N` (0 = introduzione, 1-15 = le vite, 16 = conclusione) e `chapter_prefazione` per la prefazione, che `publish.sh` mette davanti a tutto.

**Correzioni note** (REG-56). Ogni rilievo che resta aperto alla consegna di un capitolo va in `CORREZIONI_APERTE.md`, con l'esito: `APERTA`, `APPLICATA: quando` o `RESPINTA: motivo`. La bozza le elenca, la pubblicazione si ferma finché ce n'è una aperta.

**Pubblicazione.** `./publish.sh --draft` (predefinito) costruisce `dist/book-draft.*` con i manoscritti presenti e avvisa per quelli che mancano o non hanno superato i controlli. `./publish.sh --release` costruisce `dist/book.*` solo se i 18 manoscritti attesi (prefazione, introduzione, quindici vite, conclusione) esistono, sono `APPROVED` per il testo attuale e non contengono `[CONTINUE]` o `[BLOCKED]`, se in `CORREZIONI_APERTE.md` non resta niente di aperto, se c'è `bibliografia.md` e se l'ultima revisione globale copre tutti e 18 i testi attuali con esito PASS.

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
./ralph.sh 13 reader         # lettore indipendente, ultima mano, controllo dei fatti, nuova lettura
./ralph.sh 13 lint           # frasi sul processo di ricerca, formato delle note, parole del testo
./ralph.sh 1 editor          # cancelli + NUF (con retry)
./ralph.sh 1 reviewer        # revisione editoriale (con rivalidazione e verifica se cambia il testo)
./ralph.sh 1 adopt           # accetta le modifiche a mano dell'autore; le fasi successive diventano obsolete
./ralph.sh 3 author_ok       # registra che l'autore ha letto questo testo (capitoli 3, 4, 13, 14; solo su sua parola)
./ralph.sh 2 sources         # apre le fonti dei dettagli che il piano segna con ◊ e le aggiunge al registro delle prove (REG-66)
./ralph.sh 8 restore         # rimette passaggi tagliati, da restored_8.yaml (REG-91); poi il controllo dei fatti
./ralph.sh 1 insert          # le parole approvate in author_insertions_1.yaml entrano esatte, con le loro fonti (REG-63); poi due controlli dei fatti
./ralph.sh 1 passages        # analisi e versioni di prova di un passaggio (author_passages_1.md); il capitolo non cambia
./ralph.sh registro          # controlla il registro delle decisioni e le attribuzioni all'autore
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

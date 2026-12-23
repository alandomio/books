# PILOT REPORT: Quindici, capitoli 1, 6 e 13

> Rapporto sul pilota (Confucio, Gutenberg, Haber), 9-11 dicembre 2026. Riporta risultati effettivi, non obiettivi. La decisione sul pilota spetta solo all'autore: il materiale per prenderla è in `PILOT_REVIEW.md` (§ «Materiale per la decisione»); questo rapporto non autorizza nulla. In questo file `APPROVED` è il nome interno del programma: vuol dire che un capitolo ha superato i controlli, non che l'autore lo ha approvato (REG-19).

## 1. Commit e configurazione effettiva

- **Base:** `main` a `c175039` (impianto del libro e pipeline locale). Il pilota è sul branch `fm/quindici-pilota`; i commit sul runner sono elencati al § 7.
- **Runner:** la copia locale `books/quindici/ralph.sh` con `ralph_state.py`; il runner canonico `scripts/ralph.sh` non è stato toccato.
- **Ambiente:** Python 3.12.3, PyYAML 6.0.1, bash 5, Claude Code 2.1.345, Codex CLI 0.167.0, agy 1.5.28, pandoc.
- **Modelli per fase alla fine del pilota** (decisioni dell'autore del 9 e del 10 dicembre: REG-01, REG-02, REG-04):

| Fase | Modello | Ragionamento | Note |
|---|---|---|---|
| Architect fase 1 e 2 | Opus 5.5 (claude) | xhigh | GPT 5.6 Sol fino al 9 dicembre, poi solo modelli Anthropic per decisione dell'autore (REG-01) |
| Researcher | Gemini 4 Hydrogen (agy) | medium | prima Opus: Gemini Flash 3.8 non esiste più in agy; nessun ripiego silenzioso |
| Writer fase 1, revisione del cricchetto, passaggio editoriale | Opus 5.5 | medium | |
| Writer fase 2, Editor, estrazione dei rilievi | Sonnet 5 | high / medium | |
| Adversarial Reviewer, rilettura del cricchetto, controllo delle regressioni | Gemini 4 Neon (agy) | xhigh | fornitore diverso dal Writer, per decisione dell'autore del 10 dicembre (REG-04) |
| Reviewer, Book-level Reviewer | Opus 5.5 | xhigh | |
| Revisioni indipendenti dei lettori (fuori dalla pipeline) | GPT 6.2 Sol (codex) | high | su richiesta attribuita all'autore (REG-44, da confermare) |

- **Soglie:** invariate (Editor ≥ 8,5/10 con cancelli fattuali a zero; Reviewer ≥ 48/60 con i minimi per dimensione). Nessuna soglia è stata abbassata.

## 2. Preflight e test

- **Preflight (9 dicembre):** `bash -n` su `ralph.sh` e `publish.sh` puliti; 26/26 test; `./ralph.sh N status` e `--dry-run` puliti per 1, 6 e 13; il notebook NotebookLM del libro raggiungibile (fonti del capitolo 1 elencate). Un difetto di configurazione trovato al preflight: il modello predefinito del Researcher (Gemini Flash 3.8) non era più offerto da agy, che stampava la lista dei modelli e non faceva nulla.
- **Test della macchina a stati** (`python3 -m unittest discover -s tests`, senza modelli né rete, con un agente simulato): 26 all'inizio, 49 alla consegna, tutti verdi (49/49 in 585 s); `bash -n` pulito su `ralph.sh` e `publish.sh`. Ogni modifica al runner è entrata con i suoi test e con la suite completa verde prima di girare sui capitoli.

## 3. Stato finale dei tre capitoli

| | Confucio (1) | Gutenberg (6) | Haber (13) |
|---|---|---|---|
| Stato nella pipeline | **BLOCKED**, congelato per una decisione attribuita all'autore (REG-41, da confermare; stato derivato `NONE`: l'ultima revisione avversaria è BLOCKING) | **congelato**, cricchetto fermo con 1 rilievo aperto (stato derivato `NONE`) | **APPROVED** dopo il passaggio editoriale |
| Giri | 13 (più il 13b autorizzato), prima del cricchetto | 4 (il terzo e il quarto con il cricchetto) | 1 completo + il passaggio editoriale |
| Ultima revisione avversaria | 5 BLOCKING, 14 ADVISORY, 5 claim invalidati | 10 → 1 (B-04, P06) dopo la riscrittura del Reviewer | 11 → 0 in un'iterazione; dopo il passaggio editoriale: 11 rilievi chiusi mantenuti, 0 regrediti, 9 nuovi BLOCKING chiusi dal cricchetto (9 → 1 → 0) |
| Editor | FAIL 3,33/10 (giro 7) | PASS 10/10 sul testo del cricchetto | PASS 10/10 (prima e dopo il passaggio) |
| Reviewer | — | EDIT PASS 48/60, ma riscrive 22 paragrafi su 53 | VERIFY PASS 49/60 → 51/60 |
| Parole del testo | 7.622 | 4.590 | 3.823 → 3.290, più 32 note (1.594 parole) |
| Revisione indipendente (Codex, stesso prompt) | 6,5/10 | 7/10 | 7/10 prima del passaggio editoriale → 8/10 dopo |

Le impronte delle versioni consegnate sono in `PILOT_REVIEW.md`.

## 4. Problemi tecnici

Classificati come chiede il handoff: bug deterministico della pipeline, accesso all'ambiente o alle fonti, configurazione, qualità dell'output dell'agente.

| Problema | Classe | Esito |
|---|---|---|
| Il Researcher predefinito (Gemini Flash 3.8) non esiste più in agy | configurazione | Researcher su Opus (`e9eecbe`), poi su Gemini 4 Hydrogen (`393b3b3`) per decisione dell'autore (REG-02) |
| Il Researcher non interrogava il notebook NotebookLM e non leggeva l'ultima revisione avversaria | bug deterministico (prompt) | `092dedf` |
| Il Writer fase 2 modificava la bozza sul posto | bug deterministico | `139a52a` |
| Gli agenti calcolavano `input_sha256` invece di copiarlo, e il risultato veniva respinto | bug deterministico (contratto) | `b037883` |
| Un limite d'uso di codex faceva fallire l'Adversarial Reviewer senza messaggio | ambiente + bug | errore mostrato (`f7b720c`); l'autore ha spostato le fasi codex su Opus (`65492fe`, REG-01) |
| L'Adversarial Reviewer su Opus xhigh superava il tetto di 32.000 token d'uscita e non promuoveva nulla | configurazione | tetto a 64.000 (`fe81171`) |
| Un claim invalidato rendeva obsoleta la ricerca e tutto ciò che seguiva: il Writer rigenerava il capitolo (2 paragrafi su 53 sopravvissuti) e i rilievi salivano da 11 a 17 | difetto di progetto deterministico | cricchetto di revisione mirata (`17ff8b7`, `d8b2a3f`) |
| Il riassunto di un rilievo, copiato dalla revisione in prosa, perdeva un dettaglio; il Writer non leggeva la sezione completa né le note che avevano respinto la sua unità | difetto di progetto (brief) | `a218ee0`, con ripresa esplicita `--resume` |
| Il Reviewer in modalità EDIT riscriveva un testo che il cricchetto aveva chiuso (22 paragrafi su 53), e la nuova revisione avversaria completa trovava 10 rilievi, 9 sui paragrafi riscritti | difetto di progetto deterministico | Reviewer in sola verifica sui testi chiusi (`8d05326`) |
| Nessuna fase misurava la lettura; il dettaglio da «spostare in nota» non aveva dove andare | difetto di progetto | passaggio editoriale, note e controllo del metadiscorso (§ 7) |
| Un test cercava una sottostringa che il registro reale ora contiene (`chapter_1` dentro `chapter_13`) | bug deterministico (test) | marcatore esatto |
| Il Researcher ha scritto nel dossier del capitolo 13 un link `file://` con il percorso assoluto della macchina locale | qualità dell'output dell'agente | il dossier non è nel commit (correggerlo a mano renderebbe obsoleti cricchetto ed Editor); proposta: il runner respinga i percorsi assoluti nelle uscite degli agenti |
| Fonti non accessibili all'Adversarial Reviewer: 8 nel capitolo 6, 10 nel capitolo 13 | accesso alle fonti | dichiarate come non verificate, mai contate come verificate |

## 5. Problemi epistemici

- **Capitolo 1: le correzioni oscillano.** Nei giri 9-13 lo stesso claim è stato invalidato più volte (C09 quattro volte, C10 due) e ogni correzione passava all'assoluto opposto («nessuna fonte dice X»). La regola stretta attribuita all'autore (REG-41, da confermare; un'affermazione di assenza deve nominare le fonti controllate, `46c4e97`) ha fermato C09, ma nel giro 13b il secondo rilievo è di nuovo un'assenza esagerata («il discepolato poggia su quella sola fonte»: altre tre fonti lo attestano). Classe: qualità dell'output dell'agente. Il capitolo 1 non è mai passato per il cricchetto, che è arrivato dopo.
- **Capitolo 6: il rischio nominato dal handoff si è presentato.** Nel giro 1 il testo staccava la diffusione della stampa da Gutenberg contro le sue stesse fonti; l'Adversarial Reviewer l'ha preso (rilievi 3 e 9). La correzione è entrata con il cricchetto.
- **Capitolo 6: un errore nuovo introdotto correggendone uno.** B-04 (il prestito di Karle: Gutenberg garante, non debitore) è stato corretto, ma la nuova frase diceva «quei prestiti» al plurale per i registri del 1444-1458, che Schorbach (1900, n. XVII) lega al solo prestito del 1442. Il cricchetto l'ha respinto ed è fermo: qualità dell'output dell'agente, un quasi riuscito.
- **Capitolo 13: tre punti di accuratezza oltre il registro**, segnalati dal Reviewer come proposte all'autore e non risolti: «non passarono per le stesse mani» (Haber fu consulente proprio sulla crisi dei nitrati, Friedrich e James 2017, pp. 29-30); il nesso causale Nobel → isolamento; «leggi razziali» per l'aprile 1933. Il passaggio editoriale non li ha toccati, e non doveva: i claim restano bloccati e le proposte del Reviewer vanno all'autore. L'11 dicembre il Reviewer li ripropone (proposte 1, 3 e 4, accanto alla 2 su «Haber non c'era») e ne aggiunge uno nuovo (proposta 5): la frase che apre il paragrafo sui costi («L'azoto di sintesi ha anche un costo») attribuisce all'azoto di sintesi una stima che riguarda tutte le perdite di azoto reattivo. Il lettore indipendente segnala lo stesso paragrafo con gravità alta, prima e dopo il passaggio.
- **Il cricchetto aggiunge qualificazioni.** Ogni rilievo chiuso aggiunge chi lo dice e con quale limite. È giusto per i fatti, ma senza contrappeso rende il testo difensivo: è il motivo del passaggio editoriale.
- **Verifica indipendente.** L'Adversarial Reviewer ha aperto le fonti originali per i claim centrali (per esempio la trascrizione di Gottinga dell'atto Helmasperger e De Vinne nel capitolo 6; Mengzi 2A3, Shiji 67 e 121, Mingshi 70 nel capitolo 1) e ha invalidato 5 claim nel capitolo 1 (ultimo giro), 4 nel 6 e 7 nel 13. Le fonti che non ha potuto aprire sono dichiarate nelle revisioni.

## 6. Decisioni narrative significative

- **Haber:** narrazione parallela asimmetrica (il pane e il gas), apertura su un'assenza («Carl Bosch non vide l'ammoniaca.») invece che su una lettera, per non avere tre capitoli pilota su tre aperti su un atto scritto; unico capitolo con sezioni titolate (dieci). È diventata la scelta di forma proposta per il libro (§ 8).
- **Gutenberg:** apertura sul processo e sull'officina; «Gutenberg non c'è» come scelta dichiarata. Il Book-level Reviewer ha segnalato che la formula dell'assenza ora la usano due capitoli: non deve tornare una terza volta.
- **Confucio:** biografia a ritroso dal 1905 (abolizione degli esami) al 479 a.C.; la struttura è stata giudicata giusta da entrambi i lettori esterni, ma l'ordine dei salti all'indietro disorienta.
- **Voce:** dopo le revisioni indipendenti è stata adottata una nuova voce, attribuita all'autore (REG-43, da confermare): Alberto Angela, Alessandro Barbero e un'ironia asciutta alla Mario Seminerio, con limiti scritti (`STYLE_BIBLE.md` § Ironia). Le regole di stile aggiunte durante il pilota sono queste e quelle che le accompagnano (sezioni titolate e note in `STYLE_BIBLE.md` § Forma, nessuna frase sul processo di ricerca), tutte dentro la stessa scelta (REG-43).

## 7. Modifiche alla pipeline

Tutte con test deterministici; nessuna soglia abbassata; le modifiche di metodo erano dette tutte decisioni dell'autore, ma non per tutte ci sono le sue parole: vedi `REGISTRO_DECISIONI.md`, REG-41, REG-42 e REG-43.

| Commit | Che cosa cambia |
|---|---|
| `e9eecbe`, `393b3b3` | Researcher su Opus, poi su Gemini 4 Hydrogen via agy, senza ripiego silenzioso |
| `092dedf` | il Researcher interroga prima il notebook NotebookLM e legge l'ultima revisione avversaria |
| `139a52a`, `b037883`, `f7b720c` | Writer fase 2 non tocca la bozza; `input_sha256` si copia; errori di codex visibili |
| `65492fe` | solo modelli Anthropic per Architect e Adversarial Reviewer (decisione dell'autore, 9 dicembre, REG-01) |
| `fe81171` | tetto d'uscita di claude a 64.000 token |
| `46c4e97` | un'affermazione di assenza nomina le fonti controllate, o si taglia |
| `17ff8b7`, `d8b2a3f` | **cricchetto di revisione mirata**: rilievi strutturati con paragrafi e citazione esatta, paragrafi e claim senza rilievi bloccati, unità accettate solo se chiudono i rilievi senza nuovi problemi, conteggio che deve scendere a ogni iterazione, arresto con rapporto; Adversarial Reviewer su Gemini 4 Neon |
| `a218ee0` | il Writer del cricchetto legge la sezione completa del rilievo e le note che hanno respinto la sua unità; una seconda ricerca per un rilievo rimasto aperto; ripresa solo esplicita (`--resume`) |
| `8d05326` | il Reviewer solo verifica un testo chiuso dal cricchetto; le modifiche che propone vanno all'autore |
| `bb86cac` | **passaggio editoriale** su un capitolo APPROVED (`./ralph.sh N editorial`), da una revisione del lettore; controllo delle sole regressioni da parte dell'Adversarial Reviewer, con il cricchetto sulle regressioni; **note a piè di pagina** controllate dal runner (e rese uniche per capitolo in `publish.sh`); **controllo del metadiscorso** (frasi sul processo di ricerca: respinte nel passaggio editoriale, vietate come aggiunta nel cricchetto, FAIL dell'Editor); nuova voce in `STYLE_BIBLE.md` e `PRD.md` § 3 |

## 8. Confronto qualitativo dei tre manoscritti

Due letture esterne indipendenti, che non hanno visto la pipeline: tre revisioni di Codex (GPT 6.2 Sol) con solo il capitolo e il profilo del lettore, e una recensione esterna del capitolo 1 (ChatGPT) fornita dall'autore. Concordano quasi punto per punto.

| | Confucio (1) | Gutenberg (6) | Haber (13) prima → dopo |
|---|---|---|---|
| Complessivo | 6,5 | 7 | 7 → **8** |
| Incipit e domanda | 6 | 8 | 7 → 9 |
| Struttura e orientamento | 5,5 | 7 | 7 → 7 |
| Densità e selezione | 5 | 6 | 6 → 7 |
| Ritmo | 5,5 | 6 | 6,5 → 7 |
| Chiarezza per il non specialista | 6 | 7 | 6,5 → 8 |
| Voce e prosa | 7,5 | 8 | 8 → 9 |
| Presenza della persona | 6 | 7 | 7 → 7 |
| Conclusione | 6 | 6 | 6,5 → 9 |

- **In comune:** il rigore c'è; manca la gerarchia. Densità (5-6), posta in gioco che arriva dopo i dati, chiuse che aprono un tema nuovo invece di chiudere l'arco, la persona che arretra dietro le prove. La voce è la dimensione migliore.
- **Il divario con la pipeline:** l'Editor dava 10/10 ai capitoli 6 e 13 e il Reviewer 48-49/60; il lettore indipendente li porta a 7. Nessuna fase misurava la lettura.
- **Solo nel capitolo 1:** il testo espone il proprio processo di ricerca (11 frasi trovate dal nuovo controllo, nessuna nei capitoli 6 e 13). È l'effetto di 13 giri contro l'Adversarial Reviewer prima del cricchetto: ogni giro ha aggiunto difese.
- **Il campione del passaggio editoriale (capitolo 13):** il passaggio è stato fatto una volta, sul solo capitolo 13, dalla revisione indipendente del 10 dicembre (`reader_review_13.md`), con la nuova voce.
  - **Che cosa ha fatto:** testo da 3.823 a 3.290 parole (−14%), con 32 note (1.594 parole) per rese, rinvii alle fonti, serie di cifre e nomi secondari; la posta in gioco prima dei dati (terzo paragrafo); la biografia spostata dopo il filo del pane; una sezione nuova sulla commemorazione e una chiusa nuova su Otto Hahn; i cinque «qui» sostituiti dal «noi» del narratore.
  - **Accuratezza:** il controllo delle regressioni (Neon xhigh, sulle fonti originali) ha trovato gli 11 rilievi chiusi tutti mantenuti, nessuno regredito, e 9 errori nuovi, quasi tutti nelle note nuove (pagine di Johnson, attribuzioni dei rinvii, una «frazione di pfennig»); il cricchetto li ha chiusi in due iterazioni (9 → 1 → 0). Senza quel controllo le note sarebbero uscite con 9 errori.
  - **Lettura:** il lettore indipendente, con lo stesso prompt e senza sapere del passaggio, sale da 7 a 8: apertura 7 → 9, chiusa 6,5 → 9, chiarezza 6,5 → 8, voce 8 → 9; struttura e presenza della persona restano a 7. Il Reviewer sale da 49 a 51/60.
  - **Che cosa non ha risolto:** i due rilievi di gravità alta sono gli stessi di prima nella sostanza (la catena dello Zyklon letta come seguito del gas di guerra; il perimetro delle stime sui costi dell'azoto), e il lettore vorrebbe il testo a circa 3.000 parole. Il passaggio ha introdotto due difetti di voce segnalati dal Reviewer: il metodo enunciato al terzo paragrafo e «stesso» quattordici volte. Su due punti i lettori divergono: la chiusa su «lo stesso Hahn» (il Reviewer toglierebbe l'enfasi, il lettore la mette fra le cose da non toccare) e «Che cosa pensasse del gas» (il Reviewer la segnala, il lettore la tiene). Sono scelte per l'autore.

## 9. Questioni aperte

- **Capitolo 1 (BLOCKED):** 5 rilievi bloccanti dell'ultimo giro; non è mai passato per il cricchetto. Poi il passaggio editoriale (11 frasi di metadiscorso da togliere, 7.622 parole contro le 6.000 proposte dal lettore).
- **Capitolo 6 (congelato):** 1 rilievo aperto (B-04, «quei prestiti» in P06). Una ripresa esplicita (`./ralph.sh 6 ratchet --resume`) è la strada prevista, ma la decisione è dell'autore. Poi il passaggio editoriale.
- **Capitolo 13:** ha superato i controlli dopo il passaggio editoriale. Restano 24 proposte del Reviewer per l'autore: 7 di accuratezza (1-7), 6 sul metodo che si vede (8-13), 6 per il lettore (14-19), 4 che richiedono prima il Researcher (20-23: Haber e i nitrati nel 1914, Le Rossignol, Nernst e Ostwald, due verifiche) e una minima su una nota (24). Ci sono poi i 12 rilievi del lettore indipendente, 2 di gravità alta. Nessuna è applicata: il testo chiuso cambia solo se lo decide l'autore, con una nuova passata nella pipeline. Il registro narrativo descrive già il testo nuovo (lo ha aggiornato il passaggio leggero dell'11 dicembre).
- **Revisione globale del Book-level Reviewer** (`./ralph.sh book_review`): non eseguita. Lavora sui capitoli APPROVED e ce n'è uno solo; una revisione «fra capitoli» su un capitolo non direbbe nulla. Le revisioni indipendenti hanno fatto da confronto fra i tre testi.
- **Scelte per tutto il libro:** sezioni titolate (sì, nella nuova `STYLE_BIBLE.md`); glossario e cronologia brevi; bibliografia (le note la alimentano, ma `bibliografia.md` non esiste ancora).
- **Il registro e le note:** il campo `placement` per claim proposto il 10 dicembre non è stato aggiunto al registro delle prove, per non toccare i claim bloccati; la collocazione in nota è nel testo stesso, e l'Adversarial Reviewer controlla le note come il testo.

## 10. Raccomandazione motivata

**In breve: il metodo regge sui fatti. Non regge ancora sulla lettura. Non raccomando di autorizzare gli altri dodici capitoli adesso.** La decisione resta dell'autore.

**Che cosa il pilota dimostra.**
- **Sui fatti la macchina funziona, a patto di passare per il cricchetto.** Sul capitolo 13 l'Adversarial Reviewer su un fornitore diverso, il cricchetto e il Reviewer in sola verifica hanno chiuso 11 rilievi bloccanti in un'iterazione. Dopo la riscrittura editoriale ne hanno chiusi altri 9 senza perdere nessuna correzione precedente. Sul capitolo 6 il cricchetto ha portato 17 rilievi a 2. Dopo la riscrittura del Reviewer, ne ha portati altri 10 a 1. Il capitolo 1, che non ci è mai passato, mostra il contrario: tredici giri di rigenerazione, correzioni che oscillano, un testo che si difende raccontando la propria ricerca.
- **La qualità fattuale non basta.** L'Editor dava 10/10 e il Reviewer 48-51/60 a testi che un lettore indipendente porta a 6,5-7. Nessuna fase misurava la lettura.
- **Il campione dice che il divario si può chiudere senza perdere rigore.** Un solo passaggio editoriale con la nuova voce ha portato il capitolo 13 da 7 a 8 per il lettore e da 49 a 51 per il Reviewer, con −14% di parole e zero regressioni. Restano però i rilievi più gravi: un passaggio libero corregge ciò che vuole, non ciò che il lettore ha segnalato.

**Prossimo passo raccomandato: il ciclo del lettore**, da costruire sulla macchina che c'è già, prima dei dodici:
1. **Reader Advocate.** La revisione indipendente diventa una fase: dopo l'Editor, su un fornitore diverso dal Writer (Codex, GPT 6.2 Sol), con solo il capitolo e il profilo del lettore, rilievi strutturati e nessuna riscrittura. Nei primi capitoli i suoi voti sono consultivi, per tarare le soglie.
2. **Editor-in-Chief e cricchetto editoriale.** Un agente consolida in un solo piano di intervento i rilievi del Reader Advocate, le proposte del Reviewer e i rilievi consultivi dell'Adversarial Reviewer. Per ogni voce indica che cosa fare (tagliare, spostare in nota, spiegare, riordinare) e che cosa preservare. Il piano passa per il cricchetto esistente: i paragrafi senza rilievi restano bloccati e un'unità è accettata solo se chiude la sua voce. Il controllo delle regressioni di questo pilota rilegge i fatti, il Reader Advocate riverifica le voci chiuse, e se il conteggio non scende il ciclo si ferma. Le proposte che toccano un claim (come le 1-5 del Reviewer sul capitolo 13) passano prima dal Researcher.
3. **Contratto del capitolo con budget di parole.** Nella struttura validata l'Architect fase 2 fissa la domanda centrale, l'apertura e la chiusa con il loro richiamo, e un budget di parole per sezione con obiettivo e massimo. Il runner controlla la lunghezza in modo deterministico; superare il massimo richiede una motivazione. Per il capitolo 13 il lettore indica circa 3.000 parole di testo, per il capitolo 1 circa 6.000 contro 7.622.
4. **Soglie del lettore.** Dopo la taratura l'autore fissa i minimi del Reader Advocate (struttura, accessibilità, ritmo, conclusione), accanto a quelli del Reviewer.

**Ordine proposto:**
- implementare i punti 1-3 con test deterministici (circa un giorno sul runner);
- portare il capitolo 1 per il cricchetto sui suoi 5 bloccanti e riprendere il 6 su B-04;
- passare tutti e tre i capitoli per il ciclo del lettore;
- eseguire la revisione globale del Book-level Reviewer sui tre capitoli che hanno superato i controlli;
- solo allora la lettura dell'autore e la decisione in `PILOT_REVIEW.md`.

Il costo per capitolo, misurato sul 13, è di circa 1-2 ore di modello per il passaggio editoriale con il suo cricchetto. La revisione indipendente aggiunge una decina di minuti.

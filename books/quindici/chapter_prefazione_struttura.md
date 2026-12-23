# Prefazione — Struttura: "Prefazione. Come è fatto questo libro"

**Core question (da PRD.md § 4):** Come sono stati scelti i quindici e come è stato scritto il libro: chi ha deciso che cosa, e con quali strumenti?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). La prefazione si scrive per ultima, insieme a introduzione e conclusione (INSTRUCTION.md § 0), perché deve raccontare il metodo come è stato davvero applicato, non come era previsto.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** breve resoconto in prima persona dell'autore, documentato: racconta le decisioni nell'ordine in cui sono state prese, con le ragioni e con i limiti degli strumenti usati.
**Target indicativo:** circa 2.500 parole

## Pre-flight checks (Architect)
- **Continuity check:** la prefazione cita la selezione dei quindici e gli esclusi con le stesse ragioni di `PRD.md` § 8 e dell'introduzione (capitolo 0); se l'introduzione approvata le formula diversamente, vale l'introduzione e la prefazione si allinea.
- **Glossary check:** nessun termine nuovo; usa "seconda vita", "linea" e il grado di certezza solo se servono a spiegare la pipeline.
- **Voce:** è l'unica parte del libro in prima persona dell'autore (Alan Domio, come in `PUBLISH_CONFIG.md`). Le regole epistemiche di `STYLE_BIBLE.md` valgono anche qui; la persona "Lo storico narratore" no: `ralph.sh` dà alla prefazione un prompt di voce proprio (`INSTRUCTION.md` § Writer fase 1, eccezione).
- **Non celebra la tecnologia.** Dice chi è responsabile delle conclusioni (l'autore), come e da chi sono state controllate le fonti, quali limiti hanno gli strumenti e che cosa i controlli non garantiscono, che cosa ha deciso e fatto l'autore. Descrive ciò che è successo davvero, a libro finito.
- **Sovrapposizioni:** il criterio di selezione e lo squilibrio della rosa sono argomenti dell'introduzione; la prefazione racconta **come** si è deciso, l'introduzione **perché** quel criterio. Nessun contenuto dei capitoli biografici.
- **Repository pubblico:** nessun identificativo interno, percorso di file o nome di strumento oltre alle famiglie di modelli (Claude, GPT/ChatGPT, Gemini).

## Ipotesi di lavoro [HYPOTHESIS]
Ipotesi: un lettore si fida di più di un libro scritto con strumenti di intelligenza artificiale se sa esattamente chi ha deciso che cosa: i modelli hanno proposto, discusso, cercato, scritto e corretto; l'autore ha scelto a ogni passaggio (REG-40, REG-42), e ha cambiato la pipeline quando una revisione esterna ne ha mostrato i difetti.

**Domanda di ricerca:** quali decisioni sul libro sono state prese dall'autore, quali sono state proposte da modelli e accolte o respinte, e che cosa è cambiato nella pipeline dopo le revisioni?

**Che cosa la smentirebbe o la correggerebbe:**
- Se i registri delle decisioni mostrassero scelte fatte dai modelli e mai discusse dall'autore, la prefazione deve dirlo invece di attribuirle all'autore.
- Se, a libro finito, la pipeline effettivamente usata fosse diversa da quella descritta in `INSTRUCTION.md` (fasi saltate, cancelli non applicati), la prefazione racconta quella usata davvero.
- Se l'introduzione approvata già racconta la selezione, la prefazione si riduce al metodo di scrittura.

## Grado di certezza
Qui il grado di certezza riguarda il libro stesso, ed è alto: le decisioni sono registrate per iscritto.
- **Documentato:** le sintesi dei due consigli sulla selezione; le decisioni dell'autore (REG-40) con data; la configurazione della pipeline (`INSTRUCTION.md`, `ralph.sh`); le revisioni del primo piano (verifica fattuale e revisione editoriale dell'8 dicembre 2026); la storia del repository.
- **Tradizione:** nessuna.
- **Ricostruzione:** le ragioni non scritte di una scelta; se servono, l'autore le dichiara come sue ragioni di oggi.

## Aperture possibili
- **Un elenco che perde tre nomi.** Diciotto candidati proposti da un modello (Gemini) e la richiesta a un consiglio di tre modelli di toglierne esattamente tre: apre sul fatto che il libro comincia con una sottrazione.
- **Una revisione che dice "no".** La revisione editoriale del primo piano, chiesta a ChatGPT, che conclude "REQUEST CHANGES" e propone di "standardizzare il rigore, non la narrazione".
- Se il materiale non regge una scena, si apre sulla domanda che un lettore farebbe: "chi ha scritto questo libro?"

## Persona e seconda vita
Non applicabile come nei capitoli biografici. Applicata al libro stesso:
- **Dell'autore:** la scelta del tema e del lettore; ogni decisione sulla rosa (compresi i vincoli posti ai consigli); il titolo; l'accettazione o il rifiuto di ciascuna proposta; la decisione di riscrivere la pipeline dopo la revisione.
- **Dei modelli:** la proposta dei diciotto candidati; gli argomenti dei consigli; la ricerca, le strutture, la prosa, le verifiche e le revisioni dentro la pipeline.
- **Ipotesi sulla linea [HYPOTHESIS]:** la linea fra autore e strumenti passa vicino all'autore per le scelte e lontano per l'esecuzione; la prefazione lo verifica sui registri a libro finito.

## Punti contesi
1. **Che cos'era il "consiglio di esperti".** Non un gruppo di persone: tre voci di modelli di fornitori diversi, ciascuna con un ruolo (Claude come storico del mondo, un modello GPT come editor, Gemini come scettico dei controfattuali), moderate da un altro modello. Va detto con queste parole, senza lasciar intendere esperti umani.
2. **Il primo consiglio.** Su diciotto candidati proposti da Gemini (dodici principali e sei riserve), raccomandò di togliere Tim Berners-Lee (all'unanimità), Alessandro Magno e Charles Darwin (a maggioranza di due su tre); l'autore aveva posto due vincoli: Napoleone per lo Stato moderno e il diritto, Turing per la civiltà digitale come emblema di un'opera collettiva. Il disaccordo sul terzo taglio (Darwin, Watt o Cai Lun) fu deciso dall'autore (REG-40).
3. **Cai Lun e il secondo consiglio.** L'autore tolse Cai Lun perché la sua influenza appartiene alla carta, una tecnica già esistente che lui perfezionò e fece adottare, più che alla persona. Il secondo consiglio mise a confronto Confucio e il Buddha per il posto rimasto, con Darwin che restava fuori, e scelse Confucio a maggioranza di due su tre (Gemini preferiva il Buddha); accolse l'obiezione dell'autore su Watt, che resta come emblema della rivoluzione industriale con i debiti verso Newcomen, Smeaton, Boulton e Hornblower dichiarati. L'autore confermò Confucio.
4. **La pipeline.** Architect, Researcher, Writer, Editor, Reviewer, ciascuno un modello che legge solo i file su disco. Va spiegata in termini di che cosa fa ciascuno e di che cosa non può fare (per esempio: il Writer non può usare un fatto che non sia nel registro delle prove).
5. **Le due revisioni del primo piano.** Una verifica fattuale indipendente trovò sette errori maggiori nelle strutture dei capitoli (per esempio una data di nascita data per documentata, un incarico di governo negato); la revisione editoriale di ChatGPT mostrò che le regole rischiavano di produrre quindici capitoli uguali e una prosa artificiale. Da lì: standardizzare il rigore e non la narrazione; strutture come ipotesi e non come tesi; cancelli fattuali indipendenti dai punteggi; una sola voce narrante; nessuna scena inventata. La prefazione racconta entrambe, con gli errori, perché sono la prova che il metodo si corregge.
6. **Limiti dichiarati.** I modelli possono sbagliare fatti e citazioni; per questo il libro ha un registro delle prove e cancelli fattuali. La prefazione dice che cosa questi controlli garantiscono e che cosa no.

## NUF — Narrative Utility Functions
```
utility(factual) [BLOCCANTE]: La composizione dei due consigli (tre modelli di fornitori diversi con i loro ruoli, un moderatore) e i loro esiti (i tre tagli del primo, Confucio due a uno nel secondo) sono riportati come nei registri delle decisioni → score += 1

utility(factual) [BLOCCANTE]: Le decisioni dell'autore (REG-40) (i vincoli posti ai consigli, l'uscita di Cai Lun, Watt come emblema, la scelta di Confucio, la riscrittura della pipeline) sono distinte dalle proposte dei modelli, con data → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire che cosa nel libro è stato deciso da una persona e che cosa è stato proposto, cercato o scritto da modelli → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può spiegare con parole sue a che cosa servono il registro delle prove e i cancelli fattuali, e che cosa non garantiscono → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: Il lettore esce dalla prefazione con fiducia nel metodo per la sua trasparenza, non per le sue promesse.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)
Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dai registri.

### Beat 1 — "Diciotto meno tre"
**Core question:** Come si è arrivati ai quindici, e chi ha deciso?
**Target:** 800-900 parole
**Funzione:** Hook (l'elenco) → Establish (il consiglio di tre modelli e il moderatore) → Complicate (i disaccordi e le decisioni dell'autore (REG-40)).
**Key facts da cercare (Researcher):**
- Dalla sintesi del primo consiglio: i diciotto candidati, i tre tagli con le maggioranze, i vincoli dell'autore su Napoleone e Turing.
- Dalla sintesi del secondo consiglio: Confucio contro il Buddha, il voto due a uno, l'obiezione su Watt accolta.
- La ragione dell'autore per togliere Cai Lun, con data.

### Beat 2 — "Cinque ruoli e un registro"
**Core question:** Come è stato scritto ogni capitolo, e che cosa può fare e non fare ciascun modello?
**Target:** 700-800 parole
**Funzione:** Establish → Resolve.
**Key facts da cercare (Researcher):**
- La pipeline effettivamente usata (da `INSTRUCTION.md` e dalla storia del repository), con le fasi e gli stati.
- Quali famiglie di modelli hanno svolto quali fasi (da `ralph.sh`), senza dettagli tecnici superflui.

### Beat 3 — "La revisione che ha cambiato il piano"
**Core question:** Che cosa hanno trovato la verifica fattuale e la revisione editoriale del primo piano, e che cosa è cambiato?
**Target:** 700-800 parole
**Funzione:** Complicate (gli errori e il rischio di uniformità) → Resolve (i cambiamenti) → Land (i limiti che restano).
**Key facts da cercare (Researcher):**
- I sette errori maggiori della verifica fattuale, in sintesi, e la loro correzione.
- Le richieste principali della revisione editoriale di ChatGPT e come sono entrate nella pipeline.

## REVIEWER READINESS NOTES
- **Tension points:** (1) un libro sull'attribuzione deve attribuire con precisione anche il proprio lavoro; (2) la tentazione di presentare il consiglio di modelli come autorità: va evitata.
- **Catene da rendere esplicite:** proposta del modello → discussione → decisione dell'autore (REG-40); errore trovato → regola cambiata.
- **Guardie di proporzionalità:** né entusiasmo per lo strumento né scuse rituali; nessun nome di strumento oltre alle famiglie di modelli; nessun identificativo interno.

## RESEARCHER BRIEF
- **Fonti:** non pubbliche. I registri delle decisioni dell'autore (REG-40), le sintesi dei due consigli e le due revisioni del primo piano sono fuori dal repository: il Researcher non li cerca sul web e marca `[BLOCKED: needs human input — estratti pubblicabili dei registri delle decisioni e delle sintesi dei consigli]` finché l'autore non li fornisce.
- **Fonti nel repository:** `PRD.md` § 8, `INSTRUCTION.md`, `BOOK_ARCHITECTURE.md`, la storia dei commit della cartella del libro.
- Oltre al dossier, scrivere `evidence_chapter_prefazione.yaml` (INSTRUCTION.md § Researcher), con un claim per ogni decisione citata.

## TARGET
- **Word count:** circa 2.500 parole (indicativo)
- **Apertura:** l'elenco di diciotto nomi e la richiesta di toglierne tre, come una delle aperture possibili.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dall'autore; nessuna sintesi imposta, nessuna frase memorabile per effetto.

# Editorial Check — Capitolo 8 (Newton. Il sistema del mondo)

**Verdetto:** PASS (0 regressioni bloccanti P0; 2 note advisory P2 di allineamento del registro delle prove).

## Stato dei rilievi bloccanti chiusi (`locked_findings.json`)

Il file `.ralph/chapter_8/locked_findings.json` del testo approvato non contiene rilievi bloccanti chiusi (`"findings": []`, `"invalidated_claims": []`). Nessun rilievo precedente è quindi regredito.

## Verifica delle modifiche rispetto al testo approvato

Confronto puntuale tra `.ralph/chapter_8/approved_text.md` e `chapter_8.md` (con la numerazione di `.ralph/chapter_8/paragraphs.md`). Sono stati modificati 20 paragrafi (`P06`, `P07`, `P14`, `P15`, `P16`, `P30`, `P32`, `P33`, `P34`, `P35`, `P44`, `P45`, `P50`, `P57`, `P59`, `P68`, `P73`, `P75`, `P80`, `P81`). Nessuna modifica introduce un errore sostanziale, una perdita di qualificazione essenziale o un falso nesso causale; al contrario, diverse correzioni migliorano l'aderenza alle fonti primarie:

- **`P06` (`C02`, F):** «in parte in stenografia» → «in stenografia». Verificato sul manoscritto del Fitzwilliam Notebook (`ALCH00069`, The Newton Project, *Editorial Note 1*): l'intero elenco dei 57 peccati (`<3r>`, `<3v>`, `<4v>`) è scritto nella stenografia di Thomas Shelton (mentre «in parte» vale per il taccuino nel suo insieme). Nessuna regressione; più preciso.
- **`P07` (`C05`, F):** taglio di «la pendenza di una curva in ogni suo punto» e aggiunta di «come» davanti a «la velocità di un corpo che accelera». Semplificazione corretta.
- **`P14` (`C32`, F):** parafrasi più snella dell'anagramma dell'*Epistola posterior* (24 ottobre 1676 O.S.), priva di virgolette e qualificata da «più o meno questo». Senso integro.
- **`P15` (`C07`, F):** «alla Royal Society che con la filosofia aveva chiuso» → «al segretario della Royal Society che, chiusa l'ultima lite, avrebbe chiuso anche con la filosofia». Verificato sulla lettera a Henry Oldenburg del 18 novembre 1676 O.S. («if I get free of Mr Linus's buisiness I will resolutely bid adew to it eternally»): più accurato.
- **`P16` (`C33`, F):** aggiustamento di raccordo («C'è poi un dettaglio.» → «Quello stesso ottobre, però,»). Nessuna variazione fattuale.
- **`P30` (`C15`, F):** «nove fogli» → «nove pagine». Verificato su George E. Smith (*Stanford Encyclopedia of Philosophy*, 2007, § 1.2: «nine-folio-page manuscript»): più fedele alla fonte rispetto alla formulazione del registro (vedi nota advisory `A-02`).
- **`P32`–`P33` (`C16`, `C23`, `C48`, `C52`, F/T):** aggiunta di «Il grosso lo scrisse in diciassette o diciotto mesi» (più fedele a `NATP00353` e alla consegna scaglionata dei Libri II–III nel 1687); sostituzione di «Ricordava il padrone in giardino» con «Si raccontava anche del padrone in giardino» e di «Nello stesso giardino c'erano le fornaci» con «In un altro giardino, il suo, accanto alle camere, c'erano le fornaci». Verificato direttamente su Humphrey Newton (`THEM00033`, Keynes MS 135) e William Stukeley (`OTHE00001`): le figure tracciate col bastone sulla ghiaia del *Fellows' garden* provengono da Stukeley, non da Humphrey Newton, che invece colloca il laboratorio con i fuochi primaverili e autunnali nel giardino privato di Newton accanto alla cappella. Correzione pienamente riuscita di due imprecisioni del testo approvato (vedi nota advisory `A-01`).
- **`P34` (`C20`, F):** «scrisse» → «scriverà». Tempo narrativo coerente con la stesura 1684–1687 e la stampa del 1687/1728.
- **`P35` (`C05`, `C20`, F):** aggiunta della spiegazione del fattore «sessanta volte sessanta più debole» e di «Stavolta i numeri combaciano». Verificato sul testo latino del Libro III, Prop. IV, Theor. IV dei *Principia* (1687, Project Gutenberg #28233: `60 × 60`, 1 minuto primo lunare vs 1 minuto secondo terrestre, `15-1/12` piedi parigini). Chiarimento corretto.
- **`P44` (`C13`, F):** taglio di ripetizioni già esposte in `P23`. Nessuna perdita di qualificazione sulla fonte (la lettera di Halley resta esplicitata).
- **`P45` (`C19`, F):** «e lì il suo nome non c'era» → «Il nome, solo in quella riga». Verificato sull'intero testo latino della prima edizione dei *Principia* (1687, Libri I–III, Project Gutenberg #28233): `Hookius` compare una sola volta in tutto il volume stampato del 1687, nello *Scholium* a Libro I, Prop. 4 (`Wrennus, Hookius & Halleus`). Pienamente confermato.
- **`P50` (`C25`, F):** «passò alla Zecca centoventitré giorni a interrogare [...] Raccolse circa duecento deposizioni» → «andò alla Zecca centoventitré giorni, e tenne più di cento interrogatori [...] Raccolse deposizioni». Più preciso rispetto a `C25` (distingue i 123 giorni di presenza dai >100 interrogatori); il taglio di «circa duecento» è legittimo.
- **`P57` (`C31`, F):** snellimento («vent'anni prima», 1684 vs 1704) e taglio del rimando ai nove fogli. Corretto.
- **`P59` e `P80` (`C14`, `C35`, F/T):** il riferimento ad Abraham de Moivre come membro del comitato del 1712 è spostato da `P59` alla nota `[^2]` (`P80`: «poi fra i giudici di Leibniz»). Cronologicamente corretto (visita di Halley 1684 → comitato 1712 → racconto 1727).
- **`P68` (`C05`, F):** taglio di «, li abbiamo». Nessuna variazione fattuale.
- **`P73` (`C42`, F):** «le riscrisse per i lettori del Continente nei segni che conoscevano» → «in coda rifece le principali nei segni che i lettori del Continente conoscevano». Più preciso rispetto alla struttura effettiva dei *Principes mathématiques* (1759), dove la traduzione del testo newtoniano conserva le prove geometriche e il rifacimento in calcolo leibniziano è nella *Solution analytique* in appendice al secondo volume.
- **`P75` (`C44`, F):** taglio di «di oltre seicento giorni» e precisazione «Vicino al Sole passò il 13 marzo» (distingue chiaramente l'avvistamento del 25 dicembre 1758 dal perielio del 13 marzo 1759). Miglioramento di chiarezza.
- **`P81` (`C39`, `C40`, T):** «La raccontarono, fra il 1726 e il 1728, Stukeley, il marito della nipote e un paio di altri. Nelle carte di Newton che precedono quegli anni...» → «La seppero in quegli anni, da lui o da chi gli stava vicino, Stukeley, il marito della nipote e un paio di altri. Nelle carte di Newton più vecchie...». Più accurato: Stukeley udì la storia nel 1726 ma stese la bella copia delle *Memoirs* nel 1752, e Voltaire la apprese da Catherine Barton («da chi gli stava vicino»).

## Regressioni bloccanti (P0)

Nessuna.

## Note advisory (P1–P3)

### A-01 · C16 · dossier_misreading · ADVISORY

- **Paragrafi:** `P32`, `P33`
- **Citazione:** «Si raccontava anche del padrone in giardino, che si ferma, raccoglie un bastone, traccia una figura sulla ghiaia e se ne va; e dei professori del Trinity che nei giorni seguenti ci girano intorno per non calpestarla.» / «In un altro giardino, il suo, accanto alle camere, c'erano le fornaci.»
- **Tipo:** FACT
- **Gravità:** P2
- **Prova e grado di certezza:** Alta certezza, verificata direttamente sui testi primari. Nelle due lettere di Humphrey Newton a John Conduitt (`Keynes MS 135`, The Newton Project `THEM00033`, datate **17 gennaio e 14 febbraio 1727/8 O.S.** — non 17 febbraio come indicato in `C16`) compaiono i pasti dimenticati, l'unica risata (con rinvio alla lettera di Stukeley sull'episodio di Euclide) e il laboratorio con i fuochi primaverili e autunnali nel giardino privato di Newton, ma **non** l'episodio delle figure tracciate con un bastone sulla ghiaia. Quest'ultimo compare invece nelle *Memoirs* di William Stukeley (`OTHE00001`), riferito ai *Fellows' gardens*. Il passaggio editoriale ha già corretto il testo del capitolo in `P32` e `P33`, ma `C16` in `evidence_chapter_8.yaml` mantiene ancora l'attribuzione impropria a Humphrey Newton e la data del 17 febbraio.
- **Effetto sul lettore:** Nessun inganno sul lettore del capitolo, perché la prosa di `chapter_8.md` è ora esatta; resta soltanto un disallineamento interno del registro delle prove (`C16`).
- **Intervento minimo e costo:** Nessuna modifica necessaria al testo di `chapter_8.md`. In un eventuale aggiornamento del registro delle prove, correggere `C16` (data `14 febbraio 1727/8 O.S.` e attribuzione dell'aneddoto della ghiaia a Stukeley, `OTHE00001`). Costo sulla prosa: nullo.
- **Esito:** [aperto]

### A-02 · C15 · dossier_misreading · ADVISORY

- **Paragrafi:** `P30`
- **Citazione:** «A novembre Halley ricevette nove pagine.»
- **Tipo:** FACT
- **Gravità:** P2
- **Prova e grado di certezza:** Alta certezza, verificata su George E. Smith, «Isaac Newton», *The Stanford Encyclopedia of Philosophy* (2007, § 1.2), che definisce *De Motu Corporum in Gyrum* «a nine-folio-page manuscript» (nove pagine in formato in-folio, non nove fogli). Il passaggio editoriale ha reso la prosa più fedele alla fonte rispetto al registro (`C15`, che parla di «9 fogli»).
- **Effetto sul lettore:** Nessuno; il lettore riceve l'informazione corretta («nove pagine»).
- **Intervento minimo e costo:** Nessuna modifica al capitolo; allineare «9 fogli» a «9 pagine in-folio» in `C15` se il registro venisse rivisto. Costo sulla prosa: nullo.
- **Esito:** [aperto]

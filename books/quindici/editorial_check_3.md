# Controllo delle regressioni — Capitolo 3 (Gesù. Il predicatore di Galilea)

Esito: **PASS** — **0** regressioni bloccanti (`BLOCKING`), **0** note (`ADVISORY`).

## Rilievi bloccati (`locked_findings.json`)

`locked_findings.json` non contiene rilievi bloccati (`"findings": []`): il testo approvato non ha richiesto una revisione mirata a cricchetto su rilievi P0 aperti.

Per completezza si è controllato anche che il testo rivisto non reintroduca alcuno dei cinque problemi già chiusi nel registro delle prove (`invalidated_claims` in `locked_findings.json`: `C37`, `C47`, `C48`, `C72`, `C78`):

- `C37` (assenza di scritti di Gesù; paragone con Socrate): assente dal testo.
- `C47` (cifre della folla pasquale in Flavio Giuseppe): assente dal testo (`P31` dice soltanto «La città era piena»).
- `C48` (crocifissione sotto Pilato e portata dei testimoni): invariato rispetto al testo approvato (`P04`, `P37`, `P38`), pienamente coerente con il registro.
- `C72` (tolleranza prima del 313): `P62` e la nota `P72` (`[^5]`) riprendono parola per parola il testo approvato senza presentare l'accordo del 313 come primo atto di tolleranza né come «editto di Milano».
- `C78` (leggi contro i sacrifici nel IV secolo): assente dal testo (la nota `P72` nomina solo la legge del 380 di Teodosio e dei suoi colleghi, `C77`).

## Modifiche verificate rispetto al testo approvato

Il confronto integrale fra `approved_text.md` e `chapter_3.md` (note comprese) rileva dodici interventi locali. Nessuno introduce una regressione P0 né un problema P1–P3; diversi migliorano la precisione dell'attribuzione alle fonti:

1. **`P09` (`C82`) — Miglioramento:** «un fratello di Gesù che manda gente» → «un fratello di Gesù da cui arriva gente». Più fedele al greco di Galati 2,12 (`τινας ἀπὸ Ἰακώβου`, «alcuni da parte di Giacomo», già in `P07`), che non stabilisce se Giacomo li abbia inviati personalmente.
2. **`P13` (`C22`) — Neutro:** «Ai suoi seguaci, in seguito» → «Ai suoi seguaci, col tempo». Ritocco lessicale privo di effetti fattuali; il dato sul battesimo e la protesta di Giovanni in Matteo 3,14 restano intatti.
3. **`P18` (`C89`) — Miglioramento:** «In una c'è un uomo che prepara una grande cena» → «In una, che abbiamo da Luca, un uomo prepara una grande cena». Attribuisce esplicitamente la parabola a Luca 14,15-24 (dove risponde alla beatitudine sul regno di Dio al v. 15), distinguendola dalla versione divergente di Matteo 22,1-14.
4. **`P33` (`C40`, `C44`) — Miglioramento:** «Nel Tempio, raccontano i Vangeli, Gesù rovesciò i tavoli dei cambiavalute. Citava il profeta Isaia: la casa di Dio sarà chiamata casa di preghiera «per tutte le nazioni».» → «Nel Tempio, scrive Marco, …». Corregge una leggera imprecisione del testo approvato: solo Marco 11,17 conserva «per tutte le nazioni» (`πᾶσιν τοῖς ἔθνεσιν`) accanto al rovesciamento dei tavoli dei cambiavalute (11,15).
5. **`P42` (`C98`) — Taglio legittimo:** eliminato «e la spedirono a Gerusalemme» nella frase su Teuda («Arrivò prima la cavalleria, e a Teuda tagliarono la testa.»). Il taglio non rende fuorviante ciò che resta, confermato da Flavio Giuseppe (*Antichità giudaiche* XX.97-98).
6. **`P45` (`C14`) — Taglio legittimo e selezione fedele:** «primo Cefa, poi i Dodici, poi più di cinquecento persone in una volta, poi Giacomo, poi tutti gli apostoli. In fondo aggiunge sé stesso.» → «primo Cefa, cioè Pietro, più avanti Giacomo, e in mezzo più di cinquecento persone in una volta. In fondo aggiunge sé stesso.». L'ordine di 1 Corinzi 15,5-8 è rispettato (Cefa al v. 5, oltre cinquecento al v. 6 fra Cefa e Giacomo, Giacomo al v. 7, Paolo per ultimo al v. 8), e «più avanti» / «in mezzo» non fanno credere che la lista contenga solo quattro voci.
7. **`P46` (`C15`) — Taglio legittimo:** eliminata la frase «Che cosa si siano detti non lo scrive.» prima di «Possiamo immaginare che a raccontare, per una volta, fosse l'altro.». La frase che resta era già identica nel testo approvato e dichiara apertamente la congettura («Possiamo immaginare»), senza spacciare nulla per attestato né violare il cancello più stretto del capitolo.
8. **`P48` (`C60`) — Miglioramento:** «Passarono quattordici anni e Paolo tornò a Gerusalemme, con Barnaba.» → «A Gerusalemme Paolo tornò dopo quattordici anni, con Barnaba.». Più vicino alla formulazione di Galati 2,1 (`διὰ δεκατεσσάρων ἐτῶν`) e meno esposto a legare i quattordici anni al paragrafo precedente su Antiochia.
9. **Taglio dopo `P50` (`C05`) — Taglio legittimo:** rimosso il capoverso «Giacomo restò a Gerusalemme. Nel 62 un sommo sacerdote lo fece lapidare.». Nessun passo successivo dipende da questa notizia né diventa fuorviante per la sua assenza.
10. **`P53` (`C63`, `C82`, `C83`) — Miglioramento:** «Per quella tavola aveva litigato con Cefa davanti a tutti.» → «Per la tavola di Antiochia aveva litigato con Cefa davanti a tutti.». Elimina l'ambiguità con la tavola di Corinto appena nominata in `P52`.
11. **`P62` (`C74`, `C75`, `C106`) — Riordino neutro:** invertito l'ordine interno fra le due frasi su Costantino e Nicea e le due sull'accordo del 313 (`[^5]`) e sulla persecuzione precedente. Fatti, date, pronomi e numerazione delle note restano coerenti.
12. **`P66` (`C75`, `C109`, `C110`) — Miglioramento:** «Molte chiese d'Oriente facevano ancora i conti con gli ebrei, e dovevano smettere.» → «Molte chiese d'Oriente la regolavano ancora sulla Pasqua degli ebrei, e dovevano smettere.». Rende trasparente e storicamente accurato il nodo del computo pasquale attestato dalla lettera sinodale di Nicea e dalla lettera di Costantino in Eusebio (*Vita di Costantino* III.18-19).

## Regressioni (BLOCKING)

Nessuna regressione bloccante.

## Note (ADVISORY)

Nessuna nota.

## Fonti riaperte per le affermazioni modificate

- `C14`: 1 Corinzi 15,5-8 (SBLGNT) — ordine delle apparizioni.
- `C15`: Galati 1,18-19 (SBLGNT) — visita di Paolo a Cefa e incontro con Giacomo.
- `C22`: Matteo 3,14 (SBLGNT) — protesta di Giovanni al battesimo.
- `C40`, `C44`: Marco 11,15-17 (SBLGNT) — rovesciamento dei tavoli dei cambiavalute e citazione di Isaia 56,7 con «πᾶσιν τοῖς ἔθνεσιν».
- `C60`: Galati 2,1 (SBLGNT) — ritorno a Gerusalemme dopo quattordici anni.
- `C75`: Lettera sinodale del Concilio di Nicea (325, trad. NPNF) — chiese d'Oriente che seguivano l'uso ebraico per la Pasqua.
- `C82`: Galati 2,12 (SBLGNT) — «τινας ἀπὸ Ἰακώβου».
- `C89`: Luca 14,15-16 (SBLGNT) — contesto sul regno di Dio e inizio della parabola della grande cena.
- `C98`: Flavio Giuseppe, *Antichità giudaiche* XX.97-98 (trad. Whiston) — cavalleria di Fado e decapitazione di Teuda.
- `C106`: Eusebio di Cesarea, *Vita di Costantino* III.15 (trad. NPNF) — ventesimo anno di regno, banchetto dei vescovi, guardie con spade sguainate.
- `C109`, `C110`: Eusebio di Cesarea, *Vita di Costantino* III.18-19 (trad. NPNF) — lettera di Costantino sulla data comune della Pasqua, il computo ebraico e la formula «nulla in comune».

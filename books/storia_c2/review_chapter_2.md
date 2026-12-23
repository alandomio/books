# Revisione — Capitolo 2: La frattura religiosa (storia_c2, IT)

**Revisore:** THE REVIEWER (senior editor e custode della continuità)
**Data:** 6 novembre 2026
**File rivisto:** `chapter_2_it.md` (versione dell'Editor, 2.935 parole) contro `PRD.md`, `STYLE_BIBLE.md`, `chapter_2_struttura.md`, `dossier_chapter_2.md`, `MYSTERY.md`, `chapter_0_it.md`, `chapter_1_it.md`, `appendice_chapter_2.md`.

---

## 1. Sintesi

È un buon capitolo, solido nei fatti e nella forma. Le sei parti ci sono tutte, nell'ordine giusto. Le tre scene stanno tra 650 e 665 parole e ognuna ha un oggetto che fissa il concetto: il foglio appeso che sfugge all'autore, il frontespizio senza città, il registro del libraio. Il capitolo segue fedelmente il dossier sui punti delicati: l'affissione alla porta resta una "tradizione discussa", la stampa è a Schwäbisch Hall e non a Tubinga, l'*Abecedarium* ha "otto fogli, cioè sedici pagine", le istituzioni cattoliche nascono in anni diversi, il dato sull'alfabetizzazione usa la dicitura `[NO SOURCE]` alla lettera. La fine della seconda scena ("Lo dice forte. Troppo forte.") è il momento più forte del capitolo, e il filo del mistero chiude con una conseguenza visibile: il testimone è perso.

I problemi sono puntuali, ma uno è serio:
- **un errore di continuità nella prima riga del capitolo**: si dice che la missione precedente "si è chiusa nel 1522, con una nave che finiva il giro del mondo", ma il capitolo 1 si ferma al 1498 e non parla mai di quel viaggio;
- **il segno del mistero è sulla botte, mentre il canone di `MYSTERY.md` e il titolo del filo lo mettono sul carro**;
- **un verdetto che apre quasi come quello del capitolo 1** ("Nessuna delle due…"), al secondo esito "nessuna delle due" di fila, con un nesso causale sbagliato nella frase finale;
- alcune parole che una dodicenne non conosce, usate senza spiegazione: *compositore*, che lei leggerebbe come il musicista, *frontespizio*, *eresia*, *diocesi* e *remissione* nel glossario;
- un MEMO che pronuncia mezzo verdetto al posto del lettore ("la stampa da sola non basta").

Ho corretto tutto inline (§ 6). `checks.sh` passa prima e dopo.

---

## 2. Punteggio e decisione

| # | Dimensione | Voto | Motivo in una riga |
|---|---|---:|---|
| 1 | Racconto e struttura | 8/10 | Schema completo e scene che tirano; errore di continuità nell'apertura. |
| 2 | Leggibilità per 11-13 anni | 8/10 | Gulpease 80,8 e frase media 7,8; cinque parole non spiegate e un blocco di cinque date di fila nella terza scena. |
| 3 | Accuratezza storica | 8/10 | Nessuna contraddizione col dossier; un nesso causale sbagliato nel debriefing e due ambiguità (Trubar "serve" ancora a Trieste? quale casa gli tolgono?). |
| 4 | Alex e Maja | 8/10 | Voci distinte e nessuno sempre in ragione; Alex fa un po' troppo la spalla nella seconda scena. |
| 5 | Documento e checkpoint | 7/10 | Documento vero e domanda buona, ma il frontespizio in gotico tedesco non si "guarda", si legge in traduzione; secondo "nessuna delle due" di fila con un verdetto quasi identico al cap. 1. |
| 6 | Voglia di continuare | 8/10 | Cliffhanger forte e un gancio sul "lago che scompare" che parla alla lettrice; la terza scena (Roma, commissari, date) è la più faticosa per lei. |
| | **Totale** | **47/60** | |

**Decisione: REVIEWER_CORRECTIONS** (36-47). Ho riscritto i paragrafi indicati qui sotto e ho ricontrollato con `checks.sh` dopo ogni gruppo di modifiche.

| Misura (`checks.sh`) | Prima | Dopo |
|---|---:|---:|
| Parole | 2.935 | 3.006 |
| Gulpease | 80,8 | 80,1 |
| Frase media | 7,8 | 8,0 |
| Glossario | 5 | 5 |
| Firme | 3 (2 Maja) | 3 (2 Maja) |
| Cosa devi ricordare | presente | presente |

---

## 3. Rilievi, con citazioni esatte

Stato: **[CORRETTO]** = modificato inline; **[NOTA]** = lasciato, con indicazione per i capitoli successivi o per la stampa.

### 3.1 Racconto e struttura

- **[CORRETTO] Continuità con il capitolo 1 (grave).** *"Mission Control ad Alex e Maja. Si torna nel Cinquecento."* e *"L'ultima missione si è chiusa nel 1522, con una nave che finiva il giro del mondo. Ora facciamo un passo indietro di cinque anni."* Il capitolo 1 copre il 1415-1498 (ultima data della linea del tempo: da Gama 1498) e non nomina mai Magellano né il 1522. La lettrice che ha appena finito il capitolo 1 si chiede: "Quale nave? Me lo sono perso?". In più "si torna" è sbagliato: nel Cinquecento non ci sono ancora stati. L'errore viene dalla struttura (`chapter_2_struttura.md`, Tempo detto in chiaro), che citava il viaggio del 1522 presente nel dossier 1 ma non nel testo del capitolo 1.
- **[CORRETTO]** Nell'ipotesi iniziale: *"Un prete delle terre slovene finisce in esilio, vicino a una tipografia tedesca."* "Vicino a una tipografia" è goffo e non è il senso giusto (Trubar fugge nelle terre tedesche, dove si stampa). Ora: *"Un prete delle terre slovene fugge nelle terre tedesche, dove si stampano libri."*
- **Funziona:** la crepa (*"Fila liscio. Eppure qualcosa non torna. Un torchio può copiare qualunque lingua."*) è detta e non risolta, come chiede la Style Bible. Le chiusure di scena sono concrete e senza morale (*"Chi li ha scritti è lontano, e non può più riprenderli."*; *"E a sapere subito quale non si deve più leggere."*). Il filo sta tra checkpoint e verdetto: fa da pausa tra la scelta e la risposta, ed è un buon effetto.

### 3.2 Leggibilità

- **[CORRETTO]** *"Le dita del compositore sono nere fino alle nocche."* Per una dodicenne il compositore è uno che scrive musica. Ora una riga nella voce di Maja scioglie l'equivoco.
- **[CORRETTO]** *"Il correttore mi passa il frontespizio del catechismo."* La parola torna altre tre volte (scena 3, documento) e non è mai spiegata. Ora è spiegata alla prima occorrenza: *"la prima pagina con il titolo"*.
- **[CORRETTO]** *"Nel 1542 nasce l'Inquisizione romana, un tribunale contro l'eresia."* La parola *eresia* non è spiegata. Ora: *"…contro l'eresia, cioè le idee che la Chiesa condanna."*
- **[CORRETTO]** *"Ogni vescovo deve vivere nella sua diocesi."* Ora: *"…nella sua diocesi, in mezzo alla sua gente."* Il senso si capisce senza una definizione da dizionario.
- **[CORRETTO]** Glossario: *"Indulgenza: remissione di una pena religiosa. Lutero ne critica la predicazione, come se si potesse comprare."* La definizione è più difficile del termine (*remissione*) e la seconda frase è ambigua: chi pensa che si possa comprare, Lutero o i predicatori?
- **[CORRETTO]** *"Nero, denso, colla come il catrame."* "Colla" qui non è un verbo italiano. Ora: *"appiccicoso come il catrame"*.
- **[NOTA]** Il passaggio più denso del capitolo sono due interventi di MEMO di fila con cinque date (*"Nel 1540 il papa approva i Gesuiti… Nel 1542 nasce l'Inquisizione romana…"* / *"Il Concilio di Trento si apre nel 1545 e chiude nel 1563. Primo Indice romano: 1559. Indice nuovo, con regole per correggere: 1564."*). L'ho lasciato perché la struttura impone la sequenza contro il "falso simultaneismo" del dossier. Suggerimento per l'impaginazione: aggiungere **1540** e **1542** alla linea del tempo d'apertura (sono nel dossier, Beat 5), così il lettore vede le date mentre MEMO le dice.
- **[NOTA]** *"un patriota illirico"* resta senza spiegazione. Una glossa servirebbe, ma il dossier non spiega "illirico"; il termine tornerà con le Province Illiriche nel capitolo 7.

### 3.3 Accuratezza storica

- **[CORRETTO] Nesso causale sbagliato nel verdetto.** *"Senza la casa di Trieste, chi lo proteggeva e chi portava i fogli sui carri, quei libretti sarebbero rimasti in un'officina."* La casa di Trieste spiega la formazione di Trubar, non l'uscita dei libri dall'officina. "Chi lo proteggeva" non è mai mostrato nelle scene, e il verdetto deve richiamare prove viste. Riscritto (§ 5.3).
- **[CORRETTO]** *"Dal 1524 serve a Trieste il vescovo Pietro Bonomo"*: in una scena del 1550 questo presente fa pensare che Trubar sia ancora al suo servizio (Bonomo muore nel 1546). Inoltre il paragrafo seguente dice *"il ragazzo"* senza averlo introdotto. Ora: *"Nel 1524, ancora ragazzo, entra a Trieste al servizio del vescovo Pietro Bonomo"*.
- **[CORRETTO]** *"Nel 1547 il nuovo vescovo di Lubiana perseguita chi segue le idee di Lutero. Nel 1548 Trubar fugge […] e gli tolgono la casa."* Il testo non dice mai che Trubar segue Lutero: la lettrice deve dedurlo. E il lettore che ha appena letto di Trieste pensa che la casa tolta sia quella. Ora: *"…e Trubar è tra loro"* e *"la casa di Lubiana"* (dossier, Beat 3: sequestro della casa in Levstikov trg).
- **[CORRETTO]** *"Nessuno la cita mai, questa riga."* (la parola *Slovenci*). È il tic di Maja, ma detto così è falso proprio per il pubblico sloveno e di confine: in Slovenia quella riga si studia a scuola. Ora Maja dice ciò che sa: *"A casa mia questa riga la conoscono tutti. Fuori, quasi nessuno."*
- **[CORRETTO]** *"Poi lo gira, e cerca sul retro un permesso scritto a mano."* Il dossier (Beat 5, LIFE-HACK) dice che ogni foglio stampato doveva recare l'autorizzazione "firmata a mano". La firma a mano su ogni copia stampata è improbabile: di norma si firmava il manoscritto e l'*imprimatur* si stampava nel libro. Ho reso la riga compatibile con entrambe le letture (*"il permesso di stampa"*). **Da verificare nel dossier prima della stampa** (README, controllo citazioni).
- **[CORRETTO]** MEMO alla fine della prima scena: *"Nota: la stampa da sola non basta. Negli anni seguenti Lutero avrà bisogno della protezione di principi e città."* La Style Bible dice che MEMO "non sceglie mai al posto dei cronoriporter quale lettura delle prove regga". "La stampa da sola non basta" è mezzo verdetto del checkpoint, detto da MEMO. Ora MEMO dà solo il fatto: *"negli anni seguenti, oltre ai torchi, Lutero avrà bisogno della protezione di principi e città."*
- **Verificato senza rilievi:** 31 ottobre 1517, lettera all'arcivescovo con 95 tesi in latino; affissione come tradizione discussa; ristampe senza il permesso dell'autore; Lipsia, Norimberga e Basilea; "si stimano centinaia di copie" (ESTIMATE reso con prudenza); il life-hack dell'umettatura; Trubar figlio di mugnaio, cantore e servitore di Bonomo, le quattro lingue; Textor nel 1547, fuga nel 1548, condanna in contumacia; Interim "due anni fa", nomi falsi, luogo e data assenti; il correttore che non capisce lo sloveno e corregge "a vista"; "otto fogli, cioè sedici pagine"; i manoscritti precedenti; dicitura `[NO SOURCE]` sull'alfabetizzazione usata alla lettera; teli cerati, botti asciutte, balle di lana; 1540, 1542, 1545-1563, 1559, 1564; conferma dei decreti a gennaio 1564; residenza dei vescovi, seminari, collegi gesuitici gratuiti; Bibbia in volgare solo con licenza. Nessun "protestante" nella scena del 1517. Nessun anacronismo di oggetti; il presente (k-pop) sta solo a Mission Control.

### 3.4 Alex e Maja

- **Funziona:** le due voci sono diverse. Maja guarda il destinatario della lettera e la lingua (*"Io guardo sempre a chi è indirizzata una lettera"*). Alex guarda la persona e il coraggio (*"Però sfida un arcivescovo. Da solo."*), poi la paura del libraio. Lo scambio *"Discussa non vuol dire falsa." / "E famosa non vuol dire provata."* è il migliore del capitolo: pari e patta. Maja sbaglia due volte (la "bandiera" nella seconda scena, il carrettiere "che sapeva" nel filo), Alex corregge lei nel filo e ammette la colpa senza che lei infierisca (*"Potevamo."*). La scena di Roma richiama Maja senza farla parlare (*"guarda chi tiene la chiave della lingua"*).
- **[CORRETTO]** *"Allora è un libro politico. Una sfida all'imperatore."* L'errore di Maja deve essere quello del dossier (leggere un movente nazionale dove c'è un bisogno pastorale). Ma "sfida all'imperatore" non è del tutto sbagliato: il libro aggira davvero il divieto imperiale. Così la correzione del correttore resta confusa, e la riga dopo (*"Forse ho visto una bandiera dove c'era solo un bisogno"*) non aggancia. Ora: *"Una bandiera per gli sloveni."*
- **[NOTA]** Nella seconda scena Alex serve solo a farsi correggere (*"Quindi è qui che nasce lo sloveno?"*). Nel capitolo sbaglia quattro volte: martello, "nasce lo sloveno", "lo bruciate?", il grido. Maja sbaglia due volte. Il conto regge perché Alex ha ragione nel filo, ma nel capitolo 3 conviene che sia Maja a correre e Alex a frenarla.
- **Equilibrio nel libro:** finora Alex ha narrato 4 scene (cap. 0: 2; cap. 1: 1; cap. 2: 1) e Maja 5. In equilibrio. Il capitolo 3 può dare due scene ad Alex.

### 3.5 Documento e checkpoint

- **Funziona:** il documento è vero (ÖNB 393.181-B, dLib URN in appendice). La didascalia dice che cos'è, chi l'ha fatto e quando, e la domanda (*"perché un libro nato per insegnare la fede comincia insegnando le lettere?"*) è la domanda giusta. Il checkpoint chiede di motivare prima del verdetto. A e B sono entrambe plausibili sulle prove mostrate.
- **[NOTA]** Il frontespizio è in gotico tedesco: la lettrice non può "guardare bene", può solo leggere la traduzione e il proemio sotto. Quando il photo researcher conferma il file, se la parola *Abecedarium* è la più grande della pagina, si può aggiungere un appiglio visivo ("Trova la parola più grande: che cosa vuol dire?"). Non l'ho aggiunto perché non ho visto l'impaginazione dell'originale.
- **[CORRETTO] Ripetizione dell'esito.** Il capitolo 1 si chiude con "neither" (*"Nessuna delle due risposte è provata."*). Il capitolo 2 aveva *"Nessuna delle due spiegazioni basta da sola."* La regola è rispettata (due di fila, non tre), ma per la lettrice le due aperture sono la stessa frase, e alla seconda volta sembra un trucco. In realtà il verdetto del capitolo 2 è diverso: non "nessuna è provata", ma "servono entrambe, e non bastano". Il verdetto riscritto lo dice (§ 5.3).
- **[NOTA, vincolante] Il capitolo 3 NON può avere esito "nessuna delle due".** Deve essere A, B o domanda aperta.

### 3.6 Il filo del mistero

- **[CORRETTO] Posizione del segno.** Il testo metteva il segno sulla botte (*"Fissa il fianco della botte."*; *"Sul fianco di una botte, tre tacche e una croce."*), ma il titolo del filo è *"Il segno sul carro"*. `MYSTERY.md` (opzione A) dice: *"Il segno su un carro che porta botti verso la Carniola"* e, nella soluzione, *"su un carro nel 1550"*. Non è un dettaglio: se il segno sta sulla botte dove si nascondono i libri, la lettrice lo legge come un codice dei contrabbandieri ("qui ci sono i libri"). La soluzione del capitolo 12 dice invece esplicitamente che il segno *non* è un codice segreto ma la firma di una famiglia di trasportatori. Sul carro, cioè sulla cosa che appartiene al carrettiere, il segno porta nella direzione giusta. Corretto in quattro punti del capitolo e, per coerenza, in `appendice_chapter_2.md` e `images_chapter_2.md`.
- **Funziona:** 192 parole, più circa 50 parole di aggancio alla fine della seconda scena: dentro i 150-250. Errore con conseguenza visibile: il testimone se ne va e non possono "chiedere la strada" né "controllare il carico". Il k-pop resta a Mission Control. Il segno non tocca il documento vero. Si richiama bene il capitolo 1: lì MEMO aveva detto ad Alex *"la prossima pista non la scegli da solo"*, e qui Alex propone Wittenberg e resta con Maja.

---

## 4. Le tre domande della lettrice di prova

*Risposte come le darebbe lei, 12 anni, seconda media, letto da sola.*

**Che cosa è successo?**
"Lutero ha scritto delle frasi in latino contro quelli che vendevano le indulgenze, tipo un biglietto per accorciare la pena. In una tipografia le stampavano senza chiedergli il permesso, così sono andate dappertutto. Poi un prete sloveno, Trubar, è dovuto scappare in Germania. Lì gli hanno stampato il primo libro in sloveno di nascosto, con i nomi finti, perché l'imperatore lo vietava. Il correttore non capiva neanche una parola, correggeva guardando le forme delle lettere! Alla fine a Roma due signori controllavano i libri di una libreria con l'elenco dei libri proibiti, però la Chiesa apriva anche delle scuole. E Alex ha urlato del segno e il carrettiere è scappato."

**Perché?**
"Perché la stampa faceva tante copie, però ci voleva anche qualcuno con un motivo: Trubar voleva che la sua gente capisse la fede nella sua lingua, perché quasi nessuno sapeva leggere. E ci volevano anche persone che rischiavano, tipo lo stampatore e quello del carro."
*Dove si sarebbe persa prima delle correzioni:* "Che nave del 1522? Nel capitolo prima non c'era." / "Il compositore suona?" / "Perché Trubar deve scappare se è un prete?" / "Il segno è sulla botte, allora è un segnale per i libri nascosti?"

**Vuoi leggere il seguito?**
"Sì. Voglio sapere che cosa vuol dire il segno, e sono un po' arrabbiata con Alex. E il lago che scompare mi incuriosisce. La parte di Roma con tutte quelle date era un po' noiosa."

---

## 5. Paragrafi riscritti

### 5.1 Apertura: il salto dal capitolo 1

**Originale**
> Mission Control ad Alex e Maja. Si torna nel Cinquecento.
>
> L'ultima missione si è chiusa nel 1522, con una nave che finiva il giro del mondo. Ora facciamo un passo indietro di cinque anni. Mentre si aprono gli oceani, in Europa si apre una crepa. Passa dentro le chiese, le città, le case.

**Riscritto**
> Mission Control ad Alex e Maja. Questa volta si va nel Cinquecento.
>
> L'ultima missione si è fermata alla fine del Quattrocento. Ora saltiamo avanti di una ventina d'anni, al 1517. Mentre le navi aprono gli oceani, in Europa si apre una crepa. Passa dentro le chiese, le città, le case.

**Perché:** il capitolo 1 finisce nel 1498 e non racconta il viaggio di Magellano. "Si torna" e "un passo indietro" mandano la lettrice a cercare qualcosa che non ha letto. La nuova versione tiene l'immagine della crepa e dice l'anno in chiaro, come chiede la Style Bible.

### 5.2 Seconda scena: l'errore di Maja

**Originale**
> Sulla bozza leggo una parola: *Slovenci*. Gli sloveni. È la prima volta che finisce su una pagina stampata. Nessuno la cita mai, questa riga. Eppure è qui che un popolo viene chiamato per nome davanti a tutti.
>
> **Maja:** "Allora è un libro politico. Una sfida all'imperatore."

**Riscritto**
> Sulla bozza leggo una parola: *Slovenci*. Gli sloveni. È la prima volta che finisce su una pagina stampata. A casa mia questa riga la conoscono tutti. Fuori, quasi nessuno. Eppure è qui che un popolo viene chiamato per nome davanti a tutti.
>
> **Maja:** "Allora è un libro politico. Una bandiera per gli sloveni."

**Perché:** "Nessuno la cita mai" è falso per i lettori sloveni e di confine, che sono una parte del pubblico (PRD § 11). Il tic di Maja resta, ma ora dice una cosa vera dal suo punto di vista. "Sfida all'imperatore" confondeva due cose: il libro sfida davvero il divieto imperiale, quindi la correzione del correttore non colpiva l'errore. L'errore del dossier è leggere un movente nazionale (Beat 3, ANACHRONISM-WATCH). "Bandiera" lo nomina e aggancia la riga successiva (*"Forse ho visto una bandiera dove c'era solo un bisogno."*).

### 5.3 Debriefing: il verdetto

**Originale**
> Nessuna delle due spiegazioni basta da sola. La stampa ha reso possibili molte copie, leggere e facili da trasportare. La frattura religiosa, l'esilio e la scelta di Trubar hanno dato a quelle copie una lingua e uno scopo. Senza la casa di Trieste, chi lo proteggeva e chi portava i fogli sui carri, quei libretti sarebbero rimasti in un'officina.

**Riscritto**
> Il verdetto: non vince né A né B. Servono tutte e due, e da sole non bastano. La stampa ha reso possibili molte copie, leggere e facili da trasportare. La frattura religiosa e l'esilio hanno dato a Trubar un motivo per scrivere nella lingua della sua gente. Poi ci sono le persone: il ragazzo cresciuto a Trieste tra quattro lingue, lo stampatore che rischia l'officina, il carrettiere che porta i fogli lontano. Senza di loro, quei libretti non sarebbero nati, né arrivati a chi parlava sloveno.

**Perché:** l'apertura originale era quasi identica a quella del capitolo 1 ("Nessuna delle due risposte è provata"), al secondo esito "nessuna" di fila. La nuova distingue i due esiti: qui servono entrambe le cause e altro ancora. L'ultima frase originale attribuiva alla casa di Trieste un effetto che non ha (far uscire i libri dall'officina) e citava "chi lo proteggeva", che le scene non mostrano. Ora il verdetto richiama solo prove viste nel capitolo (Trieste nel MEMO della seconda scena, l'officina a rischio, il carrettiere del filo) ed è una risposta che si può scrivere sul quaderno.

### 5.4 Filo: il segno sul carro

**Originale**
> Il cortile della locanda, all'alba. Un carro pronto a partire verso la Carniola. Sul fianco di una botte, tre tacche e una croce. Dentro quella botte asciutta, avvolti nei teli cerati, ci sono i fogli piegati dei libri di Trubar.

**Riscritto**
> Il cortile della locanda, all'alba. Un carro pronto a partire verso la Carniola. Sul fianco del carro, tre tacche e una croce. Sopra, in una botte asciutta, avvolti nei teli cerati, ci sono i fogli piegati dei libri di Trubar.

**Perché:** il titolo del filo è "Il segno sul carro" e `MYSTERY.md` mette il segno sul carro nel 1550. Sulla botte dei libri nascosti il segno sembra un codice da contrabbandieri, cioè proprio la lettura che la soluzione del capitolo 12 esclude. Stessa correzione in *"Fissa il fianco del carro."*, *"Guarda Alex, poi il segno."*, *"Hanno un segno su un carro."*

### 5.5 Seconda scena: l'ancoraggio

**Originale**
> Le dita del compositore sono nere fino alle nocche. I polpastrelli sono ruvidi, segnati dal metallo.

**Riscritto**
> Le dita del compositore sono nere fino alle nocche. Non scrive musica: compone le righe, lettera per lettera. I polpastrelli sono ruvidi, segnati dal metallo.

**Perché:** prima parola nuova della scena, e la lettrice la conosce con un altro significato. Una riga nella voce di Maja scioglie l'equivoco senza riquadro e senza lezione.

---

## 6. Correzioni applicate (elenco completo)

`chapter_2_it.md`:
1. Apertura: 1522/"passo indietro"/"si torna" → fine Quattrocento, avanti al 1517 (§ 5.1).
2. Ipotesi: "vicino a una tipografia tedesca" → "fugge nelle terre tedesche, dove si stampano libri".
3. Scena 1: "colla come il catrame" → "appiccicoso come il catrame".
4. Scena 1: MEMO "la stampa da sola non basta" → solo il fatto della protezione di principi e città.
5. Scena 2: glossa di *compositore* (§ 5.5).
6. Scena 2: MEMO su Trubar, "Dal 1524 serve" → "Nel 1524, ancora ragazzo, entra… al servizio".
7. Scena 2: MEMO sull'esilio, "e Trubar è tra loro", "la casa di Lubiana".
8. Scena 2: glossa di *frontespizio*.
9. Scena 2: tic di Maja e il suo errore, "bandiera" (§ 5.2).
10. Scena 2 e filo: il segno sul carro, non sulla botte (4 punti, § 5.4).
11. Scena 3: "lo gira… scritto a mano" → "gira la pagina e cerca, sul retro, il permesso di stampa".
12. Scena 3: glossa di *eresia*; "diocesi, in mezzo alla sua gente".
13. Glossario: definizione di *Indulgenza* senza "remissione".
14. Debriefing: verdetto riscritto (§ 5.3).
15. Commento finale `WORD COUNT` aggiornato a ~3006.

`appendice_chapter_2.md` e `images_chapter_2.md`: segno "sulla botte" → "sul carro", per coerenza.

Copia della versione precedente: `/tmp/storia_c2_review/` (fuori dal repository, solo per sicurezza durante la revisione).

---

## 7. Indicazioni per i capitoli successivi

- **Esito del checkpoint del capitolo 3: A, B o domanda aperta.** Mai "nessuna delle due" (cap. 1 e 2 lo sono già).
- **Continuità temporale:** il capitolo 3 parte dal Seicento. Il capitolo 2 si chiude nel 1564 (Roma) e il gancio dice "nel Seicento". L'apertura del capitolo 3 deve partire da lì, non da date che il testo non ha raccontato.
- **Mistero:** la scommessa è ferma a Maja 1, Alex 0 (MEMO, cap. 1). Nel capitolo 2 nessun punto. `MYSTERY.md` prevede per il capitolo 3 che Maja ceda ad Alex il suo turno di domande (prima piccola fiducia): è la risposta naturale al *"Potevamo."* di questo capitolo.
- **Alex:** dargli nel capitolo 3 almeno un momento in cui ha ragione prima di Maja, sulle prove.
- **Dossier, prima della stampa:** verificare la voce del Beat 5 sull'autorizzazione "firmata a mano" su ogni foglio stampato (§ 3.3).
- **Impaginazione:** aggiungere 1540 e 1542 alla linea del tempo del capitolo 2 (§ 3.2); confermare l'impaginazione del frontespizio ÖNB prima di aggiungere un appiglio visivo alla domanda del documento (§ 3.5).

---

## 8. Verdetto

**REVIEWER_CORRECTIONS applicate: 47/60.** Il capitolo regge la domanda guida e la lettrice saprebbe dire che cosa è successo e perché. I difetti erano di continuità (l'apertura, il segno) e di vocabolario, non di impianto, e sono corretti. Dopo le correzioni il capitolo passa tutti i controlli di `checks.sh` e le voci 1-10 della checklist a mano della Style Bible (§ 13). Unico vincolo che passa ai capitoli seguenti: niente terzo "nessuna delle due" di fila. Il capitolo può andare alla lettura di prova.

# Revisione — Capitolo 1: La mappa, il mare e il fiume (storia_c2, IT)

**Revisore:** THE REVIEWER (senior editor e custode della continuità)
**Data:** 6 novembre 2026
**File rivisto:** `chapter_1_it.md` (versione dell'Editor, 2.906 parole, identica a `draft_prose_1_it.md`) contro `PRD.md`, `STYLE_BIBLE.md`, `chapter_1_struttura.md`, `dossier_chapter_1.md`, `MYSTERY.md`, `images_chapter_1.md`, `chapter_0_it.md`, `chapter_2_it.md`, `chapter_index.md`, `appendice_chapter_1.md`.
**Nota d'ordine:** questa revisione arriva dopo quella del capitolo 2. Ho controllato che le correzioni non tocchino nulla di ciò che il capitolo 2 dà per acquisito (scommessa Maja 1 - Alex 0, "la prossima pista non la scegli da solo", segno sulla botte nel 1489, "deve venire da Trieste").

---

## 1. Sintesi

È un capitolo che si legge bene e si ricorda. Le sei parti ci sono, nell'ordine giusto; le tre scene stanno tra 630 e 655 parole; Gulpease 78,3 e frase media 8,6 sono tra i valori migliori del libro. La seconda scena è la migliore: Alex vuole "la frase eroica", Dias lo guarda "come si guarda un passeggero inutile", e la prova arriva come deve arrivare, una linea scura che non si muove. I punti delicati del dossier sono rispettati: niente Terra piatta, Umanesimo e Rinascimento definiti con la correzione `[CORRETTO storia_c2]`, Lubiana "non è la capitale di uno Stato sloveno", nessun carico che viaggia tra il 1463 e il 1489, il nome del Capo lasciato fuori dalla disputa.

I problemi sono di quattro tipi:
- **Continuità.** Alex "apre la sua breve registrazione delle saline di Zaule, nel 1463", ma nel capitolo nessuno è mai andato a Zaule: la lettrice si chiede quando sia successo. In apertura "il vostro primo salto vero" contraddice il capitolo 0, dove Alex ha già "un salto alle spalle". Nella seconda scena Alex ricorda il trucco della cera "che Maja ha visto a Venezia", ma a Venezia c'era anche lui.
- **Trieste promessa e mai mostrata.** La domanda guida e il checkpoint parlano di "Trieste e Lubiana", ma Trieste non compare in nessuna scena e la data 1463 della linea del tempo non viene mai spiegata.
- **Equilibrio Alex/Maja.** Alex sbaglia in tutti e quattro gli scambi (mappa, frase eroica, registro del dazio, segno sulla botte) e Maja non sbaglia mai. La Style Bible lo vieta ("Mai Alex ingenuo e Maja infallibile").
- **Checkpoint sbilanciato.** Le prove ricordate nel riquadro ("Finora hai visto") stanno tutte dalla parte della continuità, cioè dell'esito "nessuna delle due", mentre il lettore deve scegliere A o B. Così la scelta sembra un tranello.

Più alcuni rilievi puntuali di accuratezza: la punta dell'Africa identificata con il Capo di Buona Speranza; "quasi tutti" al posto della dicitura `[NO SOURCE]`; una crepa d'apertura che risolve già l'ipotesi.

Ho riscritto i paragrafi indicati (§ 5-6). `checks.sh` passa prima e dopo.

---

## 2. Punteggio e decisione

| # | Dimensione | Voto | Motivo in una riga |
|---|---|---:|---|
| 1 | Racconto e struttura | 8/10 | Schema completo e scene che tirano; il salto a Zaule spunta dal nulla, Trieste promessa e mai mostrata, la crepa risolve l'ipotesi in anticipo. |
| 2 | Leggibilità per 11-13 anni | 9/10 | Gulpease 78,3, frase media 8,6, numeri tondi con paragoni ("una dozzina di automobili"); qualche nome proprio di troppo nella terza scena e un riquadro astratto. |
| 3 | Accuratezza storica | 8/10 | Nessuna contraddizione col dossier sui punti grandi; Capo di Buona Speranza scambiato per la punta, "quasi tutti" contro `[NO SOURCE]`, due contraddizioni interne (primo salto, Alex a Venezia). |
| 4 | Alex e Maja | 7/10 | Voci nette e diverse (lui l'odore e il film, lei la lingua del registro), ma lui sbaglia sempre e lei mai. |
| 5 | Documento e checkpoint | 7/10 | Documento vero e ben agganciato a Fra Mauro, ma domanda generica ("Guarda bene: guarda…"); prove del checkpoint tutte da una parte. |
| 6 | Voglia di continuare | 8/10 | Cavalli, nave, segno sulla botte, scommessa con una conseguenza; il gancio sul libro mai stampato è forte. |
| | **Totale** | **47/60** | |

**Decisione: REVIEWER_CORRECTIONS** (36-47). Ho riscritto i paragrafi indicati e ricontrollato con `checks.sh` dopo ogni gruppo di modifiche.

| Misura (`checks.sh`) | Prima | Dopo |
|---|---:|---:|
| Parole | 2.906 | 3.012 |
| Gulpease | 78,3 | 78,2 |
| Frase media | 8,6 | 8,7 |
| Glossario | 5 | 5 |
| Firme | 3 (2 Maja) | 3 (2 Maja) |
| Cosa devi ricordare | presente | presente |
| Scene (parole) | 652 / 647 / 631 | 655 / 651 / 690 |
| Filo (senza il gancio finale) | 188 | 202 |

---

## 3. Rilievi, con citazioni esatte

Stato: **[CORRETTO]** = modificato inline; **[NOTA]** = lasciato, con indicazione per i capitoli successivi o per la stampa.

### 3.1 Racconto e struttura

- **[CORRETTO] Il salto a Zaule che nessuno ha visto (grave).** *"Alex apre la sua breve registrazione delle saline di Zaule, nel 1463."* Il briefing annuncia "Tre salti" (Venezia, Africa, Lubiana) e nessuno è a Zaule. La struttura prevedeva la registrazione ma non diceva come ci fosse arrivato Alex; `MYSTERY.md` la scriveva per la vecchia struttura a cinque scene di storia_c. La lettrice si ferma: "Quando c'è andato? Me lo sono perso?". Ora è un "salto lampo, fatto da solo" (vedi § 5.5), e questo dà senso alla conseguenza di MEMO: *"la prossima pista non la scegli da solo"*.
- **[CORRETTO] Trieste promessa e mai mostrata.** Il briefing dice *"Le due città sono Trieste, sul mare, e Lubiana, sul fiume"* e il checkpoint chiede del *"valore di Trieste e Lubiana"*, ma prima della correzione Trieste compariva solo nel filo (*"Il segno deve venire da Trieste"*). Anche la tappa *"1463 guerra del sale"* della linea del tempo restava muta. Ora la terza scena nomina Trieste come origine dei muli e ricorda la guerra del sale come antecedente (voce 27, ammessa dalla struttura "solo come antecedente"): Venezia combatté proprio perché quel sale arrivava in Carniola. È anche la prova che il collegamento costa-entroterra aveva valore, cioè un argomento per la lettura B del checkpoint.
- **[CORRETTO] La crepa risolve l'ipotesi.** *"Qualcosa, però, non torna. I portoghesi navigavano lungo l'Africa già da decenni, e i commerci con l'Asia continuarono anche dopo il 1453."* La Style Bible (§ 1.1) chiede una frase che dica che qualcosa non torna "senza spiegare che cosa". Qui la crepa smonta già due anelli della catena, e la stessa coppia di fatti torna poi nel MEMO della prima scena, nel riquadro, nel checkpoint e nel verdetto: cinque volte. Ora la crepa manda la lettrice a cercare il 1415 sulla linea del tempo (vedi § 5.1), con lo stesso "Tienila d'occhio" del capitolo 0, e la scoperta resta alla prima scena.
- **[NOTA]** L'ultima domanda (*"Se merci e mappe possono viaggiare…"*) sta sotto il titolo *"### Il segno sulla botte"*, quindi in impaginazione sembra parte del filo e non la voce di Mission Control. Basta un `---` prima del gancio, o spostare il filo prima del debriefing come nel capitolo 2. Lasciato così per non cambiare la struttura approvata; da decidere in impaginazione.
- **Funziona:** le chiusure di scena sono concrete e senza morale (*"Il mare intorno all'Africa, per ora, esiste solo su questa pelle."*; *"L'India è ancora lontana, oltre un mare che nessuno a bordo conosce."*; *"La barca risale il fiume, un passo alla volta."*). Le tre scene vanno da un'ipotesi disegnata (1459) alla prova sul campo (1488) a una rete che continua a lavorare (1489): una progressione chiara.

### 3.2 Leggibilità

- **Funziona:** frasi brevi ma non tutte uguali; i concetti nuovi arrivano con un oggetto (*"Senza frigorifero, il sale serve a far durare carne e pesce per tutto l'inverno."*; *"sedici tonnellate: il peso di una dozzina di automobili"*). Il geografo greco non viene nominato: un nome in meno da ricordare, ed è giusto così.
- **[CORRETTO]** Riquadro, punto 3: *"Colombo raggiunse Guanahaní nel 1492 e da Gama arrivò a Calicut nel 1498"*. Guanahaní e Calicut non compaiono mai nel testo: due nomi nuovi in un riquadro "per l'interrogazione". Ora: *"Dias superò la punta dell'Africa nel 1488, Colombo arrivò in America nel 1492 e da Gama arrivò in India nel 1498"*, con le parole del manuale.
- **[NOTA]** Terza scena: oltre a Lubiana e Ljubljanica (i due nomi previsti) entrano Carniola, Asburgo, Vrhnika e Carso. Carniola e Asburgo servono e tornano nel capitolo 2; Vrhnika è sulla carta. Accettabile, ma è il limite.
- **[NOTA]** Riquadro, punto 2: *"il Rinascimento fu l'epoca più ampia in cui studi, arti, tecniche e scoperte si intrecciarono"* è astratto per una dodicenne. È la dicitura corretta del dossier (voce 9) e il glossario la ripete in forma più semplice: lasciato.

### 3.3 Accuratezza storica

- **[CORRETTO] Punta dell'Africa e Capo di Buona Speranza.** *"la punta del continente è già dietro di noi. È il capo che oggi chiamiamo Capo di Buona Speranza."* La punta meridionale dell'Africa non è il Capo di Buona Speranza (è il Capo Agulhas); la voce 13 parla di "estremità meridionale" e `images_chapter_1.md` mette il Capo all'estremità "sud-occidentale". Ora: *"la punta del continente è già dietro di noi, e con lei il capo che oggi chiamiamo Capo di Buona Speranza"* (vedi § 5.6). La frase del manuale ("Dias doppiò il Capo di Buona Speranza") resta vera.
- **[CORRETTO] Dicitura `[NO SOURCE]`.** *"Perché scrivete in tedesco, se quasi tutti qui parlano sloveno?"* La voce 36 dice di usare "la maggior parte della gente"; "quasi tutti" è più forte. La narrazione subito dopo usava già la dicitura giusta. Ora: *"se qui la gente parla sloveno?"*
- **[CORRETTO] Contraddizione con il capitolo 0.** *"È il vostro primo salto vero"*. Nel capitolo 0 Alex torna "da veterano" con "un salto alle spalle". Ora: *"Per Maja è il primo salto vero, per Alex il primo in squadra."*
- **[CORRETTO] Contraddizione interna.** *"È lo stesso trucco che Maja ha visto a Venezia, ventinove anni prima."* Nella prima scena Alex era lì (*"Alex è accanto a me"*) quando il marinaio spiega la cera. Ora: *"che ho visto a Venezia con Maja"*.
- **[CORRETTO] Affermazione non documentata.** *"L'anno scorso, lontanissimo, Dias ha passato la punta dell'Africa. Qui nessuno lo sa."* Il dossier non dice chi a Lubiana sapesse che cosa. Ora: *"Qui, forse, nessuno lo sa ancora."*
- **[NOTA per la stampa]** La voce 10 dice che il mappamondo terminato nel 1459 è quello "per la corte portoghese". Quella copia, mandata a Lisbona, è perduta; il mappamondo della Marciana è l'esemplare rimasto a Venezia. Il testo (*"Questa mappa la sta finendo per il re del Portogallo"*) non sbaglia, ma un insegnante che conosce la Marciana può chiederselo. Ho aggiunto una nota nell'appendice, da confermare su Falchetta 2006.
- **[NOTA]** Il MEMO d'apertura della terza scena dice *"Questo porto e i suoi lavori sono documentati"*, ma gli interpreti al banco sono `[RECONSTRUCTED]` nel dossier (voce 39). La seconda frase (*"Il singolo scarico e le sue battute sono ricostruiti"*) basta a coprirli; lasciato.
- **Funziona:** l'avviso sulla Terra piatta è in apertura e non torna come lezione; il nome del Capo resta fuori dal conflitto; *"tra i due filmati passano ventisei anni: non è la stessa botte"* applica in modo esplicito la correzione del dossier sul carico di sale; le cifre (13 giorni, 16 tonnellate, 26 e 29 anni) sono tutte nel dossier o calcolate dalle sue date.

### 3.4 Alex e Maja

- **[CORRETTO] Alex sbaglia sempre, Maja mai.** Prima scena: Alex scambia la mappa per una rotta, Maja lo corregge. Seconda: Alex vuole la frase eroica, Dias lo corregge. Terza: *"Però paga. Quindi il sistema funziona." / "Funziona per chi tiene la penna."*, e l'ultima parola è di Maja. Filo: Alex dice "deve", Maja vince il punto. La Style Bible dà a Maja un punto cieco preciso: "a volte vede un'intenzione politica dove c'era solo necessità pratica". Ora nella terza scena Alex vede la cosa materiale che lei trascura (la protesta ha fatto pesare la botte, c'è un interprete apposta) e Maja lo ammette a metà (vedi § 5.2). È anche la complementarità del § 4: Alex vede l'oggetto, Maja la struttura.
- **Funziona:** le due voci si riconoscono senza firma. Alex: *"Respiro con la bocca. Non aiuta."*, *"Brucia. Ha ragione lui, però."* Maja: *"Un re lontano paga un monaco di Venezia per vedere il mondo intero. Già questo mi dice qualcosa."* Il tic di Alex (aspettativa da film) compare due volte, il massimo; quello di Maja una volta. La scena condivisa è vera: lei guarda chi porta i dati, lui guarda le mani di Fra Mauro.
- **[NOTA]** Nessun tratto del presente di Maja (pallavolo, k-pop, bici) nel capitolo 1. Va bene: il capitolo 0 ha la pallavolo, il capitolo 2 la playlist k-pop. I cavalli infangati e il crine nel campanello tengono il filo degli animali.

### 3.5 Documento e checkpoint

- **[CORRETTO] Domanda del documento.** *"**Guarda bene:** guarda le coste oltre l'Europa: quali informazioni nuove avrà dovuto ricevere il cartografo dai viaggiatori per disegnarle?"* Ha "guarda" due volte e chiede di indovinare "informazioni" in generale, non di guardare una cosa precisa. Ora: *"trova la punta dell'Africa e la costa che risale verso l'India. Chi ha portato al cartografo le notizie per disegnarle?"* La lettrice cerca un punto preciso sulla carta e può rispondere con quello che ha letto (i marinai di Dias e di da Gama), collegando la prima e la seconda scena. Il ritaglio indicato da `images_chapter_1.md` comprende proprio il contorno dell'Africa verso Calicut.
- **[CORRETTO] Checkpoint sbilanciato.** *"Finora hai visto: le rotte portoghesi erano iniziate prima del 1453; il Mediterraneo continuò a commerciare; nel 1489 il sale della costa passava ancora per Lubiana."* Tutte e tre le prove dicono "nulla cambia subito", e A e B cominciano entrambe con "Sì". Una lettrice attenta capisce che la risposta è "nessuna delle due", ma deve scegliere A o B: è il "tranello ovvio" che la Style Bible esclude. Ora il riquadro dà una prova per parte (Dias apre la strada per mare: A; sale e privilegi dei barcaioli nel 1489: B), e il verdetto "nessuna delle due" nasce da "subito" e dalla mancanza di numeri (vedi § 5.3).
- **[CORRETTO] Verdetto.** Il vecchio verdetto diceva *"Una cosa non la sappiamo ancora: se… l'Atlantico abbia aumentato o ridotto il valore delle due città. Il cambiamento fu lento."*: prima "non lo sappiamo", poi una risposta. E l'ipotesi iniziale (la catena del 1453) non veniva chiusa in modo esplicito. Riordinato (vedi § 5.4). L'apertura *"Nessuna delle due risposte è provata"* resta: il capitolo 2 è già stato corretto per non ripeterla.
- **[NOTA] Esiti.** Capitolo 1 "neither", capitolo 2 "neither": **il capitolo 3 deve avere esito A, B o domanda aperta** (già scritto nell'indice).

### 3.6 Il filo del mistero

- **Funziona:** 202 parole, alla chiusura, nessuna quarta scena. Il segno è sulla botte (come in `MYSTERY.md` per il 1489), non è il documento vero e non entra in un registro reale: la botte passa davanti al registro del dazio, ma il segno è inciso sul legno. Il segno viene piantato nella scena (*"Su un fianco intravedo dei segni incisi. La botte gira, e non faccio in tempo a guardarli."*) e ritrovato nel filo: buon meccanismo. L'errore di Alex ha una conseguenza visibile (non sceglie da solo la prossima pista), e Alex fa anche una cosa giusta: *"Il segno no. Lo dice lui per primo, senza inventare niente."*
- **[CORRETTO]** Vedi § 3.1, il salto a Zaule.

---

## 4. Le tre domande della lettrice di prova

Risposte come le darebbe lei, dopo la lettura della versione corretta.

**Che cosa è successo?**
"Alex e Maja vanno a Venezia da un monaco, Fra Mauro, che disegna una mappa del mondo enorme, rotonda. L'Africa ha il mare tutto intorno, ma nessuno ci è ancora passato con la nave: lui l'ha disegnata ascoltando i marinai. Poi Alex è sulla nave di Dias dopo una tempesta. Non vedono terra per giorni, e quando la vedono la costa va verso est, quindi hanno già girato la punta dell'Africa senza accorgersene. Però poi devono tornare indietro perché sono distrutti. Poi Maja è a Lubiana, dove arrivano le barche con il sale, tirate dai cavalli. Lì tutti parlano sloveno ma il registro lo scrivono in tedesco. Alla fine Maja trova il segno del campanello della bisnonna su una botte."

**Perché?**
"Il libro di scuola dice che i turchi prendono Costantinopoli e allora gli europei cercano un'altra strada per l'Asia. Ma non è proprio così: i portoghesi navigavano già dal 1415, l'avevo visto sulla linea del tempo, e il commercio con l'Asia non si era fermato. E Lubiana è importante perché lì il sale passa dai muli alle barche e si paga il dazio. Venezia aveva perfino fatto la guerra a Trieste per quel sale."

**Vuoi leggere il seguito?**
"Sì. Voglio sapere chi ha inciso il segno, e se Alex avrà ragione su Trieste. Mi è piaciuto quando Alex vuole la frase da film e Dias lo guarda come un passeggero inutile. Il checkpoint era difficile: ho scelto B per via dei barcaioli, e invece non era né A né B."

**Dove inciampava sulla versione originale:** "Quando è andato a Zaule Alex? Me lo sono perso?"; "Perché parlano di Trieste se non ci andiamo mai?"; e al checkpoint: "Ma se tutte le prove dicono che non è cambiato niente, perché devo scegliere tra due sì?"

---

## 5. Paragrafi riscritti

### 5.1 Apertura: la crepa

**Originale**
> Qualcosa, però, non torna. I portoghesi navigavano lungo l'Africa già da decenni, e i commerci con l'Asia continuarono anche dopo il 1453.

e, nella prima scena:
> **MEMO:** *"Nota spostata nella colonna delle domande. I portoghesi esplorano la costa africana da prima del 1453. Dopo quell'anno, il commercio con l'Asia non si è fermato."*

**Riscritto**
> Qualcosa, però, non torna. Sulla linea del tempo c'è una data che viene prima del 1453. Tienila d'occhio.

> **MEMO:** *"Nota spostata nella colonna delle domande. I portoghesi navigano lungo l'Africa dal 1415, molto prima del 1453. E dopo il 1453 il commercio con l'Asia non si è fermato."*

**Perché:** la Style Bible vuole una crepa che dica che qualcosa non torna "senza spiegare che cosa". La nuova crepa non risolve niente ma dà alla lettrice un compito concreto (trovare il 1415 sulla linea del tempo) e ripete il "Tienila d'occhio" della pallina di carta del capitolo 0, che lei conosce già. La scoperta torna alla prima scena, dove MEMO aggancia il 1415 della linea del tempo (voce 12: la presa di Ceuta apre l'elenco delle imprese portoghesi). Il fatto ora compare quattro volte invece di cinque, e la prima volta è una scoperta.

### 5.2 Terza scena: chi tiene la penna

**Originale**
> **Alex:** "Però paga. Quindi il sistema funziona."
>
> **Maja:** "Funziona per chi tiene la penna."
>
> Il barcaiolo si avvicina.

**Riscritto**
> **Alex:** "Però paga. Quindi il sistema funziona."
>
> **Maja:** "Funziona per chi tiene la penna."
>
> **Alex:** "Non solo. Lui ha protestato, e la botte l'hanno pesata. E c'è un ragazzo apposta per tradurre."
>
> Ha ragione a metà, e mi secca ammetterlo. Il tedesco non è un dispetto ai barcaioli: è la lingua dell'ufficio.
>
> Il barcaiolo si avvicina.

**Perché:** prima Maja aveva l'ultima parola in ogni scambio del capitolo. Ora mostra il suo punto cieco della Style Bible (un'intenzione politica dove c'è una necessità pratica) e Alex vede una cosa materiale che lei ha appena raccontato senza pesarla: la bilancia e l'interprete (voce 39). Nessuno dei due vince: il barcaiolo resta escluso dal registro, e l'ufficio fa comunque lo sforzo di farsi capire. Per restare sotto le 700 parole ho tolto una frase che ripeteva la chiusura del paragrafo precedente (*"Chi non sa leggere quelle lettere deve fidarsi di chi le legge."*).

### 5.3 Checkpoint: le prove

**Originale**
> Finora hai visto: le rotte portoghesi erano iniziate prima del 1453; il Mediterraneo continuò a commerciare; nel 1489 il sale della costa passava ancora per Lubiana.

**Riscritto**
> Finora hai visto: nel 1488 Dias passa la punta dell'Africa e apre una strada per mare verso l'Asia; nel 1489 il sale della costa arriva ancora fino a Lubiana, e l'imperatore conferma i privilegi dei barcaioli.

**Perché:** le due letture devono essere "entrambe plausibili sulle prove mostrate". Ora A ha la sua prova (le navi possono aggirare il Mediterraneo) e B la sua (nel 1489 la rete costa-fiume è così preziosa che l'imperatore conferma i privilegi di chi la fa funzionare). La lettrice sceglie davvero, e il verdetto "nessuna delle due" la sorprende per la ragione giusta: "subito" e la mancanza di numeri, non un riquadro che le aveva già dato la risposta.

### 5.4 Debriefing: il verdetto

**Originale**
> Nessuna delle due risposte è provata. Il 1453 cambiò il controllo e il costo dei commerci, ma non chiuse le vie verso l'Asia. Inoltre, i viaggi portoghesi erano iniziati prima. Le rotte oceaniche allargarono gli scambi senza cancellare subito il Mediterraneo e la rete tra la costa e Lubiana.
>
> Una cosa non la sappiamo ancora: se, alla fine del Quattrocento, l'Atlantico abbia aumentato o ridotto il valore delle due città. Il cambiamento fu lento. Le due città restarono utili come nodi della loro regione.

**Riscritto**
> Nessuna delle due risposte è provata. La catena del 1453 non regge: i viaggi portoghesi erano cominciati prima, e il commercio con l'Asia non si fermò, divenne solo più controllato e costoso. Le rotte oceaniche aprirono strade nuove, ma il cambiamento fu lento. Trieste e Lubiana restarono utili come nodi della loro regione: il sale continuava ad arrivare dal mare al fiume.
>
> Una cosa non la sappiamo ancora: se, alla fine del Quattrocento, l'Atlantico abbia fatto crescere o calare il valore delle due città. Per dirlo servirebbero numeri che le nostre fonti non danno.

**Perché:** il verdetto ora chiude in modo esplicito l'ipotesi d'apertura ("La catena del 1453 non regge"), nomina le due città della domanda guida e mette la "cosa che non sappiamo" alla fine, da sola, con il motivo per cui non la sappiamo. Prima la frase "Il cambiamento fu lento" arrivava subito dopo "non lo sappiamo" e sembrava rispondere alla domanda appena dichiarata aperta. Tutto viene dal dossier (voci 3, 6, 12, 25, 32-35) e da quanto mostrato nelle scene.

### 5.5 Filo: da dove viene la registrazione di Zaule

**Originale**
> Alex apre la sua breve registrazione delle saline di Zaule, nel 1463. Ci sono i salinai, i muli, i mucchi di sale bianco.

**Riscritto**
> Alex apre la registrazione di un salto lampo, fatto da solo. Sono le saline di Zaule, vicino a Trieste, nel 1463: l'anno della guerra del sale. Ci sono i salinai, i muli, i mucchi di sale bianco.

**Perché:** la lettrice non ha mai visto Alex a Zaule. Due frasi bastano a dirle da dove viene il filmato, dove si trova Zaule e che cosa vuol dire il 1463 della linea del tempo, che ora la terza scena ha appena spiegato. "Fatto da solo" prepara la conseguenza di MEMO poche righe dopo (*"la prossima pista non la scegli da solo"*): Alex ha fatto di testa sua e paga.

### 5.6 Seconda scena: la punta e il Capo

**Originale**
> Vuol dire una cosa sola: la punta del continente è già dietro di noi. È il capo che oggi chiamiamo Capo di Buona Speranza. Le navi l'hanno passato senza vederlo.

**Riscritto**
> Vuol dire una cosa sola: la punta del continente è già dietro di noi, e con lei il capo che oggi chiamiamo Capo di Buona Speranza. Le navi li hanno superati senza vederli.

**Perché:** il Capo di Buona Speranza non è la punta dell'Africa. La nuova frase è esatta, resta d'accordo con il manuale ("Dias doppia il Capo di Buona Speranza") e non entra nella disputa sul nome, come chiede il `[CONFLICT]` del dossier.

---

## 6. Correzioni applicate (elenco completo)

**`chapter_1_it.md`**
1. Apertura: *"È il vostro primo salto vero, e vi porta nel Quattrocento…"* → *"Per Maja è il primo salto vero, per Alex il primo in squadra. Si va nel Quattrocento…"* (continuità con il capitolo 0).
2. Apertura: crepa riscritta (§ 5.1).
3. Prima scena: MEMO con il 1415 (§ 5.1).
4. Seconda scena: *"che Maja ha visto a Venezia"* → *"che ho visto a Venezia con Maja"*.
5. Seconda scena: punta dell'Africa e Capo di Buona Speranza (§ 5.6).
6. Terza scena: *"Dalla costa, i muli…"* → *"Da Trieste e dalla costa, i muli…"* (voce 32).
7. Terza scena: nuovo paragrafo sulla guerra del sale del 1463 (voce 27, solo come antecedente).
8. Terza scena: *"se quasi tutti qui parlano sloveno?"* → *"se qui la gente parla sloveno?"* (`[NO SOURCE]`, voce 36).
9. Terza scena: tolta *"Chi non sa leggere quelle lettere deve fidarsi di chi le legge."*; aggiunta la replica di Alex e l'ammissione di Maja (§ 5.2).
10. Terza scena: *"Qui nessuno lo sa."* → *"Qui, forse, nessuno lo sa ancora."*
11. Riquadro, punto 3: Guanahaní e Calicut → America e India; "il capo africano" → "la punta dell'Africa".
12. Documento: domanda riscritta (§ 3.5).
13. Checkpoint: "Finora hai visto" riscritto (§ 5.3).
14. Debriefing: verdetto riordinato (§ 5.4).
15. Filo: salto lampo a Zaule (§ 5.5).
16. Commento finale: `WORD COUNT: ~3012`.

**`appendice_chapter_1.md`**: aggiunte le fonti delle frasi nuove (voce 12 per il 1415; voce 27 per la guerra del sale; voci 27-29, 32 e `[SHADOW]` Beat 4 per il salto lampo a Zaule), la nota sul Capo di Buona Speranza e la nota per l'insegnante sulla copia portoghese del mappamondo di Fra Mauro.

---

## 7. Indicazioni per i capitoli successivi

- **Esito del capitolo 3:** A, B o domanda aperta. Due "neither" di fila (cap. 1 e 2) sono il massimo.
- **Equilibrio degli errori:** nei capitoli 0-2 Alex sbaglia più spesso di Maja. Al capitolo 3 conviene un errore di Maja con una conseguenza (per esempio un'intenzione politica letta in una scelta pratica), come prevede la Style Bible. `MYSTERY.md` per il capitolo 3 prevede che Maja ceda ad Alex il suo turno di domande: è il posto giusto.
- **Salti fuori scena:** se un filmato o una registrazione viene da un luogo che il lettore non ha visto, va detto in una riga da dove viene.
- **Crepa d'apertura:** una frase che apre il problema senza risolverlo (il capitolo 2 lo fa bene: *"Un torchio può copiare qualunque lingua."*).
- **Trieste:** i capitoli che la mettono nella domanda guida devono mostrarla almeno in un dettaglio dentro una scena.

---

## 8. Verdetto

**REVIEWER_CORRECTIONS, 47/60.** Il capitolo era già leggibile e onesto con le fonti. Le correzioni chiudono un buco di continuità (Zaule), mantengono la promessa della domanda guida (Trieste), danno ad Alex una ragione e a Maja un errore, e rendono il checkpoint una scelta vera. `checks.sh` passa: 3.012 parole, Gulpease 78,2, frase media 8,7, glossario 5, tre firme (2 di Maja), "Cosa devi ricordare" presente. Il capitolo può andare alla lettrice di prova; dopo la sua lettura, l'adattamento sloveno.

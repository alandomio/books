**Capitolo 6 — Gutenberg. Il debitore di Magonza.** Passaggio leggero sul testo uscito dalla correzione delle ripetizioni. La nota delle 14:22 aveva bloccato il capitolo per una sola ripetizione non giustificata: la chiusa, tornata in cerchio sulla posta in gioco e sul titolo con un elenco, come quella del capitolo 1. La correzione ha cambiato soltanto l'ultima frase e ha applicato parola per parola la versione 2 della proposta A1 del Reviewer, quella che la nota delle 14:22 indicava come preferibile. Dopo la correzione il controllo delle regressioni ha dato PASS, senza rilievi, e i 13 rilievi chiusi dal cricchetto per il lettore restano `kept`. Poi l'Editor ha dato PASS (10/10, nessun cancello) e il Reviewer in sola verifica PASS (50/60: 8, 8, 9, 8, 9, 8), con il testo invariato. **Verdetto: PASS.** La chiusa non ripete più quella del capitolo 1: misura la fama contro i documenti e porta un solo documento attribuito, senza elenco, senza persone e senza ritorno alla scena d'apertura. Il ritorno al debitore del titolo è un'eco voluta. Le tre tracce più piccole rientrate con il giro del lettore sono ancora nel testo e restano giustificate, come alle 14:22. La correzione, per regola, non le toccava. Le correzioni consigliate valgono ancora (L1, A2, B4, B12), e nessuna tocca un fatto.

**Base del confronto.**

- `NARRATIVE_LEDGER.md` registra i capitoli 1 e 13 nelle versioni uscite dal giro del lettore e il 6 nella versione approvata alle 13:15. Con questo PASS la voce del 6 viene sostituita da quella che segue.
- Ho confrontato il testo nuovo con il testo bloccato alle 14:22 (`git diff` su `chapter_6.md`), e la differenza è una riga sola. Il controllo delle regressioni (`editorial_check_6.md`) lo conferma: è cambiato soltanto il paragrafo P59, e soltanto nell'ultima frase. Ho riletto per intero il testo attuale. `./ralph.sh 6 lint` dà 3.958 parole di testo, 29 note e nessuna frase sul processo di ricerca.
- Nel testo reale dei capitoli 1 e 13 ho riletto le ultime frasi. Ho letto anche la revisione in sola verifica (`review_chapter_6_verifica.md`, R1-R3 e D1) e la nota delle 15:28 sul capitolo 13.
- Nell'ordine del libro il 6 viene dopo l'1 e prima del 13. Per la chiusa, le eco con l'1 le crea il 6, quelle con il 13 le crea il 13.

### Che cosa fa il capitolo

Racconta Gutenberg attraverso i soli tipi di prova che ha lasciato e segue un conto che cambia segno.

- **La vita, dagli atti di denaro e di giustizia.**
  - A Strasburgo vende i suoi segreti per 410 fiorini. Nella lettera del 1434 rinuncia a un credito di 310: è l'unica volta che parla in prima persona.
  - Con il Capitolo di San Tommaso è prima «soltanto garante», poi debitore.
  - A Magonza «cambia la scala»: dai 150 fiorini presi tramite Gelthus agli 800 + 800 di Fust. Nella sua stessa versione gli strumenti stanno in pegno al creditore.
  - Nel 1455 non va nel refettorio e ci manda tre uomini «per sentire e per vedere».
  - Finisce cortigiano di Adolfo II, pagato in grano e vino. Alla morte i suoi strumenti risultano di Humery.
- **L'invenzione, dagli oggetti.** Il sistema di Magonza, ricostruito a ritroso, è seguito «dal metallo alla pagina». Poi i precedenti in tre passaggi (le tavole, i caratteri mobili, il metallo), le tracce europee e una trasmissione dall'Asia che nessuna fonte documenta.
- **La Bibbia, dalle stime e da un testimone che non nomina nessuno.** L'attribuzione all'officina di Gutenberg è una ricostruzione.
- **Dopo il 1455, «Due registri».** Nel primo c'è la stampa, con i nomi di Fust e Schöffer. Nel secondo c'è l'uomo, che si assottiglia.
- **La diffusione e le conseguenze, dagli economisti.** Keffer porta il refettorio a Norimberga. Poi i prezzi, le città, l'oggetto (Manuzio), la circolazione dei testi (Lutero), la Riforma come stima e il dibattito fra Eisenstein e Johns.
- **Il nome, dalla memoria.** «Nei libri il nome manca». Poi le prime attestazioni, il merito che si divide («e conta chi parla»), Coster e i monumenti.
- **La chiusa, in due frasi.** La prima misura la fama contro i precedenti asiatici e i documenti. La seconda dice che cosa contiene il documento di Magonza più vicino all'invenzione, e chi lo dice: è il pegno, nella dichiarazione di Gutenberg stesso.

**Prima frase:** «Due soci di Strasburgo, Andreas Dritzehn e Andreas Heilmann, si erano impegnati a pagare a Johannes Gutenberg 410 fiorini perché insegnasse loro tutti i suoi segreti e le sue invenzioni.»
**Ultima frase:** «In quelli di Magonza, per sua stessa dichiarazione, i suoi strumenti stavano in pegno a un creditore.» La precede: «La memoria successiva lo ha fatto inventore della stampa in assoluto, più di quanto permettano i precedenti asiatici e i documenti.»

Il testo passa da 3.975 a 3.958 parole, note escluse; le note restano 29.

### Ripetizioni significative di capitoli precedenti

| # | Tipo | Con | Ripetizione | Giustificata? |
|---|---|---|---|---|
| 1 | apertura | 1 | Invariata dalle 14:22. La prima frase è sul pagamento. Nella seconda è rientrato con il giro del lettore il verbo «chiudere», vicino alla data e all'atto, in una frase che comincia con «Lo»: «Lo raccontano le deposizioni di una causa nata dalla loro società e chiusa da una sentenza il 12 dicembre 1439.» Nel capitolo 1: «Il 2 settembre 1905 la corte Qing chiuse gli esami di Stato [...] Lo fece con un editto [...]». | **Sì**, come alle 14:22. La forma che la condizione vietava (la data in testa, un'autorità come soggetto, «chiuse» come verbo principale) non c'è. Qui «chiusa» è un participio, in una subordinata che dice la fonte, ed è il verbo piano per una lite. La correzione delle ripetizioni non poteva toccarlo, perché per regola cambia solo le frasi non giustificate. Resta consigliata la proposta L1: «decisa da una sentenza». |
| 2 | apertura | 13 | Tre capitoli pilota su tre hanno una data piena nel primo paragrafo. | Sì, come nei passaggi precedenti. Qui la data appartiene al documento e sta in fondo alla seconda frase; nel 13 chiude un paragrafo di scena. |
| 3 | struttura | 13 | L'apertura a metà della vita, poi un passo indietro, in una frase, fino alla nascita («Veniva da Magonza, dove era nato verso il 1398-1400, secondo la tradizione»). | Sì. Il passo indietro segue l'ordine della certezza: prima gli atti, poi l'anno di nascita, che è tradizione. Nel 13 il passo indietro è dichiarato («Torniamo indietro») e viene dopo il filo industriale. |
| 4 | struttura | 13 | Il parallelo: «Due registri», contro il parallelo che regge tutto il 13. | Sì. Qui il parallelo è locale e nasce dai documenti: dopo il 1455 i libri portano nomi di altri, e gli atti seguono l'uomo. |
| 5 | struttura | 1 | Sezioni titolate e note; nessun paragrafo fuori sezione. | Sì. È la forma che `STYLE_BIBLE.md` § Forma prescrive per tutto il libro. Il numero dei paragrafi fuori sezione varia: sei nel capitolo 1, quattro nel 13, nessuno qui. |
| 6 | struttura | 1 | Il paragrafo della posta in gioco, presto. | Sì. È invariato e non ha una frase di metodo: il filo del conto mostra il criterio senza enunciarlo. |
| 7 | chiusura | 1 | **Corretta.** Il testo bloccato chiudeva con un elenco di tre voci, introdotto dai due punti, che ricopiava il quinto paragrafo e tornava in cerchio sulla posta e sul titolo. Ora: «La memoria successiva lo ha fatto inventore della stampa in assoluto, più di quanto permettano i precedenti asiatici e i documenti. In quelli di Magonza, per sua stessa dichiarazione, i suoi strumenti stavano in pegno a un creditore.» Resta il ritorno al debitore del titolo e al pegno della posta in gioco. Anche il capitolo 1 chiude tornando al titolo: «Dopo di lui, a trasmettere furono altri: [...]». | **Sì**, ora come eco voluta. Le ragioni: <br>1. La chiusa paga la domanda dell'apertura, come vuole `STYLE_BIBLE.md` § Principi editoriali, e il conto che «cambierà segno» è il filo proprio del capitolo. <br>2. La forma non è più quella del capitolo 1: non c'è elenco, non ci sono persone e la chiusa non torna alla scena d'apertura (Strasburgo). Le voci sono diventate un solo documento. <br>3. Non ricopia il quinto paragrafo: il pegno è detto con parole nuove, e ora è attribuito («per sua stessa dichiarazione», C05). <br>4. Tiene il ricongiungimento che il lettore aveva chiesto due volte (il rilievo 11, poi R-13). <br>È la versione che la nota delle 14:22 aveva giudicato giustificata in anticipo. Il Reviewer, che ha messo a confronto le tre chiuse (R2), arriva alla stessa conclusione. |
| 8 | chiusura | 13 | La memoria come ultima sezione, con gli onori postumi nell'ultimo paragrafo: qui la statua di Thorvaldsen e il Gutenberg-Museum, nel 13 l'istituto che prende il nome di Haber. | Sì, come nei passaggi precedenti. Il nome manca dai libri, e la memoria è il luogo dove l'attribuzione nasce. Nel 13 la memoria è un atto di colleghi contro un divieto; qui è un'attribuzione contesa, e la chiusa ne misura la fama. |
| 9 | chiusura | 1 e 13 | **Nuova con la correzione.** Ora tutti e tre i capitoli pilota finiscono accostando due fatti attestati, senza commento. Nel capitolo 1: la corte che «chiudeva gli esami e teneva i Classici». Nel 13: Otto Hahn che pronuncia la commemorazione ed era stato «fra gli scienziati dei reparti speciali del gas». Qui: la fama «in assoluto» e il pegno. In tutti e tre l'ultima frase tocca anche una parola del titolo («trasmettere»; «gas»; Magonza e il creditore). | **Sì.** L'accostamento è l'ironia che `STYLE_BIBLE.md` § Ironia prescrive. Questa chiusa ne realizza quasi alla lettera il modello dato in § Persona: «il mito postumo accanto all'atto notarile». La frase porta un'informazione, perché l'unica rivendicazione di Gutenberg sugli strumenti che il capitolo riporti («suoi») viene dalla stessa dichiarazione che li dà in pegno. I tre oggetti sono diversi: un'istituzione, in un elenco di persone (1); una persona in due ruoli (13); una fama contro un documento, senza persone (6). Il 6 finisce su un documento, che `BOOK_ARCHITECTURE.md` elenca fra le chiuse possibili. **Avviso** per la revisione globale e per i capitoli 2, 5 e 7 (sotto, punto 2). |
| 10 | espediente | 13 | **Nuova con la correzione.** L'ultima frase fa perno su «stessa» («per sua stessa dichiarazione»); quella del 13 su «lo stesso Hahn». | Sì. Le funzioni sono diverse: qui il «stessa» attribuisce una dichiarazione, nel 13 richiama una persona. Qui riprende anche, di proposito, «nella sua stessa versione» di «Il denaro di Fust», e chiude il filo del pegno. Nell'ordine del libro il 6 viene prima, e la proposta 18 del Reviewer del 13 toglie già il «lo stesso Hahn». Se la revisione globale vorrà togliere anche questa, la D1 del Reviewer lo fa senza perdere l'attribuzione: «In quelli di Magonza è lui a dire che [...]». |
| 11 | espediente | 1 | La lacuna della fonte dislocata, una volta: «Che cosa si facesse con la pressa e con le forme, i verbali non lo dicono». Ha quasi la sagoma di una frase del capitolo 1: «Chi lo facesse parlare, e con quanta fedeltà, i manoscritti non lo dicono.» | Sì, come alle 14:22. È una sola occorrenza, sul silenzio che conta di più nella prima sezione, ed è il caso che la condizione ammetteva. Resta consigliata la proposta A2, almeno nella versione minima. |
| 12 | espediente | 13 | La stessa cadenza nel 13: «Quante persone mangino grazie a essa, le tonnellate non lo dicono.» | Sì, come alla riga 11. |
| 13 | espediente | 1 | «Del suo lavoro resta, alla fine di quello stesso mese, una carta scritta da un altro.» Ha la forma «Del [...] resta(no)» del capitolo 1: «Dell'uomo, dietro la scuola, restano [...]». | Sì, come alle 14:22. La frase introduce un solo documento, la ricevuta di Humery, come chiedeva il rilievo R-10 del lettore, e non fa l'inventario delle prove. Con la chiusa nuova ciò che resta di lui è detto due volte e non più tre: qui e in «quasi sempre è un altro a scriverli». Resta consigliata la proposta B4. |
| 14 | espediente | 13 | «Poi il merito comincia a dividersi, e conta chi parla.» Nel 13, nella posta: «conta chi c'era e chi no, a ogni passo». | Sì. Qui la formula è locale e il paragrafo la mostra subito (Zell, Schöffer, «una versione interessata»). Nel 13 enuncia il metodo, e la sua proposta 8 la toglie. Nell'ordine del libro viene prima il 6. |
| 15 | espediente | 13 | L'assenza. Il nome assente compare ora sette volte (erano otto): la chiusa nuova ha tolto «una Bibbia senza firma». Nel 13: «Carl Bosch non vide l'ammoniaca.»; «Haber non c'era.» | Sì, come nei passaggi precedenti: il 6 ne è l'origine, e qui l'assenza è la condizione documentaria del protagonista. La proposta B12 riporta il conto a sei, il massimo indicato. Non torni in un terzo capitolo. |
| 16 | espediente | 13 | Il «noi» del narratore come cerniera: «Teniamo a mente», «Fermiamoci», «Seguiamolo», «Lo conosciamo», «Uno di loro lo abbiamo già incontrato». Nel 13: «Torniamo indietro», «Saltiamo». | Sì. È la voce che `STYLE_BIBLE.md` § Persona prescrive, con verbi diversi da quelli del 13. |
| 17 | espediente | 1 e 13 | Il richiamo con «lo stesso» a metà del testo: «lo stesso Adolfo II», «la stessa comunità nel cui refettorio [...]», «lo stesso atto chiama», «alla fine di quello stesso mese». Nel 13: «lo stesso Haber», «Alwin Mittasch, lo stesso che [...]»; nel capitolo 1: «lo stesso Zilu». | Sì. I richiami portano un'informazione: chi saccheggiò è chi pagò; il refettorio è anche il luogo della sepoltura. Per la chiusa vale la riga 10. |
| 18 | espediente | 1 | La frase breve che attribuisce: «I segreti erano di Gutenberg [...]»; «Il denaro non è di Gelthus»; «Nel 1442 il debito con il Capitolo è suo»; «Sono scelte di un editore veneziano, mezzo secolo dopo.» Nel capitolo 1: «La decisione era della corte.»; nel 13: «La decisione non fu sua.» | Sì, come nei passaggi precedenti. Qui la frase attribuisce una proprietà o un debito, non una decisione. |
| 19 | espediente | 13 | Il contratto come prova del controllo: i fiorini di Fust, il 6%, il pegno. Nel 13: i contratti della BASF. | Sì. È la funzione che `BOOK_ARCHITECTURE.md` assegna al capitolo («tecnica, debito e mercato»), e nessuno dei due capitoli spiega di nuovo il concetto. |
| 20 | espediente | 1 | L'accostamento senza commento a metà del testo: il sacco del 1462 e il vitalizio di «lo stesso Adolfo II»; la sepoltura nella chiesa del refettorio; Trithemius su parola di Schöffer. | Sì. È l'ironia che `STYLE_BIBLE.md` prescrive, sempre fra fatti del registro, e non colpisce le vittime del sacco. |
| 21 | espediente | 13 | Le stime con il loro intervallo: «le stime vanno da 4,88 milioni secondo De Vinne a più di 12 milioni secondo [...]». Nel 13: «Le stime vanno da alcune centinaia a circa 5.000». | Sì. È il modo più piano di dare un intervallo con i suoi autori. |
| 22 | espediente | 13 | La domanda indiretta in testa alla frase: «Quanto lavoro ci fosse dietro quei fascicoli si sa solo per stima.» Nel 13: «Quanti uomini morirono quel giorno non si sa con una cifra sola.» Nel capitolo ce ne sono circa otto. | Sì, con l'avviso dei passaggi precedenti. Hanno funzioni diverse: lacune, statuto di un'affermazione, domanda del capitolo. La proposta B7 del Reviewer toglie la più vicina al 13. |
| 23 | espediente | 1 | «Dunque» e «quindi» che tirano le somme, quattro volte. Il capitolo 1 ne ha otto. | Sì. Sono connettivi comuni, e nessuno sta nella chiusa. |

**Concetti spiegati due volte:** nessuno. La chiusa non spiega nulla di nuovo. Il pegno è già spiegato in «Il denaro di Fust», e la frase finale lo richiama con la sua attribuzione.

**Condizioni dei passaggi precedenti, verificate sul testo:**

| Condizione | Esito |
|---|---|
| La chiusa non riepiloghi e non torni in cerchio con un elenco (14:22, necessaria) | Rispettata: è la proposta A1 nella versione 2, parola per parola (righe 7 e 9) |
| La correzione cambi solo le frasi giudicate non giustificate | Rispettata: è cambiata una sola frase (P59), il resto del testo è identico |
| La prima frase cambi forma: data dopo, niente «chiuse» | Rispettata nella prima frase. Nella seconda resta «chiusa»: L1 è consigliata (riga 1) |
| La lacuna della fonte dislocata si diradi | Una sola occorrenza: A2 è consigliata (riga 11) |
| L'inventario non prenda la forma del capitolo 1 | «Del suo lavoro resta» resta, con un solo oggetto: B4 è consigliata. Il secondo inventario è uscito con la chiusa (riga 13) |
| Il nome assente non oltre sei volte | Sette, da otto: B12 lo porta a sei (riga 15) |
| Le antitesi sulle cifre si varino (B15) | Rispettata |
| Nessuna frase di metodo nella posta (B2) | Rispettata |
| Il «noi» con verbi diversi da «Torniamo» e «Saltiamo» | Rispettata |
| Nessuna frase sul processo di ricerca | Rispettata (`./ralph.sh 6 lint`) |

**Ripetizioni interne**, che non riguardano altri capitoli e sono già all'autore in `review_chapter_6_verifica.md`:

- il 1378 e il ritorno al legno, tre volte in tre paragrafi (B3);
- «il primo atto» due volte (B6);
- «cambia» in testa a tre paragrafi di seguito (B8);
- le note che ripetono il corpo (B11).

Ce n'è una nuova, voluta, e il Reviewer la segnala (R2). Il pegno torna ora cinque volte nel corpo, e la quinta è la chiusa: «per sua stessa dichiarazione» riprende «nella sua stessa versione». È il filo del capitolo che si chiude, e non deve tornare altrove. «Gli storici attribuiscono» scende da cinque a quattro.

### Contributo al libro

- **La prova tecnica ed economica del pilota.** La persona è nota solo da atti di denaro e di giustizia scritti da altri, l'opera solo da oggetti senza firma. Il capitolo usa questa condizione come metodo e non lo dichiara.
- **La linea si sposta dentro una sola vita, sul denaro:** creditore, «soltanto garante», debitore, cortigiano pagato in natura, strumenti che alla morte sono di un altro. Nessun altro capitolo pilota ha questo movimento.
- **L'invenzione scomposta.** Le tavole, i caratteri mobili e il metallo vengono da altri e da prima; a Magonza resta la combinazione di strumenti. Il lettore riceve le ragioni per decidere fra inventore e perfezionatore, non il verdetto.
- **Una sentenza letta per funzioni.** L'effetto pratico, la condizione sugli interessi e tre cifre, ciascuna con il suo ruolo.
- **La diffusione separata dall'uomo.** Un lavorante con un nome (Keffer) lega il refettorio a Norimberga. Gli economisti stimano, e le stime hanno autori e ipotesi.
- **Il nome che manca dai libri e resta nella memoria.** La memoria è un'attribuzione contesa, in cui «conta chi parla». Ora la chiusa la misura contro l'unico atto in cui Gutenberg dice «suoi» gli strumenti, che è lo stesso atto che li dà in pegno.
- **I precedenti asiatici.** Fra i capitoli scritti, la cultura del libro cinese e coreano entra solo qui.
- **La forma.** È l'unica inchiesta del pilota, accanto a una retrospettiva (1) e a una narrazione parallela (13). Con la correzione il pilota ha di nuovo tre chiuse di forma diversa: in cerchio con un elenco di persone (1), su una persona sola (13), su un documento attribuito (6).

### Per la revisione globale del pilota

1. **La correzione delle ripetizioni ha funzionato come previsto.** Ha cambiato una frase, ha seguito la via per sbloccare scritta nella nota e ha lasciato identico il resto, e il controllo delle regressioni lo ha verificato. Le correzioni solo consigliate (L1, A2, B4, B12) restano all'autore; costano una frase ciascuna. Se l'autore le adotta, conviene farlo prima del nuovo punteggio del lettore (`reader_score_6.md`), perché il punteggio va dato sul testo che il libro terrà. L1 e A2 toccano la prima sezione, che il lettore legge per prima; B4 e B12 toccano «Due registri» e l'attacco di «Il nome».
2. **Le chiuse del pilota hanno ora tre tratti in comune, pur con forme diverse:**
   - tutte e tre stanno nella memoria postuma;
   - tutte e tre accostano due fatti attestati nell'ultima frase;
   - tutte e tre toccano una parola del titolo.

   Ciascun tratto è giustificato nel suo capitolo, ma insieme fanno una cadenza. I capitoli 2, 5 e 7, i prossimi nell'ordine di lettura, non chiudano su un accostamento ironico né sulla parola del titolo, e non chiudano nella memoria postuma. Possono chiudere dentro la vita, su una conseguenza, su una data o su una domanda aperta.
3. **«Stesso» nelle chiuse.** Le ultime frasi del 6 e del 13 fanno perno su «stesso». Se la revisione globale ne vuole togliere uno, tolga prima quello del 13 (proposta 18 del suo Reviewer), che è una sottolineatura; quello del 6 porta l'attribuzione del pegno. La D1 resta l'alternativa per il 6.
4. **Gli avvisi che restano:**
   - la data piena nel primo paragrafo (tre capitoli su tre);
   - l'assenza (6, 13) e la catena (1, 13), che non tornino in un terzo capitolo;
   - la memoria come ultima sezione (6, 13);
   - la scena a metà vita seguita dalla nascita (6, 13);
   - «conta chi» (6, 13), da lasciare in un solo capitolo dopo la revisione globale;
   - «Del [...] resta», che con la B4 resterebbe solo al capitolo 1.
5. **Lunghezze.** Il 6 ha 3.958 parole di testo, contro le 5.500 indicative.

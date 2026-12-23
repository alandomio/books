<div class="disclaimer">

# Nota Metodologica sul Processo Editoriale

**CHRONOS: Ai Confini dell'Impero**
*Dal Rinascimento alla Belle Époque, tra la Grande Storia e le Terre di Mezzo*

**Autore e curatore editoriale:** Alan Domio
**Anno:** 2026
**Versione:** 2.0

---

## 1. Natura dell'Opera

Questo libro è un'opera di narrativa storica a scopo didattico, prodotta per studenti di seconda media (11-13 anni) attraverso un processo editoriale ibrido uomo-macchina. La visione, il curricolo, l'architettura narrativa e ogni decisione strutturale sono opera dell'autore; la ricerca documentale, la stesura in prima bozza e i controlli di qualità sono eseguiti da sistemi di intelligenza artificiale sotto vincoli espliciti definiti dall'autore stesso, con revisione e approvazione umana finale.

I personaggi Alex e Maja sono cronoriporter immaginari; i personaggi storici che incontrano sono realmente esistiti. Quando non esiste una citazione documentata delle loro parole, i dialoghi sono ricostruzioni narrative plausibili — coerenti con quanto sappiamo del personaggio e del contesto, ma non citazioni storiche letterali. Anche la famiglia del filo narrativo che attraversa i capitoli è immaginaria; la storia in cui si muove è documentata. Gli elementi di gioco (schede personaggio, box informativi, checkpoint) sono strumenti didattici e non vanno interpretati come dati storici in senso stretto.

Questa seconda versione è pensata come lettura da affiancare al manuale scolastico, non come suo sostituto: capitoli più brevi, un documento vero per capitolo, fonti precise raccolte nell'appendice per l'insegnante.

## 2. Architettura del Processo Produttivo

Il libro è prodotto da una pipeline editoriale a fasi, ciascuna eseguita da un agente di intelligenza artificiale specializzato, stateless (senza memoria tra una fase e l'altra — ogni fase legge solo i documenti scritti dalla fase precedente, mai la conversazione che l'ha generata):

| Fase | Funzione | Modello impiegato |
|---|---|---|
| **Architect** | Progettazione di ogni capitolo: domanda guida, tre scene, documento, checkpoint | GPT-5.6-Sol, ragionamento esteso |
| **Researcher** | Ricerca fattuale e triangolazione delle fonti, solo per i fatti mancanti nei dossier | Gemini Flash 3.8 |
| **Ricerca immagini** | Individuazione di documenti e immagini autentici di pubblico dominio | Gemini Flash 3.8 |
| **Writer** (due stadi) | Stesura narrativa in italiano e rifinitura, con l'appendice per l'insegnante | Claude Opus (stadio 1), Claude Sonnet 5 (stadio 2) |
| **Editor** | Controllo di qualità: misure automatiche di lunghezza e leggibilità (indice Gulpease) e verifica delle fonti, con blocco del capitolo in caso di violazione | Claude Sonnet 5 |
| **Reviewer** | Revisione editoriale finale su sei dimensioni | Claude Opus, ragionamento esteso |
| **Linguista** | Adattamento sloveno del capitolo italiano approvato | Claude Sonnet 5 |

Ogni capitolo attraversa questa sequenza almeno una volta; in caso di esito negativo di un controllo di qualità, la fase di scrittura viene ripetuta (fino a un massimo di tre tentativi) prima dell'escalation a revisione umana diretta.

## 3. Metodologia di Ricerca e Verifica delle Fonti

La fase di ricerca segue un protocollo a quattro livelli progressivi (contesto generale, eventi specifici, dettagli materiali della vita quotidiana, triangolazione incrociata tra fonti indipendenti). Ogni affermazione storica riportata nel testo deve essere tracciabile a una fonte documentata in un archivio di ricerca dedicato per capitolo; il sistema non ammette l'invenzione di dettagli "plausibili" non verificati.

Le affermazioni per cui le fonti storiografiche riportano stime, intervalli o posizioni discordanti sono segnalate come tali nel testo (con formule esplicite di cautela, es. "si stima", "secondo alcune fonti"), non presentate come dati certi. Per i contenuti relativi al territorio sloveno, il processo di ricerca richiede sistematicamente almeno una fonte in lingua slovena, per ridurre il rischio di appiattire figure e concetti sloveni su fonti italiane che li trattano solo marginalmente.

**Limite noto:** nonostante questi vincoli, i sistemi di intelligenza artificiale impiegati possono produrre errori fattuali non rilevati dal processo di verifica interno. Il lettore, l'insegnante o il genitore che riscontri un'imprecisione è invitato a segnalarla; il testo è soggetto a revisione continua.

## 4. Immagini e Metodologia Bilingue

Le immagini del libro sono documenti autentici di pubblico dominio (mappe, stampe, fotografie, frontespizi), con fonte e segnatura nell'appendice per l'insegnante; mappe e linee del tempo sono disegnate dai dati dei dossier. Il libro non contiene illustrazioni storiche inventate: l'intelligenza artificiale può solo pulire o adattare un'immagine vera, senza aggiungere nulla.

L'edizione italiana viene scritta per prima. L'edizione slovena è un adattamento leggero di ogni capitolo italiano già approvato: stessi fatti, stesse scene e stessi documenti, con frasi riscritte in modo naturale, non una traduzione letterale.

## 5. Supervisione Umana

L'autore definisce il curricolo, la struttura di ogni capitolo, le regole di stile e i criteri di qualità applicati dal sistema; approva o corregge l'output finale prima della pubblicazione. Ogni capitolo italiano viene letto da una lettrice della fascia d'età del libro prima di procedere con il capitolo successivo e con l'adattamento sloveno. Il processo descritto in questa nota è documentato in dettaglio nei file di configurazione del progetto, disponibili su richiesta per finalità didattiche o di ricerca.

## 6. Licenza

Quest'opera è distribuita sotto Licenza Creative Commons **Attribuzione - Non commerciale - Non opere derivate 4.0 Internazionale (CC BY-NC-ND 4.0)**. È consentito condividere e ridistribuire il materiale in ogni supporto o formato, a condizione di darne credito appropriato, non utilizzarlo per scopi commerciali e non modificarlo.

Leggete con spirito critico.

</div>


<div style="page-break-after: always;"></div>

# Capitolo 0 — Il nuovo membro della squadra

## Briefing

![Tre carte per tre scale: l'Europa e il mondo, l'Alto Adriatico e le terre slovene.](immagini/cap0_mappa.png)

*Tre scale per leggere la stessa storia.*

![Dal 1453 al 1891, con il presente fuori scala.](immagini/cap0_linea.png)

*Il viaggio va dal 1453 al 1891. Oggi è il punto di partenza.*

Mission Control a tutta la squadra. Siamo oggi, alla base. Nessun salto nel passato, per ora.

Alex ha già chiuso la prima missione, alle porte dell'Età moderna. La seconda comincia qui, con una novità.

La base e i salti nel tempo fanno parte del racconto. I fatti storici che incontrerete sono veri.

**Domanda guida:** come distinguiamo ciò che sappiamo da ciò che pensiamo di sapere?

Sul tuo libro di storia è il capitolo su fonti e metodo storico, o il riquadro su come lavora uno storico. Qui lo proviamo in piccolo: non un argomento del programma, l'allenamento prima della partita.

L'ipotesi di partenza è semplice. Una pallina di carta finisce fuori dal cestino. Quindi Alex ha mirato male. Un tiro uguale fallirà nello stesso modo.

Qualcosa non torna. Prima di cadere, la pallina cambia direzione. Tienila d'occhio: forse capirai il perché prima di Alex.

Oggi alla base:

*   **Il controllo a voce alta.** Mission Control, oggi. Racconta Alex.
*   **La voce dietro la porta.** Mission Control, oggi. Racconta Maja.
*   **Una sola cosa alla volta.** Mission Control, oggi. Racconta Alex.

---

## Il controllo a voce alta
<span class="byline">Cronaca di Alex</span>

L'aria della base sa di niente. È secca, filtrata, un po' di plastica calda.

Poi aggancio l'auricolare e parte il ronzio. È basso, lo sento più nell'osso della mascella che nell'orecchio. Vuol dire che il traduttore si sta sincronizzando. Senza quello, nel passato non capirei una parola.

Torno alla base da veterano. Una missione chiusa, un salto alle spalle e un ricordo che preferisco non raccontare: dopo l'arrivo avevo una gran voglia di vomitare. Mission Control lo chiama disorientamento cronocinetico. Io lo chiamo con il suo nome vero.

Mi aspettavo una pacca sulla spalla. Invece sul banco mi aspetta una lista. Lunga, con le caselle ancora vuote.

**MEMO:** *"Controllo dell'equipaggiamento. Io leggo la voce. Tu tocchi il comando e rispondi."*

**Alex:** "Lo so, MEMO. Non è la mia prima volta."

**MEMO:** *"Registrato. Contatore incarichi: secondo incarico."*

MEMO è l'intelligenza artificiale della base. Parla come un referto medico. Niente complimenti, niente battute. Le battute le tengo per me.

Prendo gli scarponcini. Sembrano calzari antichi, di cuoio grezzo. Sotto, però, hanno la suola scolpita da trekking. La prima volta mi hanno salvato da una bella scivolata.

**MEMO:** *"Calzature."*

Tocco la fibbia. Si chiude con uno scatto magnetico.

**Alex:** "Calzature, chiuse."

**MEMO:** *"Confermato. Auricolare."*

**Alex:** "Auricolare, acceso."

Lo dico mentre guardo lo schermo. La mano resta ferma sul banco. Non tocco niente.

**MEMO:** *"Controllo nullo. Hai risposto senza toccare il comando. Si ricomincia dalla prima voce."*

**Alex:** "Ma è acceso! Lo sento ronzare."

**MEMO:** *"Possibile. Non verificato."*

Sbuffo. Il trucco me l'avevano spiegato alla prima missione. Una persona dice la voce. L'altra tocca il comando e conferma. Valgono solo gesto e risposta insieme, come fanno i piloti prima di un volo. Serve contro la memoria che fa le cose in automatico.

E io ci sono cascato lo stesso. Ho detto "acceso" perché è sempre acceso. Non perché l'avevo controllato.

Ricomincio da capo. Calzature: tocco, scatto, "chiuse". Auricolare: premo il tasto gommoso, il ronzio sale, "acceso". Questa volta MEMO dice solo: *"Confermato."*

Due minuti persi. Sembrano venti, perché li passo a rifare cose che sapevo già fare e che, a quanto pare, non avevo fatto per niente.

**Alex:** "Contenta, MEMO?"

**MEMO:** *"Non provo contentezza. Controllo completo."*

Mentre riordino il banco trovo un foglio di prova, pieno di scarabocchi. Lo appallottolo. La carta è ruvida e scricchiola tra le dita. Il cestino sta vicino alla parete, sotto una bocchetta dell'aria.

Facile. Ho fatto canestri più difficili, a scuola, con lo zaino ancora in spalla.

Tiro. La pallina vola diritta, poi all'ultimo piega di lato. Cade sul pavimento, fuori dal cestino. Rotola un po' e si ferma.

**Alex:** "Ok, mira storta. Ero ancora arrabbiato per il controllo."

**MEMO:** *"Un tiro registrato. Esito: fuori. Causa: non determinata."*

**Alex:** "Come, non determinata? Ho tirato io. Ho sbagliato io."

**MEMO:** *"È una spiegazione. Un solo tiro non basta a dimostrarla."*

Raccolgo la pallina. Per me è tutto chiarissimo. Avevo il polso rigido e la mano tesa, come quando ti sgridano e poi devi subito fare una cosa di precisione. Succede, quando uno si innervosisce.

Però c'è quella curva alla fine. La pallina non è partita storta. Andava bene, poi ha cambiato strada, come se qualcuno l'avesse toccata con un dito invisibile all'ultimo metro.

**Alex:** "Vuoi che tiri altre dieci volte, così sei contenta?"

**MEMO:** *"Non è richiesto. Registro il tuo commento."*

Fantastico. Adesso ho anche un commento registrato.

Non ci penso troppo. Butto la pallina sul banco, accanto alla lista. Sulla console scrivo una riga veloce: *Causa: mira sbagliata.*

**MEMO:** *"Prossima voce sospesa. Rilevo un'autorizzazione in arrivo. Non è la tua."*

Fuori, nel corridoio, dei passi che non conosco rallentano. Qualcuno si ferma davanti alla porta.

---

## La voce dietro la porta
<span class="byline">Cronaca di Maja</span>

Sento la sua voce prima di vederlo. Parla in fretta, a frasi spezzate. È il tono di chi dà ordini a una macchina, e la macchina non risponde a tono.

Apro la porta. Il ragazzo al banco si gira. Ha un auricolare all'orecchio e una pallina di carta vicino alla mano.

**Alex:** "Tu sei la nuova, vero? Io sono Alex. Ti do un consiglio: stammi vicino e guarda come si fa."

Stringo il taccuino. Ha la copertina di tela nera, gli angoli consumati e una spirale d'ottone. Ci scrivo con una matita morbida. Non mi fido della memoria, nemmeno di quella di MEMO.

**Maja:** "Io sono Maja. Non sono la tua assistente. Sono cronoriporter, come te."

**Alex:** "Sì, certo. Ma io una missione l'ho già fatta."

**Maja:** "E io ho fatto lo stesso addestramento. Una missione in più non ti fa capo."

Lui apre la bocca. Poi la richiude.

Sono cresciuta tra Lubiana e il Carso. So già che cosa pensa Alex: che io sia qui per la parte slovena, una nota a margine in fondo alla pagina.

Sul muro si accende la carta. È l'Europa centrale, con tre tracce colorate. Nessuna è più grande delle altre.

**Mission Control:** "Squadra, briefing. Questa missione segue tre tracce. Europa e mondo. Alto Adriatico. Terre slovene."

Alex guarda subito i nomi accanto alle tracce. Vuole sapere chi fa che cosa. Io guardo altro. Chi ha deciso queste tre categorie? E quale terra rischia di finire in un angolo?

**Alex:** "Terre slovene? Perché non dite Slovenia e basta?"

**Maja:** "Perché nell'Età moderna uno Stato chiamato Slovenia non c'era."

**Alex:** "E allora dove stava chi parlava sloveno?"

Lo chiede sul serio. Non mi sta prendendo in giro. Forse avevo deciso troppo in fretta che cosa pensa di me.

**Maja:** "In tante province diverse, quasi tutte governate dalla stessa famiglia di sovrani. Una lingua, tanti confini. Per quei secoli si dice terre slovene."

Lo so dai libri di casa, non dalla scuola. Perché nessuno lo racconta mai? Basta guardare la carta: quella d'allora non somiglia a quella di oggi. Mettere i confini di adesso sui secoli passati è sbagliare strada prima di partire.

**Mission Control:** "Alex segue Europa e mondo, e l'Alto Adriatico. Maja segue le terre slovene. Ma non solo quelle. Lingue, leggi e potere contano in tutta Europa. I fatti europei passano anche da lei."

Alex si gira verso di me. Ha la faccia di chi ha perso un punto.

**Alex:** "Però io ho due tracce. Lei una."

**Mission Control:** "Contano uguale. Nessuna traccia comanda sulle altre. E il prossimo test lo conduce Maja."

**Alex:** "Il test? Quale test?"

Non rispondo. Mi siedo vicino alla parete e apro il taccuino. Lì accanto c'è una bocchetta dell'aria. Soffia piano, senza fermarsi mai.

La pagina aperta si solleva. Trema con un fruscio leggero e si piega da una parte. La tengo ferma con il pollice.

Guardo la pallina di carta sul banco di Alex. Accanto, sulla console, c'è una riga scritta da lui: *Causa: mira sbagliata.* Poi guardo il cestino, proprio sotto la bocchetta.

Scrivo: *aria della bocchetta. Possibile causa?* Ci metto un punto di domanda grande. Una pagina che trema non prova niente. È solo un indizio da controllare. Magari Alex ha mirato male davvero.

**MEMO:** *"Annotazione su carta rilevata. Vuoi una copia digitale?"*

**Maja:** "No, grazie. La carta la tengo io."

Nei salti troverò fogli molto più vecchi di questo. Per capire se sono antichi ho un trucco: una lampada tenuta bassa, quasi sdraiata sul foglio. Si chiama luce radente. Su un foglio antico fa vedere i rilievi della carta e i solchi dell'inchiostro. Una copia moderna, invece, resta piatta e liscia.

Oggi però il mio foglio è nuovo. Trema solo per l'aria.

Alex mi guarda scrivere.

**Alex:** "Che cosa scrivi?"

**Maja:** "Una cosa che forse non c'entra."

Chiudo il taccuino. La spirale d'ottone fa un piccolo clic.

---

## Una sola cosa alla volta
<span class="byline">Cronaca di Alex</span>

Il fruscio della bocchetta non si ferma mai. Prima non ci avevo fatto caso. Adesso lo sento.

Maja posa il taccuino aperto sul banco. Sulla pagina c'è una riga sola, con un punto di domanda enorme.

**Maja:** "Il tuo tiro di prima. Dici che hai mirato male."

**Alex:** "Non lo dico. È così. Ero nervoso."

**Maja:** "Va bene. Che cosa potrebbe smentirti?"

La domanda mi blocca. Nessuno me l'ha mai fatta così. Di solito un'idea la difendi come un portiere difende la porta. Non cerchi il modo di farti fare gol.

**Alex:** "Niente. Se rifaccio il tiro, sbaglio di nuovo."

**Maja:** "Allora proviamo. Ma cambiamo una cosa sola."

Mi spiega il piano. Stessa pallina. Stesso punto di partenza. Stesso gesto. L'unica differenza la mette lei: una cartellina rigida, tenuta in piedi tra la bocchetta e il cestino. Fa da scudo all'aria.

**Alex:** "E se poi faccio canestro perché sono più calmo?"

**Maja:** "Buona obiezione. Allora prima tiri senza cartellina. Poi con."

Un punto a me, almeno. Però la soluzione l'ha trovata lei, e in un secondo. Mi dà fastidio.

Primo tiro, senza scudo. Stringo la carta ruvida e piego il polso come prima. La pallina parte diritta. Vicino al cestino, però, piega di lato. Tocca il bordo, cade sul linoleum e rotola via.

**MEMO:** *"Tiro senza schermo. Esito: fuori. Deviazione finale presente."*

**Alex:** "Visto? Mira storta."

**Maja:** "Oppure aria. Ancora non lo sappiamo."

Maja alza la cartellina. Il fruscio arriva più smorzato. Raccolgo la pallina e torno nello stesso punto. Mi viene voglia di tirare un po' peggio, per dispetto. Non lo faccio: cambierei due cose invece di una. Stesso gesto, giuro.

Tiro.

La pallina va diritta. Non piega. Cade nel cestino con un tonfo leggero di carta.

Silenzio. Solo la bocchetta che soffia dietro la cartellina.

**MEMO:** *"Tiro con schermo. Esito: dentro. Nessuna deviazione."*

**Alex:** "Colpo di fortuna."

**Maja:** "Rifallo. Se esce di nuovo, hai ragione tu."

Lo rifaccio. Con la cartellina, la pallina entra ancora diritta.

Allora non era la mia mano. Era l'aria, che spingeva la carta proprio quando la pallina passava sotto la bocchetta. Non l'avevo vista perché non la cercavo: avevo già la mia spiegazione, e mi bastava.

**Alex:** "Tu lo sapevi già, dalla pagina che tremava."

**Maja:** "No. Lo sospettavo. Poteva anche andare al contrario."

Sulla console c'è ancora la mia riga di prima: *Causa: mira sbagliata.* L'avevo scritta io, sicurissimo. La seleziono e la cancello. Poi la riscrivo sotto un'altra voce: *Ipotesi scartata.*

Brucia un po'. Però è anche strano. Adesso so una cosa che prima credevo soltanto di sapere.

**Mission Control:** "Questo è il metodo che userete in ogni salto. Un'ipotesi. Le prove. Una scelta motivata. Poi il verdetto."

**Alex:** "E se le prove non bastano?"

**Mission Control:** "Lo direte. Per questo ci servono tre parole. La prima è fatto: una cosa sostenuta da una fonte sicura. Due tiri dentro con la cartellina, registrati da MEMO. Questo è un fatto."

**Maja:** "E la seconda?"

**Mission Control:** "Stima: un calcolo con un margine. Dice 'più o meno', e lo dice apertamente. Alex, quante palline hai tirato nel cestino in vita tua?"

**Alex:** "Boh. Tra cento e mille?"

**Mission Control:** "Ecco una stima. La terza è ricostruzione: un passaggio plausibile, cioè credibile, quando mancano le parole esatte."

**MEMO:** *"Una stima non è falsa. Una ricostruzione non è una citazione. Le segnalerò sempre."*

**Mission Control:** "Nel passato incontrerete persone vere. Spesso le loro parole non ci sono arrivate. Quando non abbiamo le parole esatte, le ricostruiamo in modo plausibile e lo diciamo."

Maja annota tutto sul taccuino. Io guardo lo schermo grande, che cambia.

Compare una riga sola, bianca su nero:

**1453 → caduta di Costantinopoli → vie verso l'Asia in difficoltà → ricerca di rotte oceaniche**

Costantinopoli. Quella me la ricordo dalla prima missione. Sotto la riga, MEMO aggiunge una parola sola: *ipotesi.*

La pallina è nel cestino. Questa catena, invece, nessuno l'ha ancora messa alla prova.

::: memo-box
### MEMO GLOSSARIO

*   **Ipotesi:** una spiegazione provvisoria che si può controllare.
*   **Prova:** un indizio controllato, che sostiene o smentisce un'ipotesi.
*   **Fatto:** un dato sostenuto con certezza da una fonte.
*   **Stima:** un calcolo approssimato che dichiara il suo margine.
*   **Ricostruzione:** un passaggio plausibile, usato quando mancano parole o dettagli esatti.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  Alex e Maja sono cronoriporter alla pari. MEMO analizza, ma non decide per loro.
2.  Il libro segue tre tracce alla pari: Europa e mondo, Alto Adriatico, terre slovene.
3.  Un fatto ha una fonte sicura. Una stima dice "più o meno". Una ricostruzione è credibile, ma non è una citazione.
4.  Un'ipotesi si mette alla prova chiedendo che cosa potrebbe smentirla.
:::

---

### Il campanello

Il giorno dopo Maja arriva di corsa dall'allenamento di pallavolo. Il borsone resta accanto alla porta, con una ginocchiera che spunta dalla cerniera.

Dalla tasca tira fuori un campanello d'ottone, di quelli che si appendevano ai cavalli. È consumato, liscio sui bordi. Sopra c'è un segno inciso: tre tacche e una croce. Nel gancio è rimasto impigliato un ciuffo di crine.

**Maja:** "Era della mia bisnonna. Diceva che veniva dalla strada di Trieste."

**Alex:** "Un cimelio di famiglia. Scommetto che lo capisco prima di te."

**Maja:** "Prima bisogna dimostrare che cos'è. Poi vediamo chi lo capisce."

**MEMO:** *"Segno confrontato con gli archivi della base. Nessuna corrispondenza."*

**Alex:** "Visto? È un mistero."

**Maja:** "Nessuna corrispondenza vuol dire solo che non sappiamo."

**Alex:** "Allora chi l'ha inciso, quel segno?"

Maja non risponde. Fa girare il campanello tra le dita, poi lo rimette in tasca. Il primo punto non va a nessuno dei due.

*La famiglia del campanello è inventata; la storia che la circonda è vera.*

---

## Debriefing

La squadra è completa: due cronoriporter alla pari e MEMO che controlla i dati. Il metodo è pronto, e ha già fatto cambiare idea a qualcuno. Sullo schermo, però, la prima spiegazione storica è ancora un'ipotesi. Non sappiamo se la catena del 1453 regge alle prove.

La caduta di Costantinopoli ha davvero spinto l'Europa verso l'oceano?

<!-- WORD COUNT: ~2480 -->
<!-- CHECKPOINT OUTCOME: nessuno (capitolo 0, nessun checkpoint) -->


<div style="page-break-after: always;"></div>

# Capitolo 1 — La mappa, il mare e il fiume

## Briefing

![Le rotte di Dias, Colombo e Vasco da Gama, e in basso la strada del sale da Trieste a Lubiana.](immagini/cap1_mappa.png)

*Sullo stesso foglio: le nuove rotte sull'oceano e la breve rete tra la costa e il fiume. Quale delle due conti di più, la carta non lo dice.*

![Dal 1415 al 1498.](immagini/cap1_linea.png)

*1415 Ceuta · 1453 Costantinopoli · 1459 la mappa di Fra Mauro · 1463 guerra del sale · 1488 Dias · 1489 barcaioli di Lubiana · 1492 Colombo · 1498 da Gama*

Mission Control ad Alex e Maja. Oggi lasciamo la base. Per Maja è il primo salto vero, per Alex il primo in squadra. Si va nel Quattrocento, tra il 1415 e il 1498.

**Domanda guida:** come cambia il valore di due piccole città di confine, una sul mare e una nell'entroterra, quando si aprono le rotte dell'oceano?

Sul tuo libro di storia è il capitolo su Umanesimo e Rinascimento, caduta di Costantinopoli ed esplorazioni geografiche. Qui lo guardiamo da vicino.

Le due città sono Trieste, sul mare, e Lubiana, sul fiume. Le trovi nel riquadro piccolo della carta.

L'ipotesi di partenza la conoscete già dalla base. Ecco la catena intera:

**1453 → Costantinopoli cade → le vie verso l'Asia si chiudono → gli europei cercano rotte sull'oceano → l'Atlantico si apre → i vecchi porti del Mediterraneo perdono valore.**

Un avviso, prima di partire. Nessuno, in quel secolo, ha paura di cadere dal bordo di una Terra piatta. Chi studia sa che la Terra è una sfera. I problemi sono altri: le misure, le distanze, i costi, e chi controlla le rotte.

Qualcosa, però, non torna. Sulla linea del tempo c'è una data che viene prima del 1453. Tienila d'occhio.

Tre salti:

*   **Il mondo disegnato prima del viaggio.** Venezia, 1459. Racconta Maja.
*   **La terra dietro la tempesta.** Costa meridionale dell'Africa, 1488. Racconta Alex.
*   **Il mare arriva sul fiume.** Lubiana, 1489. Racconta Maja.

---

## Il mondo disegnato prima del viaggio

![Fra Mauro al lavoro sul grande mappamondo di Venezia (1459).](immagini/cap1_scena1.png)

<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Le parole in questa stanza non sono registrate. La mappa e il modo in cui fu costruita lo sono."*

Il primo suono è un raschiare leggero. Un monaco giovane strofina un foglio di pergamena con polvere di pomice. La pelle diventa liscia e chiara.

L'inchiostro, invece, lo sento con il naso. È nero, aspro, quasi di ferro. Si fa con le noci di galla, mi sussurra MEMO.

Siamo in un monastero su un'isola di Venezia. Mission Control ci ha mandati qui insieme, nello stesso istante. Alex è accanto a me e guarda già il tavolo grande.

Sul tavolo c'è un mondo. È un cerchio enorme di pergamena, fissato a un telaio di legno.

Un uomo con la tonaca si china sul bordo. Ha le dita sporche di rosso. Con un tiralinee di bronzo traccia una riga sottile, dritta, verso il mare. È Fra Mauro. Questa mappa la sta finendo per il re del Portogallo.

Un re lontano paga un monaco di Venezia per vedere il mondo intero. Già questo mi dice qualcosa. Il Portogallo vuole sapere che cosa c'è oltre le sue coste.

**Alex:** "Eccola. È la mappa per andare in India. Basta seguirla."

Guardo dove punta il dito. In basso c'è l'Africa.

Su uno scaffale vedo un libro antico, tradotto in latino. È l'opera di un geografo greco. Gli studiosi dell'Umanesimo l'hanno ritrovata e studiata, perché insegna a disegnare la Terra con una griglia di linee. Ma su un punto quel libro sbagliava. Chiudeva l'oceano Indiano come un lago, con una terra senza fine.

Qui no. Qui l'Africa finisce, e tutto intorno c'è acqua.

Io però guardo un'altra cosa. Fra Mauro non ha mai navigato laggiù. Allora chi gli ha detto com'è fatta quella costa?

**Maja:** "Padre, voi non siete mai stato in quei mari. Come fate a disegnarli?"

Lui posa il tiralinee e indica una pila di fogli arrotolati.

**Fra Mauro:** "Ascolto. I marinai mi portano le loro carte. I mercanti mi raccontano i viaggi. Leggo anche i libri dei geografi arabi."

**Maja:** "E se due voci dicono cose diverse?"

**Fra Mauro:** "Le confronto. Tengo quello che ha visto chi viaggia. Le favole senza prova restano fuori."

Ecco che cosa mi interessa. Questa mappa non è il lavoro di un uomo solo. È un incrocio di voci: piloti, mercanti, libri in altre lingue. Qualcuno sceglie quali tenere. Qualcuno decide quali scartare.

Alex, invece, guarda le mani di Fra Mauro.

**Alex:** "Quindi butta via le leggende. Anche quelle famose?"

**Fra Mauro:** "Se un marinaio ha visto un'altra cosa, credo al marinaio."

Alex annuisce piano. Gli piace, si vede. Un uomo che preferisce le prove alla fama.

**Alex:** "Contraddire un libro famoso. Coraggioso."

**Fra Mauro:** "Il libro è vecchio. Le navi tornano ogni anno con notizie nuove."

Alla porta compare un marinaio con un tubo di cuoio sotto il braccio. Lo apre e srotola una carta più piccola, piena di linee a raggiera. È un portolano.

**Marinaio:** "Il retro è passato con la cera, così l'acqua scivola via. Poi si arrotola e si chiude nel cuoio. Gli spruzzi non entrano."

Fra Mauro stende la carta accanto al cerchio. Copia un tratto di costa, riga dopo riga.

Alex detta a MEMO, a bassa voce.

**Alex:** "Colonna delle prove. Nel 1459 la rotta intorno all'Africa esiste."

**Maja:** "Esiste sulla pergamena. Nessuno l'ha ancora percorsa tutta."

**Alex:** "Ma lui l'ha disegnata!"

**Maja:** "Disegnare non è navigare. È un'ipotesi fatta bene."

Alex mette il broncio. Poi riguarda il bordo d'acqua intorno all'Africa. Nessuna nave è passata di lì. Non ancora.

**MEMO:** *"Nota spostata nella colonna delle domande. I portoghesi navigano lungo l'Africa dal 1415, molto prima del 1453. E dopo il 1453 il commercio con l'Asia non si è fermato."*

Quindi la caduta di Costantinopoli non ha acceso il motore. Il motore girava già.

Fra Mauro soffia piano sull'inchiostro rosso. La riga si asciuga. Il mare intorno all'Africa, per ora, esiste solo su questa pelle.

---

## La terra dietro la tempesta

![La nave di Dias, dopo la tempesta: all'orizzonte, la costa (1488).](immagini/cap1_scena2.png)

<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Le parole a bordo non ci sono arrivate. La tempesta, l'approdo e la decisione di tornare sono documentati."*

La nave non sta mai zitta. Le tavole stridono a ogni onda, come una porta che nessuno ha mai oliato.

Poi arriva l'odore. Dal fondo della nave risale una melma scura che sa di marcio. Si mescola al grasso rancido spalmato sulle corde, che serve a non farle marcire. Respiro con la bocca. Non aiuta.

Mi aspettavo un quadro da film. Bandiere al vento, un capitano a prua, una frase da scolpire nella pietra. Invece vedo uomini seduti contro il legno. Sono grigi in faccia, con le mani spaccate dall'acqua gelida.

Per tredici giorni una tempesta li ha spinti verso sud, in mare aperto. Da allora non hanno più visto terra.

È il febbraio del 1488. Le navi sono partite da Lisbona l'agosto scorso.

Un uomo passa tra loro senza fermarsi. Ha la barba bianca di sale e il mantello pesante d'acqua. Guarda il cielo, poi le vele, poi il barile delle scorte. Dentro ci sono gallette dure come sassi e carne sotto sale. L'acqua delle botti sa già di vecchio. L'uomo è Bartolomeu Dias, il comandante.

**Alex:** "Comandante, dove siamo?"

**Bartolomeu Dias:** "Più a sud di qualunque nave del nostro re. Di più non so dirti."

Non ha strumenti magici. Ha una bussola, una clessidra a sabbia e la sua esperienza. In mare aperto la posizione è solo una stima.

Dopo la tempesta Dias ha girato la prua verso est, per ritrovare la costa. Niente, solo acqua. Allora ha puntato a nord.

**Alex:** "E se la costa non ci fosse più?"

**Bartolomeu Dias:** "C'è. Forse ce la siamo lasciata alle spalle."

Lo dice piano, mentre stringe una corda unta. Mi serve un momento per capire. Se a est la terra non c'è, forse l'hanno già superata. Forse hanno girato intorno alla punta dell'Africa senza vederla.

Un marinaio apre un astuccio di cuoio e sfila una carta arrotolata. Il retro è lucido di cera, e le gocce ci scivolano sopra. È lo stesso trucco che ho visto a Venezia con Maja, ventinove anni prima. Ma su questa carta, più giù, non c'è niente. Solo pergamena vuota.

Io voglio la mia frase eroica per la cronaca. Allora ci provo.

**Alex:** "Che cosa dirà al re, quando torna?"

**Bartolomeu Dias:** "Niente, se non trovo terra. Senza terra non ho prove."

Mi guarda come si guarda un passeggero inutile. Brucia. Ha ragione lui, però. Una bella frase non dimostra niente. Mi serve una cosa che si possa vedere.

Salgo verso prua e mi aggrappo al legno freddo. Guardo a nord. Per ore c'è solo grigio, onde, schiuma.

Poi compare una linea scura. È bassa, lunga, ferma. Non è una nuvola: le nuvole si muovono.

**Marinaio:** "Terra!"

Nessuno urla di gioia. Gli uomini si alzano piano, come se avessero paura di farla sparire.

Guardo meglio. La costa non scende verso sud, come tutta l'Africa vista finora. Corre verso est. Vuol dire una cosa sola: la punta del continente è già dietro di noi, e con lei il capo che oggi chiamiamo Capo di Buona Speranza. Le navi li hanno superati senza vederli.

**Alex:** "Ce l'avete fatta. Avete girato l'Africa!"

**Bartolomeu Dias:** "Abbiamo trovato una costa. Adesso servono acqua e cibo."

**MEMO:** *"Approdo in una baia della costa meridionale: 3 febbraio 1488. Qualche settimana dopo Dias dovrà tornare indietro. L'equipaggio è sfinito, senza scorte fresche, vicino alla rivolta."*

Ecco la parte che nei film manca. Aprire una strada non vuol dire poterla usare subito. Gli uomini non hanno più forze. Il Portogallo è lontanissimo.

Guardo la linea scura sull'acqua. Per me è la prova che cercavo. Per loro è solo il prossimo problema: dove trovare acqua, quanto cibo resta, quanto è lunga la strada di casa.

La nave ha passato il capo. L'India è ancora lontana, oltre un mare che nessuno a bordo conosce.

---

## Il mare arriva sul fiume

![Il porto fluviale di Lubiana: il sale scende dalla chiatta (1489).](immagini/cap1_scena3.png)

<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Questo porto e i suoi lavori sono documentati. Il singolo scarico e le sue battute sono ricostruiti."*

Pece nera e segatura bagnata di abete. È l'odore delle chiatte, le grandi barche piatte del fiume. Sotto, le carrucole cigolano a ritmo. Sulla riva sbuffano i cavalli, infangati fino ai garretti.

Siamo al porto fluviale di Lubiana, nel 1489. Il fiume si chiama Ljubljanica. È stretto, verde, lento.

Lubiana non è la capitale di uno Stato sloveno. Quello Stato non esiste. È il centro più importante della Carniola, una terra degli Asburgo.

Una chiatta scende piano con la corrente. È carica di botti. Nelle botti c'è sale di mare.

**Alex:** "Sale? Ma qui il mare non c'è."

**Maja:** "Appunto. Per questo vale."

Il viaggio lo conosco. Da Trieste e dalla costa, i muli portano il sale su per il Carso fino a Vrhnika. Lì il carico passa dai muli alle chiatte. Poi scende il fiume fino a qui. Senza frigorifero, il sale serve a far durare carne e pesce per tutto l'inverno.

Nel 1463 Venezia ha fatto la guerra a Trieste proprio per questo sale. Non voleva che il sale triestino arrivasse fin qui: quel commercio lo voleva per sé.

La chiatta tocca il molo. Due uomini agganciano la prima botte alla carrucola. Su un fianco intravedo dei segni incisi. La botte gira, e non faccio in tempo a guardarli.

Prima delle botti, però, noto le voci. I barcaioli gridano in sloveno, la lingua della mia bisnonna. Al banco del dazio, invece, un uomo scrive su un registro. Le lettere sono strette e appuntite. È tedesco.

**Addetto al dazio:** "Sei botti di sale. Si paga per ogni botte."

Accanto a lui un ragazzo ripete tutto in sloveno, ad alta voce. Il barcaiolo più anziano scuote la testa.

**Barcaiolo:** "Quella là pesa meno. Dillo al signore, prima che scriva."

Il ragazzo traduce. L'uomo del registro alza appena gli occhi.

**Addetto al dazio:** "Allora si pesa."

Due uomini rotolano la botte fino alla bilancia. Il ragazzo legge il peso e lo ripete in sloveno. Il barcaiolo annuisce, ma non sorride. L'uomo intinge la penna e scrive.

**Maja:** "Perché scrivete in tedesco, se qui la gente parla sloveno?"

**Addetto al dazio:** "Le carte dell'ufficio si scrivono così. In tedesco. Quelle della Chiesa, in latino."

Lo sloveno lo parla la maggior parte della gente. Al mercato, sulle barche, nelle botteghe. Ma sul registro non c'è. Perché nessuno lo racconta mai? Il barcaiolo discute il prezzo del suo carico, e il suo carico finisce scritto in una lingua che non sa leggere.

**Alex:** "Però paga. Quindi il sistema funziona."

**Maja:** "Funziona per chi tiene la penna."

**Alex:** "Non solo. Lui ha protestato, e la botte l'hanno pesata. E c'è un ragazzo apposta per tradurre."

Ha ragione a metà, e mi secca ammetterlo. Il tedesco non è un dispetto ai barcaioli: è la lingua dell'ufficio.

Il barcaiolo si avvicina. Ha le mani nere di pece e una corda di canapa sulla spalla. Le chiatte grandi, mi dice MEMO, portano fino a sedici tonnellate: il peso di una dozzina di automobili.

**Barcaiolo:** "Quest'anno l'imperatore ci ha confermato i privilegi. Il trasporto grosso sul fiume tocca a noi."

**Alex:** "Cioè nessun altro può portare queste merci?"

**Barcaiolo:** "Le barche piccole sì. Sale, ferro, grano e legname, sulle chiatte grandi, li portiamo noi."

Adesso capisco perché questa città conta. Qui finisce la strada dei muli e comincia quella del fiume. Le merci arrivano, vengono pesate, scritte, tassate. Poi ripartono verso altre terre. Lubiana è uno snodo: un nodo che tiene insieme le strade.

L'anno scorso, lontanissimo, Dias ha passato la punta dell'Africa. Qui, forse, nessuno lo sa ancora. Il sale della costa continua a salire fino al fiume.

Più in là, una chiatta vuota riparte verso Vrhnika, contro corrente. Sulla riva due cavalli tirano lunghe corde legate alla barca. A bordo, un barcaiolo a prua e uno a poppa tengono in mano una pertica di frassino. La puntano sul fondo di ghiaia e spingono, per tenere la barca lontana dalle secche.

Una pertica affonda nella ghiaia. La barca risale il fiume, un passo alla volta.

---

::: reality-check
### COSA DEVI RICORDARE

1.  Nel 1453 Costantinopoli cadde sotto il dominio ottomano, ma i commerci tra Asia ed Europa non si fermarono: divennero più controllati, incerti e costosi.
2.  L'Umanesimo recuperò e studiò testi antichi; il Rinascimento fu l'epoca più ampia in cui studi, arti, tecniche e scoperte si intrecciarono. Le persone istruite sapevano già che la Terra era sferica.
3.  Le esplorazioni portoghesi iniziarono prima del 1453; Dias superò la punta dell'Africa nel 1488, Colombo arrivò in America nel 1492 e da Gama arrivò in India nel 1498.
4.  Le rotte oceaniche non fecero crollare subito il Mediterraneo: il sale della costa e il porto fluviale di Lubiana mostrano che le reti locali restavano attive.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Umanesimo:** il movimento di studiosi che recupera e studia i testi antichi.
*   **Rinascimento:** l'epoca, tra Quattrocento e Cinquecento, in cui quel nuovo modo di studiare si unisce all'arte, alla tecnica e alle scoperte.
*   **Portolano:** carta nautica fatta a mano, usata dai marinai per seguire coste, porti e direzioni dei venti.
*   **Dazio:** tassa pagata quando una merce entra, esce o attraversa un luogo controllato.
*   **Snodo commerciale:** luogo in cui merci e vie di trasporto si incontrano e cambiano direzione.
:::

Fra Mauro disegnò l'Africa prima che una nave la girasse. La carta qui sotto è nata dopo: dopo Dias, dopo Colombo, dopo da Gama.

::: documento
### DOCUMENTO: Il mondo dopo i viaggi

![Planisfero di Cantino, 1502: una carta del mondo aggiornata dopo i viaggi atlantici. L'ha disegnata a mano, su pergamena, un cartografo portoghese di cui non conosciamo il nome.](immagini/cap1_documento.jpg)

**Guarda bene:** trova la punta dell'Africa e la costa che risale verso l'India. Chi ha portato al cartografo le notizie per disegnarle?
:::

::: checkpoint
### CHECKPOINT: Le rotte oceaniche cambiarono subito il valore di Trieste e Lubiana?

Finora hai visto: nel 1488 Dias passa la punta dell'Africa e apre una strada per mare verso l'Asia; nel 1489 il sale della costa arriva ancora fino a Lubiana, e l'imperatore conferma i privilegi dei barcaioli.

*   **A.** Sì, lo ridussero: le navi oceaniche potevano aggirare i vecchi nodi del Mediterraneo.
*   **B.** Sì, lo aumentarono: più rotte e più merci resero più utili i collegamenti tra costa ed entroterra.

Scegli A o B e scrivi una prova che sostiene la tua scelta. Fallo prima di leggere il verdetto.
:::

---

## Debriefing

Nessuna delle due risposte è provata. La catena del 1453 non regge: i viaggi portoghesi erano cominciati prima, e il commercio con l'Asia non si fermò, divenne solo più controllato e costoso. Le rotte oceaniche aprirono strade nuove, ma il cambiamento fu lento. Trieste e Lubiana restarono utili come nodi della loro regione: il sale continuava ad arrivare dal mare al fiume.

Una cosa non la sappiamo ancora: se, alla fine del Quattrocento, l'Atlantico abbia fatto crescere o calare il valore delle due città. Per dirlo servirebbero numeri che le nostre fonti non danno.

### Il segno sulla botte

Tornati alla base, Maja riguarda il filmato del porto sul fiume. A un tratto lo ferma.

**Maja:** "Guarda la botte vicino al banco."

Sul legno c'è un segno inciso: tre tacche e una croce. È lo stesso del campanello della bisnonna. Dietro, nel fotogramma, i cavalli infangati tirano la chiatta. Maja posa il campanello sul banco. Nel gancio c'è ancora il ciuffo di crine.

Alex apre la registrazione di un salto lampo, fatto da solo. Sono le saline di Zaule, vicino a Trieste, nel 1463: l'anno della guerra del sale. Ci sono i salinai, i muli, i mucchi di sale bianco. Il segno no. Lo dice lui per primo, senza inventare niente.

**Alex:** "Qui non c'è. Però il sale veniva dalla costa. Il segno deve venire da Trieste."

**Maja:** "Può darsi. Non è provato. E tra i due filmati passano ventisei anni: non è la stessa botte."

**MEMO:** *"Affermazione di Alex registrata come ipotesi. Primo punto della scommessa: Maja."*

**Alex:** "Un punto per una botte?"

**MEMO:** *"Conseguenza: la prossima pista non la scegli da solo."*

Alex sbuffa e incrocia le braccia. Maja rimette il campanello in tasca. Il segno è lì, fermo sul legno. Che cosa voglia dire, nessuno lo sa ancora.

Se merci e mappe possono viaggiare, che cosa accade quando a viaggiare è un libro scritto in una lingua mai stampata prima?

<!-- WORD COUNT: ~3012 -->
<!-- CHECKPOINT OUTCOME: neither -->


<div style="page-break-after: always;"></div>

# Capitolo 2 — La frattura religiosa

## Briefing

![La strada dei libri: da Wittenberg e Schwäbisch Hall all'Alto Adriatico e alla Carniola.](immagini/cap2_mappa.png)

*Dalla Sassonia all'Alto Adriatico: la diffusione della Riforma e la stampa dei primi libri sloveni. Tubinga è segnata solo per le ristampe del 1555.*

![Dal 1517 al 1564.](immagini/cap2_linea.png)

*Dal 1517 al 1564: le tesi di Lutero, Trubar a Trieste, il Concilio di Trento, i primi libri sloveni, gli Indici dei libri proibiti.*

Mission Control ad Alex e Maja. Questa volta si va nel Cinquecento.

L'ultima missione si è fermata alla fine del Quattrocento. Ora saltiamo avanti di qualche decennio, al 1517. Mentre le navi aprono gli oceani, in Europa si apre una crepa. Passa dentro le chiese, le città, le case.

**Domanda guida:** come può una protesta nata a Wittenberg far nascere, quasi per caso, il primo libro stampato in sloveno?

Sul tuo libro di storia è il capitolo su Riforma protestante e Controriforma. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Nel 1517 un monaco critica le indulgenze. I torchi moltiplicano le sue tesi. La frattura religiosa passa i confini. Un prete delle terre slovene fugge nelle terre tedesche, dove si stampano libri. Nel 1550 esce il primo libro stampato in sloveno. Intanto la Chiesa di Roma risponde con riforme, scuole e controlli.

Fila liscio. Eppure qualcosa non torna. Un torchio può copiare qualunque lingua.

Tre salti, in quest'ordine:

*   **Il foglio che scappa di mano.** Lipsia, fine 1517. Racconta Maja.
*   **Il libro senza città.** Schwäbisch Hall, 1550. Racconta Maja.
*   **La rete e il filtro.** Roma, 1564. Racconta Alex.

---

## Il foglio che scappa di mano

![La tipografia di Lipsia, a fine 1517: i fogli stampati appesi ad asciugare.](immagini/cap2_scena1.png)

<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Questa specifica giornata in tipografia non è documentata: ricostruiamo il lavoro dalle copie e dalle pratiche del tempo."*

L'inchiostro brucia nel naso. È olio di lino bollito con resina e fuliggine. Nero, denso, appiccicoso come il catrame.

Poi arriva il colpo. Un uomo tira la barra del torchio con tutto il corpo. La vite di legno cigola, il piano scende: tump. Risale. Tump. Ha il ritmo di un cuore lento.

Siamo a Lipsia, alla fine del 1517. Fuori fa freddo, e dalle finestre entra una luce grigia. Sotto il soffitto corrono corde di crine di cavallo. Ci pendono fogli ancora umidi, gialli e ruvidi, perché la carta è fatta di stracci.

Mi avvicino a uno. Le righe sono fitte. E sono in latino.

**Maja:** "Alex, è latino. Non è scritto per la gente in piazza."

**Alex:** "Aspetta. Dov'è il martello? Lutero non le aveva inchiodate sulla porta di una chiesa?"

Alex si guarda intorno. Sembra che aspetti il monaco con i chiodi in mano. Ha in testa il quadro dei libri di scuola: un uomo solo, una porta, un colpo forte.

**MEMO:** *"Affissione alla porta: tradizione discussa, nessun testimone del 1517. Documentata: una lettera del 31 ottobre a un arcivescovo, con 95 tesi allegate."*

**Alex:** "Discussa non vuol dire falsa."

**Maja:** "E famosa non vuol dire provata."

Lui fa una smorfia. Io torno al foglio.

Martin Lutero è un monaco. Insegna all'università di Wittenberg. Le sue tesi sono frasi da discutere in una disputa, una gara di argomenti tra studiosi. Il bersaglio sono le indulgenze. Certi predicatori le vendono come un biglietto: paghi, e la pena dopo la morte si accorcia.

**MEMO:** *"Per Lutero il denaro non cancella le pene. Serve un pentimento sincero. La salvezza è un dono di Dio, ricevuto con la fede."*

Io guardo sempre a chi è indirizzata una lettera. Lutero non scrive a un re e nemmeno alla folla. Scrive a un arcivescovo, cioè a un suo superiore, e usa la lingua dei dotti. Resta dentro le regole della Chiesa.

**Maja:** "Non vuole fondare un'altra Chiesa. Chiede una discussione."

**Alex:** "Però sfida un arcivescovo. Da solo. Questo è coraggio, non una lettera qualsiasi."

Su questo ha ragione. Ma anche la mia idea ha un buco. Una lettera resta chiusa in un palazzo. Questo foglio, invece, sta per uscire in strada.

Un lavorante con il grembiule nero solleva una pila di carta. I fogli sono pesanti e bagnati.

**Maja:** "Perché la bagnate? Non si rovina?"

**Lavorante:** "Ieri sera l'abbiamo spruzzata d'acqua. Poi tutta la notte sotto le tavole, con le pietre sopra."

**Alex:** "E se resta secca?"

**Lavorante:** "Secca è dura come cuoio. L'inchiostro non entra, oppure la carta si strappa."

Prende due mazzette di cuoio imbottite. Le batte sull'inchiostro, poi sui caratteri di piombo. Il gesto è veloce, preciso, ripetuto mille volte.

Indico il foglio appeso.

**Maja:** "L'autore vi ha dato il permesso di stamparlo?"

**Lavorante:** "Il testo gira. Ce l'ha portato chi l'ha avuto da Wittenberg. Se la gente lo vuole, lo stampiamo. E se lo stampiamo noi, domani lo ristampa un'altra città."

Alex mi guarda. Per una volta non ha la battuta pronta.

**MEMO:** *"Copie superstiti: fine 1517 e inizio 1518, a Lipsia, Norimberga e Basilea. Si stimano centinaia di copie per ogni edizione."*

**Alex:** "Andiamo a Wittenberg. Voglio vedere quella porta."

**Maja:** "E che cosa ti dice una porta? Il foglio è qui. Seguiamo lui."

Brontola, ma resta. Ha capito che la porta non può rispondere, anche se gli costa ammetterlo. Il foglio invece sì: basta vedere dove va, e chi lo compra.

**MEMO:** *"Nota: negli anni seguenti, oltre ai torchi, Lutero avrà bisogno della protezione di principi e città."*

Il lavorante stacca dalla corda un foglio asciutto. Lo piega in due e lo passa a un ragazzo, che esce di corsa nel freddo.

Sopra le nostre teste, gli altri fogli oscillano piano. Chi li ha scritti è lontano, e non può più riprenderli.

---

## Il libro senza città

![La notte di Schwäbisch Hall, 1550: si corregge un libro senza capirlo.](immagini/cap2_scena2.png)

<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Conosciamo l'officina, i caratteri e i libri; gesti e dialoghi di questa notte sono ricostruiti."*

Le dita del compositore sono nere fino alle nocche. Non scrive musica: compone le righe, lettera per lettera. I polpastrelli sono ruvidi, segnati dal metallo. Pesca le lettere dai cassettini inclinati senza guardare. Una, poi un'altra, poi un'altra ancora.

Schwäbisch Hall, 1550. È notte. Le lucerne a sego fanno più fumo che luce. La porta è sbarrata.

Al tavolo c'è un uomo magro, un predicatore che fa da correttore. Ha davanti due fogli: uno scritto a mano e uno appena stampato. Muove il dito sul primo, poi sul secondo. Lettera per lettera.

Mi chino sulla carta. E sento un tuffo allo stomaco. Quelle parole le conosco. È sloveno.

**Maja:** "Lei capisce che cosa c'è scritto?"

**Correttore:** "Nemmeno una parola. Né io né lo stampatore."

**Maja:** "E allora come fa a correggere?"

**Correttore:** "Guardo le forme. L'autore scrive chiarissimo, ogni segno staccato. Se la lettera stampata è diversa da quella scritta, la cambio."

Corregge un libro come si ricopia un disegno. Senza capirlo.

L'autore non c'è. Si chiama Primož Trubar, ed è più prudente che non si faccia vedere.

**MEMO:** *"Trubar è figlio di un mugnaio. Nel 1524, ancora ragazzo, entra a Trieste al servizio del vescovo Pietro Bonomo, come cantore e servitore. In quella casa si parlano latino, italiano, tedesco e sloveno."*

Quattro lingue sotto lo stesso tetto. In cambio del suo lavoro, il ragazzo aveva un letto, un posto a tavola e i libri del vescovo. Bonomo leggeva con i suoi giovani i testi degli umanisti. Lì un figlio di mugnaio ha imparato a passare da una lingua all'altra. Anche sulla carta.

**MEMO:** *"Nel 1547 il nuovo vescovo di Lubiana perseguita chi segue le idee di Lutero, e Trubar è tra loro. Nel 1548 fugge nelle terre tedesche. Lo condannano in sua assenza e gli tolgono la casa di Lubiana."*

Il correttore mi passa il frontespizio del catechismo, la prima pagina con il titolo. Cerco il nome dell'autore. Non c'è. Al suo posto c'è un nome latino inventato, che vuol dire più o meno "un patriota illirico". Anche lo stampatore ha un nome finto. Città e data vere non ci sono.

**Maja:** "Perché tutti questi nomi falsi?"

**Correttore:** "Due anni fa l'imperatore ha vietato di stampare libri come questo. Se ci scoprono, chiudono l'officina."

Un libro senza città. Per proteggere chi lo fa.

Alex sbuca dalla penombra, con gli occhi rossi di sonno.

**Alex:** "Quindi è qui che nasce lo sloveno?"

**Maja:** "No. Lo sloveno si parla da secoli. Ci sono testi scritti a mano molto più vecchi. Questo è il primo libro stampato."

Sulla bozza leggo una parola: *Slovenci*. Gli sloveni. È la prima volta che finisce su una pagina stampata. A casa mia questa riga la conoscono tutti. Fuori, quasi nessuno. Eppure è qui che un popolo viene chiamato per nome davanti a tutti.

**Maja:** "Allora è un libro politico. Una bandiera per gli sloveni."

**Correttore:** "È un libro di un prete. Vuole che la sua gente capisca la fede nella propria lingua. Pensa alle anime, non ai re."

Forse ho visto una bandiera dove c'era solo un bisogno. Mi brucia un po'.

Sul tavolo c'è un fascicolo sottile. È l'abbecedario: otto fogli, cioè sedici pagine. Sta in una mano.

**Maja:** "Chi lo leggerà? Nelle terre slovene quasi nessuno sa leggere."

**Correttore:** "Uno legge ad alta voce. Gli altri ascoltano e ripetono. Le lettere si imparano così, cantando."

Ha ragione. Pochissimi sanno leggere, qualcuno in più in città, quasi nessuno in campagna. Per loro leggere vuol dire ascoltare.

Verso l'alba, i fogli stampati non vengono cuciti. Restano sciolti e piegati, così occupano poco. Il compositore li avvolge in teli cerati, contro l'acqua. Poi li porta fuori, nel cortile della locanda accanto.

Lì aspetta un carro. Ci sono botti asciutte e balle di lana. Un pacco sparisce dentro una botte. Il coperchio torna al suo posto.

Alex si blocca. Fissa il fianco del carro.

**Alex:** "Maja! Tre tacche e una croce!"

Lo dice forte. Troppo forte. Il carrettiere alza la testa e ci guarda.

---

## La rete e il filtro

![La bottega del libraio a Roma, nel 1564: l'ispezione dell'Indice.](immagini/cap2_scena3.png)

<span class="byline">Cronaca di Alex</span>

**MEMO:** *"La procedura è documentata; questa bottega e i suoi dialoghi sono una ricostruzione."*

Sento la ceralacca prima di vederla. Odore dolce e bruciato, come una candela spenta male. Poi arriva il graffio delle penne d'oca. Fitto, continuo, come un topo dentro un muro.

Roma, primavera 1564. La bottega del libraio è stretta e lunga. Gli scaffali arrivano al soffitto. I volumi hanno fermagli di metallo che luccicano.

Due uomini in nero siedono al banco. Sono commissari. Uno tiene aperto un registro rilegato. L'altro ha un libro sottile, fresco di stampa: l'Indice dei libri proibiti.

Mi aspettavo un falò, e guardie che sfondano la porta. Invece ci sono due signori che leggono in silenzio. Il fuoco esiste: in alcune piazze si bruciano libri. Ma qui, oggi, si lavora con la penna.

La prima cosa che vedo è il libraio. Sta in piedi, le mani strette una nell'altra. Gira e rigira un anello. Ha paura, e non lo nasconde bene.

**Commissario:** "L'inventario."

Il libraio porta un registro. Dentro ci sono tutti i suoi libri, in ordine alfabetico. Deve tenerlo per legge, e aggiornarlo.

Non possono controllare ogni libro, sono troppi. Allora il commissario scorre i titoli con il dito e ne sceglie uno a caso. Il libraio apre una cassa, solleva un telo e porta il volume. Il commissario guarda il frontespizio. Poi gira la pagina e cerca, sul retro, il permesso di stampa.

**Commissario:** "C'è l'autorizzazione. Questo può restare."

Ne prende un altro. Lo confronta con l'Indice.

**Commissario:** "Questo autore è nell'elenco. Non si vende."

**Alex:** "E lo bruciate?"

**Commissario:** "Lo togliamo dalla bottega. Altri invece si possono salvare."

**Libraio:** "Questo, per esempio? È un buon libro. Ha solo qualche frase sbagliata."

**Commissario:** "Le nuove regole permettono di correggerlo. Si cancellano le righe, poi si può vendere."

**Alex:** "Cioè lo tagliate a pezzi."

**Commissario:** "Lo correggiamo. Non è la stessa cosa."

Per lui no. Per chi l'ha scritto, forse sì.

Nella mia testa le date si mescolano. Concilio, Inquisizione, Gesuiti: mi sembrano un blocco solo.

**MEMO:** *"Separa le date. Nel 1540 il papa approva i Gesuiti, un nuovo ordine di religiosi. Nel 1542 nasce l'Inquisizione romana, un tribunale contro l'eresia, cioè le idee che la Chiesa condanna."*

**MEMO:** *"Il Concilio di Trento si apre nel 1545 e chiude nel 1563. Primo Indice romano: 1559. Indice nuovo, con regole per correggere: 1564."*

Quindi il Concilio non ha creato tutto. Sono pezzi arrivati in anni diversi.

Sul banco c'è anche un foglio stampato. Sono decreti del Concilio, confermati dal papa a gennaio. Il commissario lo tiene sotto una mano, come un fermacarte.

**Alex:** "Anche quelli sono divieti?"

**Commissario:** "Questi riguardano i preti. Ogni vescovo deve vivere nella sua diocesi, in mezzo alla sua gente. E ogni diocesi deve aprire un seminario, una scuola per i futuri preti."

**Libraio:** "E i Gesuiti aprono collegi gratuiti. Anche per i ragazzi che non diventeranno preti."

Scuole. Questo proprio non me l'aspettavo. Pensavo che la risposta di Roma fosse solo fuoco e divieti, e invece è fatta di due cose insieme. Da una parte i tribunali e gli elenchi. Dall'altra i banchi di scuola. Nessuna delle due cancella l'altra.

Il libraio indica uno scaffale in alto.

**Libraio:** "E le Bibbie in italiano? La gente me le chiede."

**Commissario:** "Solo a chi ha una licenza scritta del vescovo o dell'inquisitore."

Mi torna in mente Maja, a Schwäbisch Hall. Lì un libretto insegnava a leggere in sloveno. Qui si decide chi può leggere la Bibbia nella propria lingua. Lei me lo direbbe subito: guarda chi tiene la chiave della lingua.

I commissari si alzano. Uno preme l'anello sulla ceralacca calda, sul verbale della visita. Escono senza salutare.

Il libraio resta solo con il registro. Prende la penna. Accanto a un titolo traccia una riga. Accanto a un altro scrive: *da correggere*.

Quel registro serve a trovare un libro in un attimo. E a sapere subito quale non si deve più leggere.

---

::: memo-box
### MEMO GLOSSARIO

*   **Indulgenza:** riduzione della pena per i peccati, concessa dalla Chiesa. Lutero critica i predicatori che la presentano come una cosa da comprare.
*   **Giustificazione per sola fede:** idea di Lutero. La salvezza è un dono di Dio ricevuto con la fede, non si compra e non si merita.
*   **Riforma:** frattura religiosa nata dalle critiche alla Chiesa di Roma. Da lì nascono nuove Chiese cristiane.
*   **Catechismo:** breve libro di domande, risposte e preghiere per insegnare la fede.
*   **Controriforma:** azione della Chiesa cattolica per difendersi, controllare e riconquistare le terre passate alla Riforma. Va insieme alla riforma interna della Chiesa.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  Nel 1517 Lutero critica l'abuso delle indulgenze. Vuole aprire una disputa, non fondare subito una nuova Chiesa.
2.  La stampa diffonde la Riforma. Ma servono anche la protezione di principi e città, e persone disposte a far viaggiare i testi.
3.  Nel 1550 Trubar fa stampare a Schwäbisch Hall i primi libri stampati in sloveno. Esistevano già testi sloveni scritti a mano.
4.  La risposta cattolica unisce riforma e scuole a Inquisizione e censura. Le sue istituzioni nascono in anni diversi.
:::

::: documento
### DOCUMENTO: Il primo abbecedario sloveno

![Frontespizio dell'Abecedarium vnd der klein Catechismus in der Windischen Sprach. Lo prepara Primož Trubar, senza firmarlo. Lo stampa un'officina di Schwäbisch Hall nel 1550. Ne resta un solo esemplare originale, a Vienna.](immagini/cap2_documento.jpg)

Il titolo è in tedesco. Vuol dire: "Abbecedario e piccolo catechismo in lingua slovena". Sotto il titolo, nelle prime righe della pagina, Trubar spiega a chi serve:

> "Un libretto dal quale i giovani e semplici sloveni possono facilmente imparare a leggere in breve tempo."

Sono otto fogli, cioè sedici pagine. Dentro ci sono l'alfabeto e un piccolo catechismo.

**Guarda bene:** perché un libro nato per insegnare la fede comincia insegnando le lettere? Indica un dettaglio del frontespizio che sostiene la tua risposta. Un indizio: cerca la parola "Slouenci" nella riga slovena.
:::

::: checkpoint
### CHECKPOINT: Che cosa ha fatto nascere il primo libro stampato in sloveno?

Finora hai visto: un torchio che moltiplica le tesi di Lutero senza chiedergli il permesso; un prete in esilio che prepara libri per chi parla sloveno.

*   **A.** Soprattutto la stampa. Senza copie numerose e facili da trasportare, una disputa locale non avrebbe attraversato l'Europa. E una lingua parlata non sarebbe mai entrata in tipografia.
*   **B.** Soprattutto la frattura religiosa. Senza il bisogno di insegnare la fede e senza l'esilio di Trubar, nessuno avrebbe corso quel rischio per stampare in sloveno.

Scegli A o B e scrivi perché, in una frase, prima di andare avanti.
:::

---

### Il segno sul carro

Alla base, Maja mette in pausa la sua playlist k-pop. Sullo schermo grande parte il filmato di Schwäbisch Hall. Sono pochi secondi. Lei li manda avanti un fotogramma alla volta.

Il cortile della locanda, all'alba. Un carro pronto a partire verso la Carniola. Sul fianco del carro, tre tacche e una croce. Sopra, in una botte asciutta, avvolti nei teli cerati, ci sono i fogli piegati dei libri di Trubar.

Poi la voce di Alex, fortissima: "Tre tacche e una croce!"

Il carrettiere si gira. Guarda Alex, poi il segno. Sale sul carro e fa schioccare la frusta. Nel fotogramma dopo, il cortile è vuoto.

**Maja:** "È scappato. Quindi sapeva dei libri nascosti."

**Alex:** "Forse. Oppure un ragazzo strano gli ha urlato contro all'alba."

Maja apre la bocca, poi la richiude. Rimanda indietro il filmato e lo guarda ancora.

**Alex:** "Comunque è colpa mia. Potevamo chiedergli la strada. E chiedere dove andava il carico."

**Maja:** "Potevamo."

Non aggiunge altro. Nemmeno lui.

Sullo schermo il carro è fermo, a metà di un fotogramma. Hanno un segno su un carro. Non hanno più nessuno a cui chiedere che cosa vuol dire.

---

## Debriefing

Il verdetto: non vince né A né B. Servono tutte e due, e da sole non bastano. La stampa ha reso possibili molte copie, leggere e facili da trasportare. La frattura religiosa e l'esilio hanno dato a Trubar un motivo per scrivere nella lingua della sua gente. Poi ci sono le persone: il ragazzo cresciuto a Trieste tra quattro lingue, lo stampatore che rischia l'officina, i carrettieri che portano i fogli lontano. Senza di loro, quei libretti non sarebbero nati e non avrebbero viaggiato.

Anche la risposta cattolica usa testi, scuole e regole. Ma usa anche tribunali e divieti.

Una cosa non la sappiamo: il viaggio di ogni copia uscita nel 1550.

E adesso: nel Seicento, che cosa lega un re deciso a controllare tutto a un nobile carniolino che misura un lago che scompare?

<!-- WORD COUNT: ~3006 -->
<!-- CHECKPOINT OUTCOME: neither -->


<div style="page-break-after: always;"></div>

# Capitolo 3 — Assolutismo e rivoluzione scientifica

## Briefing

![L'Europa del Seicento: le corti, le frontiere contese e il lago di Cerknica.](immagini/cap3_mappa.png)

*Potere accentrato, frontiere contese e nuove rotte della prova scientifica nell'Europa del XVII secolo. Una freccia porta dalla Carniola a Londra.*

![Dal 1609 al 1687.](immagini/cap3_linea.png)

*Dal 1609 al 1687: Galileo e il cannocchiale, la guerra di Gradisca, la Guerra dei Trent'anni, il processo a Galileo, la Pace di Vestfalia, Versailles, il lago di Cerknica, la lettera a Londra.*

Mission Control ad Alex e Maja. Si va nel Seicento.

L'ultima missione si è chiusa a Roma, nel 1564. Ora saltiamo avanti di circa quarantacinque anni. È un secolo di guerre. Sull'Isonzo, Venezia e gli Asburgo si combattono intorno alla fortezza di Gradisca. Poi, dal 1618, una guerra lunga trent'anni attraversa l'Europa. Si stima che uccida milioni di persone.

**Domanda guida:** che cosa lega il potere di Luigi XIV al metodo di un nobile carniolino che misura un lago che scompare?

Sul tuo libro di storia è il capitolo sulla Guerra dei Trent'anni, sull'assolutismo e sulla rivoluzione scientifica. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Una guerra religiosa e politica devasta l'Europa. Nel 1648 la Pace di Vestfalia ridistribuisce poteri e territori. Alcuni re raccolgono nelle loro mani uomini, denaro e decisioni. Luigi XIV fa della sua corte uno strumento di governo.

Nello stesso secolo, le vecchie spiegazioni del mondo vengono messe alla prova. Si osserva, si misura, si fanno calcoli. Così un nobile della Carniola studia un lago che va e viene.

Due storie diverse, una accanto all'altra. Fila liscio. Eppure qualcosa non torna. L'uomo che mette in dubbio i vecchi libri sul cielo dà alle sue scoperte il nome di una famiglia potente.

Tre salti, in quest'ordine:

*   **Le ombre sulla Luna.** Padova, inverno 1609-1610. Racconta Alex.
*   **Il re passa nel corridoio.** Versailles, 6 maggio 1682. Racconta Alex.
*   **Il lago non obbedisce.** Lago di Cerknica, 1684-1685. Racconta Maja.

---

## Le ombre sulla Luna

![Padova, gennaio 1610: Galileo e il cannocchiale puntato su Giove.](immagini/cap3_scena1.png)

<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Conosciamo strumenti, disegni e osservazioni; questa notte e i dialoghi sono ricostruiti."*

L'odore mi prende alla gola. È pece calda, la stessa delle navi. Qui serve a incollare dischetti di vetro su pezzi di legno.

Poi sento il rumore. Uno stridore lento, di sabbia bagnata. Un ragazzo sfrega un vetro dentro una ciotola di ferro. Avanti e indietro. Avanti e indietro. Sul tavolo c'è una polvere bianca, e pezze di pelle morbida per l'ultima lucidatura.

Siamo a Padova, a metà gennaio del 1610. Questo non è un laboratorio. È una bottega, con lime, torni di legno e trucioli per terra.

Galileo Galilei insegna matematica all'università. Ha le dita nere di pece e un mantello pesante sulle spalle. Non si chiamerebbe mai scienziato: la parola non esiste ancora. Lui è un matematico, un filosofo naturale.

Mi aspettavo un telescopio da osservatorio, lucido ed enorme. Invece è un tubo di cartone, rivestito di cuoio rosso. Poggia su un sostegno di legno, appesantito perché non tremi.

Usciamo nel freddo. Galileo accende una sola candela di sego. La mette dietro un cartone spesso, con un foro.

**Alex:** "Così ci vediamo poco."

**Galileo:** "Appunto. L'occhio deve restare abituato al buio. Copri l'altro con questa."

Mi passa una benda di tela scura. Un occhio va nel tubo. L'altro resta coperto: servirà dopo, per la penna e il foglio, alla luce della candela.

Guardo. Vedo un pezzetto di cielo piccolissimo, meno di metà Luna. Intorno alle stelle tremano aloni colorati. Se sfioro il tubo, tutto scappa. Galileo lo sposta di un niente alla volta, con due dita.

Su un tavolino, accanto al sostegno, ci sono i suoi disegni della Luna, fatti in autunno. Inchiostro bruno, macchie, ombre. Li ha tracciati in fretta, una notte dopo l'altra. Ogni volta ha confrontato le ombre con quelle della notte prima.

I libri dei suoi colleghi dicono che la Luna è liscia. Una sfera perfetta, come uno specchio. Nei disegni non c'è niente di liscio.

**Galileo:** "Guarda il confine tra luce e buio. Vedi quei punti chiari, staccati dal resto?"

**Alex:** "Sembrano isole."

**Galileo:** "Sono cime di monti. Il sole le tocca prima delle valli. Come da noi, all'alba."

Ma stanotte il tubo punta su Giove. Accanto al pianeta brillano quattro puntini, in fila.

**Galileo:** "La prima sera erano tre. Ogni notte cambiano posto. Stanotte sono quattro."

**Alex:** "Allora girano intorno a Giove! Quindi la Terra gira intorno al Sole. Il vecchio cielo è finito!"

**MEMO:** *"Osservato: quattro corpi che cambiano posizione vicino a Giove. Lettura possibile: gli girano intorno. Non dimostrato da questo: che la Terra giri intorno al Sole."*

Grazie, MEMO. Sempre un piacere.

Però ha ragione. Nel mio quaderno ho due colonne: "prova" e "domanda". Cancello la riga dalla prima. La riscrivo nella seconda.

**Alex:** "Comunque è incredibile. L'ha inventato lei, questo strumento."

Galileo ride, senza staccare l'occhio.

**Galileo:** "Io? No. Più di un anno fa un occhialaio olandese ha chiesto di essere l'unico a costruire un tubo così. Ingrandiva tre volte. Io ne ho avuto notizia in primavera. Il mio ingrandisce venti volte."

**Alex:** "E a che cosa serve, oltre alle stelle?"

**Galileo:** "L'estate scorsa l'ho mostrato ai senatori di Venezia, in cima al campanile di San Marco. Vedevano arrivare le vele due ore prima che si vedessero a occhio nudo. Mi hanno dato la cattedra a vita, con uno stipendio più alto."

**Alex:** "E i puntini? Li chiamerà col suo nome?"

**Galileo:** "Col nome di una famiglia potente di Firenze. Un'idea nuova ha bisogno di un protettore. Chi la attacca, deve attaccare anche lui."

Rimango zitto. Pensavo che una scoperta bastasse a se stessa. Invece servono l'artigiano che leviga, lo stampatore, il principe. Fra poche settimane, a Venezia, uscirà un libretto con queste notti.

Galileo intinge la penna. Accanto al disegno di Giove aggiunge un puntino.

Il quarto.

---

## Il re passa nel corridoio

![Versailles, 6 maggio 1682: il vassoio del re attraversa il corridoio.](immagini/cap3_scena2.png)

<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il trasferimento e il cerimoniale sono documentati; questo percorso del vassoio e i dialoghi sono ricostruiti."*

Il profumo arriva come un'onda. Cipria, muschio, lavanda. Sotto, però, c'è un altro odore. Viene dai vasi da notte, dietro le tende.

Nelle sale bruciano candele di cera d'api. Nelle anticamere dei servitori, invece, si usa il sego, e puzza di grasso bruciato. Da un camino rientra un filo di fumo.

Siamo a Versailles, il 6 maggio 1682. A circa venti chilometri da Parigi. Oggi Luigi XIV porta qui la sua corte e il governo di Francia.

Ho già pronto il titolo del rapporto. Lo scrivo in grande: "LO STATO SONO IO".

**MEMO:** *"Frase non documentata. Non compare nei registri del tempo. Viene scritta per la prima volta in un libro del 1818."*

Più di un secolo dopo. Perfetto. Il mio titolo migliore è nato quando il re era morto da un pezzo.

**Alex:** "Ma la sanno tutti!"

**MEMO:** *"Famosa non vuol dire provata."*

Lo diceva anche Maja. Cancello la frase. Ora il rapporto ha un buco in cima, e devo riempirlo con prove vere.

Dal fondo del corridoio arriva un piccolo corteo. Due guardie, poi servitori con le braccia tese. Portano piatti chiusi sotto campane di metallo. Dietro, una cassa rivestita di feltro.

Succede una cosa strana. Chi incrocia il corteo si ferma. Si toglie il cappello. Fa la riverenza. A un vassoio.

Seguo il corteo. Accanto a me cammina un uomo con un registro sotto il braccio. È un funzionario della casa del re.

**Alex:** "Perché si inchinano a un piatto?"

**Funzionario:** "È la carne del re. Dove passa il suo cibo, si rispetta il re. E nessuno può toccarlo."

**Alex:** "Paura del veleno?"

**Funzionario:** "Prudenza. Per questo le guardie."

Le cucine sono in un edificio separato, lontano dalla tavola del re. Il cibo deve arrivare caldo. Le campane trattengono il calore. Nella cassa di feltro, un piccolo braciere tiene le braci accese. Come facevano senza termos? Così.

Il corridoio è lunghissimo. Le guardie non corrono. Il cibo, invece, sembra avere fretta.

Passiamo davanti a una fila di nobili. Hanno vestiti carissimi e facce stanche. Aspettano.

**Alex:** "Che cosa aspettano?"

**Funzionario:** "Una pensione. Un comando nell'esercito. Un favore. Tutto passa dal re, e il re vive qui. Quindi vivono qui anche loro."

**Alex:** "Comodo, per lui. Così li tiene d'occhio."

**Funzionario:** "E loro guardano lui. Lo guardano alzarsi al mattino, mangiare, andare a letto. Ogni giorno, con le stesse regole."

Non dice altro. Ma quando il re era bambino, mi spiega MEMO, i grandi nobili gli si sono ribellati. Lui non l'ha dimenticato.

**Funzionario:** "Il re decide con tre o quattro ministri. Nelle province manda gli intendenti. Giudicano, controllano le tasse, tengono l'ordine. Se sbagliano, li richiama."

**Alex:** "E se qualcuno si ribella?"

**Funzionario:** "Il re ha un esercito che resta in armi sempre, anche in tempo di pace."

Ecco la mia prova, penso. Decisioni raccolte in poche mani. Funzionari che il re può togliere quando vuole. Soldati sempre pronti.

Il funzionario apre il registro e mi mostra una lettera sigillata.

**Funzionario:** "Questa va nel sud del regno. A cavallo, servono da cinque a dodici giorni."

**Alex:** "E intanto, laggiù?"

**Funzionario:** "Laggiù ci sono giudici che hanno comprato la loro carica. Non si possono mandare via. Ci sono province che discutono le tasse con il re, prima di pagarle. E città con antichi privilegi."

Scrivo nel rapporto, sotto il buco: "Accentrato, sì. Senza limiti, no."

Il re non l'ho visto. Ho visto la strada che fanno le cose per arrivare a lui.

Il vassoio gira l'angolo. Un'ultima fila di cappelli si abbassa.

---

## Il lago non obbedisce

![Il lago di Cerknica che si svuota, tra il 1684 e il 1685.](immagini/cap3_scena3.png)

<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Misure, visite e testimonianze sono documentate; questa uscita sul lago e i dialoghi sono ricostruiti."*

Un rombo sale da sotto i piedi. È lungo e sordo, come un tuono che non finisce. Dalle fessure della roccia esce un'aria fredda e umida. Sa di canne marce.

Siamo al lago di Cerknica, in Carniola, tra il 1684 e il 1685. È un lago che va e viene. Adesso se ne sta andando. Dove poco fa si andava in barca, c'è fango nero.

Nelle pozze si dibattono pesci rimasti in trappola: carpe, lucci, tinche. I contadini arrivano con ceste di vimini. Affondano fino al ginocchio e riempiono le ceste. Molti vanno a piedi nudi, con i pantaloni arrotolati.

Saliamo su un drevak, una barca scavata in un solo tronco. Ha il fondo piatto. Un barcaiolo la spinge con una lunga pertica a forcella, dal manico consumato. Sul fango la barca scivola quasi come una slitta. Il legno scricchiola.

A prua c'è un nobile con il mantello schizzato di fango. È Janez Vajkard Valvasor, un barone della Carniola. Per pagare questi viaggi si sta riempiendo di debiti. Cala in una pozza una fune con un peso. La tira su bagnata, conta i nodi. Poi scrive su una tavoletta coperta di pergamena cerata. L'acqua ci scivola sopra.

Mi sporgo. Scrive in tedesco. Qualche parola è in latino, la lingua degli studiosi di tutta Europa.

Intorno a noi, invece, tutti parlano sloveno. Il barcaiolo, i pescatori, le donne con le ceste.

**Maja:** "Alex, guarda. Le loro parole sulla tavoletta non ci sono. Il sapere del lago resterà fuori. Come sempre."

**Alex:** "Aspetta a dirlo. Guarda il barone: non toglie gli occhi dal barcaiolo."

Valvasor si gira verso il barcaiolo. Gli chiede quando torna l'acqua, e da dove esce. Il barcaiolo risponde in sloveno, indicando i buchi nel fondo. Poi dice una frase che fa ridere i pescatori.

**Barcaiolo:** "V enem letu in na enem kraju ribariš, loviš in žanješ."

Nello stesso luogo e nello stesso anno puoi pescare, cacciare e mietere. D'estate, a lago asciutto, sul fondo si semina e si falcia il fieno. D'inverno, se l'acqua torna e gela, ci si va con le slitte. Valvasor la scrive.

Poi mi porge la tavoletta. In alto ci sono tre nomi del lago. Uno in latino. Uno in tedesco. E uno come lo dicono qui: *Zjirknisko Jeſero*.

**Maja:** "Ha scritto il nome sloveno."

**Valvasor:** "È il nome che usa chi ci vive. Chi meglio di loro sa quando il lago se ne va?"

Mi brucia un po'. Alex l'aveva visto prima di me. Avevo già deciso che li lasciava fuori. Invece li sta ascoltando. La domanda giusta non è "chi resta fuori?". È "chi entra, e con quali parole?".

Valvasor prende un'altra tavoletta. Disegna una montagna, e dentro due grandi caverne piene d'acqua. Una più in alto, una più in basso. Le collega al lago con canali piegati ad arco.

**Valvasor:** "Sono sifoni. Come il tubo che si usa per travasare il vino. Quando piove, la caverna alta si riempie e l'acqua sale nel lago. Quando il livello scende, entra aria. E l'acqua scappa giù."

**Alex:** "È bellissimo. Ha risolto il mistero!"

**Maja:** "E se fosse sbagliato? Che cosa lo smentirebbe?"

Alex mette il broncio. Guarda il disegno, poi il fango. Non risponde subito.

Io ho sbagliato sulla lingua. Lui sta sbagliando sul disegno. Siamo pari.

**Maja:** "Fai tu la prossima domanda."

Alex mi guarda, sorpreso. Poi si schiarisce la voce.

**Alex:** "E se un giorno il lago non fa quello che dice il disegno? Lei che cosa fa?"

Valvasor ci pensa. Batte la penna sulla tavoletta.

**Valvasor:** "Misuro ancora. Per questo torno qui più volte, con il lago pieno e vuoto. Conto i giorni che ci mette a svuotarsi e a riempirsi. Se i numeri non tornano, cambio il disegno."

**MEMO:** *"Il modello dei sifoni oggi è considerato sbagliato. Nel 1687 la sua descrizione sarà stampata a Londra da una società scientifica, la Royal Society. Valvasor sarà eletto membro senza andarci mai."*

Il barcaiolo pianta la pertica nel fango e spinge. Una pozza, davanti a noi, si svuota con un gorgoglio.

---

::: memo-box
### MEMO GLOSSARIO

*   **Assolutismo:** forma di monarchia in cui il re prende, da solo o con pochi fedeli, le decisioni più importanti. Il suo potere è grande, ma ha dei limiti.
*   **Intendente:** funzionario mandato dal re nelle province per giustizia, ordine e tasse; il re può richiamarlo quando vuole.
*   **Rivoluzione scientifica:** il grande cambiamento, soprattutto nel Seicento, nel modo di studiare la natura. Si osserva, si misura, si calcola, e ogni spiegazione si può controllare.
*   **Filosofo naturale:** nome che nel Seicento si dava a chi studiava la natura. La parola "scienziato" nasce molto più tardi.
*   **Società scientifica:** gruppo organizzato di studiosi che legge, discute e controlla le osservazioni mandate da altri.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  La Guerra dei Trent'anni (1618-1648) comincia nel Sacro Romano Impero, tra l'imperatore cattolico e i principi protestanti. Poi diventa una guerra di tutta Europa.
2.  Nel 1648 la Pace di Vestfalia, fatta di due trattati, chiude la guerra. Ridistribuisce poteri e territori e fissa regole per far convivere fedi diverse. Non crea in un giorno gli Stati moderni.
3.  Con Luigi XIV le decisioni più importanti passano dal re, da pochi ministri e dagli intendenti. Restano però privilegi, distanze e trattative.
4.  La rivoluzione scientifica è un lavoro di molti: si osserva, si misura e si controllano le spiegazioni. Galileo e Valvasor ne sono due esempi. Nel 1633 Galileo è processato a Roma perché difende l'idea che la Terra giri intorno al Sole.
:::

::: documento
### DOCUMENTO: Il lago di Valvasor, stampato a Londra

![Tavola incisa e ripiegata con la pianta del lago di Cerknica e il disegno dei canali sotterranei immaginati. È di Janez Vajkard Valvasor. La Royal Society la pubblica a Londra, nel dicembre 1687, insieme alla sua lettera sul lago.](immagini/cap3_documento.jpg)

Valvasor manda a Londra appunti e disegni. Là la sua lettera viene riassunta in inglese e stampata nella rivista della Royal Society. Il titolo la presenta come una descrizione "completa e accurata" del "meraviglioso lago". Nella tavola c'è il lago visto dall'alto, con le sue rive. E c'è quello che, secondo Valvasor, succede sotto i monti.

**Guarda bene:** nella tavola, che cosa Valvasor ha potuto vedere con i suoi occhi, e che cosa ha solo immaginato? Da quale dettaglio lo capisci?
:::

::: checkpoint
### CHECKPOINT: Che cosa lega davvero il potere di Luigi XIV al lavoro di Valvasor?

Finora hai visto: a Versailles ci si inchina perfino al piatto del re, mentre Valvasor è pronto a cambiare il suo disegno se le misure non tornano. Però il re ha bisogno di ministri e di lettere a cavallo, e Valvasor si riempie di debiti per lavorare.

*   **A.** Sono soprattutto opposti. Il re chiede obbedienza. Chi studia la natura, invece, mette in dubbio anche i libri più autorevoli.
*   **B.** Si somigliano più di quanto sembri. Il re e chi studia la natura hanno bisogno delle stesse cose: denaro, molte persone che lavorano per loro, lettere che viaggiano lontano.

Scegli A o B e scrivi perché, in una frase, prima di andare avanti.
:::

---

### Il segno sulla pertica

Alla base, Maja è appena tornata dall'allenamento di pallavolo. Ha ancora le ginocchiere. Sullo schermo grande riparte il filmato del lago. Sono pochi secondi.

Lei lo ferma sulle pozze. I pesci guizzano nel fango, lucci e tinche tutti insieme. Poi lo ferma sul barcaiolo. L'uomo guarda l'acqua e il fango prima di spingere. Sa dove la barca passa e dove no.

Maja manda avanti di un fotogramma. Le mani del barcaiolo scivolano sulla pertica. Sul manico consumato ci sono tre tacche e una croce.

**Maja:** "Allora. Che cosa possiamo dire, di questo segno?"

Lo chiede ad Alex. Per primo.

Alex guarda il fotogramma a lungo. L'ultima volta ha gridato, e il carrettiere se n'è andato.

**Alex:** "Che il segno è sulla pertica di un barcaiolo. Uno che lavorava alle misure del lago. Basta."

**Maja:** "Non dici che è della mia famiglia?"

**Alex:** "Non lo so. Tu lo sai?"

**Maja:** "No."

**MEMO:** *"Affermazione registrata come osservazione. Identità del barcaiolo: non verificata. Scommessa invariata: Maja 1, Alex 0."*

Maja scrive la frase di Alex sul suo quaderno, parola per parola. Non aggiunge niente.

---

## Debriefing

Il verdetto: vince B. Il re e chi studia la natura hanno bisogno delle stesse cose. A Versailles servono ministri, intendenti, soldati e lettere a cavallo. Galileo ha bisogno dell'artigiano, dello stampatore e del principe. Valvasor si riempie di debiti, e alla fine dovrà vendere gran parte dei suoi castelli.

Chi ha scelto A, però, ha visto una cosa vera. Una differenza resta. Al re si obbedisce. Una misura si controlla, anche quando la fa un barone.

Le guerre del secolo, da Gradisca alle terre tedesche, spingono i sovrani a raccogliere soldati, tasse e decisioni. Intanto, un lago delle terre slovene finisce sulle pagine di una rivista di Londra.

E adesso, il Settecento. Arrivano sovrani che vogliono comandare da soli, ma usando la ragione. Come possono far nascere un porto pieno di popoli sul mare e un salotto di studiosi nell'entroterra?

<!-- WORD COUNT: ~3110 -->
<!-- CHECKPOINT OUTCOME: B -->


<div style="page-break-after: always;"></div>

# Capitolo 4 — Il secolo dei Lumi

## Briefing

![Merci, libri e decisioni tra Vienna, Trieste, Lubiana, Milano e Livorno nel Settecento.](immagini/cap4_mappa.png)

*Rotte delle merci, canali scavati e strade dei libri nel Settecento. Trieste, Lubiana, Vienna, Milano e Livorno, legate da frecce di navi, carri e corrieri.*

![Dal 1719 al 1788.](immagini/cap4_linea.png)

*Dal 1719 al 1788: il porto franco di Trieste, lo scavo del Canal Grande, il libro di Beccaria, il codice del 1768, la fine della tortura nel 1776, la casa di Zois a Lubiana, la Patente di tolleranza, la storia della Carniola di Linhart.*

Mission Control ad Alex e Maja. Si va nel Settecento.

L'ultima missione si è chiusa nel 1687, con la lettera di Valvasor stampata a Londra. Ora saltiamo avanti di circa trent'anni. È il secolo che si fa chiamare "dei Lumi". La luce, qui, è la ragione.

In Francia, nel 1748, Montesquieu propone di dividere il potere. Chi fa le leggi non deve essere chi governa. E nessuno dei due deve giudicare. In Italia, nel 1764, un libro anonimo attacca la tortura.

**Domanda guida:** come può un sovrano che comanda da solo far crescere un porto pieno di popoli e una rete di studiosi?

Sul tuo libro di storia è il capitolo su Illuminismo e dispotismo illuminato, con le riforme di Maria Teresa e Giuseppe II. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Le idee illuministe arrivano alla corte di Vienna. Il sovrano decide le riforme. Cadono dazi e divieti. Mercanti e studiosi si incontrano. Così Trieste cresce, e a Lubiana nasce un circolo di studiosi.

Fila liscio. Eppure qualcosa non torna. La mano che apre le porte tiene ancora la chiave.

Tre salti, in quest'ordine:

*   **La città non nasce da una firma.** Trieste, estate 1755. Racconta Alex.
*   **Il sigillo e la prova.** Vienna, 2 gennaio 1776. Racconta Maja.
*   **La biblioteca senza statuto.** Lubiana, 1788. Racconta Maja.

---

## La città non nasce da una firma
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il cantiere è documentato; questo turno di lavoro e i dialoghi sono ricostruiti."*

Atterro dove la mia mappa segna il porto finito. Errore. Il mio stivale destro affonda fino alla caviglia.

Fango grigio, salato. Puzza di alghe morte cotte dal sole. Tiro su il piede e fa un risucchio, come un lavandino.

**Alex:** "MEMO, avevi detto porto franco dal 1719. Merci senza dazi, navi dappertutto."

**MEMO:** *"Corretto. Il decreto è del 1719. Questo è il 1755. Qui c'erano le saline."*

Davanti a me non c'è un porto. C'è un fosso lungo e dritto. Decine di uomini scavano con pale e picconi. Altri spingono carriole di legno. L'acqua di mare entra piano dal fondo.

Più in là, sul colle, c'è la città vecchia. Mura, torri, una cattedrale, case strette una sull'altra. Tutto quello che c'era prima sta lassù. Qui sotto, fino a poco fa, c'erano solo vasche di sale.

Poi sento un tonfo. Poi un altro. Il terreno mi trema sotto i piedi.

Un gruppo di uomini tira una corda tutti insieme. In alto sale un blocco pesante. Lo lasciano cadere su un palo di legno. Tonf. Il palo scende di un dito.

Un operaio si asciuga la fronte con il dorso della mano. Ha le braccia bianche di polvere.

**Alex:** "Perché piantate pali nel fango?"

**Operaio:** "Perché il fango non regge niente. Il palo deve arrivare alla pietra dura, sotto. Rovere o larice, legno duro."

**Alex:** "E quanti ne servono?"

**Operaio:** "Per una casa? Centinaia. Sopra mettiamo travi, tavole, poi la pietra."

Dalla strada arrivano grida. Sono carrettieri. Portano blocchi di calcare bianco dalle cave del Carso. La polvere si alza a ogni sobbalzo.

Mi ero immaginato un imperatore che firma, e tac: ecco la città. Invece qui si costruisce un palo alla volta.

Sul mare, oltre la riva, aspettano due velieri. Hanno vele quadre e scafi panciuti. Quando il canale sarà finito, barche come quelle entreranno fin dentro il quartiere.

**MEMO:** *"Nel 1719 l'imperatore Carlo VI firma la patente del porto franco. Maria Teresa allora ha due anni. La griglia del nuovo quartiere parte solo verso il 1750, sotto di lei."*

Una patente è un decreto scritto del sovrano. Apre una possibilità. Non scava i canali.

Più avanti, una casa ha già il tetto. Davanti alla porta, un mercante controlla sacchi e barili. Ha una giacca lunga e un registro sotto il braccio. Parla italiano, ma con un accento che non riconosco.

**Alex:** "Non li tenete per terra?"

**Mercante:** "Mai. L'umido del mare rovina tutto. Il pavimento è rialzato. E i sacchi stanno sui graticci, travi di legno sollevate. Sotto passa l'aria."

**Alex:** "E il canale a che cosa vi serve?"

**Mercante:** "Le barche arriveranno fino a questa porta. Scarichi qui, e non paghi nessuno per trasportare."

Mi dice che la sua comunità è di rito ortodosso. Nel 1751 l'imperatrice ha dato ai mercanti come lui una patente. Possono pregare nel loro culto e costruire una chiesa comune, proprio sulle vecchie saline.

**Alex:** "Quindi siete uguali agli altri."

Il mercante ride, ma non tanto.

**Mercante:** "Siamo utili. È diverso. Niente campane in pubblico. Niente cariche importanti in città."

Utili. La parola mi resta in gola.

**MEMO:** *"Nel 1719 Trieste non era un borgo di pescatori, come si legge a volte. Era una piccola città murata, con poche migliaia di abitanti, secondo le stime. Negli anni Ottanta del secolo la città continua a crescere in fretta e supera di molto i diecimila abitanti."*

Apro il mio rapporto. C'è una freccia sola: 1719 → grande porto. La cancello.

Ne scrivo tre. Decreto. Cantieri. Persone.

Alle mie spalle, un uomo apre una piccola chiusa. L'acqua del canale avanza nel fosso, grigia e lenta. Si ferma a due passi dai magazzini.

---

## Il sigillo e la prova
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Il decreto e il lavoro della cancelleria sono documentati; questa stanza, l'impiegato e i dialoghi sono ricostruiti."*

Una penna d'oca graffia la carta. Veloce, poi si ferma. L'impiegato la tempera con un temperino corto e riprende.

Siamo a Vienna, il 2 gennaio 1776. Fa freddo, anche qui dentro. Sul tavolo ci sono pile di fogli stampati, tutti uguali. Accanto, un calamaio e un'ampolla di sabbia fine.

L'impiegato sparge la sabbia sull'inchiostro fresco. Fa un sibilo leggero. Poi la soffia via.

Alex è con me. Mission Control ci ha mandati nello stesso istante. Lui guarda le mani dell'impiegato. Io guardo il testo.

È un decreto della sovrana, Maria Teresa. Dice che nei suoi domini austriaci e boemi i giudici non possono più usare la tortura.

Io noto subito chi manca, su questo foglio. Non c'è la voce di un giudice. Non c'è quella di un prigioniero. Ci sono solo una firma in alto e i timbri degli uffici.

**Maja:** "Chi ha deciso questo testo?"

**Impiegato:** "La sovrana firma. Ma ne hanno discusso a lungo. Il figlio, Giuseppe II, voleva questa legge. E un consigliere di corte ha scritto contro la tortura, l'anno scorso."

**Maja:** "E il consigliere da dove ha preso le idee?"

L'impiegato apre un cassetto. Tira fuori un libretto sottile, consumato agli angoli.

**Impiegato:** "Da qui. Lo ha scritto un milanese, Beccaria. È uscito senza il suo nome, nel 1764."

Sfoglio il libro. Una frase mi ferma. "Un uomo non può chiamarsi reo prima della sentenza del giudice." Reo vuol dire colpevole.

**Impiegato:** "Il suo argomento è semplice. Con la tortura, il forte resiste al dolore e si salva. Il debole, anche se innocente, confessa il falso pur di farla finire."

Quindi la tortura non trova la verità. Trova solo chi è più robusto.

Prendo il mio quaderno. Scrivo in fretta, in grande: *Vittoria dei diritti per tutti.*

Alex legge da sopra la mia spalla. Non dice niente. Poi fruga tra gli scaffali e torna con un volume grosso.

**Alex:** "Guarda la data."

È un codice penale. Dice 1768.

**Alex:** "L'ha firmato la stessa sovrana. Otto anni fa. Qui la tortura non è vietata. È spiegata. Ci sono perfino le figure."

Apro una pagina. È un'incisione con gli strumenti e il modo di usarli. Chiudo il libro.

**Maja:** "Allora non l'ha fatto perché era buona."

**MEMO:** *"Pressione degli illuministi. Spinta del figlio, che governa con lei. E confessioni false che producevano errori e ritardi nei processi."*

Guardo la mia frase. *Diritti per tutti.* La cancello con una riga. Sotto scrivo: *Riforma razionale dello Stato.* Il mio rapporto adesso ha una cancellatura che si vede. Va bene così.

**Maja:** "Però resta una domanda. Chi era in prigione ieri non ha potuto scegliere niente."

**Alex:** "Né ieri, né oggi. Ha deciso Vienna."

L'impiegato scalda un bastoncino di ceralacca sulla candela. Odore di resina. Lascia cadere una goccia rossa sul foglio e preme il sigillo con l'aquila a due teste. Poi chiude il sigillo in una piccola capsula, legata al foglio con cordoni di seta.

**Alex:** "E come arriva fino a Trieste?"

**Impiegato:** "A cavallo. Il corriere si fa firmare una ricevuta a ogni stazione di posta. Con l'ora e il giorno."

Alex alza le sopracciglia. Sta già contando i giorni di viaggio sulle dita. Io trattengo una risata.

**Maja:** "E chi non sa leggere?"

**Impiegato:** "In provincia stampano un avviso. Il parroco lo legge dal pulpito, la domenica."

**Maja:** "E il governatore della provincia?"

**Impiegato:** "Deve registrarlo nei libri del tribunale. E farlo leggere ad alta voce, davanti a tutti."

Il corriere entra con il mantello bagnato. Prende il pacco sigillato. La porta si richiude.

---

## La biblioteca senza statuto
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"La casa, i libri e la rete sono documentati; questa riunione e i dialoghi sono ricostruiti."*

Il calore mi arriva addosso appena entro. Viene da una grande stufa di piastrelle verdi, nell'angolo.

Siamo a Lubiana, nell'inverno del 1788. È una casa sul Breg, la riva del fiume. Dalle finestre entra una luce bianca. Sotto scorre la Ljubljanica, scura e gelida.

Le pareti sono coperte di libri. Dorsi di pelle marrone, lucidi. Sento odore di cera d'api. Qualcuno li ha lucidati da poco, uno per uno.

Su un tavolo ci sono vassoi di velluto scuro. Sopra, pietre: cristalli di quarzo, pirite che sembra oro. Accanto, una lente d'ottone.

Il padrone di casa si chiama Žiga Zois. Si alza piano, appoggiandosi al tavolo. Le articolazioni gli fanno male. Ha poco più di quarant'anni.

**MEMO:** *"Gotta. Lo ha colpito per la prima volta a Roma, nove anni fa. Peggiora lentamente."*

**Maja:** "Questa è una biblioteca pubblica?"

**Zois:** "No. È la mia. Entra chi invito io."

**Maja:** "E chi invita?"

**Zois:** "Chi studia. Chi scrive. Chi ha bisogno di un libro che a Lubiana non si trova."

Zois è nato a Trieste. Suo padre era un mercante. La famiglia ha miniere e ferriere in Carniola. Il ferro parte verso Trieste, Vienna, Venezia. I suoi agenti, in quelle città, comprano anche libri.

**Zois:** "Il ferro va. I libri tornano. E li paghiamo con il ferro."

**Maja:** "E se piove sulle montagne?"

**Zois:** "Casse di pino, foderate di latta. L'acqua resta fuori. Le carte arrivano asciutte."

**MEMO:** *"Una collezione privata di alcune migliaia di libri. Tenuta al secondo piano, lontano dalle piene del fiume."*

Questo è mecenatismo: Zois usa il suo denaro per far lavorare gli studiosi.

Gli chiedo se questo gruppo ha un nome. Uno statuto, cioè regole scritte. Una data di fondazione.

**Zois:** "Uno statuto? Ci vediamo, parliamo, ci prestiamo libri. Mangiamo insieme."

Niente atto, niente verbale. È una rete di persone, non un'associazione. Più tardi la chiameranno "circolo di Zois".

Al tavolo vicino alla finestra lavora un uomo più giovane. Ha le dita sporche d'inchiostro e una pila di fogli stampati davanti. È il vicino di casa di Zois: Anton Tomaž Linhart. Scrive per il teatro e libri di storia. Di mestiere, controlla le scuole del suo distretto.

Ha appena fatto stampare il primo volume della sua storia della Carniola e delle terre slave vicine.

**Maja:** "Posso vedere?"

Apro il libro. È in tedesco.

**Maja:** "Una storia degli slavi, scritta in tedesco?"

**Linhart:** "Il tedesco lo leggono gli studiosi di tutto l'Impero. Voglio che questa storia la leggano loro."

**Maja:** "E che cosa c'è di nuovo, dentro?"

**Linhart:** "Di solito si racconta di duchi e di confini. Io racconto un popolo. Sta in Carniola, in Carinzia, in Stiria. Lo tiene insieme la lingua che parla."

Perché nessuno lo racconta mai? Per secoli i libri hanno seguito i signori. Questo segue chi parla la stessa lingua, lo sloveno, oltre i confini delle province.

**Maja:** "Allora vuole uno Stato per questo popolo?"

Linhart quasi ride.

**Linhart:** "Sono un funzionario dell'imperatore. Voglio che questa lingua abbia dignità, non che abbia un re."

Mi fermo. A Vienna ho scritto troppo in fretta. Qui non lo rifaccio.

Le riforme di Vienna hanno aperto un varco. Nel 1774 Maria Teresa ha riordinato le scuole elementari, anche nella lingua del popolo. Nel 1781 Giuseppe II ha reso la censura meno stretta. Vienna voleva sudditi più istruiti e più utili. Questa casa usa quel varco per altro: ricerca, storia, teatro.

Linhart cerca un titolo raro. Zois gli passa un fascicolo piccolo, rilegato, da tasca. È il catalogo della biblioteca, scritto a mano.

Linhart lo sfoglia. Alza gli occhi. Va dritto al terzo scaffale. Il libro è lì.

---

::: memo-box
### MEMO GLOSSARIO

*   **Illuminismo:** movimento del Settecento che usa la ragione per criticare società, leggi e potere.
*   **Separazione dei poteri:** divisione tra chi fa le leggi, chi governa e chi giudica.
*   **Dispotismo illuminato:** riforme razionali decise da un sovrano che però tiene tutto il potere.
*   **Porto franco:** porto dove le merci non pagano dazi e imposte, per decisione del sovrano.
*   **Mecenatismo:** sostegno in denaro dato a studiosi, artisti o scrittori.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  Gli illuministi usano la ragione per criticare il potere. Montesquieu propone di separare i poteri. Beccaria mostra che la tortura non trova la verità.
2.  Il dispotismo illuminato riforma lo Stato dall'alto. Non dà ai sudditi il potere politico né l'uguaglianza completa.
3.  Il porto franco del 1719 apre una possibilità per Trieste. Il nuovo quartiere e il Canal Grande richiedono decenni di lavori, sotto Maria Teresa.
4.  A Lubiana il circolo di Zois è una rete privata e informale. Usa libri, denaro e spazi aperti dalle riforme per far crescere la ricerca e dare dignità alla lingua slovena.
:::

::: documento
### DOCUMENTO: Trieste disegnata verso il 1780

![Pianta della "Cesarea Regia Marittima Città e Porto franco di Trieste", disegnata a mano verso il 1780. Non sappiamo con certezza chi l'ha disegnata: nella legenda di destra parla un capomastro dei lavori imperiali.](immagini/cap4_documento.jpg)

Più di sessant'anni dopo il decreto, qualcuno disegna la città e il suo porto. Le lettere della legenda di sinistra ti aiutano a orientarti. La a è la "Citta Vecchia", stretta intorno al colle. La b è la "Citta Teresiana", il quartiere nuovo con le strade dritte. La l è il "Canal Grande".

**Guarda bene:** nella legenda di destra ci sono due colonne di lavori. Verso il 1780 il porto è già finito? Quale parola te lo dice?
:::

::: checkpoint
### CHECKPOINT: Che cosa unisce davvero il porto di Trieste e il circolo di Zois?

Finora hai visto: a Trieste il nuovo quartiere parte con una decisione presa sotto Maria Teresa; a Lubiana un circolo senza statuto usa i libri per fare ricerca e storia, oltre i piani di Vienna.

*   **A.** Sono due effetti del dispotismo illuminato. Il sovrano apre dall'alto spazi utili al commercio e all'istruzione, e intanto tiene il controllo.
*   **B.** Sono soprattutto il risultato di reti di mercanti, operai e studiosi. Trasformano le aperture di Vienna in qualcosa che la corte non aveva progettato fino in fondo.

Scegli A o B. Scrivi perché, con una prova da Trieste e una da Lubiana, prima di andare avanti.
:::

---

## Debriefing

Il verdetto: vince A. All'inizio di tutte e due le storie c'è una decisione di Vienna. A Trieste il nuovo quartiere parte sotto Maria Teresa, e i mercanti ortodossi arrivano con una sua patente. A Lubiana scuole e censura cambiano per ordine della corte, e Linhart stesso controlla le scuole per l'imperatore.

Chi ha scelto B ha visto una cosa vera: il sovrano non pianta pali e non scrive libri, lo fanno operai, mercanti e studiosi, a Lubiana anche oltre i piani di Vienna. Le porte le apre il sovrano, e la chiave resta sua: per questo si chiama dispotismo illuminato.

Una cosa non la sappiamo ancora. Fin dove si sarebbero spinti gli studiosi di Lubiana, se Vienna non avesse tenuto la censura?

### Il segno sul carro

Alla base, Maja ha le cuffie al collo. Dentro suona ancora una canzone k-pop, piano. Sullo schermo grande riparte il filmato di Trieste. Il cantiere, il fango, i carri di pietra.

Alex lo ferma. Torna indietro di tre fotogrammi. Sul fianco di un carro, accanto alla ruota, c'è un segno tracciato nel legno. Tre tacche e una croce.

Lo aveva visto per primo, durante il salto. Non l'aveva detto a nessuno.

**Alex:** "Controlla tu."

Non aggiunge altro. Le passa il controllo e si siede.

**Maja:** "Perché non me l'hai detto subito?"

**Alex:** "Volevo essere sicuro di averlo visto davvero."

Maja guarda il fotogramma a lungo. Poi conta sulle dita.

**Maja:** "Uno: è un carro che porta pietra del Carso al cantiere. Due: il segno è inciso nel legno, come sul campanello. Tre: non prova che il carrettiere sia della mia famiglia."

**Alex:** "D'accordo su tutti e tre."

**MEMO:** *"Osservazione registrata. Identità del carrettiere: non verificata. Scommessa invariata: Maja 1, Alex 0."*

Maja scrive sul quaderno: *Trieste, 1755, carro di pietra.* Sotto aggiunge, più piccolo: *visto da Alex.*

---

E adesso: che cosa succede quando, dall'altra parte dell'Atlantico, qualcuno dice che il potere non deve scendere dal sovrano, ma salire dal popolo?

<!-- WORD COUNT: ~3000 -->
<!-- CHECKPOINT OUTCOME: A -->


<div style="page-break-after: always;"></div>

# Capitolo 5 — Rivoluzione americana e rotte atlantiche

## Briefing

![Dall'America alle terre asburgiche: le rotte commerciali e librarie possibili.](immagini/cap5_mappa.png)

*Boston, Filadelfia, Trieste e Lubiana. Una freccia va da Boston a Filadelfia: dalla protesta del porto al Congresso. Altre linee attraversano l'Atlantico verso Londra e Amsterdam, poi scendono nel Mediterraneo. In legenda: rotte commerciali e librarie possibili.*

![Dal 1773 al 1797.](immagini/cap5_linea.png)

*16 dicembre 1773: il tè finisce in mare a Boston. 2-4 luglio 1776: voto dell'indipendenza e Dichiarazione. 3 settembre 1783: la Gran Bretagna riconosce gli Stati Uniti. 17 settembre 1787: firma della Costituzione. 4 marzo 1789: parte il nuovo governo federale. 1797: il catalogo di Zois e una censura severa; a Trieste, Vienna accetta il primo console degli Stati Uniti.*

Mission Control ad Alex e Maja. Oggi si torna indietro.

L'ultima missione si è chiusa a Lubiana, nel 1788. Ora facciamo un passo di quindici anni all'indietro e attraversiamo l'oceano. Si parte nel 1773, sulle coste dell'America del Nord. Si arriva nel 1797, nove anni dopo la vostra ultima visita in casa di Zois.

In America ci sono tredici colonie della Gran Bretagna. Hanno porti, campi, botteghe. Il re e il Parlamento stanno a Londra, dall'altra parte del mare.

**Domanda guida:** quanto tempo impiega l'idea che il potere viene dal popolo a viaggiare da Filadelfia a un salotto dell'impero asburgico?

Sul tuo libro di storia è il capitolo sulle colonie nordamericane e sulla Rivoluzione americana. Qui lo guardiamo da vicino.

Il manuale propone questa catena. La Gran Bretagna tassa e controlla le colonie. I coloni si ribellano. Dichiarano che il potere viene dal popolo. Stampano quelle parole e le fanno viaggiare. Navi, librai e carri le portano fino a Trieste e Lubiana.

Sembra un viaggio facile. Eppure qualcosa non torna. Nella ricca biblioteca di Zois ci sono libri sull'America, ma dei due testi decisivi non resta nessuna traccia.

Tre salti, in quest'ordine:

*   **Il tè che costa meno.** Boston, 1773. Racconta Alex.
*   **Due fogli, un noi troppo stretto.** Filadelfia, 1776 e 1787. Racconta Alex.
*   **Il libro che non c'è.** Lubiana, 1797. Racconta Maja.

---

## Il tè che costa meno
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"La notte è documentata; gesti e dialoghi dei partecipanti sono ricostruiti da testimonianze raccolte anche molti anni dopo."*

Prima ancora di vedere qualcosa, sento l'odore. Legno di quercia bagnato. Pece. E alghe marce, perché c'è la bassa marea.

È il 16 dicembre 1773. Boston. Fa freddo, quasi zero. In cielo c'è una luna sottile, al primo quarto: dà poca luce. Il molo è buio. Ci sono solo poche lanterne cieche, con lo sportello quasi chiuso: lasciano uscire un filo di luce, non un fascio. Tre navi sono legate alla banchina. Hanno la pancia piena di casse di tè.

Io so già tutto, credo. Il manuale dice: tassa nuova, tè più caro, coloni furiosi. Facile.

Un gruppo di uomini scende verso il molo. Mi aspetto piume e costumi, come nei film. Niente piume. Hanno la faccia nera di fuliggine, fredda e unta di grasso. Uno ha una vecchia coperta di lana legata al collo. Non è uno spettacolo. È un modo per non farsi riconoscere.

Un uomo mi passa accanto. È un artigiano: mani grosse, unghie nere, un'ascia infilata nella cintura.

**Alex:** "Quanto costa adesso il tè? Tanto, immagino, con la tassa nuova."

**Artigiano:** "Nuova? Non c'è nessuna tassa nuova, ragazzo. Con questa legge il tè costa meno."

**Alex:** "Meno? E allora perché lo volete buttare?"

**Artigiano:** "Perché è il tè della Compagnia. Lo porta solo lei, e lo vende solo ai suoi amici. E nel prezzo c'è ancora la vecchia tassa. Se lo compriamo, diciamo sì a Londra."

**MEMO:** *"Tea Act, maggio 1773. Nessuna tassa in più: il tè della Compagnia britannica delle Indie Orientali costa meno perfino del tè di contrabbando. Resta però la tassa di tre penny a libbra, decisa a Londra."*

La mia domanda era sbagliata. Cercavo un rincaro. Il rincaro non c'è.

Allora seguo il filo dei soldi. Da più di cent'anni le colonie devono comprare e vendere passando da Londra. Londra guadagna su ogni nave che arriva. È il mercantilismo: lo Stato usa le colonie per diventare più ricco. Adesso Londra fa un passo in più. Una sola compagnia per tutto il tè: è un monopolio. I mercanti di Boston restano fuori. Chi importava tè in proprio, chi lo vendeva nella sua bottega, chi lo portava di contrabbando dall'Olanda: tutti rischiano di restare senza lavoro. Con la nuova legge, il tè legale si compra solo dai pochi negozianti scelti dalla Compagnia.

**Alex:** "Ma è solo una tassa piccola, no?"

**Artigiano:** "Piccola o grande, chi la decide? A Londra nessuno ci rappresenta. Chi non ci rappresenta non ci tassa."

Ecco il punto. Non il prezzo. Il permesso.

Saliamo a bordo. Gli uomini aprono la stiva e tirano su le casse con le corde. Uno prova con una leva. Non si apre niente.

**Alex:** "Perché è così dura?"

**Artigiano:** "Dentro il legno c'è il piombo. Una scatola saldata, contro l'umidità del mare e gli odori della stiva."

Ora capisco le scuri. Il colpo è sordo, ritmico. Il legno si spacca, il metallo si piega. Poi la cassa si rovescia oltre il bordo. Tonfo. Le foglie secche cadono nell'acqua gelida e scricchiolano. Galleggiano tutte insieme, come una zattera di fango.

**MEMO:** *"Casse distrutte: 342, in circa tre ore. Uomini a bordo: tra sessanta e più di centotrenta, secondo le testimonianze. Il nome 'Tea Party' arriverà solo decine di anni dopo."*

Nessuno tocca i marinai. Nessuno ruba altro carico. È un carico di grande valore, e finisce tutto in mare.

Alla fine gli uomini prendono le scope. Spazzano il ponte, poi se ne vanno al buio.

**MEMO:** *"Risposta di Londra, primavera 1774: il porto di Boston resta chiuso finché il tè non viene ripagato, e le assemblee cittadine non si riuniscono più senza il permesso del governatore. Invece di isolare Boston, queste leggi avvicinano le colonie. A settembre dodici di loro si riuniscono a Filadelfia."*

Io guardo l'acqua nera. Stanotte affonda il tè. Fra pochi mesi si chiude il porto.

---

## Due fogli, un noi troppo stretto
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Sono due momenti reali, separati da undici anni; la presenza di Alex e i dialoghi in bottega e nella sala sono ricostruiti."*

Filadelfia, notte tra il 4 e il 5 luglio 1776. Nella bottega fa un caldo da forno. Le lampade a olio bruciano e puzzano. L'inchiostro ha un odore acre, che pizzica il naso.

Il tipografo lavora in maniche di camicia. Ha le dita nere fino alle nocche. Prende le lettere di piombo da una cassetta di legno, una alla volta. Tic, tic, tic. Le mette in fila al contrario, su un piccolo listello.

**Alex:** "È questa l'indipendenza? Stanotte firmano tutti?"

**Tipografo:** "Il voto c'è stato due giorni fa. Oggi il Congresso ha approvato il testo. Sotto ci vanno solo due nomi: il presidente e il segretario."

**MEMO:** *"La Dichiarazione d'Indipendenza. Il voto è del 2 luglio, il testo del 4. La pergamena firmata dalla maggioranza dei delegati arriva solo il 2 agosto."*

Il tipografo tira la leva del torchio. Un colpo sordo. Il foglio esce umido, grande quasi come un poster. Lo leggo alla luce della lampada. I governi, dice, ricevono i loro giusti poteri dal consenso dei governati.

**Alex:** "Consenso dei governati. Quindi governano tutti!"

**Tipografo:** "Io stampo, ragazzo. Le parole le scelgono loro."

Scrivo sul taccuino: *consenso dei governati = governano tutti.* Lo sottolineo due volte.

**Alex:** "Perché non ne fate un libro? Sarebbe più serio."

**Tipografo:** "Un libro chiede giorni. Un foglio si stampa stanotte. All'alba partono i corrieri a cavallo."

Le copie si accumulano sul banco. Sono circa duecento, secondo le stime. All'alba le piegano e le infilano in bisacce di cuoio con la cera, contro la pioggia. In ogni città qualcuno le leggerà ad alta voce. In piazza, in chiesa, davanti ai soldati. Poi le inchioderanno sulla porta della taverna. Così le ascolta anche chi non sa leggere.

**MEMO:** *"Salto. Stessa città, 17 settembre 1787. Nel mezzo: sette anni di guerra e la pace del 1783, quando la Gran Bretagna riconosce gli Stati Uniti. Poi un governo comune troppo debole: non può nemmeno riscuotere le tasse."*

La sala è chiusa. Finestre sbarrate, tende pesanti. Nessuno da fuori deve sentire. Dentro c'è odore di lana bagnata di sudore. Le mosche arrivano dalle stalle vicine e pungono le gambe dei delegati.

Un delegato con la parrucca bianca si fa vento con un ventaglio di carta. Davanti a lui c'è il secondo foglio: la Costituzione degli Stati Uniti.

**Alex:** "Allora adesso vota il popolo? Tutto il popolo?"

**Delegato:** "Chi vota lo decide ogni Stato. Quasi ovunque bisogna avere terra, o pagare le tasse."

**Alex:** "E le donne?"

**Delegato:** "Le donne non votano. Quasi da nessuna parte."

**MEMO:** *"Gli storici stimano che potesse votare solo una piccola frazione degli abitanti. La schiavitù resta, protetta da compromessi: una persona schiavizzata conta tre quinti di una libera, per dividere i seggi. I popoli nativi non contano: vivono in nazioni separate, e i loro membri non sono cittadini degli Stati Uniti. Lo diventeranno tutti solo nel 1924."*

Guardo il foglio. È fatto bene, devo ammetterlo. C'è un governo comune per tutti gli Stati. Ogni Stato tiene una parte dei poteri. Chi fa le leggi, chi governa e chi giudica sono tre parti diverse. Quel giorno lo firmano trentanove delegati su quarantadue.

**Delegato:** "Senza questo foglio, tredici Stati litigano come tredici vicini di casa."

**Alex:** "E con questo foglio chi decide, alla fine?"

**Delegato:** "Chi può votare."

Riapro il taccuino. La riga di undici anni fa è ancora lì, sottolineata due volte: *governano tutti.* La lascio com'è. Così vedo quanto correvo. Il foglio del 1776 dice da dove viene il potere. Il foglio del 1787 dice chi lo usa davvero. Non sono la stessa cosa.

Sotto, scrivo una domanda: *il potere viene dal popolo. Ma chi è il popolo?*

---

## Il libro che non c'è
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"I cataloghi di Zois e i canali dei libri sono reali; questa seduta e i dialoghi sono ricostruiti."*

La stufa verde è accesa, ma non basta. Žiga Zois tiene le mani sopra una coperta. Le dita sono gonfie e rosse. Non si chiudono del tutto.

Siamo a Lubiana, autunno 1797, nella sua casa sul Breg. La luce è grigia. Sa di cera d'api e di carta secca.

Alex è con me. Mission Control ci ha mandati nello stesso istante. Lui guarda l'uomo. Io guardo i registri.

Zois è seduto su una sedia con le ruote di legno. Le gambe non lo reggono più. Un giovane la spinge piano verso il leggio. Le ruote scricchiolano sul pavimento.

**MEMO:** *"Jernej Kopitar. Da quest'anno è il segretario e il bibliotecario di Zois."*

Kopitar apre un quaderno rilegato in cartone grezzo. Il cartone fa un piccolo fruscio. Dentro, i titoli più vecchi sono scritti in una corsiva tedesca stretta, difficile da leggere per chi non la conosce. I titoli più recenti li scrive invece in caratteri latini, più semplici e tondi. Legge un titolo ad alta voce, poi lo scrive. Latino. Poi un titolo tedesco. Poi uno francese.

**Maja:** "In quante lingue sono questi libri?"

**Kopitar:** "Latino, tedesco, francese, italiano, inglese. E ordiniamo per materie: natura, storia, dizionari. Quest'anno facciamo anche l'elenco dei libri slavi."

**Maja:** "E chi decide in quale gruppo va un libro?"

**Kopitar:** "Io propongo la materia. Il barone approva. Natura con natura, storia con storia, dizionari con dizionari. Un libro fuori posto è un libro perso."

Una casa di Lubiana che tiene in ordine mezza Europa. Perché nessuno lo racconta mai? Qui ci sono alcune migliaia di libri. È la biblioteca privata più ricca delle terre slovene.

Sul tavolo vedo dei cataloghi stampati. Zois ne sfoglia uno con fatica. Accanto ad alcuni titoli c'è un segno a matita.

Alex si avvicina e mi parla piano.

**Alex:** "Guarda le mani. Gli fa male tenere la matita. E segna lo stesso."

Io avevo visto solo i segni. Lui ha visto chi li fa.

**Maja:** "Come arrivano qui, i libri?"

**Zois:** "Dalle fiere tedesche mi mandano gli elenchi delle novità. Io segno quello che voglio. Poi ci pensano un libraio di Lubiana, i librai di Vienna, gli amici di Trieste e di Venezia."

**Maja:** "Tutta questa gente, solo per un libro?"

**Zois:** "Lettera dopo lettera. Io scrivo a loro, loro scrivono ai colleghi. Nessuno viaggia per un libro: viaggiano le lettere, e alla fine le casse."

Accanto ai cataloghi c'è un altro elenco. È la lista dei libri proibiti. Zois la tiene aperta, piena di segni.

**Alex:** "Quella non serve a sapere cosa *non* leggere?"

**Zois:** "Serve a sapere di cosa si parla in Europa."

Alex sorride. Poi guarda fuori, verso il cortile. Due casse pesanti aspettano vicino al portone.

**Zois:** "Minerali per le mie ferriere. Pietre, campioni. Nessun doganiere svuota volentieri un quintale di sassi."

Kopitar prende un volume in francese. È una storia dell'America. Poi uno in inglese: un viaggio nell'America del Nord. Li scrive tutti e due nel registro, con cura.

**Maja:** "E la Dichiarazione di Filadelfia? O la loro Costituzione?"

Kopitar scorre le pagine. Torna indietro. Scuote la testa.

**Zois:** "Di politica, in questa casa, non si scrive."

**MEMO:** *"Dopo una congiura scoperta nel 1794, Vienna ha messo una censura preventiva molto severa. Tenere un foglio che dice 'il potere viene dai governati' può valere l'accusa di tradimento. Il giornale di Lubiana dà solo brevi notizie di battaglie e di navi."*

**Maja:** "Ecco. È la censura. I testi sono arrivati e li hanno nascosti."

**Alex:** "Aspetta. Che prova hai che siano arrivati?"

Mi giro. Sento le guance calde.

**Maja:** "La rete c'è. Le casse ci sono. La paura pure."

**Alex:** "Sì. Però magari quei fogli qui non sono mai arrivati. Che cosa lo esclude?"

Non rispondo subito. Ha ragione su una cosa. Il vuoto nel registro non dice perché è vuoto.

Apro il mio quaderno. Faccio due colonne. In una scrivo: *nascosto.* Nell'altra: *mai arrivato.*

**Alex:** "E io volevo già dire che stavano sotto le pietre. Anche la mia storia non ha prove."

Kopitar intinge la penna e scrive il titolo successivo. Non parla dell'America.

---

::: memo-box
### MEMO GLOSSARIO

*   **Mercantilismo:** sistema in cui lo Stato controlla commerci e colonie per diventare più ricco.
*   **Monopolio:** diritto riservato a una sola compagnia di vendere o trasportare una merce.
*   **Sovranità popolare:** principio per cui il potere del governo viene dal consenso del popolo.
*   **Federale:** detto di uno Stato che divide i poteri tra un governo comune e i singoli Stati membri.
*   **Censura preventiva:** controllo che può vietare un testo prima che venga stampato o diffuso.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  La legge sul tè del 1773 non aggiunge una nuova tassa e rende il tè legale meno caro. I coloni contestano il monopolio e le tasse decise senza loro rappresentanti.
2.  La Dichiarazione d'Indipendenza del 1776 afferma che il governo riceve i suoi poteri dal consenso dei governati.
3.  La Costituzione del 1787 crea un governo federale e separa i poteri. Ma il diritto di voto resta ristretto, e la schiavitù è protetta da compromessi.
4.  Nel 1797 Zois possiede libri sull'America. Nessuna fonte superstite prova che la Dichiarazione o la Costituzione siano state lette nel suo circolo.
:::

::: documento
### DOCUMENTO: Il foglio stampato in una notte

![La Dichiarazione d'Indipendenza stampata a Filadelfia dal tipografo del Congresso, nella notte tra il 4 e il 5 luglio 1776. È un manifesto su un solo foglio, tirato in circa duecento copie per far viaggiare la notizia a cavallo. Non è la pergamena firmata dalla maggioranza dei delegati il 2 agosto. Oggi è conservato alla Library of Congress di Washington.](immagini/cap5_documento.jpg)

È uno dei fogli usciti dal torchio quella notte. Il testo sta tutto su una facciata, senza pagine da girare. Sotto il testo ci sono i nomi stampati del presidente e del segretario del Congresso, non le firme dei delegati.

**Guarda bene:** il titolo è a lettere grandi, il testo a lettere piccole e fitte. A chi serviva il titolo, e a chi il testo?
:::

::: checkpoint
### CHECKPOINT: Nel 1797 le parole di Filadelfia erano già arrivate nel circolo di Zois?

Finora hai visto: un foglio fatto per viaggiare in fretta, e un registro di Lubiana dove quel foglio non compare.

*   **A.** Sì, ma senza lasciare tracce aperte. Le reti dei libri arrivavano fino a Lubiana, Zois aveva opere sull'America e la censura rendeva pericolosi i testi repubblicani.
*   **B.** No. Il registro e il giornale di Lubiana non mostrano né la Dichiarazione né la Costituzione. Conoscere l'America non vuol dire conoscere quei testi.

Scegli A o B. Scrivi perché, con una prova sulla rete dei libri e una sul posto vuoto nel registro, prima di andare avanti.
:::

---

## Debriefing

Il verdetto: la domanda resta aperta. Nel 1776 la sovranità popolare è stampata in una forma fatta per viaggiare, e le reti europee dei libri arrivano fino a Lubiana. Però nel 1797 nessuna fonte superstite prova che la Dichiarazione o la Costituzione siano entrate nel circolo di Zois. Per questo non possiamo misurare il viaggio dell'idea fino a quel salotto.

Chi ha scelto A ha una strada vera: fiere, librai, casse di minerali. Chi ha scelto B ha un registro vero, con un posto vuoto. Le fonti non permettono di scegliere.

Guarda le tre tappe insieme. A Boston una protesta sul tè diventa una domanda su chi può decidere le tasse. A Filadelfia quella domanda diventa un foglio stampato in una notte, e poi una legge per tredici Stati, con un popolo più piccolo di quello scritto. A Lubiana c'è la rete per far arrivare le idee, e c'è la paura che può farle sparire.

Una cosa non la sappiamo ancora. Quei testi sono arrivati senza lasciare traccia, oppure non sono arrivati affatto?

### La cassa nel cortile

Alla base, Maja posa il casco della bici accanto allo schermo. Ha ancora i capelli schiacciati. Sullo schermo riparte il filmato del cortile di Zois.

Un carrettiere scarica una cassa di campioni minerali. Alex ferma l'immagine. Sul fianco della cassa, nel legno, ci sono tre tacche e una croce.

**Alex:** "Eccolo. La tua famiglia portava casse a Zois. Niente Dichiarazione sotto le pietre, va bene. Ma le notizie dall'America viaggiavano anche su quei carri!"

**Maja:** "Frena. Questa cassa prova un trasporto verso quella casa. Non dice che cosa c'è dentro. Non dice da dove viene. E non dice che il carrettiere è un mio parente."

**Alex:** "Però il segno..."

**Maja:** "Il segno è sulla cassa. Non sappiamo chi l'ha inciso. Il resto è la tua storia."

Alex guarda la cassa ancora un momento. Poi annuisce.

**Alex:** "Va bene. Scrivo solo quello che si vede."

Maja non ride di lui. Gli passa il quaderno. Alex scrive: *Lubiana, 1797, cassa di minerali. Contenuto: non visto.*

**MEMO:** *"Ipotesi di Alex: non verificata. Scommessa invariata: Maja 1, Alex 0."*

**Alex:** "Per ora."

---

E adesso: nel 1797 Vienna ha paura soprattutto di un altro Paese, la Francia della rivoluzione, con cui è in guerra. Che cosa succede quando non viaggia più soltanto un'idea, ma arriva la notizia che Venezia è finita? Come la ricevono un mercante di porto e un contadino?

<!-- WORD COUNT: ~3164 -->
<!-- CHECKPOINT OUTCOME: open question -->


<div style="page-break-after: always;"></div>

# Capitolo 6 — La Rivoluzione francese

## Briefing

![Dalla Bastiglia a Campoformio: l'esercito francese, Venezia e la Carniola occupata.](immagini/cap6_mappa.png)

*Parigi, Venezia, Trieste, Lubiana, Leoben e Campoformido. Una freccia va dall'Italia del Nord verso Gorizia, Trieste, la Carniola e Leoben: è la marcia francese del 1796-1797. Un richiamo a parte indica Passariano, dove il trattato fu davvero firmato. Un'ombra copre la campagna intorno a Lubiana.*

![Dal 1789 al 1797.](immagini/cap6_linea.png)

*14 luglio 1789: presa della Bastiglia. 26 agosto 1789: Dichiarazione dei diritti dell'uomo e del cittadino. Settembre 1793-luglio 1794: il Terrore. 1796: Bonaparte prende il comando dell'Armata d'Italia. 28 marzo-8 maggio 1797: i francesi occupano Lubiana e la Carniola. 12 maggio 1797: finisce la Repubblica di Venezia. 17 ottobre 1797: trattato di Campoformio.*

Mission Control ad Alex e Maja. Oggi si torna indietro.

L'ultima missione si è chiusa a Lubiana, nell'autunno del 1797. Adesso facciamo un salto di otto anni all'indietro. Si parte da Parigi, nel 1789. Poi si torna verso casa, fino all'autunno del 1797.

In mezzo c'è una rivoluzione. E c'è un esercito che attraversa le Alpi.

**Domanda guida:** come viene accolta la stessa notizia, la fine di Venezia, da un mercante di porto e da un contadino?

Sul tuo libro di storia è il capitolo sulla Rivoluzione francese e su Napoleone in Italia. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Lo Stato francese è pieno di debiti e il pane costa troppo. La gente protesta contro i privilegi dei nobili e del clero. Scoppia la Rivoluzione, che scrive diritti uguali per tutti. Poi gli eserciti francesi portano quelle idee in Italia. Così anche la fine di Venezia sembra una liberazione dall'Antico Regime, il vecchio mondo dei re e dei privilegi.

Sembra una strada dritta. Eppure qualcosa non torna. Chi legge un trattato dalla banchina di un porto non lo pesa come chi ha già visto i soldati entrare nel granaio.

Tre salti, in quest'ordine:

*   **La polvere dietro le torri.** Parigi, 14 luglio 1789. Racconta Maja.
*   **La libertà chiede il fieno.** Campagna vicino a Lubiana, aprile 1797. Racconta Maja.
*   **Il prezzo di una firma.** Trieste, fine ottobre 1797. Racconta Alex.

---

## La polvere dietro le torri
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"La giornata e la testimonianza dell'orologiaio sono documentate; la presenza dei cronoriporter e i loro dialoghi sono ricostruiti."*

È ancora buio. Nella mano destra ho una corda di canapa, ruvida e umida. È tesa lungo il muro di una casa. Davanti a me c'è una donna con uno scialle grigio. Dietro, un bambino mezzo addormentato. Tutti tengono la corda con una mano.

Parigi, 14 luglio 1789. Siamo in fila davanti a un forno, prima dell'alba.

**Alex:** "Una coda al guinzaglio. Mai vista."

**Donna:** "Al buio qualcuno prova sempre a passare davanti. Così non può. Chi lascia la corda, perde il posto."

Le chiedo quanto costa il pane. Lei ride, ma non è una risata allegra.

**Donna:** "Quasi quindici soldi la pagnotta grande. Due anni fa ne costava nove. Mio marito, quando lavora, ne guadagna venti o trenta al giorno."

**MEMO:** *"Grandine nell'estate 1788, inverno gelido dopo. Raccolto perduto. Il pane si mangia gran parte della paga di un giorno."*

Io però guardo un'altra cosa: chi decide. In Francia la gente è divisa in tre gruppi, detti ordini: il clero, i nobili e tutti gli altri. Tutti gli altri sono il Terzo Stato, quasi tutto il Paese. Eppure le tasse più pesanti le paga quasi solo lui. Clero e nobili ne sono quasi liberi. È un privilegio: un vantaggio scritto nella legge, solo per alcuni.

**Maja:** "E quando si vota, chi conta?"

**Donna:** "Ogni ordine fa un voto solo. Clero e nobili fanno due. Noi, uno. Così perdiamo sempre."

Per questo, a giugno, i deputati del Terzo Stato si sono chiamati Assemblea Nazionale. Vogliono un voto per ogni deputato, non uno per ordine.

Nel pomeriggio la città è un'altra. Seguiamo la folla verso est. Davanti a noi c'è una fortezza di pietra grigia, con otto torri. È la Bastiglia.

L'aria brucia in gola. Sa di polvere nera e di calce. Nel cortile qualcuno ha dato fuoco a carri di paglia, e il fumo copre tutto. Dai camminamenti cadono pietre. Intorno a me tintinnano canne di fucile. Le tengono garzoni con il grembiule di cuoio. Sul cappello hanno coccarde blu e rosse.

Io so che cosa cercano. O credo di saperlo. La Bastiglia è una prigione del re. Dentro ci saranno decine di oppositori.

Vicino a me c'è un uomo con un fucile. Ha le mani fini, attente. Dice di chiamarsi Jean-Baptiste Humbert, e di fare l'orologiaio.

**Maja:** "Quanti prigionieri ci sono là dentro? Chi sono?"

**Humbert:** "Non lo so, ragazza. Non sono qui per loro."

**Maja:** "E allora per chi?"

Non risponde. La folla spinge e lo trascina in avanti, verso il ponte. In un attimo è sparito nel fumo. Avevo il tempo per una domanda sola. L'ho spesa sui prigionieri.

Alex mi tira per la manica. È rimasto vicino a un gruppo che grida contro le mura. Ha registrato tutto.

**Alex:** "Maja, non cercano persone. Cercano barili. Senti."

Nella registrazione un uomo urla che stamattina hanno preso migliaia di fucili agli Invalides. Ma la polvere da sparo, là, era quasi finita. Due giorni fa l'hanno portata qui.

**MEMO:** *"Circa 250 barili di polvere nei sotterranei. Detenuti presenti: sette. Quattro falsari, due malati di mente, un nobile chiuso lì dalla sua famiglia."*

Sette. Mi sento stupida. Ho passato il pomeriggio a cercare martiri. Alex invece ha ascoltato chi gridava, e ha sentito la parola giusta. Stavolta la sua prova è migliore della mia.

**Maja:** "Però guarda i cannoni. Puntano sulle case del quartiere. Questa fortezza è il re che sorveglia la gente."

**Alex:** "Un simbolo non lo carichi nel fucile. La polvere sì."

Non ci diamo ragione. Verso le cinque il ponte levatoio si abbassa. In cima a una torre compare un uomo. Da quaggiù non vedo se ha le mani di un orologiaio.

---

## La libertà chiede il fieno
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Occupazione, proclami, requisizioni e nascondigli sono documentati; questa famiglia e i dialoghi sono ricostruiti."*

Il fango della strada è viscido. Ogni passo fa un rumore di risucchio. L'aria sa di stalla, di letame e di terra bagnata. Ha piovuto tutta la notte, e la mia giacca di lana è ancora umida.

Siamo in Carniola, una provincia degli Asburgo. La sua città principale è Lubiana, qui vicino. È l'aprile del 1797. Da fine marzo i soldati francesi sono in città.

Da lontano arriva un rullo di tamburi. Poi il rumore di zoccoli sulla strada.

All'incrocio c'è un foglio inchiodato a un palo. È scritto in tedesco, la lingua degli uffici. Ma un uomo lo legge ad alta voce in sloveno, la lingua di chi ascolta. Intorno a lui ci sono una decina di contadini, con il cappello in mano.

Questa volta non faccio domande. A Parigi ho sprecato la mia. Prima ascolto.

Il foglio promette molte cose. L'esercito della Repubblica francese rispetterà la religione. Rispetterà le persone e le proprietà. Nessuno deve scappare. Le armi vanno consegnate entro un giorno. Poi, quasi in fondo, c'è un'altra frase. La città deve fornire carne e pane per i soldati, avena e fieno per i loro cavalli.

Alex è rimasto indietro, vicino a un carrettiere che parla piano ai suoi buoi. Io resto con la gente del foglio.

Una donna si stringe nello scialle bagnato. Ha le mani screpolate dal freddo.

**Maja:** "Hanno detto *svoboda*. Libertà. Che cosa vuol dire, per voi?"

**Contadina:** "Vuol dire che stanotte i miei figli hanno portato via le bestie."

Mi indica la collina. Sopra i campi c'è un bosco di faggi, ancora spoglio.

**Contadina:** "Due buoi e i maiali sono lassù, tra gli alberi. I ragazzi li tengono legati corti, con le cavezze morbide. E gli danno fieno senza fermarsi mai."

**Maja:** "Perché senza fermarsi?"

**Contadina:** "Un bue che mangia non muggisce. Se muggisce, la pattuglia lo sente."

Questo è il punto che il foglio non dice. Una requisizione è un ordine dei soldati: devi consegnare cibo, animali o carri. Nessuno ti chiede se puoi. E un bue non è solo carne. È l'animale che tira l'aratro. Senza buoi, a maggio, il campo non si semina.

Anche il grano da seminare non è nel granaio vicino a casa. È il primo posto dove guardano. La donna non mi dice dove l'ha messo. Fa bene.

Il marito arriva dalla strada con un rastrello in spalla. Ha gli stivali pieni di fango fino al ginocchio.

**Maja:** "Con i francesi, finisce la *tlaka*?"

La *tlaka* sono le giornate di lavoro gratis per il signore. Si lavorano i suoi campi con le braccia, oppure con i propri buoi.

**Contadino:** "Finisce? Giovedì vado sui campi del signore, come sempre. Nessuno ha toccato i suoi registri. E dopodomani devo portare il mio carro ai soldati. I buoi li riporto giù dal bosco solo per quel giorno."

**Maja:** "Tutte e due le cose?"

**Contadino:** "Tutte e due. Il signore resta. I francesi passano. Ma intanto mangiano."

**MEMO:** *"L'occupazione francese di Lubiana e della Carniola dura 41 giorni, dal 28 marzo all'8 maggio 1797. Non abolisce né la servitù né la tlaka. Aggiunge requisizioni e trasporti per l'esercito."*

Guardo di nuovo il foglio sul palo. Le parole sono belle. Uguaglianza, libertà, rispetto. Per un intellettuale di Lubiana forse sono una promessa. Per questa famiglia oggi la Francia ha un altro nome: fieno da consegnare.

Perché nessuno racconta mai il fieno? Eppure senza fieno i cavalli di un esercito non vanno lontano.

L'uomo che leggeva il foglio se ne va. Il gruppo si scioglie. Ognuno torna ai suoi campi, a testa bassa.

Nel bosco, in alto, un bue muggisce piano. Un ragazzo gli infila in bocca un altro ciuffo di fieno.

---

## Il prezzo di una firma
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Le reazioni della comunità mercantile sono documentate; questo mercante, la lettera e il dialogo sono ricostruiti."*

Catrame. È la prima cosa che mi entra nel naso, densa e appiccicosa. Poi arriva l'odore delle aringhe salate, chiuse nei barili di legno. Sulla banchina c'è polvere di grano dappertutto. Mi si attacca alle scarpe.

Trieste, fine ottobre 1797. Il Canal Grande è pieno di velieri, uno accanto all'altro. Le carrucole di legno cigolano. I sacchi salgono e scendono dai ponti.

Un mercante esce da un magazzino con una lettera in mano. Giacca scura, calze bianche, un cappello a tre punte. La lettera è piegata su se stessa e chiusa con ceralacca rossa. Lui la rompe con un coltellino di corno. *Crac.*

Legge. E sorride.

Io so già che cosa vuol dire, penso. Sono arrivate le notizie dalla Francia. Ecco un uomo contento della Rivoluzione. Libertà, uguaglianza, tutto il pacchetto.

**Alex:** "Belle notizie dai francesi, signore?"

**Mercante:** "Dai francesi? Ragazzo, i francesi sono stati qui da marzo a maggio. Ci hanno fatto pagare milioni di franchi. Hanno portato via merci dai magazzini. No, i francesi non mi fanno sorridere."

**Alex:** "E allora che cosa c'è scritto?"

**Mercante:** "La pace. L'hanno firmata a Campoformio, in Friuli. Venezia, l'Istria e la Dalmazia passano all'Austria."

**Alex:** "Venezia? Ma non era già finita? Mi pare a maggio."

**Mercante:** "A maggio è finita la Repubblica. Il consiglio dei nobili che governava Venezia ha lasciato il potere, con i francesi alle porte. Adesso hanno deciso a chi va la città. Sono due cose diverse."

**MEMO:** *"12 maggio 1797: fine della Repubblica di Venezia. 17 ottobre 1797: trattato di Campoformio. Cinque mesi di distanza."*

Trieste è un porto franco: qui le merci entrano ed escono senza pagare dazi. Ma l'olio, il legname e la pietra arrivano da terre di Venezia. E Venezia, su quelle merci, faceva pagare i suoi dazi. Il mercante conta sulle dita.

**Mercante:** "Prima, per l'olio dell'Istria, pagavo i dazi a Venezia. Per il legname della Dalmazia, uguale. Per la pietra, uguale. Da oggi è tutto sotto lo stesso sovrano. Niente più dazi veneziani."

Ecco il sorriso. Non è per la libertà. È per il legname.

Poi il sorriso gli passa. Si gratta il mento.

**Mercante:** "Ma c'è l'altra faccia. Venezia adesso è nostra. Cioè è dell'imperatore, come noi. E se Vienna regala a Venezia i privilegi che ha dato a Trieste? Allora avrò una concorrente in casa. E ha un porto più vecchio del mio."

Io ci ero arrivato con una spiegazione sola: politica, francesi, idee. E invece lui pensa a due cose insieme. Un guadagno e una paura. Nella stessa lettera, nello stesso minuto.

**Alex:** "Quindi adesso compra o vende?"

**Mercante:** "Adesso controllo. Una lettera sola può mentire. Può averla scritta qualcuno che vuole far scendere il prezzo dell'olio."

Mi spiega come fa. Chi scrive una notizia importante ne fa tre copie. Una viaggia per terra, a cavallo. Una per mare, su un'altra nave. La terza resta copiata nel libro della ditta. Se arrivano due copie uguali per due strade diverse, è più facile crederci.

Poi lui va al caffè dei mercanti, vicino alla Borsa. Lì si confrontano le voci. I capitani appena sbarcati portano i giornali di bordo e i fogli di sanità, con le date e i porti toccati.

Lo seguo. Il caffè è pieno di fumo e di voci. Le lampade a olio sono già accese, anche se è pomeriggio. Le penne d'oca grattano sui registri.

Un capitano è appena arrivato da Venezia. Racconta la stessa notizia della lettera: è la seconda strada, e dice la stessa cosa. Il mercante annuisce piano.

**Mercante:** "Allora è vero. Domani compro legname. E scrivo a Vienna. Voglio sapere che cosa promettono a Venezia, prima che lo sappiano gli altri."

Esco sulla banchina. Una carrucola cigola. Un sacco di grano sale sul ponte di un brigantino. Nessuno sa ancora a che prezzo lo venderà.

---

::: memo-box
### MEMO GLOSSARIO

*   **Antico Regime:** il sistema politico e sociale europeo fondato sulla monarchia e sui privilegi di nascita, prima della Rivoluzione francese.
*   **Terzo Stato:** tutti quelli che non appartenevano al clero o alla nobiltà, nella Francia dell'Antico Regime.
*   **Privilegio:** diritto o vantaggio riservato per legge a un gruppo e negato agli altri.
*   **Requisizione:** ordine militare che obbliga a consegnare cibo, animali, carri o altri beni.
*   **Tlaka:** giornate di lavoro non pagato che i contadini dovevano al signore, nelle terre slovene.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  Debiti dello Stato, tasse diseguali e pane carissimo alimentarono la Rivoluzione francese. Il Terzo Stato chiese il voto per testa, cioè un voto per ogni deputato, non per ordine.
2.  Il 14 luglio 1789 la folla cercò alla Bastiglia soprattutto la polvere da sparo. Il mese dopo, la Dichiarazione affermò libertà, uguaglianza davanti alla legge e sovranità della nazione.
3.  Le vittorie di Bonaparte portarono in Italia le idee della Rivoluzione, ma anche governi dipendenti dalla Francia, tasse di guerra e requisizioni.
4.  Venezia smise di essere una repubblica il 12 maggio 1797 e fu ceduta all'Austria a Campoformio il 17 ottobre. In Carniola la *tlaka* rimase.
:::

::: documento
### DOCUMENTO: L'ultima pagina del trattato

![Questo foglio è l'ultima pagina del documento con cui la Francia e l'Austria posero fine alla guerra del 1796-1797. Il trattato porta il nome del villaggio friulano di Campoformido (Campoformio), ma fu discusso e firmato a Villa Manin, a Passariano, nella notte tra il 17 e il 18 ottobre 1797. Oggi è conservato agli Archivi nazionali di Francia, a Parigi.](immagini/cap6_documento.jpg)

È scritto a mano, in francese, con una grafia elegante e fitta. A metà pagina ci sono cinque firme e cinque sigilli di ceralacca rossa. La firma grande a destra è di Bonaparte, per la Repubblica francese: prova a trovarla. Le quattro a sinistra sono degli inviati dell'imperatore, che regna a Vienna. Più in basso, senza sigilli, ci sono altre firme. Sono i capi del governo francese: qualche giorno dopo, a Parigi, dicono sì al trattato.

**Guarda bene:** chi decide il futuro di Venezia, e quale voce manca dal foglio?
:::

::: checkpoint
### CHECKPOINT: Il 1797, l'anno in cui finisce Venezia, fu soprattutto un'apertura o una nuova imposizione?

Finora hai visto: un mercante di Trieste che fa i conti con una lettera, e una famiglia della Carniola che nasconde i buoi.

*   **A.** Soprattutto un'apertura. Per Trieste cadono vecchie barriere verso l'Istria e la Dalmazia. In Carniola i proclami francesi parlano di libertà e di rispetto delle proprietà.
*   **B.** Soprattutto una nuova imposizione. Venezia viene scambiata tra due potenze. I mercanti temono una concorrente protetta da Vienna. I contadini subiscono requisizioni e continuano la *tlaka*.

Scegli A o B. Scrivi perché, con una prova presa dal porto e una presa dalla campagna, prima di andare avanti.
:::

---

## Debriefing

Il verdetto: nessuna delle due letture basta da sola. Per il mercante di Trieste la notizia apre nuovi commerci e insieme la paura di una concorrente nuova. Per il contadino della Carniola la libertà francese era arrivata già in primavera, con le requisizioni, e senza cancellare la *tlaka*. Apertura e imposizione stanno nello stesso anno, a pochi giorni di strada.

Chi ha scelto A ha visto il legname che viaggia senza dazi. Chi ha scelto B ha visto il fieno portato via. Tutti e due hanno visto una cosa vera, ma solo metà del quadro.

E Parigi? Lì la Rivoluzione era partita dal pane e dal voto. Otto anni dopo, ai confini dell'impero, le stesse parole arrivano sui fogli dei soldati. Ma ognuno le legge dal punto in cui sta.

Una cosa non la sappiamo. Le fonti non ci dicono come un contadino della Carniola abbia ricevuto, in ottobre, la notizia di Campoformio. Sappiamo però due cose. La sua terra restava degli Asburgo, prima e dopo il trattato. E la guerra, in primavera, gli aveva già chiesto il fieno.

### Il giogo nel fermo immagine

Alla base, Maja ha ancora le ginocchiere della pallavolo abbassate sulle caviglie. Alex non la aspetta. Ha già fatto ripartire il filmato della campagna carniolina.

**Alex:** "Mentre tu ascoltavi il proclama, io parlavo con il carrettiere. Quello dei buoi."

**Maja:** "Ti ho visto. Pensavo che stessi solo accarezzando le bestie."

**Alex:** "Anche. Gli ho chiesto come si chiamavano. Lui si è messo a ridere. E poi mi ha raccontato delle pattuglie sulla strada."

Ferma l'immagine. I due buoi tirano un carro vuoto. Sul giogo di legno, tra le loro teste, c'è un segno inciso. Tre tacche e una croce.

Alex non dice "visto?". Non dice "tua famiglia". Gira solo lo schermo verso di lei.

**Alex:** "Dice solo che quel segno viaggiava con un carrettiere, nel 1797. Il resto controllalo tu."

Maja guarda a lungo il giogo.

**Maja:** "Io quell'uomo non l'avrei avvicinato. Stavo dietro al foglio. Hai trovato un testimone vero."

**Alex:** "Però?"

**Maja:** "Però non sappiamo come si chiama. Hai chiesto il nome ai buoi, e non a lui."

**Alex:** "...Già."

**Maja:** "E non sappiamo se è un mio parente."

**MEMO:** *"Testimone trovato da Alex. Legame di famiglia: non provato. Scommessa invariata: Maja 1, Alex 0."*

Alex sbuffa. Ma stavolta sorride.

---

E adesso? Che cosa cambia quando i francesi tornano e, per quattro anni, fanno di Lubiana una capitale?

<!-- WORD COUNT: ~3136 -->
<!-- CHECKPOINT OUTCOME: neither -->


<div style="page-break-after: always;"></div>

# Capitolo 7 — Le Province Illiriche

## Briefing

![Le Province Illiriche, il blocco dei porti e la flotta inglese a Lissa.](immagini/cap7_mappa.png)

*Parigi, da dove partono gli ordini dell'imperatore. Lubiana, con una stella: capitale del Governo Generale. Trieste, con il simbolo del porto. L'isola di Lissa, base delle navi britanniche nell'Adriatico. Un'ombra copre le Province Illiriche: Carniola, Carinzia occidentale, Gorizia, Gradisca, Trieste, Istria, Fiume, la Croazia a sud della Sava, la Dalmazia e Ragusa. In legenda ci sono due segni diversi: la barriera della dogana francese nei porti e il pattugliamento delle navi britanniche dal mare.*

![Dal 1806 al 1813.](immagini/cap7_linea.png)

*21 novembre 1806: Decreto di Berlino, comincia il Blocco continentale. 14 ottobre 1809: nascono le Province Illiriche. 4 luglio 1810: primo decreto sulle scuole nella lingua del paese. 12 febbraio 1811: decreto generale sull'istruzione pubblica. 15 aprile 1811: decreto che organizza le Province. 1° gennaio 1812: entra in vigore il Codice civile. 29 ottobre 1813: cade la fortezza di San Giusto e finisce l'amministrazione francese a Trieste.*

Mission Control ad Alex e Maja. Si riparte da dove eravamo rimasti.

L'ultima missione si è chiusa a Trieste, nell'autunno del 1797. Adesso saltiamo avanti di qualche anno. Siamo all'inizio dell'Ottocento, nel tempo di Napoleone.

Nel 1806 l'imperatore dei francesi chiude i porti del continente alle merci inglesi. Nel 1809 prende anche gran parte delle terre slovene e la costa adriatica, da Trieste alla Dalmazia. Per quattro anni, qui, comanda la Francia.

**Domanda guida:** che cosa succede quando, per quattro anni, la capitale non è la città sul mare ma quella dell'entroterra?

Sul tuo libro di storia è il capitolo sull'età napoleonica, sul Codice civile e sul Blocco continentale. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Napoleone vuole mettere in ginocchio la Gran Bretagna. Allora chiude i porti del continente alle sue merci. La costa adriatica resta esposta e al governo francese serve poco. Così la capitale amministrativa va a Lubiana, protetta nell'entroterra e piazzata sulle strade principali. Da lì partono leggi nuove e scuole nuove.

Una catena pulita. Eppure qualcosa non torna. La stessa valigia può portare una riforma e un ordine che pesa sulle famiglie.

Tre salti, in quest'ordine:

*   **Il porto chiuso da due lati.** Trieste, 1811. Racconta Maja.
*   **La lingua dell'ordine.** Lubiana, primavera 1811. Racconta Alex.
*   **Uguali, ma non nei campi.** Lubiana, gennaio 1812. Racconta Alex.

---

## Il porto chiuso da due lati
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Il controllo e il capitano sono ricostruiti; i due corredi di documenti e le regole dei due blocchi sono documentati."*

Il Canal Grande è troppo silenzioso. Sento solo l'acqua che batte piano contro scafi fermi. Batte sempre uguale, come se aspettasse qualcosa. L'aria sa di sale e di muffa.

Lungo la riva ci sono magazzini con le porte chiuse da catene arrugginite. Dalle fessure vedo pochi sacchi. Il resto è buio.

Trieste, 1811. Non ci sono grandi velieri con gli alberi alti. Ci sono barche da pesca e qualche barca da carico malconcia.

Alex è accanto a me. Mission Control ci ha messi nello stesso punto, alla stessa ora. Lui guarda le persone. Io guardo chi controlla.

Una piccola barca costiera entra nel canale. Porta sacchi di farina dall'Istria. Sulla riva l'aspettano tre doganieri francesi. Uno ha in mano una lunga sonda di ferro.

Il doganiere infila la sonda in un sacco. La tira fuori. La infila in un altro. Il ferro tintinna contro la fibbia di una cinghia.

**Alex:** "Che cosa cerca? Lì dentro c'è farina."

**Doganiere:** "Merci inglesi. Tessuti, zucchero, caffè. Possono stare in fondo a qualunque sacco."

Qui zucchero e caffè sono diventati un lusso. Sulle merci che arrivano dalle colonie lontane ci sono dazi altissimi.

Ecco la prima cosa che capisco. Il Blocco continentale non è una flotta francese che chiude il mare. La flotta francese il mare non lo controlla più. È una chiusura doganale: tutti i porti del continente devono rifiutare le merci inglesi. Il blocco si fa qui, sulla banchina, con una sonda di ferro.

**Maja:** "E il porto franco? A Trieste le merci entravano senza dazi."

**Doganiere:** "Il nome c'è ancora. Ma adesso valgono le regole dell'Impero, come in ogni altro porto."

Nessuno ha cancellato il porto franco con una sola firma. L'hanno svuotato, una regola dopo l'altra.

Il capitano scende a terra. È un uomo basso, con un berretto di lana e le mani screpolate dal sale. Porge al doganiere un fascio di carte legate con uno spago. Il doganiere legge, annuisce, timbra.

Poi il capitano torna a bordo, mentre i doganieri finiscono di sondare i sacchi. Io lo seguo con gli occhi. Sotto la panca di poppa apre un cassetto nascosto. Dentro c'è un secondo fascio di carte.

**Maja:** "Quelle per chi sono?"

Il capitano guarda i doganieri, poi abbassa la voce.

**Capitano:** "Per quelli là fuori."

Indica il mare con il mento. Lontano, oltre la punta, si sente un colpo sordo. Poi un altro. Cannoni.

**Capitano:** "Le navi inglesi girano al largo. Se ti fermano, vogliono vedere altri fogli. Chi mostra le carte sbagliate perde la barca."

Due controlli, due fasci di carte. È così che una barca piccola sopravvive.

Le navi là fuori sono della Royal Navy, la marina da guerra britannica. Lei non si limita a vietare un commercio. Ferma le navi con i cannoni. È un blocco navale armato.

Trieste è stretta fra due blocchi. A terra c'è la dogana francese. In mare ci sono le fregate inglesi.

Alex intanto guarda altrove. Sul molo, seduti sulla pietra, alcuni uomini rammendano reti vecchie. Sono marinai e facchini: prima caricavano e scaricavano navi dalla mattina alla sera.

**Alex:** "Non c'è lavoro per voi?"

**Facchino:** "Per una barca così bastano quattro braccia. Guarda quanti siamo."

**Alex:** "E gli altri dove sono?"

**Facchino:** "Partiti. Verso l'Austria, verso altri porti. Chi è rimasto si arrangia. Anche di notte, lungo la costa."

Alex non fa battute. Si gira verso di me.

**Alex:** "Tu dici che è colpa delle regole. Lui ti direbbe che è colpa del mare vuoto."

**Maja:** "Nessuna delle due, da sola. Per svuotare un porto ci vogliono tutte e due."

Secondo le stime, il traffico delle grandi navi d'alto mare quasi scompare. Restano barche come questa, che portano da mangiare.

Il doganiere restituisce le carte. La piccola barca passa e si accosta sotto un magazzino chiuso. Dietro di lei, lungo la banchina, restano solo anelli di ferro senza corde.

## La lingua dell'ordine
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il percorso di questa copia e il dialogo in classe sono ricostruiti; decreti, incarico di Vodnik e libri del 1811 sono documentati."*

Prima arriva l'odore. Cavallo sudato, fango, cuoio bagnato.

Siamo in una stazione di posta, alle porte di Lubiana. È la primavera del 1811. Un corriere salta giù da un cavallo che fuma di fatica. Un altro è già in sella, su un cavallo fresco.

Il primo gli passa la valigia della posta, una grossa borsa di cuoio. È lucida, quasi unta.

**Alex:** "Perché brilla così?"

**Corriere:** "Cera. Se piove, le carte restano asciutte."

**MEMO:** *"Una stazione di posta ogni 10-14 chilometri circa. A ogni stazione, cavallo nuovo. La valigia non si ferma mai."*

Dentro ci sono ordini di ogni tipo: tasse da pagare, ragazzi da arruolare. E una copia del nuovo ordine sulle scuole. Seguiamo quella, in città.

Lubiana è piena di rumore. Rullano i tamburi delle guardie. Passano carrozze, ufficiali con i pennacchi, contadini con carri di legna. E ovunque ci sono uffici: palazzi del governo, un tribunale, tipografie, caserme.

**Alex:** "Ecco perché la capitale è qui. Il mare è lontano, le navi inglesi non arrivano. Facile."

**Maja:** "Non solo. Qui si incrociano due strade grandi. Una va da Vienna a Trieste. L'altra dall'Italia verso i Balcani."

**Alex:** "E i palazzi c'erano già. Bastava riempirli di funzionari."

Un cancelliere prende il foglio e lo porta in una scuola. Noi dietro.

Dentro la classe il rumore cambia. Niente tamburi. Solo uno stridio sottile e continuo, come unghie sulla pietra. Sono le tavolette d'ardesia che i ragazzi tengono sulle ginocchia. Nell'angolo, una grande stufa di maiolica verde fa un po' di fumo. I ragazzi sono tutti maschi. Hanno le dita macchiate di nero.

Alcuni posti sono vuoti. È primavera, e molti bambini sono già al pascolo.

Io mi aspetto il francese. Siamo nell'Impero di Napoleone, no? Il maestro scrive una parola sulla lavagna grande. Il ragazzo migliore della fila la indica su un grande cartellone appeso al muro. Tutti la ripetono in coro, cantilenando.

**Classe:** "Kme-ti-ja!"

Non è francese. È sloveno.

Accanto al maestro c'è un uomo in abito nero da prete. Legge il foglio appena arrivato, con il sigillo spezzato. Sotto il braccio ha un libretto nuovo.

**Maja:** "È Valentin Vodnik. Prete e poeta. Il governo francese gli ha affidato le scuole della Carniola."

**Alex:** "Scusi, ma qui non si studia in francese?"

**Vodnik:** "Il francese si studia, certo. Ma si insegna nella lingua del paese. Un bambino non impara a leggere in una lingua che non capisce."

Mi passa il libretto. Sulla prima pagina c'è scritto *Pismenost ali gramatika sa perve shole*. La prima parola vuol dire, più o meno, "saper leggere e scrivere".

**Alex:** "*Shole*? Si scrive così?"

**Maja:** "Era l'ortografia di allora. Oggi si scrive in un altro modo."

**Vodnik:** "È una grammatica della nostra lingua. E per la prima volta è scritta tutta nella nostra lingua."

Le grammatiche di prima spiegavano lo sloveno in latino o in tedesco. Questa no.

**Maja:** "Però lo sloveno in classe c'era già, prima. I maestri lo usavano a voce, per spiegare."

**Vodnik:** "A voce, sì. Serviva per arrivare al tedesco. Adesso è la lingua ufficiale d'insegnamento. Ed è anche una materia."

**Maja:** "Allora i francesi vogliono bene alla nostra lingua!"

**Vodnik:** "Vogliono farsi capire. Dai padri che pagano le tasse. Dai figli che un giorno marceranno con l'esercito."

Maja guarda il sigillo spezzato sul foglio. Per un po' non dice niente.

**Maja:** "Quindi non stanno costruendo un Paese per gli sloveni. Stanno costruendo un modo per governarli."

Eppure il libretto è lì, tra le mie mani. Stampato a Lubiana, nel 1811.

Un ragazzo in prima fila passa la spugna umida sulla tavoletta. La parola sparisce dalla pietra. La lingua in cui era scritta, però, adesso sta anche in un libro.

## Uguali, ma non nei campi
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"L'udienza, la famiglia e i dialoghi sono ricostruiti; le regole applicate dal giudice sono documentate."*

La stanza sa di polvere di carta e di cera d'api. Fuori è gennaio e si gela. Dentro, i fogli frusciano sotto le dita del cancelliere.

Lubiana, gennaio 1812. Tribunale di prima istanza. Da pochi giorni vale una legge nuova, uguale in tutte le Province Illiriche: il Codice civile.

Su una panca aspetta una famiglia di contadini. Il padre ha una camicia di lino ruvido e il cappello di feltro in mano. Accanto a lui c'è la moglie. Dietro, tre vicini con gli scarponi infangati.

**Alex:** "Che cosa devono fare?"

**Cancelliere:** "Lui deve provare chi è. Vuole la casa del padre, che è morto. Ma il registro della parrocchia è bruciato."

Niente carta d'identità. Niente foto. E allora come si fa?

Il giudice chiama i vicini. Uno alla volta, alzano la mano e giurano.

**Vicino:** "Lo conosco da quando era bambino. Avrà una quarantina d'anni. Fa il contadino. Ha una cicatrice sul dorso della mano sinistra."

Il giudice parla francese. Un interprete ripete tutto in tedesco e nella lingua del paese. Maja lo nota subito: la lingua del contadino arriva per ultima. Il cancelliere scrive su carta bollata, con la penna d'oca. Poi scalda la ceralacca rossa. Il timbro d'acciaio scende con un colpo secco: un'aquila.

**MEMO:** *"Atto di notorietà. I vicini giurano chi è una persona. Il sigillo rende valido il foglio."*

Il contadino guarda il foglio come si guarda un vitello appena nato. Non sa leggerlo. Ma sa che adesso, per la legge, quello sulla carta è lui.

**Alex:** "Quindi adesso è uguale per tutti. Nobile o contadino, stesso giudice."

**Cancelliere:** "Stesso tribunale, sì. Il tribunale del signore non c'è più. E nascite, matrimoni e morti adesso li scrive il municipio."

**Maja:** "E il parroco? Prima i registri li teneva lui."

**Cancelliere:** "Spesso li scrive ancora lui. Molti sindaci di campagna non sanno scrivere bene. Così il parroco compila anche il foglio del municipio. Per il contadino è un viaggio solo."

Mi piace. Lo scrivo sul taccuino: *uguali davanti alla legge*. E ci metto un punto.

Maja invece non guarda il sigillo. Guarda chi parla, chi firma, chi possiede.

**Maja:** "E lei?"

Indica la moglie. La donna ha le mani strette in grembo.

**Moglie:** "Il prato vicino al fiume l'ho portato io, quando mi sono sposata. Posso venderlo?"

**Cancelliere:** "Solo se suo marito dà il consenso. Per scritto."

**Moglie:** "E se lui non vuole?"

Il cancelliere non risponde. Gira il foglio.

Guardo il mio taccuino. Il punto non mi sembra più così sicuro.

Fuori, sui gradini, il contadino si rimette il cappello. Gli corro dietro.

**Alex:** "Almeno adesso siete liberi dal signore. No?"

**Contadino:** "Liberi? Lunedì devo andare dal signore con i miei buoi, a portargli la legna. Come faceva mio padre."

È la *tlaka*: giornate di lavoro gratis per il signore. Il Codice non l'ha cancellata.

**Contadino:** "La legge dice che posso liberarmene. Pagando. Con quali soldi?"

**Maja:** "E le tasse nuove?"

**Contadino:** "Quelle si pagano lo stesso. Sulla terra, sulla mia persona, su quello che compro al mercato. E mio figlio grande l'hanno chiamato soldato."

Non dice altro. Si stringe nella giacca di lana. La moglie lo raggiunge sui gradini, senza parlare. I tre vicini sono già lontani, sulla neve sporca della strada.

Riapro il taccuino. Cancello il punto dopo *uguali davanti alla legge*. Ci metto una virgola. Poi scrivo: *ma non le mogli, e non nei campi*.

**Maja:** "Non hai sbagliato. Il tribunale nuovo è vero."

**Alex:** "Lo so. È solo che la frase era troppo corta."

Il sigillo ha reso valido l'atto. L'uomo se lo porta via piegato sotto la giacca. Lunedì, con i suoi buoi, lo aspetta lo stesso il lavoro dovuto al signore.

---

::: memo-box
### MEMO GLOSSARIO

*   **Blocco continentale:** sistema con cui Napoleone vieta ai porti del continente di commerciare con la Gran Bretagna.
*   **Province Illiriche:** territori adriatici e balcanici governati direttamente dall'Impero francese tra il 1809 e il 1813.
*   **Capitale amministrativa:** città dove hanno sede il governo e i principali uffici di un territorio.
*   **Codice civile:** raccolta di leggi su persone, famiglia, proprietà e contratti.
*   **Stato civile:** registri pubblici di nascite, matrimoni e morti tenuti dal municipio.
:::

::: reality-check
### COSA DEVI RICORDARE

1.  Il Blocco continentale francese chiudeva i porti alle merci britanniche; la Gran Bretagna rispondeva anche con un blocco navale armato.
2.  Le Province Illiriche nacquero nel 1809 come territorio strategico dell'Impero francese, non come Stato sloveno. Lubiana fu scelta per sicurezza, strade e uffici.
3.  Nel 1810-1811 lo sloveno divenne lingua ufficiale d'insegnamento nelle scuole elementari dove si parlava sloveno. Vodnik pubblicò la prima grammatica scritta tutta in sloveno.
4.  Il Codice civile entrò in vigore nel 1812. Tolse privilegi davanti ai tribunali, ma lasciò le donne sposate sotto il controllo del marito e non cancellò la *tlaka*.
:::

::: documento
### DOCUMENTO: Una carta stampata a Parigi

![Carta geografica *Provinces Illyriennes, Servie et Bosnie* ("Province Illiriche, Serbia e Bosnia"). La incise a Parigi Jean-Baptiste-Marie Chamouin, nel 1812; le scritte sono di Giraldon. I confini sono colorati a mano. Oggi è conservata alla Biblioteca nazionale e universitaria di Lubiana.](immagini/cap7_documento.jpg)

Questa non è la mappa del Briefing. È un foglio vero, stampato a Parigi proprio negli anni in cui la Francia governava queste terre. Il titolo è in francese. I colori stesi a mano separano i territori. Attenzione: qui Lubiana si chiama LAYBACH, scritto in maiuscolo. Il «Laybach» più piccolo, poco più a ovest, è un altro paese.

**Guarda bene:** trova Lubiana e Trieste. Quale delle due città è più al riparo da una flotta che arriva dal mare, e quale dettaglio della carta ti aiuta a dirlo?
:::

::: checkpoint
### CHECKPOINT: Fare di Lubiana la capitale fu soprattutto una riforma per le persone o una scelta di guerra e di controllo?

Finora hai visto: un porto stretto fra due blocchi e una capitale al riparo nell'entroterra; una scuola in sloveno e un tribunale pubblico; una moglie e un contadino rimasti fuori da una parte dei vantaggi.

*   **A.** Soprattutto una riforma per le persone. La scuola nella lingua del paese, lo stato civile e la giustizia pubblica cambiano davvero la vita di tutti i giorni. Un bambino impara a leggere nella sua lingua. Un contadino senza registro può provare chi è.
*   **B.** Soprattutto una scelta di guerra e di controllo. La capitale è sicura e ben collegata. Tasse, soldati e regole sul commercio servono all'Impero. Le riforme restano a metà.

Scegli A o B. Scrivi perché in una frase, con una prova presa da una delle tre scene, prima di andare avanti.
:::

---

## Debriefing

Il verdetto: regge meglio B. Lubiana viene scelta prima di tutto perché è protetta dal mare, sta sulle strade utili all'Impero e ha già gli uffici che servono. Le scuole nella lingua del paese e il Codice civile cambiano davvero le cose. Ma non erano un progetto per una nazione slovena, e non rendono tutti uguali. Trieste mostra l'altra faccia della stessa guerra: la dogana francese e il blocco navale britannico quasi svuotano il porto.

Chi ha scelto A non ha visto cose false. La grammatica di Vodnik è rimasta. Il tribunale pubblico era un cambiamento vero. Ma sono conseguenze, non lo scopo. E dentro la riforma non c'erano né la moglie con il suo prato né il contadino con i suoi buoi.

E l'Europa? Napoleone aveva firmato il Blocco a Berlino, nel 1806, contro Londra. Pochi anni dopo, quella guerra fatta di dogane e di navi decide dove sta una capitale, chi lavora sul molo di Trieste e che cosa porta una valigia di cuoio.

Una cosa non la sappiamo. Non sappiamo con esattezza quanti bambini riuscirono ad andare a scuola con continuità. Le stime cambiano molto da una stagione all'altra: d'inverno i banchi erano più pieni, in primavera molti tornavano al pascolo.

### Tre tacche sulla patta

Alla base, Maja ha un auricolare per orecchio e una playlist k-pop a volume basso. Sta rivedendo il filmato della stazione di posta. All'improvviso mette in pausa la musica. Poi ferma anche l'immagine.

La valigia di cuoio cerato passa da un corriere all'altro. Sulla patta consumata c'è un segno inciso. Tre tacche e una croce.

**Maja:** "Di nuovo."

Alex si avvicina. Guarda il segno, poi lei. Gli occhi gli brillano troppo in fretta.

**Alex:** "Aspetta. A Trieste il capitano aveva due fasci di carte, uno per i francesi e uno per gli inglesi. E adesso il segno della tua famiglia corre su una valigia della posta, sulle strade dell'Impero. Torna tutto. I tuoi facevano contrabbando."

Maja si toglie un auricolare.

**Maja:** "Hai visto merci vietate?"

**Alex:** "No, però..."

**Maja:** "Sai chi è quel corriere? Sai se è un mio parente?"

**Alex:** "È una possibilità."

**Maja:** "Una possibilità. E tu l'hai già detta come una prova. Sulla mia famiglia."

Chiude il filmato. Prende il campanello d'ottone dal tavolo e lo stringe nel pugno.

**Maja:** "Il prossimo indizio lo controllo da sola."

**Mission Control:** "Ricevuto. La prima verifica della prossima missione è di Maja. Senza Alex."

Alex apre la bocca. Poi la richiude. Stavolta le parole non bastano. Gli servirà una prova.

---

E adesso? Da dove viene davvero l'idea che cambierà la navigazione: dal mare o dai boschi?

<!-- WORD COUNT: ~3231 -->
<!-- CHECKPOINT OUTCOME: B -->


<div style="page-break-after: always;"></div>

# Capitolo 8 — Dal bosco al mare

## Briefing

![Il percorso dell'indagine: da Vienna alla Bassa Carniola e al golfo di Trieste.](immagini/cap8_mappa.png)

*Tre luoghi uniti da una linea tratteggiata: è il percorso dell'indagine. Vienna, dove si firma l'Atto finale del Congresso. Un'area colorata in Bassa Carniola, con due nomi: Pleterje e Krakovski gozd. Trieste e il suo golfo, dove una nave prova l'elica.*

![Dal 1813 al 1836.](immagini/cap8_linea.png)

*1813-1814: le truppe asburgiche rioccupano le ex Province Illiriche. 9 giugno 1815: firma dell'Atto finale del Congresso di Vienna. 26 settembre 1815: nasce la Santa Alleanza. 1816: Vienna crea il Regno d'Illiria, capitale Lubiana. 16 marzo 1817: Josef Ressel diventa funzionario forestale a Pleterje. 11 febbraio 1827: Ressel ottiene il privilegio n. 746 per l'elica. Estate 1829: prova della Civetta nel golfo di Trieste. 1833-1836: nasce il Lloyd Austriaco, poi la sua sezione di navigazione a vapore.*

Mission Control ad Alex e Maja. Si riparte.

L'ultima missione si è chiusa nel 1813, con la fine del governo francese. Adesso saltiamo avanti di due anni. Siamo nel 1815, all'inizio dell'Ottocento. Le truppe dell'Austria sono di nuovo a Lubiana e a Trieste. Napoleone è stato sconfitto e mandato in esilio sull'isola d'Elba. Ma è scappato, ed è tornato in Francia.

A Vienna i vincitori si siedono a un tavolo. Devono decidere che forma dare all'Europa dopo Napoleone.

**Domanda guida:** da dove viene davvero l'idea che cambierà la navigazione: dal mare o dai boschi?

Sul tuo libro di storia è il capitolo sul Congresso di Vienna, sulla Restaurazione e sulla prima rivoluzione industriale, con il vapore applicato alle navi. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Napoleone cade. Vienna riprende le terre perdute. I suoi funzionari misurano boschi, acque e legname. Uno di loro, un forestale, usa quello che sa e immagina una spinta nuova per le navi: l'elica. Poi la prova in mare apre la strada alla navigazione a vapore.

Una catena pulita. Eppure qualcosa non torna. Nessun documento dice in quale bosco, o in quale porto, è nata l'idea.

Maja, i primi due salti sono tuoi. Da sola, come avevi chiesto. Alex, tu resti alla base fino al terzo.

*   **La carta non torna indietro.** Vienna, 9 giugno 1815. Racconta Maja.
*   **Misurare il bosco, immaginare la spinta.** Krakovski gozd, 1817. Racconta Maja.
*   **L'elica gira, la caldaia cede.** Golfo di Trieste, estate 1829. Racconta Alex.

---

## La carta non torna indietro
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"La clausola e il lavoro di Gentz sono documentati; questo incontro e queste battute sono ricostruiti."*

La stanza sa di cera lacca fusa. Un piccolo braciere la tiene morbida, in un angolo. Sopra c'è un odore più acido: l'inchiostro, fatto con le galle della quercia e con il ferro.

Sui tavoli i fogli sono coperti di sabbia fine. Serve ad asciugare l'inchiostro. Quando un segretario li scuote, la sabbia scricchiola. Fuori, i cerchioni di ferro delle carrozze battono sul selciato. Dalla strada sale anche l'odore dei cavalli.

Siamo nella Cancelleria di Stato. Qui si scrive la nuova carta d'Europa.

Noto subito le candele. Sui tavoli dei segretari bruciano candele di sego, che fumano e puzzano di grasso. Su quelli dei ministri ci sono candele di cera d'api, chiare e pulite. Anche la luce, qui, dice chi conta.

Un uomo sui cinquant'anni sta chino su un foglio lungo. Ha gli occhi rossi e le dita macchiate di nero. Accanto a lui c'è una pila di bozze, tutte corrette a penna. È Friedrich von Gentz, il segretario del Congresso. Il testo finale passa dalle sue mani. Passano da lui anche i verbali, le memorie, i dispacci di tutte le delegazioni.

Oggi è il 9 giugno 1815. Oggi si firma.

Io so una cosa che qui nessuno sa ancora. Fra nove giorni, a Waterloo, Napoleone perderà per sempre. Eppure questi uomini non aspettano la battaglia. La sua fuga dall'Elba non li ha fermati. Li ha fatti correre.

Sul tavolo vedo una lettera su carta sottilissima. È la copia di un dispaccio di un altro Paese.

**Maja:** "Questa non è vostra. Come l'avete avuta?"

**Gentz:** "Una lama scaldata sulla fiamma. Scivola sotto il sigillo e lo stacca intero. Si copia, si ripiega, si richiude. Il corriere riparte e nessuno sa niente."

**Maja:** "Leggete la posta degli altri."

**Gentz:** "Leggiamo prima degli altri. A questo tavolo, chi sa prima decide meglio."

Mi passa un foglio da controllare. Leggo piano. I re che regnavano prima della Rivoluzione tornano sui loro troni. Lui lo chiama principio di legittimità. Poi c'è un'altra regola. Nessuno Stato deve diventare così forte da schiacciare gli altri. È l'equilibrio delle potenze.

Allora è semplice, penso. E lo dico ad alta voce.

**Maja:** "Quindi torna tutto come prima."

Gentz alza gli occhi dal foglio e sbuffa.

**Gentz:** "Come prima? Venezia era una repubblica. Non tornerà: la diamo all'Austria. Anche Genova era una repubblica. Va al re di Sardegna."

**Maja:** "E il vecchio impero dei tedeschi?"

**Gentz:** "Napoleone l'ha sciolto nel 1806. Non lo rifacciamo. Al suo posto nasce una confederazione di trentanove Stati. Prima erano più di trecento."

Tre eccezioni. E sono grandi. Mi sento le guance calde. "Come prima" era solo una parola comoda.

**Maja:** "Allora non state tornando indietro. State costruendo un'altra cosa."

**Gentz:** "Stiamo spostando confini. Legittimità, equilibrio: sono belle parole. Sotto, si dividono anime e miglia quadrate."

Si strofina gli occhi. Dice che corregge queste clausole da troppe notti.

Poi batte il dito su un articolo. Il numero è novantatré. Le terre che Napoleone aveva chiamato Province Illiriche tornano all'Impero d'Austria. Dentro c'è la Carniola. Dentro c'è Trieste.

**Maja:** "Le persone che ci vivono lo sanno?"

**Gentz:** "Lo sapranno quando arriverà un funzionario nuovo."

**Maja:** "E nessuno di loro è in questa stanza."

**Gentz:** "Gente come loro non entra mai in una stanza come questa, signorina. Io scrivo soltanto quello che altri decidono."

Guardo dalla finestra. Le carrozze passano. La mia terra, intanto, sta in un foglio pieno di sabbia.

Un segretario avvicina la cera al braciere. La lascia colare sul bordo di un fascicolo, rossa e lucida. Poi ci preme sopra un sigillo. Odora di resina calda.

Gentz soffia sulla pagina. La sabbia vola via. Sotto resta un numero: novantatré.

---

## Misurare il bosco, immaginare la spinta
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Il percorso di oggi e i dialoghi sono ricostruiti; incarico, rilievi, strumenti e lavoro forestale sono documentati."*

Il fango è nero e vischioso. A ogni passo mi tira giù le scarpe. L'acqua ferma copre le radici e sa di foglie di quercia marce.

Da lontano arrivano colpi di scure, lenti. Poi lo stridore di una sega. Un conducente grida in sloveno. Due buoi tirano un tronco squadrato nella melma, con il fango fino alle ginocchia.

È il Krakovski gozd, un bosco di pianura che spesso si allaga. Querce enormi stanno con i piedi nell'acqua. Sono passati due anni da Vienna. Siamo nel 1817.

Sono sola. L'ho chiesto io. Ogni tanto mi giro per dire qualcosa ad Alex. Poi mi ricordo che non c'è.

I boscaioli portano giacche di lana ruvida e gambali di lino legati con il cuoio. Accanto a una capanna di tronchi bolle un paiolo di ferro. Dentro ci sono gli žganci, una polenta soda di grano saraceno, con lo strutto sopra. Il lardo è avvolto in foglie di verza. Così resiste all'umido della palude per settimane.

Un giovane in giacca di panno pianta un treppiede nel terreno asciutto. Sopra c'è una tavoletta piatta, con un foglio fissato bene. Si chiama Josef Ressel. Ha poco più di vent'anni. Da marzo è il funzionario forestale di questi boschi dello Stato.

**Maja:** "Dovete contare tutti gli alberi?"

**Ressel:** "Ci vorrebbe una vita. E metà sono sott'acqua."

Lungo il sentiero misura un tratto dritto. Lo segna sul foglio: è la sua linea di partenza. Il geometra che lavora con lui pianta pali bianchi e rossi tra le querce.

Ressel si china. Guarda un palo attraverso un piccolo mirino. Traccia una riga a matita. Poi si sposta in fondo al tratto, guarda lo stesso palo e traccia un'altra riga. Le due righe si incrociano. Lì, sul foglio, c'è il palo.

**Ressel:** "Triangoli. Il bosco entra nel foglio, e io resto con i piedi all'asciutto."

Un boscaiolo stringe un compasso di legno intorno a una quercia, all'altezza del petto. Dice un numero. Ressel lo scrive.

**Ressel:** "Questa è dritta. Va bene per le navi."

Così sa quanto legno utile c'è. Lo sa prima che cada un solo albero. Le querce più dritte diventeranno le costole e le tavole di una nave.

Noto una cosa. Con il boscaiolo Ressel parla sloveno, un po' lento, con qualche errore. Poi apre il registro e scrive in tedesco, la lingua dell'ufficio.

Un funzionario dell'Impero che impara la lingua dei boscaioli. Perché nessuno lo racconta mai? Eppure senza quella lingua, qui, non saprebbe nemmeno dove sono i pali.

A Lubiana, da piccola, ho sentito una storia. Dice che proprio qui Ressel provò una barchetta sul fiume, con una vite sott'acqua. La prima elica, dicevano.

La voglio trovare. Cerco un modellino, un disegno, un appunto nel registro. Niente.

**Maja:** "Pensate mai a come far andare una barca?"

**Ressel:** "Penso all'acqua tutto il giorno. Quanto pesa un tronco. Come scende con la corrente del fiume Krka. Dove scavare un canale per asciugare la palude."

Ecco, penso. Acqua, legno, peso, spinta. È lui. È qui.

**MEMO:** *"Nessuno scritto di quegli anni parla di prove sul fiume. La storia della barchetta fu raccolta decenni dopo la sua morte. Il legame tra bosco ed elica è una deduzione degli storici, non una sua frase."*

Mi fermo. MEMO ha ragione, e mi dà fastidio. Una storia che conosco da sempre non diventa vera solo perché mi piace.

Apro il rapporto. Scrivo: *Prova sul fiume: racconto del paese, non documento. Resta tra le domande.*

I buoi tirano. Il tronco scivola nel fango, piano.

---

## L'elica gira, la caldaia cede
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Le battute sono ricostruite; propulsione a elica, guasto, arresto e divieto sono documentati. Per il giorno esatto le fonti non concordano."*

La prima cosa che sento non è il mare. È la pece bollente. Sul molo la stendono tra le tavole dello scafo, e l'odore ti si attacca alla gola. Poi arriva il fumo nero del carbone. Qualcuno batte il martello su chiodi di rame.

Mission Control ci ha messi sullo stesso molo, nello stesso minuto. Maja è a due passi da me. Non mi guarda molto.

Siamo a Trieste, d'estate, nel 1829. Davanti a noi c'è una nave di legno con due alberi. Si chiama *Civetta*. È lunga circa sedici metri: le misure riportate cambiano un po' da fonte a fonte.

Mi aspetto le grandi ruote ai lati, quelle dei battelli dei film. Non ci sono. I fianchi sono lisci.

Sul ponte c'è un uomo con la giacca scura e i guanti. Tiene un quaderno di conti sotto il braccio. È Carlo Ottavio Fontana, il commerciante che paga tutto.

**Fontana:** "Se oggi va bene, apro una linea per Venezia. Veloce, con partenze fisse."

Accanto a lui c'è Ressel. Dal bosco di Maja sono passati dodici anni, e adesso vive a Trieste. Ha in mano un foglio arrotolato. È il suo privilegio d'invenzione, del 1827. L'ha chiesto proprio da qui, due anni prima.

**Alex:** "Dove sono le ruote?"

**Ressel:** "Sott'acqua, a poppa. Una sola elica, tra lo scafo e il timone."

È di bronzo, a due pale, fusa qui a Trieste. Dal molo non si vede. Si vede solo l'asse che entra nell'acqua, unto di grasso.

Maja intanto guarda Fontana, non l'elica.

**Maja:** "E se oggi va male?"

**Fontana:** "Allora ho pagato una nave che non porta nessuno, signorina. Il mio denaro non nuota."

Saliamo. Sul ponte c'è parecchia gente, una quarantina di persone più o meno. La macchina comincia a respirare: un sibilo, poi un colpo, poi un altro. È piccola: ha la forza di sei cavalli, non di più. Pochi, per una nave così.

La *Civetta* lascia il molo. Mi sporgo sulla poppa. Sotto, l'acqua gira in gorghi rapidi. Nessuno rema. Nessuna vela è aperta. Va avanti con l'elica, e basta.

**Alex:** "Funziona. Maja, guarda! Ha vinto lui."

**Maja:** "Aspetta che torni al molo."

Facciamo forse mezzo miglio, forse uno. Poi un fischio acuto. Una nuvola bianca esce da sotto il ponte. La macchina rallenta. Si ferma.

**Un marinaio:** "La caldaia! Ha ceduto un tubo!"

Nessuno si fa male sul serio. Ma la nave è immobile in mezzo al golfo.

Il timoniere tiene la prua. I marinai corrono verso le vele di riserva. Uno anziano prepara l'ancora: se il vento non arriva, la calano, così la nave non scivola verso gli scogli. Intanto dal porto partono le lance a remi.

**MEMO:** *"Se la nave rientrò a vela o a rimorchio, le fonti non lo dicono con certezza."*

Maja guarda la poppa, poi Ressel.

**Maja:** "Allora l'elica non basta."

**Alex:** "L'elica ha funzionato. Hai visto i gorghi. Il guasto è nel tubo."

Lei apre la bocca. Poi la richiude. Il marinaio ha detto tubo, non elica.

Dopo qualche giorno arriva l'ordine del governo e della polizia del porto. Niente più prove nel golfo. Quella caldaia è pericolosa per chi vive lì intorno.

Fontana chiude il quaderno.

**Ressel:** "L'elica non ha nessun difetto! Hanno ceduto i tubi della caldaia, non la mia invenzione."

**Fontana:** "Io non vendo eliche. Vendo viaggi. Mi serve una nave intera che non si fermi. Ritiro i miei soldi."

Quel "Ha vinto lui", io l'ho gridato davanti a tutti.

**Alex:** "Ma la prova è riuscita."

**Maja:** "Per te. Per lui è fallita. Guardi l'elica, Alex. Fontana guarda tutta la nave, e la polizia guarda la riva."

Odio quando ha ragione. Qui ce l'ha solo a metà, e l'altra metà è mia. Non so se mi consola.

Ressel resta sul molo. Guarda la poppa. Sotto l'acqua, ferma, c'è l'elica. Non ha niente di rotto.

---

::: reality-check
### COSA DEVI RICORDARE

1.  Il Congresso di Vienna ridisegnò l'Europa con legittimità ed equilibrio, ma non riportò tutto alla situazione di prima di Napoleone.
2.  Dal 1817 Ressel lavorò come funzionario forestale in Bassa Carniola: misurava boschi, legname e acque; nessun documento prova che lì abbia avuto l'idea dell'elica.
3.  Nel 1827 Ressel ottenne il privilegio n. 746. Nel 1829 la *Civetta* avanzò a elica, ma si fermò per un guasto alla caldaia e le autorità vietarono altre prove.
4.  Il Lloyd Austriaco creò la sua sezione di navigazione nel 1836, con navi a vapore a ruote a pale. Non ebbe un legame tecnico diretto con Ressel.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Restaurazione:** tentativo di rimettere sul trono le vecchie dinastie dopo Napoleone, senza cancellare ogni cambiamento.
*   **Principio di legittimità:** idea che i re che regnavano prima della Rivoluzione avessero diritto a tornare sui loro troni.
*   **Equilibrio delle potenze:** sistema pensato per impedire a un solo Stato di dominare gli altri.
*   **Privilegio d'invenzione:** diritto per un tempo limitato, simile a un brevetto, concesso dall'imperatore a chi proponeva un'invenzione.
*   **Propulsione a elica:** spinta data da pale che girano sott'acqua intorno a un asse.
:::

::: documento
### DOCUMENTO: Il grande tavolo di Vienna

![Incisione d'epoca pubblicata a Norimberga dall'editore Friedrich Campe nel gennaio 1815, mentre il Congresso era ancora al lavoro. L'autore non è noto. Il titolo in tedesco dice: «Il grande Congresso di pace di Vienna, per ristabilire la libertà e il diritto in Europa». Sul tavolo c'è una carta geografica, accanto un mappamondo; in fondo, una statua della Giustizia con la bilancia. Sotto, una legenda dà un numero alle figure. È un'immagine del tempo, non una fotografia.](immagini/cap8_documento.jpg)

**Guarda bene:** intorno al tavolo ci sono sovrani e ministri, con i numeri da 1 a 10. Dietro, in piedi, il numero 11 indica principi che hanno perso i loro piccoli Stati, e altri ministri. Chi decide e chi guarda soltanto? E chi, in questa stanza, non c'è per niente?
:::

::: checkpoint
### CHECKPOINT: Da dove venne soprattutto l'idea dell'elica di Ressel: dai boschi o dal mare?

Finora hai visto: nel bosco Ressel misura acqua, legno e tronchi ogni giorno; a Trieste chiede il privilegio e prova l'elica su una nave vera.

*   **A.** Dai boschi. Il lavoro forestale viene prima del privilegio. Gli dà competenze concrete su legname, acqua, misure e trasporto sul fiume.
*   **B.** Dal mare. Ressel chiede il privilegio da Trieste, una città di porto, tra cantieri, officine e chi ci mette i soldi. Lì l'idea prende forma, e solo in acqua si vede se funziona.

Scegli A o B. Scrivi perché in una frase, con una prova presa dal bosco o da Trieste. Poi aggiungi: quale prova, se la trovassimo, ti farebbe cambiare idea? Fallo prima di andare avanti.
:::

---

## Debriefing

Il verdetto: la domanda resta aperta. I boschi spiegano che cosa Ressel sapeva fare: misurare, calcolare, pensare all'acqua che muove il legno. Il mare mostra dove l'idea diventò una prova. Sappiamo però una cosa sicura: l'elica funzionò, e la nave si fermò per un altro pezzo. Un'invenzione, da sola, non crea una linea regolare.

Chi ha scelto A e chi ha scelto B ha usato prove vere. Nessuna delle due, però, dice il momento dell'idea.

Ressel brevettò e collaudò uno dei primi sistemi funzionanti di propulsione navale a elica, collocata a poppa. Non fu lui a portarla nel commercio. Pochi anni dopo, a Trieste, la compagnia del Lloyd Austriaco aprì le sue linee a vapore con navi a ruote, non a elica. Per navigare con regolarità servivano posta, assicurazioni e capitali, non solo un'idea. Resta il foglio di Vienna. Aveva reso ufficiale il ritorno della Carniola e di Trieste nello stesso impero. È dentro quell'impero che Ressel misurò un bosco e cercò soldi in un porto.

Una cosa non la sappiamo. Non sappiamo quando e dove Ressel collegò per la prima volta il suo lavoro all'idea dell'elica.

### Tre tacche nel fango

**MEMO:** *"La famiglia e questo carico sono ricostruiti; il lavoro forestale, i buoi e la misurazione del legname sono documentati."*

Alla base Maja ha ancora il casco della bici appeso al braccio. Rivede da sola il filmato del bosco. Ferma l'immagine sui due buoi.

Il loro carico è il tronco squadrato. Sul legno, inciso, c'è il segno. Tre tacche e una croce.

**MEMO:** *"Il segno è su quel legno. Non dice chi l'ha inciso, né dove andava il carico."*

Alex è in fondo alla sala. Non si avvicina. Aspetta che lei abbia finito. Poi chiede se può dire una cosa sola.

**Alex:** "Mandalo avanti di dieci secondi."

Maja lo fa. Il boscaiolo stringe il compasso di legno intorno a quel tronco. Ressel scrive il numero nel registro. È giorno pieno, davanti al funzionario dello Stato.

**Alex:** "Non prova che la tua famiglia fosse onesta per sempre. Prova che questo carico non era nascosto. La mia accusa di contrabbando, qui, non sta in piedi. Scusa."

Maja lo guarda a lungo. Poi gira lo schermo verso di lui.

**Maja:** "Il fotogramma dopo controllalo tu."

Alex prende una sedia e si siede accanto a lei. Non troppo vicino.

---

E adesso? Quando il vapore, le assicurazioni e i capitali fanno crescere una città sul mare, chi la nutre ogni mattina senza quasi comparire nei suoi registri?

<!-- WORD COUNT: ~3157 -->
<!-- CHECKPOINT OUTCOME: open -->


<div style="page-break-after: always;"></div>

# Capitolo 9 — La città e chi la nutre

## Briefing

![Manchester e Trieste, e in basso i sentieri dal Carso e dall'Istria verso la città.](immagini/cap9_mappa.png)

*Due città lontane: Manchester, in Inghilterra, e Trieste, sull'Adriatico. In un riquadro c'è l'Alto Adriatico. Una freccia scende da Opicina, sull'altopiano del Carso, fino a Trieste sul mare: è un percorso a piedi di 6-12 km, con 300-380 metri di discesa. Una seconda freccia va dall'Istria interna, da Buzet, verso Capodistria. Le fabbriche concentrano il lavoro in città. Latte, pane, uova e legna continuano ad arrivare dalle campagne.*

![Dal 1784 al 1891.](immagini/cap9_linea.png)

*1821-1848: la città e il territorio di Trieste passano da 45.390 a 81.939 abitanti. 29 agosto 1833: in Gran Bretagna il Factory Act regola il lavoro dei minori nelle fabbriche tessili e crea ispettori fissi. 21 marzo 1840: a Trieste apre il Cantiere San Marco. 2 settembre 1840: scende in mare la prima nave del nuovo cantiere; alcune cronache dicono il giorno prima. 1857: una fonte a stampa slovena descrive le Šavrinke, donne dell'Istria che portano e vendono pane. 1891: una descrizione del tempo mostra le venditrici istriane in cammino verso Trieste e Capodistria, con cibo e legna.*

Mission Control ad Alex e Maja. Si riparte.

L'ultima missione si è chiusa nel 1829, con la prova della *Civetta* nel golfo di Trieste. Adesso andiamo avanti di pochi anni. Siamo nell'Ottocento, dal 1833 fino alla fine del secolo.

Vi eravate lasciati con una domanda. Il vapore, le assicurazioni e i capitali fanno crescere le città. Ma una città ha bisogno di braccia, di cibo, di strade. Ogni giorno.

**Domanda guida:** chi nutre davvero una città industriale che non si accorge di chi la nutre?

Sul tuo libro di storia è il capitolo sulla società industriale, sulle città e sul lavoro. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Vapore e capitali fanno nascere fabbriche e cantieri. I nuovi posti di lavoro attirano gente dalle campagne: è l'inurbamento. La città cresce. E il mercato della città procura tutto quello che serve a chi ci abita.

Una catena pulita. Eppure qualcosa non torna. Ogni mattina il latte arriva in città a piedi, e chi lo porta non lavora in nessuna fabbrica.

Maja, il primo salto è tuo. Alex, tu prendi il secondo. Il terzo lo fate insieme.

*   **L'orologio del padrone.** Manchester, 1834. Racconta Maja.
*   **Legno e ferro nello stesso cantiere.** Trieste, 2 settembre 1840. Racconta Alex.
*   **Il latte prima della città.** Dal Carso a Trieste, fine Ottocento. Racconta Alex.

---

## L'orologio del padrone
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"La legge, gli orari e le condizioni sono documentati; questa fabbrica, l'operaia e le battute sono ricostruite."*

Fuori è ancora buio. In fondo alla strada un uomo cammina con una canna lunghissima. Si ferma sotto una finestra e batte sul vetro. Tic, tic, tic. Batte finché una faccia assonnata non si affaccia. Poi passa alla casa dopo.

È il *knocker-up*, lo sveglia-operai. Qui quasi nessuno ha una sveglia. Chi arriva tardi in fabbrica paga una multa. Così le famiglie pagano lui, pochi soldi a settimana, per non perdere un pezzo di salario.

Seguo la gente che scende verso la fabbrica di cotone. Zoccoli di legno sulle pietre bagnate. Sotto la suola hanno dei ferri, perché il pavimento della fabbrica è unto d'olio.

Siamo a Manchester, nel 1834. Si stima che in trent'anni gli abitanti siano più che raddoppiati. Arrivano dalle campagne inglesi e dall'Irlanda, in cerca di pane.

Dentro, il caldo mi chiude la gola. Le finestre sono sbarrate. Da alcuni tubi esce vapore. L'aria deve restare umida, se no il filo di cotone si spezza. Fa caldo come in piena estate.

Poi c'è il rumore. Sopra le teste gira un lungo albero di ferro. Da lì scendono cinghie di cuoio, una per ogni telaio, e muovono tutto insieme. Il pavimento trema. Non sento più la mia voce.

Vicino alla porta c'è un orologio grande. È del padrone. Gli operai non possono portare il loro. L'unica ora che vale è quella appesa al muro.

Accanto all'orologio c'è un foglio stampato. È il Factory Act, la legge approvata dal Parlamento l'anno scorso, in agosto. Niente bambini sotto i nove anni nelle fabbriche tessili. Dai nove ai tredici anni, al massimo otto ore al giorno, più due ore di scuola. Sotto i diciotto anni, niente lavoro di notte.

Tiro un sospiro. Penso: allora è finita.

Una ragazza alza gli occhi dal telaio. Ha i capelli bianchi di polvere. Anche le ciglia sono bianche. Sono fili di cotone, leggeri come piume. Mi guarda e muove le labbra, senza voce. Capisco tre parole. *Vieni. Qui. Piano.*

Qui dentro parlano tutti così. Leggono le labbra, perché nessuna voce supera i telai.

Ci spostiamo vicino alla porta del cortile. Il rumore cala un poco.

**Maja:** "Hai visto la legge? Adesso i bambini sono protetti."

**Operaia:** "La legge l'ho vista. Gli ispettori no."

**Maja:** "Quanti sono?"

**Operaia:** "Quattro. Per tutto il regno. Lo sai quante fabbriche ci sono?"

Migliaia. Quattro persone per migliaia di fabbriche.

**Maja:** "E l'età? Chi la controlla?"

**Operaia:** "Un certificato. Ma di certificati falsi ne girano tanti."

Indica un bambino magro sotto un telaio. È scalzo. Raccoglie i fili caduti, tra le cinghie che girano.

**Operaia:** "Quello ha un foglio che dice tredici anni. Io dico di no."

Guardo di nuovo il foglio sul muro. Ho sbagliato domanda. Ho chiesto che cosa vieta la legge. Dovevo chiedere chi riesce a farla rispettare.

**Maja:** "Ho letto il foglio e ho pensato che bastasse. Mi sbagliavo."

**Operaia:** "Per i bambini prima era peggio, questo sì. Mia madre, da piccola, entrava alle cinque e usciva alle nove di sera. Quattordici, sedici ore."

Penso ai campi da cui arriva tanta di questa gente. Lì il lavoro seguiva il sole e le stagioni. Qui il tempo non è più suo. Non sono suoi nemmeno gli attrezzi. Il telaio è del padrone. L'ora è del padrone. È il sistema di fabbrica.

Voglio farle un'ultima domanda. Voglio sapere chi porta da mangiare a una città così, dove nessuno ha tempo.

Apro la bocca. La campana suona. Un sorvegliante guarda verso di noi e scrive qualcosa nel suo registro.

La ragazza si pulisce le mani sul grembiule. Torna al telaio senza voltarsi.

La mia domanda resta nel taccuino.

---

## Legno e ferro nello stesso cantiere
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il varo, i materiali e i lavori sono documentati; il calafato e le battute sono ricostruiti."*

L'odore arriva prima del mare. È pece bollente, nera e acre. Mi pizzica il naso come gomma bruciata.

Poi sento il ferro. Clang. Clang. Un martello su un'incudine, da qualche parte dietro una tettoia.

Ho letto il rapporto di Maja su Manchester. Telai, vapore, cinghie. Adesso sento il ferro anche qui e penso subito: ci siamo. Trieste è la Manchester dell'Adriatico. Macchine, fumo, navi di metallo.

Siamo a Trieste, il 2 settembre 1840, nell'Impero austriaco. Il posto si chiama Cantiere San Marco. Ha aperto a marzo, tra la collina di Sant'Andrea e Servola. Oggi scende in mare la prima nave costruita qui. Alcune cronache dicono il giorno prima. A me cambia poco: io sono qui adesso.

Supero la tettoia. E il mio film si rompe.

Sullo scalo c'è uno scafo di legno. Legno! Tavole di quercia e di larice, curve come le costole di una balena. Lo scalo è di pietra, grande e solido. Ma la nave sopra è di legno.

Il ferro c'è, ma più in là. Due fabbri scaldano dei pezzi sul carbone. Li battono con le mazze. Sono chiodi e tiranti, per le caldaie e per rinforzare le strutture.

Così il cantiere ha due voci. Il colpo sordo del legno: tum. Lo strillo del ferro: clang. Si rispondono di continuo. Accanto agli scafi, i maestri d'ascia sagomano le travi a colpi d'ascia. I trucioli volano fino ai miei piedi.

Sotto lo scafo un uomo lavora in ginocchio. Ha le dita nere fino alle nocche. Non è sporco: è catrame. Ha anche dei calli grossi come monete.

**Alex:** "Scusi, lei che lavoro fa?"

**Calafato:** "Il calafato. Faccio in modo che il mare resti fuori."

Mi mostra una matassa di fili scuri. Sembra una parrucca vecchia.

**Calafato:** "Stoppa. Vecchie corde di canapa, sfilacciate. Già piene di catrame."

Prende un ferro con una scanalatura. Lo appoggia nella fessura tra due tavole. Batte con un maglio di legno. La stoppa entra a forza, colpo dopo colpo.

**Calafato:** "Poi sopra va la pece. Bollente, mescolata col sego, il grasso degli animali. Quando tocca l'acqua fredda del porto, si fa dura e tiene."

**Alex:** "Ma il futuro non è il vapore? Caldaie, navi di ferro..."

Lui ride, senza alzare gli occhi. Prende un pezzo di stoppa e me lo mette in mano. È ruvido, appiccicoso, e puzza di bosco bruciato.

**Calafato:** "Il vapore arriva, sì. I piroscafi del Lloyd hanno bisogno di officine per le riparazioni. Ma anche un piroscafo, oggi, ha lo scafo di legno. E il legno lo chiudo io."

Guardo le tavole, le fessure, le sue mani nere. Ho sbagliato modello. Ho sentito un martello e ho visto una fabbrica inglese. Questo non è Manchester.

**Alex:** "E chi paga tutto questo?"

**Calafato:** "I mercanti. I banchieri. Quelli delle assicurazioni. Qui i soldi vengono dal porto, e al porto tornano."

È la borghesia imprenditoriale. Gente che commercia per mare e adesso investe in un cantiere, per servire le sue navi.

**Alex:** "E voi operai? Da dove venite?"

**Calafato:** "Io dal Friuli. Gli altri dall'Istria, dal Carso, dalla Carniola. Ogni anno ne arrivano di più."

Lo dicono anche i numeri. Dal 1821 al 1848 la città e il suo territorio passeranno da circa 45.000 a quasi 82.000 abitanti.

Un grido corre lungo lo scalo. Gli uomini si allontanano dallo scafo. Tolgono gli ultimi sostegni. Lo scafo trema, poi scivola giù. L'acqua si apre in un'onda grigia. Qualcuno applaude.

Ho ancora la stoppa in mano. Mi si è attaccata alle dita.

**MEMO:** *"Annoto: Alex ha cambiato modello in meno di un'ora. Versione nuova?"*

**Alex:** "Legno e ferro insieme. Una città di mercanti che impara a costruire."

Potevi anche non dirlo, quel «meno di un'ora».

Il calafato non ha guardato il varo. È già in ginocchio sotto un altro scafo, più indietro.

---

## Il latte prima della città
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il percorso, il carico e il sistema dei clienti sono documentati; questa donna, questa consegna e le battute sono ricostruite."*

Il freddo mi morde le dita. La Bora soffia così forte che devo tenermi a un muretto di sassi. Sono le quattro del mattino, forse prima. Il cielo è nero.

Questa volta Maja è con me. Mission Control ci ha mandati nello stesso istante. Siamo sull'altopiano del Carso, sopra Trieste, alla fine dell'Ottocento.

Nella stalla c'è una lanterna. Una donna munge una mucca, poi l'altra. Il latte fuma nel secchio. Odore di fieno, di stalla, di latte caldo.

Lei versa il latte attraverso un panno di lino bianco e fitto. Il panno trattiene peli e pagliuzze. Poi porta le brocche alla cisterna di pietra e le immerge nell'acqua gelata.

**Maja:** "Perché le raffredda?"

**Donna:** "Il latte esce caldo dalla mucca. Se resta caldo, in città arriva acido. E il latte acido non lo compra nessuno."

Lega un panno bagnato sulla bocca di ogni brocca. Il vento lo asciugherà piano. L'acqua che evapora si porta via un po' di calore: un frigorifero fatto di vento.

Mette le brocche in un cesto largo e piatto. Si annoda un fazzoletto scuro sotto il mento. Sulla testa si appoggia un cuscinetto di stoffa, a forma di ciambella. Poi solleva il cesto e se lo sistema sopra. Tre brocche. Venti, trenta chili. Un carico pesante quanto una buona parte di lei.

Infila in tasca una pietra liscia, scaldata nella cenere del focolare. È per le mani.

**Maja:** "È una *mlekarica*. Una donna del latte. Nei villaggi qui intorno ce ne sono tante."

Partiamo. Il sentiero scende ripido, tutto pietre. Le sue scarpe hanno chiodi sotto la suola e fanno presa sulla roccia bagnata. Io scivolo due volte.

Guardo come cammina. Non salta. Fa passi corti, con le ginocchia un po' piegate. La testa resta dritta, sempre. Le brocche non si muovono.

**Maja:** "Perché parte così presto?"

**Donna:** "In città fanno colazione alle sette. Se arrivo tardi, domani il latte lo comprano da un'altra."

Maja scrive. Io guardo il collo della donna, dritto sotto il peso. Mi fa male solo a guardarlo.

Secondo le fonti, sono da sei a dodici chilometri, a seconda del villaggio. Più di trecento metri di discesa. Quando arriviamo a Trieste, il cielo è grigio chiaro.

La donna si ferma davanti a un portone. Una serva scende con una brocca vuota. La donna versa il latte, con attenzione.

Aspetto le monete. Nei film si paga sempre subito.

Invece la donna tira fuori un libretto consumato. Ci segna qualcosa. La serva risale le scale.

**Alex:** "E i soldi?"

**Donna:** "A fine settimana. Certe famiglie pagano a fine mese."

**Alex:** "E se non pagano?"

**Donna:** "Pagano. Sono i miei clienti. Da anni."

Resto lì a fissare il portone, come se una moneta dovesse ancora cadere. Quando mi giro, la donna è già in fondo alla strada.

**Maja:** "Alex! Ha un'altra casa, e poi un'altra. Non è una vendita. È un giro fisso!"

Corro. La raggiungo all'angolo, senza fiato. Maja mi mostra il taccuino. Ha copiato i segni del libretto: righe, numeri, case. Gli stessi clienti, ogni giorno.

**Maja:** "La città la aspetta. Senza di lei, niente colazione. Perché nessuno lo racconta mai? Nei registri è solo una venditrice di latte."

**Alex:** "Però non è solo un pezzo del giro. Hai visto chi tiene il libretto? I soldi li prende lei. E li porta a casa lei."

Maja si ferma. Ci pensa. Poi fa sì con la testa, una volta sola.

All'ultima casa del giro, una signora paga il conto della settimana. Ecco le monete, finalmente. Con quelle la donna entra in una bottega. Compra farina, zucchero, sale. Petrolio per la lucerna, la lampada di casa. Aghi e un rocchetto di filo. Sul Carso gli uomini lavorano la terra, la pietra, a volte il porto. Ma il denaro che arriva con regolarità, in casa, è quello del latte. E lo custodisce lei.

Riprende la salita. Nel cesto, al posto del latte, ci sono la farina e il petrolio. Su una brocca vuota il panno è ancora umido.

---

::: reality-check
### COSA DEVI RICORDARE

1.  Nel sistema di fabbrica le macchine e l'orologio del proprietario regolavano il tempo degli operai.
2.  Il Factory Act del 1833 limitò il lavoro dei minori, ma quattro ispettori non potevano controllare migliaia di fabbriche.
3.  Nel 1840 Trieste era una città di mercanti all'inizio del passaggio all'industria, non una copia di Manchester.
4.  Le *mlekarice* portavano ogni mattina latte fresco dal Carso a Trieste e gestivano un'entrata di denaro regolare per la famiglia.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Inurbamento:** spostamento di molte persone dalle campagne verso le città in cerca di lavoro.
*   **Sistema di fabbrica:** lavoro concentrato in un edificio, con macchine, orari e regole decisi dal proprietario.
*   **Borghesia imprenditoriale:** mercanti, banchieri e proprietari che investono denaro in imprese e officine.
*   **Mlekarica:** donna del latte che dal Carso scendeva a piedi in città per le consegne.
:::

::: documento
### DOCUMENTO: Le operaie e i telai

![Incisione su acciaio intitolata *Power-loom weaving*, cioè «Tessitura con il telaio meccanico». Disegno di Thomas Allom, incisione di James Tingle. Fu pubblicata a Londra nel 1835, nel libro di Edward Baines sulla storia dell'industria del cotone in Gran Bretagna. Mostra l'interno di una tessitura inglese: file di telai, alberi e cinghie sotto il soffitto, operaie al lavoro. È un'immagine del tempo.](immagini/cap9_documento.jpg)

**Guarda bene:** dove stanno le operaie, e in che posizione lavorano? Chi si adatta a chi: le persone alle macchine, o le macchine alle persone?
:::

::: checkpoint
### CHECKPOINT: Da che cosa dipendeva davvero la vita di una città industriale?

Finora hai visto questo. A Manchester l'orologio del padrone regola ogni gesto. A Trieste mercanti e banchieri pagano il cantiere, e gli operai arrivano da fuori. Dal Carso una donna porta il latte in città ogni mattina, prima delle sette.

*   **A.** Anche dal lavoro fuori dalle fabbriche. Campagne, trasporti e venditrici rendevano possibile la vita di ogni giorno in città.
*   **B.** Soprattutto da fabbriche, cantieri e capitali. Senza di loro la città non crescerebbe, e le venditrici non avrebbero nemmeno i clienti.

Scegli A o B. Motiva con una prova presa da una città e una presa dal sentiero, prima di leggere il verdetto.
:::

---

## Debriefing

Il verdetto: regge meglio A.

Chi ha scelto B ha visto bene una cosa. Le fabbriche di Manchester, il porto e i cantieri di Trieste spiegano perché tanta gente arriva in città. È l'inurbamento.

Ma la domanda parlava della vita di una città, cioè di ogni suo giorno. La fabbrica concentra la gente. Non produce il latte, il pane, le uova. E non li porta in città prima delle sette del mattino. Lo fanno le *mlekarice*, le venditrici dell'Istria, chi cammina e chi trasporta. La città vive anche del lavoro che resta fuori dai cancelli.

Una cosa non la sappiamo. Non conosciamo il nome di molte di quelle donne. Per tanto tempo i registri le chiamarono soltanto venditrici di latte.

### Tre tacche sul fazzoletto

**MEMO:** *"La donna e il segno sul fazzoletto appartengono alla famiglia inventata; il lavoro delle mlekarice e i loro strumenti sono documentati."*

Maja entra alla base con la borsa della pallavolo in spalla. Ha un cerotto sul mignolo: un muro preso male in allenamento. Posa la borsa sulla sedia. Poi apre il filmato della discesa.

Ferma l'immagine davanti al portone di Trieste. La donna è china sulla brocca. Il fazzoletto le scivola un poco sulla fronte.

Sul bordo, cucito con filo scuro, c'è il segno. Tre tacche e una croce.

**MEMO:** *"Prima volta su una cosa che una persona indossa. Non su un carico. Non su un attrezzo."*

Alex non dice niente. Aspetta che parli lei.

**Maja:** "A casa il campanello lo chiamavano soltanto così: quello della strada di Trieste. Nessun nome. Mai. Io non voglio una leggenda di famiglia. Voglio sapere chi era."

Alex guarda il fotogramma a lungo. Il filo è storto in un punto, come se chi cuciva avesse avuto freddo alle mani.

**Alex:** "Il segno era suo. Il nome ancora no."

Maja annuisce piano. Tira fuori il campanello d'ottone e lo posa sul tavolo, vicino alla mano di Alex. Stavolta non lo stringe nel pugno.

Sulla lavagna della base la scommessa è sempre la stessa: Maja 1, Alex 0. Nessuno dei due la tocca.

---

E adesso? Le città crescono, e cresce anche chi vuole dire la sua. Nel 1848, perché due popoli vicini scriveranno programmi politici così diversi?

<!-- WORD COUNT: ~3100 -->
<!-- CHECKPOINT OUTCOME: A -->


<div style="page-break-after: always;"></div>

# Capitolo 10 — Il 1848 e la primavera dei popoli

## Briefing

![Nel 1848 la notizia corre da Parigi a Vienna e poi verso quattro programmi diversi.](immagini/cap10_mappa.png)

*L'Europa centrale e l'Italia del Nord nella primavera del 1848. Una freccia va da Parigi a Vienna: la notizia impiega 5-6 giorni. Frecce più corte partono da Vienna verso Milano, Venezia, Trieste e Lubiana. Le terre di lingua slovena sono un'area sfumata, senza un confine di Stato. Nella legenda: una repubblica a Venezia, la guerra a Milano, la fedeltà all'Impero e il porto franco a Trieste, un programma di unione autonoma nelle terre slovene.*

![Da febbraio 1848 ad agosto 1849.](immagini/cap10_linea.png)

*24 febbraio 1848: a Parigi cade il re e nasce la Seconda Repubblica. 13 marzo: rivolta a Vienna, Metternich si dimette. 16-17 marzo: a Trieste nasce la Guardia Nazionale. 18-22 marzo: le Cinque Giornate di Milano. 22 marzo: a Venezia nasce la Repubblica di San Marco. Dal 29 marzo ai primi di aprile: prende forma il programma della Slovenia unita. Da metà maggio a luglio: girano le petizioni. 7 settembre: un decreto dell'imperatore abolisce la servitù dei contadini; la tlaka e le decime finiscono, ma con un indennizzo.*

Mission Control ad Alex e Maja. Si riparte.

L'ultima missione vi ha portato nelle città dell'industria, fino alla fine dell'Ottocento. Ora tornate indietro. Otto anni dopo il varo di Trieste del 1840, è la primavera del 1848.

In pochi mesi l'Europa cambia faccia. Studenti, cittadini, lavoratori e popoli vogliono entrare nella politica. Molti per la prima volta.

**Domanda guida:** perché nel 1848 i movimenti italiano e sloveno, così vicini, scrivono programmi politici tanto diversi?

Sul tuo libro di storia è il capitolo sui moti del 1848 e sulla prima guerra d'indipendenza. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Nel 1846 e nel 1847 i raccolti vanno male. Il pane costa il doppio, le fabbriche chiudono, la gente resta senza lavoro. Poi a Parigi scoppia una rivoluzione. La notizia corre per l'Europa. I governi tremano e la censura si indebolisce. I popoli chiedono libertà e nazione. Dunque popoli vicini dovrebbero chiedere quasi la stessa cosa.

Una catena pulita. Eppure qualcosa non torna. Venezia, Trieste e i promotori sloveni partono dalla stessa primavera. Ma non scelgono lo stesso rapporto con l'Impero austriaco.

Il primo salto lo fate insieme. Il secondo è di Alex. L'ultimo è di Maja.

*   **Il foglio nella fodera.** Vienna, 13 marzo 1848. Racconta Maja.
*   **La coccarda che non diventa tricolore.** Trieste, fine maggio 1848. Racconta Alex.
*   **Un regno su un foglio.** Da Lubiana a una parrocchia della Carniola, maggio 1848. Racconta Maja.

---

## Il foglio nella fodera
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"La folla, le richieste e le concessioni sono documentate. Il corriere che seguiamo e le sue battute sono ricostruiti."*

L'aria di marzo è fredda. Ma qui nessuno ha freddo. Siamo in migliaia, stretti in una via di palazzi alti. Il fiato di tutti sale in nuvole bianche.

Il selciato è di pietra chiara. Gli scarponi ferrati battono e scivolano. Molti ragazzi portano cappotti di loden scuro e cappelli di feltro a tesa larga. Sono studenti dell'università.

Alex è accanto a me. Mission Control ci ha fatti saltare nello stesso istante, nello stesso punto. Lui però guarda da un'altra parte.

**Alex:** "Quello lì. Con gli stivali pieni di fango."

È un uomo magro, con una sacca di cuoio a tracolla. Ha gli stivali grigi di polvere fino al ginocchio. Tira fuori dalla giacca un foglio piccolo, piegato in quattro. Lo passa a uno studente. Lo studente lo passa a un altro.

**Alex:** "Come l'ha portato fin qui?"

**Il corriere:** "Nella fodera. I fogli piccoli e sottili non si vedono. Le guardie frugano nei bauli, non nelle cuciture."

Il foglio viene da Parigi. Racconta la caduta del re e la nascita di una repubblica. Da Parigi a Vienna una notizia così impiega cinque o sei giorni. Cavalli, carrozze di posta, qualche tratto di treno. Nessun filo che porta le parole in un attimo.

Davanti a noi c'è il palazzo dove oggi si riuniscono i nobili e i notabili della regione. Loro sono dentro e discutono. Noi siamo fuori, nel cortile e nella strada.

Un uomo sale su un gradino e legge ad alta voce. È il discorso di un deputato ungherese, fatto dieci giorni fa in un'altra città. Lo legge in tedesco, tradotto.

Ascolto bene. Un ungherese parla contro il governo assoluto. Un viennese lo traduce. E la folla applaude in tedesco.

**Maja:** "Hai sentito? Le idee di un ungherese, nella lingua di Vienna. Chi ha scelto le parole della traduzione?"

**Alex:** "Maja, è semplice. A Parigi hanno cacciato il re. Qui vogliono cacciare Metternich. È la stessa rivoluzione di Parigi. Si è copiata."

Klemens von Metternich ha settantaquattro anni. È il cancelliere, il capo del governo dell'imperatore. Per gli studenti, il suo nome vuol dire censura.

Non faccio ad Alex una lezione. Gli chiedo solo una cosa.

**Maja:** "Allora ascolta. Dimmi due cose che chiedono."

Alex sbuffa. Poi tende l'orecchio.

Uno studente grida: "Libertà di stampa!" Un altro: "Una costituzione!" Più in là c'è un uomo venuto dai sobborghi, con le mani nere di lavoro. Non grida niente di tutto questo. Dice soltanto, a un vicino: "Il pane costa il doppio. In fabbrica non c'è più posto."

**Alex:** "Libertà di stampa. E... pane."

**Maja:** "Stessa strada. Stesso giorno. Due domande diverse."

Alex non risponde. Cerca di nuovo il corriere, ma è già sparito tra la folla.

Poi arrivano i soldati. Un ordine secco, poi gli spari. Un vetro si rompe a un piano basso. I pezzi tintinnano sulla pietra. La gente scappa in tutte le direzioni. Io finisco schiacciata contro un portone.

Quando la strada si svuota, sul selciato resta una scarpa. Una sola. Nessuno torna a prenderla. Le fonti contano cinque morti nel cortile e nelle vie vicine.

La sera arriva la notizia. Metternich si è dimesso. Domani lascerà Vienna di nascosto, in una carrozza chiusa. Nei due giorni dopo l'imperatore toglierà la censura e prometterà una costituzione. La prometterà. Non è ancora scritta.

Alex scrive nel rapporto per la base: *Una scintilla, un programma.*

La risposta arriva subito.

**Mission Control:** "Frase non accettata. Da verificare a Trieste e nelle terre slovene."

Alex chiude il quaderno. Sul selciato la scarpa è ancora lì.

---

## La coccarda che non diventa tricolore
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il blocco, la Guardia e le misure sul pane sono documentati. Il milite e il facchino che incontriamo sono ricostruiti."*

Il molo sa di caffè. Non quello della moka di casa. Caffè crudo, verde, chiuso in sacchi di juta. Dietro le porte dei magazzini ci sono botti d'olio e balle di tabacco. Sulle porte pendono i piombi della dogana. L'odore è così forte che lo sento in bocca.

E poi le voci. Un mercante parla in dialetto triestino. Un carrettiere del Carso risponde in sloveno. Due uomini contano soldi in greco. Un impiegato del Lloyd Austriaco, la grande compagnia delle navi a vapore, dà ordini in tedesco. Quattro lingue sullo stesso pezzo di banchina.

Siamo a Trieste, alla fine di maggio del 1848. Mi aspetto bandiere tricolori. Milano si è ribellata. Venezia ha proclamato una repubblica. Il re di Sardegna ha dichiarato guerra all'Austria. Qui i mercanti parlano un dialetto veneto, simile a quello di Venezia. Quindi, penso, sarà tutto verde, bianco e rosso.

Invece vedo giubbe scure. E cappelli rigidi, alti come tubi di stufa, di feltro nero con la visiera lucida. Si chiamano *tschako*. Davanti c'è una coccarda bianca e rossa. Di verde, niente.

È la Guardia Nazionale, nata a marzo. Sono cittadini volontari, non soldati venuti da Vienna. Un milite fa la guardia davanti a un magazzino. Alla cintura ha una borsa di cuoio per le cartucce e una daga corta con il manico d'ottone.

**Alex:** "Bianco e rosso? Pensavo che qui steste con Venezia."

**Il milite:** "Bianco e rosso sono i colori di Trieste. L'alabarda di San Giusto. Noi difendiamo la città e questi magazzini."

**Alex:** "Da chi?"

**Il milite:** "Da chiunque voglia saccheggiarli. A marzo qualcuno ha portato coccarde tricolori al caffè. Le abbiamo tolte. Questo porto vive del grande mercato dell'Impero. Le merci sbarcano qui e salgono fino a Vienna, in Boemia, in Ungheria."

**Alex:** "Quindi niente riforme?"

**Il milite:** "Riforme, sì. Vogliamo un consiglio eletto dai cittadini, come una volta. Vogliamo governare la nostra città. Ma con l'Impero, non contro."

Guardo il mare. E capisco perché sul molo tutti parlano e nessuno scarica.

Al largo ci sono navi da guerra, ferme. È la flotta dell'ammiraglio Giuseppe Albini, del Regno di Sardegna. Con lui ci sono navi di Napoli e di Venezia. Dal 23 maggio bloccano il porto.

Vicino al milite c'è un facchino. Spalle larghe, mani vuote. Non ha niente da scaricare.

**Il facchino:** "Da quando ci sono quelle navi, non entra più niente. Le navi del Lloyd restano ferme. Io scarico sacchi da quando ero ragazzo. Adesso sto qui a guardare l'acqua. E la farina costa il doppio."

Migliaia di facchini, scaricatori e marinai sono rimasti senza lavoro da un giorno all'altro. Per lui Venezia non è una sorella lontana. È la flotta che gli ha tolto il lavoro.

Io però guardo ancora la coccarda del milite. E la frase mi scappa.

**Alex:** "Insomma, avete paura. Fate i servi di Vienna."

Il milite stringe le labbra. Non risponde. Parla il facchino.

**Il facchino:** "Tu non hai mai saltato un pasto, vero?"

Si gira e se ne va. Non mi dice il suo nome. Io non gliel'ho nemmeno chiesto.

Lo seguo con gli occhi. Va verso una bottega in fondo alla strada. Lì c'è una fila lunga e silenziosa.

Il Comune ha preso la farina dei mulini della città. I fornai possono fare un solo tipo di pane, di frumento e segale. Si vende a un prezzo fissato dal Comune. Ma solo a chi ha un contrassegno con il proprio nome. Lo danno i capi della Guardia, rione per rione.

Rimetto insieme i pezzi. Il molo vuoto. La fila. Le parole del milite sul mercato dell'Impero. Forse non era paura. Forse era un conto: senza navi e senza Impero, qui non si mangia.

Il facchino arriva al banco. Apre la mano. Dentro c'è il contrassegno, tutto stropicciato. Sopra c'è scritto il suo nome. Da qui non riesco a leggerlo. È il nome che io non saprò mai.

---

## Un regno su un foglio
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Il programma, i materiali e i modi di diffusione sono documentati. Questa stanza, il copista, il carrettiere e i dialoghi sono ricostruiti."*

L'inchiostro non è nero. È bruno, quasi viola. Lo fanno con le galle della quercia e un sale di ferro. Dove la penna si ferma, lascia una macchia scura.

La penna è d'oca e raschia sulla carta. È carta spessa, fatta di stracci. Se la alzo verso la finestra, vedo un disegno chiaro dentro la carta: la filigrana, il marchio della cartiera.

Siamo a Lubiana, nel maggio del 1848. In una stanza vicino alla chiesa, un seminarista copia un testo. È giovane, con la tonaca lisa ai gomiti. Prima di scrivere traccia righe sottili a matita. Servono ad allineare le firme.

**Maja:** "Che cosa stai copiando?"

**Il seminarista:** "Una supplica a Sua Maestà l'Imperatore. Per la Slovenia unita."

*Zedinjena Slovenija*, la Slovenia unita. Il programma chiede tre cose. Primo: unire tutte le terre dove si parla sloveno, che oggi sono divise tra sei province. Secondo: dare a queste terre una Dieta comune, cioè un'assemblea che faccia le sue leggi. Terzo: rendere lo sloveno pari al tedesco nelle scuole, nei tribunali e negli uffici.

**Maja:** "Unirle e staccarle dall'Austria?"

**Il seminarista:** "No. Restano sotto l'imperatore. Un regno dentro l'Impero."

Il tedesco è la lingua dei tribunali più alti, dei ginnasi e dell'università. Lo sloveno non è vietato. Ma resta nelle scuole di campagna e in chiesa. Davanti a un giudice importante, si parla tedesco.

**Maja:** "Chi l'ha scritto, questo programma?"

**Il seminarista:** "Un prete della Carinzia, Matija Majar, è stato tra i primi. Ma anche gli studenti di Vienna hanno scritto il loro. E qui a Lubiana se ne discute da settimane. È nato in tanti posti, quasi insieme."

Il seminarista arrotola i fogli e li infila in un tubo di latta. Altri fogli li avvolge nella tela cerata, così la pioggia non li rovina. Sul primo foglio il parroco ha messo il sigillo della parrocchia, in ceralacca rossa. L'ha scaldata sulla fiamma di una candela di sego. L'odore di grasso bruciato resta nella stanza.

**Il seminarista:** "Con il sigillo e la parola 'supplica', i gendarmi non lo strappano. È una preghiera all'imperatore, non un volantino."

Fuori aspetta un carrettiere. Mette il tubo sul carro, sotto una balla di fieno. Salgo anch'io.

Il carro sobbalza sulla strada bianca. Il carrettiere parla poco. Ogni tanto allunga una mano sotto il fieno e tocca il tubo, per sentire se c'è ancora.

Nella casa del parroco di un villaggio, il foglio si riempie piano. Il parroco firma per primo. Poi il maestro, il mugnaio, l'oste. Firme ordinate, sulle righe a matita.

Entra il sindaco del villaggio. Firma una volta sola. Accanto scrive: *a nome di tutta la parrocchia*.

Poi tocca ai contadini. Qui la grande maggioranza non sa scrivere. Un uomo si toglie il cappello. Prende la penna come un attrezzo pesante. Traccia tre croci. Il maestro scrive accanto il suo nome e conferma che sono sue.

Guardo il foglio. Tante firme. La frase mi esce da sola, ad alta voce.

**Maja:** "Ecco la voce del popolo sloveno!"

Il parroco sorride. L'uomo delle croci, invece, non se ne va. Gira il cappello tra le mani.

**Il contadino:** "Signor parroco, questa carta toglie la *tlaka*?"

**Il parroco:** "Chiede una Dieta. E la nostra lingua negli uffici."

**Il contadino:** "La lingua va bene. Ma io devo ancora andare a lavorare per il castello. Gratis."

Il parroco non risponde subito. Il carrettiere, sulla porta, guarda per terra.

Adesso guardo chi c'è nella stanza. Nessuna donna firma. Una sola firma vale per un villaggio intero. E chi traccia le croci non può leggere il testo che sta sopra. La voce del popolo. L'ho detto io, a voce alta, davanti a lui.

Sul tavolo restano due domande. Una è scritta sul foglio: in quale lingua? L'altra no: quanti giorni devo ancora lavorare gratis?

---

::: reality-check
### COSA DEVI RICORDARE

1.  Dopo la crisi del 1846-1847 (raccolti cattivi, pane caro, fabbriche chiuse), nel febbraio 1848 una rivoluzione a Parigi fece cadere il re; la notizia corse in tutta Europa.
2.  A Vienna la rivolta del 13 marzo fece cadere Metternich e costrinse l'imperatore a togliere la censura e a promettere una costituzione.
3.  Milano insorse con le Cinque Giornate, Venezia proclamò una repubblica e il Regno di Sardegna iniziò la prima guerra d'indipendenza; Trieste, però, difese il porto e rimase fedele agli Asburgo.
4.  *Zedinjena Slovenija* chiedeva unione delle terre slovene, una Dieta comune e parità dello sloveno, ma dentro un Impero austriaco riformato.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Costituzione:** legge fondamentale che limita il potere del sovrano e stabilisce i diritti e gli organi dello Stato.
*   **Autonomia:** possibilità di governare alcune materie con istituzioni proprie, restando dentro uno Stato più grande.
*   **Programma nazionale:** insieme di richieste politiche fatte in nome di una comunità che si sente una nazione.
*   ***Zedinjena Slovenija*:** programma del 1848 per unire le terre di lingua slovena in un'unità autonoma dell'Impero austriaco.
:::

::: documento
### DOCUMENTO: Una supplica in due lingue

![Petizione per la Slovenia unita, firmata a Brežice, nella Stiria del sud, il 18 maggio 1848: la prima delle due pagine. Il testo è stampato due volte, in sloveno a sinistra e in tedesco a destra. Sotto ci sono le firme a mano di cittadini, preti e contadini stimati del posto. L'originale è conservato in un archivio di Vienna.](immagini/cap10_documento.jpg)

**Guarda bene:** le due colonne hanno lettere diverse, sloveno a sinistra e tedesco a destra. Se il foglio chiede più spazio per lo sloveno, perché è scritto anche in tedesco?
:::

::: checkpoint
### CHECKPOINT: Perché i movimenti italiano e sloveno scrissero programmi diversi nella stessa primavera?

Finora hai visto questo. Venezia rompe con l'Austria e diventa repubblica. Trieste protegge il porto e il mercato dell'Impero. Il programma sloveno vuole unire terre e lingua, ma dentro l'Impero.

*   **A.** Soprattutto perché avevano obiettivi nazionali diversi. Gli insorti italiani volevano uscire dal dominio austriaco. I promotori sloveni volevano unirsi e ottenere autonomia dentro un Impero riformato.
*   **B.** Soprattutto perché vivevano condizioni concrete diverse. Nelle città italiane c'erano la guerra e un governo straniero. A Trieste c'erano il porto e il mercato dell'Impero. Nelle terre slovene c'erano province divise e una lingua tenuta ai margini.

Scegli A o B. Motiva con una prova presa da Trieste e una presa dal villaggio dove si firma la supplica, prima di leggere il verdetto.
:::

---

## Debriefing

Il verdetto: nessuna delle due basta da sola.

A da sola non regge. Guarda Trieste. Sul molo molti parlano italiano, come a Venezia. Eppure la Guardia toglie le coccarde tricolori e difende il porto dell'Impero. Senza navi, lì non si mangia: le condizioni contano.

Anche B da sola non regge. Guarda la casa del parroco. Il contadino delle tre croci vive nelle stesse province divise del parroco. Parla la sua stessa lingua. Ma chiede un'altra cosa: la fine della *tlaka*. Le condizioni, da sole, non scrivono un programma. Lo scrivono persone con un'idea precisa. A Venezia, una repubblica fuori dall'Impero. Nelle terre slovene, un regno dentro l'Impero.

Vienna, il 13 marzo, apre la stessa finestra per tutti. L'idea dice dove guardare. Le condizioni dicono che cosa è possibile, e che cosa è urgente. Separate, A e B sono due mezze risposte.

Le petizioni mostrano anche un limite. Si stimano circa undicimila firme: una rete politica nuova, ma non un voto di tutto il popolo.

E la *tlaka*? Il 7 settembre una legge firmata dall'imperatore la abolisce. Ma i contadini dovranno pagarne una parte, a rate, per vent'anni.

Una cosa non la sappiamo. Quante persone, dietro una firma collettiva, capivano davvero tutto il progetto?

### Tre croci e un segno

**MEMO:** *"Le croci sulle petizioni sono documentate. Il carrettiere, il foglio di prova e il segno di famiglia sono ricostruiti; non compaiono in alcun documento d'archivio."*

Alla base Maja copia su un quaderno il ritornello di una canzone k-pop. Lettera per lettera, nell'alfabeto coreano. Non sa ancora leggerlo. Sa solo ridisegnare i segni.

Si ferma a metà di una lettera. Riapre un frammento della casa del parroco, rimasto fuori dal reportage. Il carrettiere è vicino alla porta. Prende una penna avanzata e un foglio di scarto. La prova sul bordo, come si prova un attrezzo nuovo.

Traccia tre croci. Poi, sotto, un altro segno. Tre tacche e una croce.

Accartoccia il foglio e lo butta. Nessuno lo conserva.

Maja guarda il suo quaderno. Poi il fotogramma.

**Maja:** "Forse non era il segno di un carico. Era una firma. La firma di chi non sapeva scrivere."

Potrebbe chiamare subito Mission Control. Non lo fa. Il campanello d'ottone è ancora sul tavolo, vicino ad Alex, dove lei lo ha posato. Lo prende e glielo mette in mano.

**Maja:** "Prima di dirlo a qualcuno, confrontalo tu."

Alex gira il campanello verso la luce. Poi ingrandisce il fotogramma: stessa forma. Guarda la mano del carrettiere: la stessa pressione delle tre croci, lo stesso gesto lento.

**Alex:** "Ipotesi forte. Manca ancora un nome."

Maja scrive nel registro due parole sole: *ipotesi forte*. Il campanello resta nella mano di Alex. Lei non glielo chiede indietro.

---

Questa primavera non porta l'unità d'Italia. Quando arriverà davvero, come si vivrà una battaglia sul mare, vista da tre punti diversi?

<!-- WORD COUNT: 3236 (checks.sh, dopo la revisione) -->
<!-- CHECKPOINT OUTCOME: neither -->


<div style="page-break-after: always;"></div>

# Capitolo 11 — Il Risorgimento e la questione adriatica

## Briefing

![L'Adriatico del 1866: la flotta austriaca da Pola a Lissa e il nuovo confine sul Judrio.](immagini/cap11_mappa.png)

*L'Italia e il mare Adriatico nel 1866, con un riquadro sull'Europa centrale. Sono segnati Solferino, Marsala, Torino, Pola, Lissa, Trieste e Lubiana. Una freccia va da Pola, la base della flotta austriaca, fino all'isola di Lissa. Al largo dell'isola ci sono due flotte. Più a nord, una linea segue il torrente Judrio: è il nuovo confine del 1866. A ovest, nel Regno d'Italia, la provincia di Udine e la Slavia Veneta. A est, nell'Impero austriaco, Gorizia e Gradisca, Trieste e l'Istria: il Litorale austriaco.*

![Dal 1859 al 1866.](immagini/cap11_linea.png)

*24 giugno 1859: battaglie di Solferino e San Martino; la guerra porterà la Lombardia, non il Veneto. 11 maggio 1860: 1.089 volontari di Garibaldi sbarcano a Marsala. 17 marzo 1861: Vittorio Emanuele II prende il titolo di re d'Italia. 1863: lo studioso Graziadio Isaia Ascoli propone il nome «Venezia Giulia», per classificare lingue e dialetti. 3 luglio 1866: l'Austria perde contro la Prussia a Sadowa. 20 luglio 1866: battaglia navale di Lissa. 3 ottobre 1866: il Trattato di Vienna dispone la cessione del Veneto, attraverso la Francia. 21-22 ottobre 1866: plebiscito nel Veneto e nel Friuli.*

Mission Control ad Alex e Maja. Si riparte.

L'ultima missione si è chiusa nel 1848. Quella primavera non ha portato l'unità d'Italia. Ora andate avanti di diciotto anni. È l'estate del 1866.

Nel frattempo il Regno d'Italia è nato. Ma Venezia è ancora dell'Impero austriaco. E il nuovo regno è di nuovo in guerra.

**Domanda guida:** come cambia la stessa battaglia se la guardi da una nave italiana, da una nave austriaca e da Lubiana?

Sul tuo libro di storia è il capitolo sull'unità d'Italia e sulla terza guerra d'indipendenza. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Nel 1859 il Regno di Sardegna e la Francia battono l'Austria: arriva la Lombardia. Nel 1860 Garibaldi e i volontari conquistano il Sud. Nel 1861 nasce il Regno d'Italia. Nel 1866 il regno si allea con la Prussia e attacca di nuovo l'Austria. Ha una flotta con più navi e più cannoni. Dovrebbe vincere sul mare e prendersi il Veneto.

Una catena pulita. Eppure qualcosa non torna. Sul mare l'Italia perde. Il Veneto lo ottiene lo stesso. E a bordo delle navi vincitrici, molti non parlano tedesco.

Il primo salto è di Alex. Il secondo è di Maja, ma lo fate insieme. L'ultimo è di nuovo di Alex.

*   **La bandiera che cambia nave.** Acque di Lissa, 20 luglio 1866. Racconta Alex.
*   **Lo stesso urto, dall'altro ponte.** Acque di Lissa, 20 luglio 1866. Racconta Maja.
*   **Una vittoria, due notizie.** Lubiana, estate 1866. Racconta Alex.

---

## La bandiera che cambia nave
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Il cambio di nave, la bandiera di comando che non sale e l'affondamento sono documentati. La posizione di Alex, le battute a bordo e i messaggi tra le navi sono ricostruiti."*

Le bandiere si vedono ancora. Sono strisce di colore appese all'albero, rosse, gialle, blu. Ognuna è un segno. Messe in fila, fanno un ordine.

Fra poco non si vedranno più. Il fumo esce nero dai fumaioli. Sa di carbone bagnato. Si attacca alla gola.

Sono sulla *Re d'Italia*, la nave dell'ammiraglio. È una corazzata: un grande scafo di legno coperto di piastre di ferro. Le piastre sono imbullonate su travi di quercia, spesse come tronchi. Ha le vele, ma va soprattutto a vapore. È dipinta di grigio, come le altre navi italiane.

Io mi sento tranquillo. Ho fatto i conti. Gli italiani hanno più navi e più cannoni degli austriaci. È come una partita già vinta, no? Più roba, più forza.

Accanto a me c'è un segnalatore. È un ragazzo, con le maniche arrotolate. Tiene in mano un fascio di bandiere piegate.

**Alex:** "Quante bandiere servono per un ordine?"

**Il segnalatore:** "Dipende. A volte tre, a volte sei. Le alzo, e le altre navi leggono."

**Alex:** "E se c'è fumo?"

**Il segnalatore:** "Allora c'è la tromba. O il fischio a vapore. Ma un fischio dice poco. Una bandiera dice di più."

Prima della radio, una flotta parla così. Con gli occhi e con le orecchie. Se il fumo copre il mare, la flotta diventa sorda e cieca.

Poi vedo una cosa strana. L'ammiraglio Carlo Pellion di Persano scende in una lancia, una barca a remi. Con lui ci sono gli ufficiali del suo comando. Vanno verso un'altra nave.

È il nuovo ariete corazzato. Ha la prua a punta, fatta per colpire. Ed è l'unica nave con le torri corazzate, che girano con i cannoni dentro. Sembra uscita dal futuro.

Non ci penso due volte. Salto sulla lancia anch'io. Se Persano va lì, la vittoria si farà lì.

Mi giro un attimo. Il segnalatore resta sul ponte della *Re d'Italia*. Ha ancora le bandiere in mano.

**Il segnalatore:** "E il prossimo segnale? Lo leggerete da là?"

Non so che cosa rispondergli. La lancia è già lontana.

Sul nuovo ariete tutto è più stretto e più rumoroso. Il ferro vibra sotto i piedi. Persano dà ordini rapidi. Ma sull'albero non sale nessun segnale chiaro. Nessuno dice alle altre navi: l'ammiraglio adesso è qui.

Un ufficiale guarda col cannocchiale. Poi abbassa la testa.

**L'ufficiale:** "Le altre divisioni ci cercano sulla *Re d'Italia*."

**Alex:** "Ma non è lì. È qui."

**L'ufficiale:** "Tu lo sai. Loro no."

Intanto gli austriaci arrivano. Sono meno navi, ma vengono avanti compatte, come punte di freccia. La linea italiana si apre. In mezzo resta un buco. Le navi italiane rallentano, girano, aspettano un ordine che non arriva.

Poi il fumo copre tutto. Il mare diventa grigio come le navi.

Da lontano vedo la *Re d'Italia*. Non governa più bene. Gira lenta, come un animale ferito.

Una nave nera le viene addosso a tutta forza. La colpisce sul fianco con la prua di ferro. Arriva un boato sordo. Poi un rumore di legno che si spezza, lungo, terribile.

La *Re d'Italia* si piega. In meno di tre minuti scompare sotto l'acqua. Con lei vanno giù centinaia di uomini.

Penso al segnalatore. Alle sue bandiere piegate. Io sono qui, sulla nave più moderna, sano e asciutto. Ho seguito la cosa più nuova. Non la cosa giusta.

Più tardi, lontano, un'altra nave italiana prende fuoco. Il fuoco arriva alle polveri. Esplode.

Sul ponte dell'ariete nessuno parla. Un capitano, da un'altra nave, alza un segnale di domanda. Il nostro ufficiale lo legge ad alta voce.

**L'ufficiale:** "Chiedono: qual è adesso l'ammiraglia?"

Nessuno risponde. Sull'albero, la bandiera di comando non c'è.

---

## Lo stesso urto, dall'altro ponte
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Formazione, colori, lingue di bordo e collisione sono documentati. La posizione dei cronoriporter e i dialoghi sul ponte sono ricostruiti."*

Mission Control ci riporta indietro di pochi minuti. Prima dell'urto.

Questa volta siamo in due, sulla stessa nave. La *Ferdinand Max*, l'ammiraglia austriaca.

Lo scafo è nero. Tutti gli scafi di questa flotta sono neri. Intorno ai fumaioli girano fasce di colore vivo, bianche, gialle, rosse. Ogni colore indica un gruppo di navi.

**Alex:** "Perché li hanno dipinti così?"

**Maja:** "Per riconoscersi nel fumo. Le navi nere sono amiche. Le grigie sono nemiche."

Lo dico perché l'ho appena sentito. Un ordine passa da un ufficiale all'altro: speronare ogni nave grigia. Una regola semplice. Si ricorda anche quando non si vede niente.

Le navi avanzano in tre gruppi a cuneo, uno dietro l'altro. Davanti ci sono le corazzate. Sembrano tre punte di freccia puntate sulla linea italiana.

Sul ponte di comando, scoperto, c'è il contrammiraglio Wilhelm von Tegetthoff. Porta l'uniforme scura della marina, abbottonata fino al collo. Tiene il cannocchiale con una mano. Con l'altra si regge alla ringhiera.

È nato a Maribor, in Stiria. Nel nostro tempo quella città è in Slovenia. E in questa flotta lo sloveno arriva fino in alto: sei dei ventisette comandanti lo parlano, o vengono da famiglie slovene.

Ascolto la nave, prima di guardarla. È la mia abitudine.

Gli ordini scritti sono in tedesco. Sono la lingua dei comandi ufficiali e dei gradi alti. Ma nel lavoro di tutti i giorni si sente un'altra cosa. I marinai si parlano in dialetto veneto, la lingua di mare dell'Adriatico. È una lingua franca: la usa chi ha parlate diverse, per capirsi al lavoro.

Sotto, sento anche parole slovene. E croate. Questi marinai vengono dal Litorale, dall'Istria, dalla Dalmazia, dalle isole. Alcuni dalle valli della Carniola e del Goriziano.

**Maja:** "Ascolta. Parlano veneto. Sono marinai italiani, costretti a combattere per l'Austria."

Alex non guarda me. Guarda un uomo vicino a un cannone. Ha le mani nere di polvere e una medaglietta al collo.

**Alex:** "Gliel'hai chiesto?"

**Maja:** "Cosa?"

**Alex:** "Come si chiama lui. Da dove si sente. Hai sentito una lingua, non una risposta."

Mi brucia. Perché ha ragione. Quella lingua serve a tirare una cima e a girare un cannone. Non dice per chi batte il cuore di chi la parla.

Davanti a noi, il fumo si apre un attimo. Compare una nave grigia, grande, con gli alberi alti. Gira piano, come se non sapesse dove andare.

Alex si irrigidisce.

**Alex:** "È la *Re d'Italia*. Io ero lì sopra. C'era un ragazzo con le bandiere."

Per lui quella non è "la nave nemica". È un ponte dove ha parlato con qualcuno.

Tegetthoff abbassa il cannocchiale. Grida un ordine verso il timone. Non capisco le parole precise nel rumore.

Il timoniere ha le braccia larghe come rami. Gira la ruota doppia con tutto il peso del corpo. Un fischio a vapore taglia l'aria. Poi uno squillo di tromba, secco.

**Un ufficiale:** "A tutta forza!"

La macchina spinge. Il ponte trema. Il fumo è così fitto che la nave grigia sparisce a pochi metri. Poi ricompare, enorme, proprio davanti.

**Alex:** "Maja, tieniti."

Mi aggrappo a una cima. L'urto arriva.

È un boato sordo, che entra nelle ossa. Il ferro trema tutto insieme. Gli artiglieri cadono a terra come birilli. La prua di ferro della *Ferdinand Max* entra nel fianco della *Re d'Italia*. Si sente il legno di quercia che si spezza.

La nave grigia si piega su un lato. L'acqua entra dallo squarcio. In pochi minuti, va giù.

Poi, per un momento, niente. Nessun grido. Nessuna tromba.

Alex è ancora aggrappato alla ringhiera. Guarda il punto dove c'era il ponte della *Re d'Italia*. Sulla schiuma galleggia qualcosa di colorato. Forse una bandiera. Da qui non si capisce.

---

## Una vittoria, due notizie
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Gli articoli, i telegrammi e le due letture politiche sono documentati. Questa discussione nella sala e i suoi partecipanti sono ricostruiti."*

La carta è ruvida sotto le dita. È fatta di stracci, grigiastra. L'inchiostro sa di olio di lino, un odore grasso, quasi di cucina.

Siamo a Lubiana, alla fine di luglio del 1866. Una settimana dopo Lissa. Siamo nella sala di lettura nazionale: un posto dove la gente viene a leggere i giornali e a discutere.

Il tavolo è di noce scuro. Sopra pendono lampade a petrolio. Alle pareti ci sono stendardi bianchi, blu e rossi.

Sul tavolo c'è il principale giornale sloveno: le *Novice*. Lo dirige Janez Bleiweis. Un signore anziano lo tiene aperto con due mani. Legge ad alta voce, piano, come in chiesa.

Il titolo è grande: la battaglia sul mare presso Lissa. L'articolo chiama Tegetthoff "*naš vitez*", nostro cavaliere.

**Il lettore anziano:** "Nostro cavaliere Tegetthoff. Ha salvato le nostre coste."

**Alex:** "Salvate da chi?"

**Il lettore anziano:** "Dalla flotta italiana. Se vinceva, poteva arrivare a Trieste. E in Istria. Lì vive anche la nostra gente. E anche i croati."

Non c'è odio nella sua voce. C'è sollievo. Come chi sente passare un temporale lontano dal suo campo.

Proprio in quel momento suonano le campane. Fuori, dalla chiesa, arriva un canto: è il Te Deum, la preghiera di ringraziamento per la vittoria.

Ecco. Ce l'ho. Il titolo del mio reportage è già fatto: *Lubiana festeggia il suo eroe*.

**Alex:** "Maja, vado a vedere la chiesa!"

Corro fuori. La piazza è piena di gente. Le campane rimbombano nel petto. Faccio il giro, guardo, ascolto. Mi sento un giornalista vero.

Quando rientro, l'aria nella sala è cambiata. Le voci sono più basse. Più tese.

Maja è seduta in fondo al tavolo. Accanto al giornale sloveno adesso c'è un altro foglio. Sono telegrammi in tedesco, arrivati da Vienna.

**Alex:** "Che cosa mi sono perso?"

**Maja:** "La parte che non suona le campane. Leggi qui."

Leggo. Più di due settimane prima di Lissa, l'esercito austriaco ha perso una grande battaglia. È successo a Sadowa, in Boemia, contro la Prussia. Una sconfitta pesantissima.

Un uomo più giovane batte un dito sul telegramma. Ha la giacca stretta e gli occhiali sul naso.

**Il lettore giovane:** "Abbiamo vinto sul mare. Bene. Ma la guerra la decide la Boemia. E noi? Nel 1848 abbiamo chiesto le nostre terre unite. E la nostra lingua nelle scuole e negli uffici. Che cosa ci ha dato questa vittoria?"

**Il lettore anziano:** "La fedeltà all'imperatore ci proteggerà."

**Il lettore giovane:** "Ci ha protetti finora? Se l'Austria cede terre all'Italia, anche villaggi dove si parla sloveno possono passare di là."

Nessuno dei due alza la voce. Ma nessuno dei due cede.

Io butto lì la mia frase.

**Alex:** "Insomma, gli sloveni sono contenti a metà."

**Maja:** "Gli sloveni? In questa stanza ce ne sono due che non sono d'accordo. E fuori ce ne sono migliaia che non hanno letto niente."

Ha ragione. Il giornale dice che cosa pensa chi lo scrive. Non che cosa pensa tutto un popolo.

Il lettore anziano si alza. Piega una copia delle *Novice* con cura, in quattro. La infila nella giacca.

**Alex:** "La porta a casa?"

**Il lettore anziano:** "Al mio villaggio. Domenica, dopo la messa, la leggerò davanti alla chiesa. Nessuno lassù ha i soldi per comprarla. E le parole difficili le dirò come le diciamo noi."

Una sola copia, per un villaggio intero. E una voce che la traduce nel dialetto di casa.

Lui esce. Noi restiamo al tavolo.

Davanti a me ci sono due fogli. Uno parla di una vittoria sul mare. L'altro di una sconfitta nella guerra. Sono sullo stesso tavolo. Sono veri tutti e due.

---

::: reality-check
### COSA DEVI RICORDARE

1.  Nel 1859 il Regno di Sardegna ottenne la Lombardia; il Veneto rimase all'Impero austriaco.
2.  Nel 1860 la spedizione di Garibaldi conquistò il Sud; il 17 marzo 1861 nacque il Regno d'Italia, in continuità con il Regno di Sardegna.
3.  Il 20 luglio 1866 la flotta austriaca vinse a Lissa contro una flotta italiana più numerosa. Fu la prima grande battaglia navale in mare aperto tra intere flotte in cui le corazzate ebbero un ruolo decisivo.
4.  Nel 1866 l'Italia perse anche a Custoza, sulla terraferma. Eppure ottenne il Veneto; Gorizia, Trieste e l'Istria restarono all'Austria.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Risorgimento:** il processo politico e militare che portò alla nascita del Regno d'Italia.
*   **Corazzata:** nave da guerra protetta da piastre di ferro e mossa anche da una macchina a vapore.
*   **Speronamento:** attacco in cui una nave colpisce lo scafo nemico con la prua di ferro, il rostro.
*   **Plebiscito:** voto con cui una popolazione approva o respinge una scelta politica già preparata.
*   **Lingua franca:** lingua usata da persone con parlate diverse per lavorare e capirsi.
:::

::: documento
### DOCUMENTO: L'ammiraglio dipinto

![Anton Romako, *Tegetthoff nella battaglia navale di Lissa II*, circa 1880-1882. Il pittore austriaco lo dipinse molti anni dopo lo scontro, non dal vero. Oggi il quadro è in un museo di Vienna.](immagini/cap11_documento.jpg)

**Guarda bene:** chi sta in alto, al centro del quadro, e chi sta in basso, al timone? E di quale nave, nel quadro, non c'è nessuno?
:::

::: checkpoint
### CHECKPOINT: Che cosa pesò di più nel passaggio del Veneto al Regno d'Italia?

Finora hai visto questo. L'Italia perse a Lissa e a Custoza. L'Austria fu sconfitta dalla Prussia a Sadowa. Il Trattato di Vienna dispose la cessione del Veneto.

Ecco un'ultima prova, nuova. Al plebiscito di ottobre il risultato ufficiale fu quasi unanime. Ma si votava in modo palese, cioè davanti a tutti, e senza una vera alternativa.

*   **A.** Pesò soprattutto il consenso del plebiscito. Il voto diede forza politica all'annessione. E mostrò che la grande maggioranza dei votanti voleva il Regno d'Italia.
*   **B.** Pesò soprattutto la guerra europea, con l'accordo tra i governi. La sconfitta contro la Prussia costrinse l'Austria a cedere il Veneto. Il plebiscito arrivò dopo e confermò una cessione già decisa.

Scegli A o B. Motiva con una prova presa dal capitolo: una scena, la linea del tempo o queste righe. Fallo prima di leggere il verdetto.
:::

---

## Debriefing

Il verdetto è B.

Lissa fermò la flotta italiana e protesse, per il momento, la costa austriaca. Ma non cancellò la sconfitta dell'Impero contro la Prussia. Il Trattato di Vienna, il 3 ottobre, dispose la cessione del Veneto. Il plebiscito del 21 e 22 ottobre la confermò e le diede un consenso pubblico.

A non è sbagliata. Il voto contava: la Francia consegnò il Veneto all'Italia a patto che la popolazione lo approvasse. Ma A non spiega una cosa: perché l'Austria cedette il Veneto dopo aver battuto l'Italia due volte. La risposta sta in Boemia, non nell'Adriatico.

E la stessa battaglia, vista da tre punti? Dalla nave italiana è un comando perso nel fumo. Dalla nave austriaca è un ordine semplice, eseguito da marinai di tante lingue. A Lubiana è un sollievo che fa nascere una domanda.

Una cosa non la sappiamo. Come avrebbe detto la propria appartenenza ognuno di quei marinai?

### Il carro sullo Judrio

**MEMO:** *"Il nuovo confine, i passaggi locali e i carri da lavoro sono documentati. Questo carro, la famiglia e il segno sono ricostruiti."*

Maja arriva alla base dopo un giro in bici. Ha una macchia di grasso della catena su un dito. Non se ne accorge.

Mission Control apre un filmato di controllo. Il nuovo confine sullo Judrio, dopo il trattato. Un torrente tra i sassi, un casello, una guardia.

Arriva un carro. Porta fieno e attrezzi. Il contadino mostra un cartellino di transito locale, quello di chi abitava vicino al nuovo confine. La guardia guarda e fa cenno di passare.

Sul fianco del carro ci sono tre tacche e una croce.

**Maja:** "Eccolo. Il confine ha diviso la mia famiglia. Metà di qua, metà di là."

Lo dice in fretta, con gli occhi accesi. Alex ha in mano il campanello d'ottone. Non lo suona.

**Alex:** "Che cosa potrebbe smentirti?"

Maja apre la bocca. Poi guarda di nuovo il filmato. Il carro passa il torrente in regola. Dall'altra parte, il contadino scarica il fieno e si mette a lavorare.

**Maja:** "Che passano. Avanti e indietro. Il confine taglia i campi, magari i mercati. Non è detto che abbia tagliato proprio loro."

Non scrive niente nel registro. Lascia l'ipotesi così, a voce, aperta.

Alex non segna nessun punto per la scommessa. Neanche lei.

Insieme mandano a Mission Control una sola richiesta per l'ultima missione: un foglio con un nome scritto in lettere, accanto al segno.

---

Perché un canale scavato in Egitto renderà più importante una ferrovia che attraversa la Carniola e arriva a Trieste?

<!-- WORD COUNT: ~3150 -->
<!-- CHECKPOINT OUTCOME: B -->


<div style="page-break-after: always;"></div>

# Capitolo 12 — La porta d'Oriente

## Briefing

![La rotta di Suez e la ferrovia da Vienna a Trieste, a confronto con il giro dell'Africa.](immagini/cap12_mappa.png)

*Dall'Europa centrale all'Oceano Indiano. Una linea nera segue la Ferrovia meridionale: 577 chilometri da Vienna a Trieste, passando per il Semmering, Lubiana, Borovnica e Postumia. Da Trieste partono due rotte per Bombay, oggi Mumbai. Una passa dal Canale di Suez, tra Port Said e Suez. L'altra gira tutta l'Africa, fino al Capo di Buona Speranza. Trieste e Lubiana stanno nella stessa metà austriaca dell'Austria-Ungheria: tra loro non c'è nessun confine.*

![Dal 1854 al 1891.](immagini/cap12_linea.png)

*17 luglio 1854: apre al traffico regolare la ferrovia del Semmering. 27 luglio 1857: il tratto Lubiana-Trieste completa il collegamento in treno con Vienna. 25 aprile 1859: iniziano i lavori del Canale di Suez, presso la futura Port Said. 17 novembre 1869: il canale viene inaugurato. Novembre 1875: la Gran Bretagna compra il 44% delle azioni del chedivè, il governatore dell'Egitto; non compra il territorio né tutto il canale. Settembre 1882: l'esercito britannico occupa l'Egitto e controlla di fatto la rotta. 1883: a Trieste finisce la prima grande fase di moli e magazzini del Porto Nuovo. 1° ottobre 1891: l'Austria-Ungheria adotta l'ora dell'Europa centrale.*

Mission Control ad Alex e Maja. Ultimo salto.

La missione scorsa si è chiusa nel 1866, sul nuovo confine dello Judrio. Un anno dopo, nel 1867, l'Impero austriaco diventa Austria-Ungheria: un impero fatto di due metà. Le tre missioni di oggi vanno dal 1869 al 1890.

Ma guardate la linea del tempo: comincia prima, nel 1854.

**Domanda guida:** perché un canale scavato in Egitto rende importante una ferrovia che attraversa la Carniola?

Sul tuo libro di storia è il capitolo sulla seconda rivoluzione industriale, sulle ferrovie e sull'imperialismo. Qui lo guardiamo da vicino.

Il manuale propone questa catena. Nel 1869 apre il Canale di Suez. La rotta tra Asia ed Europa si accorcia. Più piroscafi arrivano a Trieste. La ferrovia porta le merci attraverso la Carniola, fino a Vienna. Il porto e le città dell'entroterra diventano subito più importanti.

Dopo l'apertura del canale, giornali e guide cominciano a chiamare Trieste "porta d'Oriente". È uno slogan, una frase da pubblicità. Non è un titolo ufficiale.

E nella catena qualcosa non torna. Il treno arriva a Trieste dodici anni prima del canale.

L'ultimo salto lo fate insieme.

*   **La strada d'acqua ha sete.** Istmo di Suez, autunno 1869. Racconta Maja.
*   **Il porto che doveva essere pronto.** Trieste, 1883. Racconta Alex.
*   **La balla che non si ferma.** Stazione merci di Lubiana, 1890. Racconta Maja.

---

## La strada d'acqua ha sete
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Il lavoro coatto, le draghe e il problema dell'acqua sono documentati. Questo lavoratore, il suo turno e le sue battute sono ricostruiti."*

La sabbia è dappertutto. È fine come farina. Mi entra negli occhi, tra i denti, dentro il colletto.

Entra anche nelle macchine. Un uomo pulisce un ingranaggio con uno straccio. Dopo un minuto la sabbia è di nuovo lì.

Davanti a me c'è un fosso lunghissimo, pieno d'acqua grigia. Sopra galleggia una barca di ferro con un camino che fuma. È una draga a vapore. Una catena di tazze di metallo scende sott'acqua e risale piena. Le tazze rovesciano fango grigio-bluastro in uno scivolo di latta, lungo decine di metri. Il fango scivola fino all'argine, sopra il deserto.

Il rumore è un tuono che non finisce mai. Nel fango brillano conchiglie fossili, bianche e dure.

Questo fosso è il Canale di Suez. Fra poche settimane lo apriranno alle navi.

Sulla draga gridano in francese. Qualcuno risponde in greco, qualcun altro in italiano. Io ascolto sempre le lingue, prima di tutto. Qui ce ne sono tante. Ma sulla draga l'arabo non lo sento.

Lo sento a terra. Un uomo spinge una carriola di carbone verso la caldaia. Ha i piedi nudi, crepati dal sale. Si ferma a bere da una brocca e fa una smorfia.

**Maja:** "È cattiva?"

**Lavoratore:** "È calda. Ma è acqua del Nilo. Arriva da là."

Indica un altro fosso, più stretto e lontano. È un canale d'acqua dolce. L'hanno scavato anni fa, solo per bere.

**Lavoratore:** "Prima era peggio. L'acqua arrivava sui cammelli, giorno e notte. Otri di pelle di capra, barilotti di legno. Oppure veniva dalla macchina di Port Said, quella che toglie il sale al mare. Calda, e sapeva di ferro."

Mi passa la brocca. Bevo un sorso e provo a immaginare l'acqua di prima. Come leccare una chiave.

Ecco la cosa strana. Per scavare una strada d'acqua nel deserto, prima hanno dovuto portarci l'acqua.

**Maja:** "Chi decide tutto questo? Il fosso, i turni, l'acqua?"

**Lavoratore:** "La Compagnia del canale. E il chedivè, al Cairo, che dà il permesso."

Mi racconta dei primi anni. Allora il governo d'Egitto mandava gli uomini dai villaggi, a forza. Decine di migliaia di contadini alla volta. Arrivavano, scavavano a mano, tornavano a casa. Poi ne arrivavano altri. Si chiamava *corvée*: lavoro obbligatorio, quasi senza paga.

Perché nessuno lo racconta mai? Alla festa ci saranno le navi, le bandiere, gli imperatori. Gli uomini dei villaggi no. Gli chiedo come si chiama. Lui guarda la draga e non risponde.

**Lavoratore:** "Io sono venuto la prima volta così. Con gli uomini del mio villaggio."

**Maja:** "E poi?"

**Lavoratore:** "Poi il lavoro forzato è finito. E sono arrivate loro."

Indica la draga. Guardo le tazze che salgono e scendono, e mi sembra di capire.

**Maja:** "Quindi le macchine vi hanno liberati."

Lui ride, ma non è una risata allegra.

**Lavoratore:** "Mi hanno liberato dalla pala. Non dal sole. Adesso spingo carbone per una paga. Il turno è lungo uguale. E quando arrivano le febbri, arrivano qui a terra. Non sopra la draga."

Sento le guance calde, e non è il sole. Ho deciso troppo in fretta. Ho visto una macchina e ho pensato: libertà.

La mia domanda era: *uomini o macchine?* Adesso è un'altra: *chi controlla uomini, acqua e macchine?*

Poi gli chiedo delle chiuse, le porte d'acqua che alzano e abbassano le barche nei canali. Lui scuote la testa.

**Lavoratore:** "Qui non servono. Il mare di là e il mare di qua sono quasi alla stessa altezza. L'acqua passa e basta."

Il primo piroscafo passerà dove adesso c'è questo fango.

**Maja:** "Ci sarai anche tu, alla festa?"

Lui alza le spalle e riprende la carriola.

Guardo il fosso. Da Trieste a Bombay, una nave farà meno della metà della strada di prima.

Ma chi ha pagato il taglio?

---

## Il porto che doveva essere pronto
<span class="byline">Cronaca di Alex</span>

**MEMO:** *"Date, magazzini e sistema delle due chiavi sono documentati. Questo mercante, il doganiere e la balla che seguiremo sono ricostruiti."*

Il naso arriva prima degli occhi. Caffè crudo, verde, che lascia nell'aria una polvere amara. Poi pece calda, quella che si spalma sugli scafi. Fumo di carbone da un rimorchiatore. E salsedine, con chiazze d'olio scuro attorno alle bitte di ferro.

Sono a Trieste, nel 1883. Ho un piano semplice. Suez ha aperto nel 1869, quindi qui è esploso tutto da quattordici anni. Mi aspetto un porto da film: navi in fila fino all'orizzonte, gru che girano come in un formicaio.

Invece vedo muratori. Un molo è finito, quello accanto ha ancora le impalcature. Una gru a vapore solleva blocchi di pietra. Un'altra la girano a mano, con una manovella.

**MEMO:** *"Lavori iniziati nel 1868. Primi moli in uso dal 1877. Prima grande fase finita quest'anno."*

Grazie, MEMO. Arrivi sempre quando ho torto. Quindici anni di cantiere: il canale era aperto, ma il porto non era pronto.

Davanti a un magazzino alto, di pietra e mattoni, aspettano due uomini. Uno ha un cappotto buono e un registro sotto il braccio: il mercante. L'altro ha divisa e berretto: il doganiere. Ognuno tiene in mano una chiave.

**Alex:** "Perché servite in due per aprire una porta sola?"

Il doganiere non risponde. Infila la sua chiave nella toppa di sinistra e la gira. Poi aspetta. Il mercante infila la sua nella toppa di destra. Solo allora la porta di ferro si muove.

Ok, capito. Da solo, nessuno dei due può portare fuori qualcosa di nascosto.

Dentro fa fresco. Il pavimento è alto, più su del molo. Sotto, da piccole aperture, passa aria. Così l'umidità del mare non sale nei sacchi. Il caffè resta asciutto, il cotone non ammuffisce.

Tra le balle ce n'è una con un marchio nero: tre lettere e un numero. Il mercante la indica a due facchini.

**Mercante:** "Quella va al treno. Oggi."

**Alex:** "Perché tanta fretta? È già arrivata, no?"

**Mercante:** "Arrivata? Una merce ferma qui non è arrivata da nessuna parte. Arriva quando qualcuno la compra, a Vienna o più su."

I facchini caricano la balla su un carretto a due ruote ed escono. Io resto indietro un attimo, a guardare le porte di ferro. Errore.

Quando esco, il carretto è sparito tra decine di altri carretti. Fermo un ragazzo con una corda sulla spalla.

**Alex:** "Scusa, dove sono i binari del Porto Vecchio?"

Mi guarda come se venissi dalla luna.

**Ragazzo:** "Porto Vecchio? Qui di vecchio non c'è niente. È tutto appena fatto."

E se ne va.

Allora capisco. "Porto Vecchio" è il nome di oggi. L'ho imparato in gita, con la classe. Ma qui nessuno l'ha mai sentito. Ho usato una parola del futuro, e ho perso la balla.

Torno al magazzino. Il mercante sospira e apre il registro. Mi mostra la riga: il marchio, il numero della balla, il peso. Poi mi dà una copia del foglio di carico, con il timbro della dogana.

Con quel foglio cerco tra i carri, uno per uno. Leggo i marchi neri sulla tela. Il sole picchia sulla pietra nuova del molo. Alla fine la trovo. È già su un vagone, accanto ai binari che entrano fin dentro il porto.

**Alex:** "Trovata! Stava per partire senza di me."

**Facchino:** "La balla non aspetta nessuno, ragazzo."

Ecco il trucco. La nave porta la balla fino al molo. Il magazzino la protegge. Il binario la porta via. Se manca un pezzo, la balla resta ferma, come ha detto il mercante.

Il vagone parte con uno strattone. Io alzo gli occhi verso la scritta sopra il cancello.

Non dice Porto Vecchio. Dice *Porto Nuovo*.

---

## La balla che non si ferma
<span class="byline">Cronaca di Maja</span>

**MEMO:** *"Merci, sosta tecnica, sigilli e lettere di vettura sono documentati. Questa balla, gli addetti e il dialogo tra i cronoriporter sono ricostruiti."*

Appoggio la mano sulla balla. La tela di iuta è ruvida e unta, come una corda vecchia. I cerchi di ferro sono arrugginiti. Si alza una polvere fine che mi gratta la gola. Tossisco.

Sulla tela ci sono lettere nere, dipinte con una mascherina. E il timbro rosso della dogana.

Siamo alla stazione merci di Lubiana, nel 1890. Alex è accanto a me. Mission Control ci ha mandati insieme, nello stesso minuto.

Il vagone è arrivato da Trieste. Sta sui binari della Ferrovia meridionale, la linea tra Trieste e Vienna. Dentro ci sono balle di cotone grezzo e sacchi di caffè crudo.

**Alex:** "Guarda il timbro. Viene dal porto, e prima ancora dall'Egitto o da Bombay. Lubiana è diventata un grande mercato di merci coloniali!"

Io non guardo il timbro. Guardo la porta del vagone. È chiusa da una stanga d'acciaio. Un filo passa negli anelli ed è stretto dentro un dischetto di piombo. Sul piombo c'è un'aquila con due teste.

Accanto, inchiodata al vagone, c'è una busta di tela cerata. Un ferroviere la apre e tira fuori la lettera di vettura. È stampata in tedesco.

**Maja:** "Che cosa fate qui con questo vagone?"

**Ferroviere:** "Prima controllo il sigillo. Se è graffiato o tagliato, il vagone non riparte. E la compagnia paga tutta la merce."

**Maja:** "E poi?"

**Ferroviere:** "Poi la locomotiva prende acqua e carbone. Cambiano macchinista e fuochista. Attacchiamo due carri di legname e uno di carbone. E via, verso Vienna."

Il nuovo fuochista sale con la pala già in mano. Sull'ultimo carro un frenatore sta all'aperto, con la mano sulla manovella del freno. Leggo la lettera di vettura sopra la spalla del ferroviere. Marchio, numero delle balle, peso, sigilli. Destinazione: quasi tutto più a nord.

**Maja:** "Visto? Qui nessuno compra niente. Lubiana è una sosta tecnica. Acqua, carbone, controlli."

**Alex:** "Ok, ok. Niente grande mercato."

Lui ha sbagliato, e io mi sento brava. Troppo brava. Perché aggiungo:

**Maja:** "Allora qui non cambia niente. Il cotone passa e basta."

Alex non risponde subito. Indica il fumo dall'altra parte dei binari.

**Alex:** "E quelle?"

Sono le officine della ferrovia. Ci lavorano centinaia di meccanici e calderai. Riparano le locomotive che passano di qui. Poi Alex prende la lettera di vettura e scorre col dito fino in fondo.

**Alex:** "E questa riga?"

Alcune balle non vanno a Vienna. Scendono prima, a Litija, poco più avanti sulla linea. Lì dal 1886 c'è la Predilnica Litija, una filanda della Carniola. Trasforma il cotone grezzo in filo.

**Maja:** "Allora non è solo un passaggio."

**Alex:** "E non è neanche un grande mercato. Abbiamo esagerato tutti e due."

Il ferroviere ci guarda e scuote la testa.

**Ferroviere:** "Mio padre portava la roba sui carri, con i cavalli. Da Trieste a Vienna, due settimane e più. Poi è arrivato il treno, e i carri sono spariti."

La linea fino a Trieste c'è dal 1857. Da allora porta un traffico di merci in rapida crescita.

Il ferroviere guarda l'orologio della stazione. Segna l'ora di Vienna, quella dei treni. In città, i campanili segnano l'ora di Lubiana. Tra le due ci sono alcuni minuti di differenza.

**Alex:** "Quindi qui ci sono due ore diverse nello stesso momento?"

**Ferroviere:** "Una per la città, una per i treni. Per me conta quella dei treni."

Apro il taccuino. Alex legge sopra la mia spalla. Cancelliamo insieme due parole: *grande mercato*, *luogo inutile*. Al loro posto scrivo: *nodo di lavoro su una rete*. Nessuno dei due dice chi ha vinto.

Un fischio. Il ferroviere richiude la busta di tela cerata e dà un colpo al vagone.

Il dischetto di piombo dondola sulla porta. Il vagone riparte verso Litija, e poi verso Vienna.

---

::: reality-check
### COSA DEVI RICORDARE

1.  La seconda rivoluzione industriale, dal 1870 circa, è anche l'età delle reti: piroscafi, porti e ferrovie collegati tra loro.
2.  La Ferrovia meridionale collegò Vienna, Lubiana e Trieste nel 1857, dodici anni prima dell'apertura di Suez.
3.  Il Canale di Suez aprì nel 1869, senza chiuse, e rese molto più breve la rotta tra Trieste e Bombay.
4.  A Trieste i moli e i magazzini del Porto Nuovo si costruirono dal 1868 al 1883, e i traffici crebbero per gradi. Lubiana fu soprattutto una stazione di transito, non un grande mercato di merci coloniali.
:::

::: memo-box
### MEMO GLOSSARIO

*   **Seconda rivoluzione industriale:** fase, dal 1870 circa, in cui elettricità, chimica, acciaio e reti di trasporto cambiano produzione e società.
*   **Corvée:** lavoro obbligatorio imposto dallo Stato senza un vero salario, o con un compenso minimo.
*   **Catena logistica:** rete di persone, mezzi e documenti che porta una merce dall'origine alla destinazione.
*   **Lettera di vettura:** documento che accompagna la merce e indica carico, destinazione, sigilli e responsabilità del trasporto.
:::

::: documento
### DOCUMENTO: Il ponte prima del canale

![Johann Bosch, costruzione del viadotto di Borovnica, 1855. La ferrovia tra Lubiana e Trieste era in cantiere quattordici anni prima dell'apertura di Suez.](immagini/cap12_documento.jpg)

Nella foto si vedono le arcate, coperte da impalcature di legno. A terra ci sono blocchi di pietra sparsi. Il treno non c'è ancora. Il canale nemmeno.

**Guarda bene:** quante file di arcate ha il ponte? Nel 1855 lo scavo di Suez non è ancora cominciato: per che cosa serviva tanta fatica?
:::

::: checkpoint
### CHECKPOINT: Che cosa trasformò davvero Trieste nella "porta d'Oriente"?

Finora hai visto questo. Suez accorciò di oltre la metà la rotta da Trieste a Bombay, e lo slogan "porta d'Oriente" nacque dopo il canale. Ma la ferrovia arrivò a Trieste dodici anni prima. E il traffico crebbe per gradi, insieme ai moli e ai magazzini del Porto Nuovo.

*   **A.** Soprattutto l'unione di tre opere. Il canale accorciò il mare. Il porto accolse e protesse le merci. La ferrovia le portò nell'entroterra.
*   **B.** Soprattutto il Canale di Suez. La ferrovia c'era già dal 1857, ma Trieste diventò la "porta d'Oriente" solo dopo il canale. Porto e ferrovia furono gli strumenti per sfruttare quel vantaggio.

Scegli A o B. Motiva con una prova dal mare e una dai binari, prima di leggere il verdetto.
:::

---

## Debriefing

Il verdetto è A.

Suez rese molto più breve la via del mare, ma non bastò da solo. La ferrovia era già pronta; il Porto Nuovo dovette essere costruito, e i traffici crebbero per gradi. La "porta d'Oriente" non era una porta sola: era una rete.

B non è sbagliata. Senza il canale la rotta per l'India restava lunghissima, e lo slogan nasce davvero dopo Suez. Ma B non spiega due cose. Perché i binari arrivano prima del canale. E perché il traffico cresce solo quando i moli sono pronti.

Ecco allora la risposta alla domanda guida. Il canale portò più navi verso Trieste. I binari, che c'erano già, portavano le loro merci attraverso la Carniola, fino a Vienna. Senza binari e senza moli, le navi potevano scegliere altri porti.

Mettete insieme le vostre tre cronache. Il lavoratore che spinge carbone sull'istmo. Le due chiavi di un magazzino a Trieste. Il sigillo di piombo controllato a Lubiana. È la stessa catena logistica, vista da tre punti.

Sull'istmo Maja si chiedeva: chi controlla uomini, acqua e macchine? Nel 1882 l'esercito britannico occupa l'Egitto e controlla di fatto la rotta. Il tuo manuale lo chiama imperialismo.

### Il nome accanto al segno

**MEMO:** *"Il declino dei carrettieri e il lavoro dei fuochisti sono documentati. Questa famiglia, questo foglio privato e il nome sono ricostruiti; non provengono da un archivio reale."*

Maja arriva alla base dall'allenamento di pallavolo. Posa a terra la borsa. Il campanello d'ottone è sul tavolo, dove l'ha lasciato Alex. Lo prende.

Mission Control apre l'ultimo filmato. Qualche anno dopo il 1857. Un cortile, un cavallo stanco, un carro vuoto. Un uomo anziano stacca il campanello dal finimento. Lo tiene un momento in mano, poi lo mette via.

Il filmato salta avanti. Un ragazzo con la faccia nera di fuliggine. È un fuochista della ferrovia, il figlio del carrettiere. È seduto a un tavolo, sotto una lampada. Su un foglio traccia tre tacche e una croce. Accanto, lettera per lettera, scrive un nome.

**Maja:** "Andrej."

Lo legge piano. Per secoli la sua famiglia ha firmato con un segno. Lui è il primo che sa scrivere il suo nome.

Non era un codice. Non era un tesoro. Era una firma.

**Maja:** "Portavano le cose che firmavano gli altri. Questa volta firma lui."

**Alex:** "Il foglio spiega il segno. Ma non ci dice tutti i rami della famiglia. Quelli restano aperti."

Maja annuisce. Allunga il campanello verso di lui. Alex lo suona una volta sola. Il suono è piccolo e chiaro. Poi glielo restituisce.

Nessuno dei due parla della scommessa.

---

Che cosa accade a una rete così fitta quando l'Europa entra nel Novecento?

<!-- WORD COUNT: ~3147 -->
<!-- CHECKPOINT OUTCOME: A -->


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 0: Il nuovo membro della squadra

> Capitolo di orientamento nel presente di Mission Control. Non copre un nucleo del manuale: insegna il metodo (ipotesi, prova, scelta motivata, verdetto) e la convenzione Fatto/Stima/Ricostruzione che il resto del volume userà a ogni capitolo.

## Briefing (apertura)

- Collocazione temporale e cornice narrativa (oggi, base di Mission Control, continuità con la prima missione di Alex): `storia_b/chapters/capitolo_12_scena_3.md` e `capitolo_12_conclusione.md`; `storia_b/INSTRUCTIONS.md` (linee 7-23).
- Riga di cornice sulla famiglia e sulla base come elementi narrativi, fatti storici reali: `chapter_0_struttura.md` § Opening page.
- Mappa e linea del tempo: dati di `IMAGES.md`, nessuna immagine da reperire per questo capitolo (vedi sotto, "Documento").

## Scena 1 — Il controllo a voce alta (Alex)

- Statuto di Alex come cronoriporter, seconda missione: `storia_b/INSTRUCTIONS.md` (linee 7-23) e `storia_b/chapters/capitolo_1_scena_1.md`.
- Equipaggiamento (scarponcini da trekking camuffati, auricolare traduttore) e "disorientamento cronocinetico": `storia_b/chapters/capitolo_1_scena_1.md` e versione slovena `capitolo_1_scena_1_sl.md`.
- Voce e registro di MEMO, limite di 3 informazioni per intervento: `STYLE_BIBLE.md` § Persona — ALEX (linee 101-110); `NARRATIVE_GLOSSARY.md` (linea 35).
- Distinzione "Missione" (voce narrante) / "Incarico" (voce clinica di MEMO): `NARRATIVE_GLOSSARY.md` (linee 19-22).
- Procedura di controllo challenge-and-response: FAA, *Aviation Instructor's Handbook* (FAA-H-8083-9B); FAA Advisory Circular AC 120-74B; dettagli sensoriali in `storia_b/chapters/capitolo_1_scena_1.md` ([SHADOW] Beat 1).
- Micro-esperimento della pallina di carta (indizio dell'ipotesi iniziale): `chapter_0_struttura.md` § Beat 4; dettagli sensoriali `STYLE_BIBLE.md` § Gold Sample (Metodo).

## Scena 2 — La voce dietro la porta (Maja)

- Statuto di Maja come cronoriporter alla pari, non assistente: `PRD.md` § 4; `STYLE_BIBLE.md` § Persona — MAJA (linee 140-186).
- Lessico sloveno di riferimento (poročevalka/kronoporočevalka, odprava/naloga): Fran.si — Slovar slovenskega knjižnega jezika (SSKJ2) e Jezikovna svetovalnica ZRC SAZU, `https://fran.si`.
- Toponimi Kras (Carso) e Ljubljana (Lubiana): Geografski inštitut Antona Melika ZRC SAZU; Fran.si, `https://fran.si`.
- "Terre slovene" come dicitura storiografica corretta per l'Età moderna (nessuno Stato sloveno unitario, province dell'Austria Interna): Zgodovinski inštitut Milka Kosa ZRC SAZU; Peter Kozler, *Zemljovid slovenske dežele in pokrajin* (1853/1861).
- Atteggiamento di Maja all'ingresso (attenzione alla lingua, rifiuto del ruolo subordinato): `[RECONSTRUCTED]`, `writing_plan.md` e `STYLE_BIBLE.md`.
- Attrezzatura personale (taccuino, matita) e tecnica della luce radente per distinguere carta antica da copia moderna: `STYLE_BIBLE.md` § Persona — MAJA; Istituto Centrale per il Restauro e la Conservazione del Patrimonio Archivistico (ICPAL) / Arhiv Republike Slovenije `[LIFE-HACK]`.

## Scena condivisa — Le tre tracce del briefing (Alex e Maja, stesso evento)

- Le tre linee territoriali paritetiche (Europa e mondo, Alto Adriatico, terre slovene) e il divieto dei tag di produzione `EU`/`GIULIA`/`SLOVENIA` nel testo finale: `PRD.md` § 4; `INSTRUCTION.md` § 5 (ADR 0001); `chapter_0_struttura.md` § 1; `STYLE_BIBLE.md` § Formatting (linea 328).
- Nota storica sul termine "Venezia Giulia"/"Julijska Krajina" (anacronistico per il Quattrocento, mai usato nel capitolo): Graziadio Isaia Ascoli, *Le Venezie* (1863); Carlo Schiffrer, *La questione etnica nei territori del litorale adriatico* (1946); ZRC SAZU. Risolto nel [CONFLICT] del dossier con la decisione di usare solo le rese naturali "Alto Adriatico"/"Zgornji Jadran".

## Scena 3 — Una sola cosa alla volta (Alex)

- Convenzione epistemica Fatto/Stima/Ricostruzione: `STYLE_BIBLE.md` § Fatto, Stima e Ricostruzione (linee 224-234); `NARRATIVE_GLOSSARY.md` (linee 13-17); lessico sloveno (dejstvo/ocena/rekonstrukcija) in Fran.si (SSKJ2 / Terminološki slovarji ZRC SAZU).
- Fondamento didattico della distinzione fonte/prova interpretata: Peter Seixas & Tom Morton, *The Big Six Historical Thinking Concepts* (Historical Thinking Project, historicalthinking.ca); Sam Wineburg, *Historical Thinking and Other Unnatural Acts* (2001).
- Principio di falsificabilità applicato al test della pallina ("regola dell'unica variabile"): Karl Popper, *Logik der Forschung* (1934); didattica laboratoriale delle scienze; dettaglio pratico in dossier `[LIFE-HACK]` Beat 4.
- Terminologia bilingue del protocollo (Ipotesi Iniziale/Začetna hipoteza, Prova/Dokaz, Checkpoint/Kontrolna točka, Verdetto/Razsodba): `NARRATIVE_GLOSSARY.md` (linee 29-33); Fran.si (SSKJ2).
- Catena causale "1453 → caduta di Costantinopoli → rotte oceaniche" mostrata **solo come ipotesi da verificare**, mai confermata né smentita in questo capitolo: `chapter_0_struttura.md` § Beat 4. La correzione storiografica (navigazioni portoghesi già in corso dal 1415; traffici veneziani continuati dopo il 1453) è materiale riservato al Capitolo 1 ed è stata volutamente omessa dal testo, come prescritto dal dossier (Fernand Braudel, *Civiltà e imperi del Mediterraneo nell'età di Filippo II*; David Abulafia, *The Great Sea*; C.R. Boxer, *The Portuguese Seaborne Empire 1415–1825*).
- Data della caduta di Costantinopoli (29 maggio 1453) e toponimo sloveno Carigrad, non usati come cifra nel testo ma verificati per coerenza interna: Encyclopædia Britannica (britannica.com/event/Fall-of-Constantinople-1453); Georgije Ostrogorski, *Storia dell'impero bizantino*; Fran.si (SSKJ2 / ZRC SAZU).

## Riquadro "MEMO GLOSSARIO"

- Definizioni di Ipotesi, Prova, Fatto, Stima, Ricostruzione: `STYLE_BIBLE.md` § Fatto, Stima e Ricostruzione; `NARRATIVE_GLOSSARY.md` (linee 13-17, 29-33).

## Riquadro "Cosa devi ricordare"

- Parità di Alex e Maja come cronoriporter e ruolo analitico (non decisionale) di MEMO: `STYLE_BIBLE.md` § Persona — MEMO, ALEX, MAJA.
- Le tre tracce paritetiche del volume: `PRD.md` § 4; `INSTRUCTION.md` § 5 (ADR 0001).
- Convenzione Fatto/Stima/Ricostruzione: `STYLE_BIBLE.md` § 7.
- Metodo della falsificazione ("che cosa potrebbe smentirti?"): Karl Popper, *Logik der Forschung* (1934), applicato secondo `chapter_0_struttura.md` § Beat 4.

## Documento vero

Nessuno. `chapter_0_struttura.md` § DOCUMENT dichiara il documento facoltativo e assente per questo capitolo: l'intera scena si svolge nel presente narrativo della base, senza una fonte storica da mostrare. Restano obbligatorie solo la mappa e la linea del tempo, disegnate dai dati di `IMAGES.md` (nessuna coordinata o rotta aggiunta oltre Trieste 45,65 N 13,78 E e Lubiana 46,05 N 14,51 E).

## Checkpoint

Assente in questo capitolo, per decisione di `chapter_0_struttura.md` § CHECKPOINT: il Capitolo 0 è escluso dalla sequenza di esiti A/B/nessuna/aperta, che comincia dal Capitolo 1.

## Filo del mistero — "Il campanello"

- Scelta dell'indizio (campanello d'ottone da cavallo, segno di tre tacche e una croce, nessuna corrispondenza negli archivi): `chapter_0_struttura.md` § THREAD, Opzione A raccomandata, in assenza di una decisione del capitano in `MYSTERY.md`.
- Oggetto e famiglia interamente inventati, dichiarazione obbligatoria da fare una sola volta nel volume: `STYLE_BIBLE.md` § 5; riga riportata nel capitolo: "La famiglia del campanello è inventata; la storia che la circonda è vera."
- Tratto di presente di Maja (pallavolo): `STYLE_BIBLE.md` § Persona — MAJA, regola D9 (tratti di oggi solo a Mission Control, mai nelle scene storiche).

## Note per l'insegnante

- Nessuna cifra storica precisa compare nel capitolo: il dossier non segnala correzioni `[NO SOURCE]` da applicare qui.
- La catena "1453 → caduta di Costantinopoli → rotte oceaniche" resta deliberatamente non verificata: è l'aggancio al Capitolo 1, dove il manuale di storia viene messo alla prova con le fonti economiche e marittime (Braudel, Abulafia, Boxer).
- Per un approfondimento in classe sulla distinzione Fatto/Stima/Ricostruzione, si rimanda a Sam Wineburg, *Historical Thinking and Other Unnatural Acts* (2001), e al Historical Thinking Project (historicalthinking.ca).


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 1: La mappa, il mare e il fiume

> Fonti del dossier (`dossier_chapter_1.md`) usate per ogni parte del capitolo. Nessuna fonte compare come nota nel testo del capitolo: questo è il luogo giusto per verificarle.

## Pagina d'apertura

- Ipotesi iniziale e crepa: voce 3 (Lybyer 1915; Inalcik 1994; Lane 1973; Ashtor 1983) e voce 12 (Boxer 1969; Diffie & Winius 1977) — le esplorazioni portoghesi cominciano decenni prima del 1453, e i commerci con l'Asia non si fermano dopo quella data. Risoluzione del conflitto in [CONFLICT] "Effetto della presa di Costantinopoli (1453) sui commerci asiatici".
- Avviso sulla sfericità della Terra: voce 9, con la correzione `[CORRETTO storia_c2]`, e [ANACHRONISM-WATCH] Beat 2, "La Terra piatta".
- Mappa e linea del tempo: dati e coordinate da `chapter_1_struttura.md` (MAP spec, TIMELINE spec), derivati dalle voci 12, 13, 16, 20, 26-27.

## Scena 1 — Il mondo disegnato prima del viaggio (Maja, Venezia 1459)

- Il mappamondo di Fra Mauro e la sua correzione dell'errore tolemaico sull'Oceano Indiano: voce 10 (Falchetta 2006).
- Metodo di lavoro di Fra Mauro (portolani, testimonianze di piloti e mercanti, letteratura geografica araba, rifiuto delle leggende): voce 11 (Cattaneo 2011; Brotton 1998).
- Le esplorazioni portoghesi anteriori al 1453 ("dal 1415", nel MEMO della scena, con la presa di Ceuta come primo passo, come nella linea del tempo): voce 12 (Boxer 1969; Diffie & Winius 1977).
- Nota per l'insegnante: la scena mostra il mappamondo che Fra Mauro sta finendo per il re del Portogallo (voce 10). Quella copia, inviata a Lisbona, è andata perduta; il mappamondo conservato oggi alla Biblioteca Nazionale Marciana è l'esemplare rimasto a Venezia. Da confermare su Falchetta 2006 prima della stampa.
- Dettagli sensoriali (pergamena, pomice, inchiostro ferrogallico, tiralinee di bronzo): [SHADOW] Beat 2, Falchetta 2006.
- Life-hack del portolano cerato e custodito in astuccio di cuoio: [SHADOW] Beat 2, Campbell 1987; Waters 1958 (anticipato qui, ripreso nella scena 2).
- MEMO iniziale e dialogo con Fra Mauro: convenzione `[RECONSTRUCTED]`, dichiarata una volta nel capitolo 0; nessuna citazione letterale attribuita a Fra Mauro.
- Errore di Alex (mappa disegnata confusa con rotta provata) e correzione di Maja: indicazione narrativa di `chapter_1_struttura.md`, scena 1.

## Scena 2 — La terra dietro la tempesta (Alex, costa meridionale dell'Africa, 1488)

- Tempesta di tredici giorni, manovra verso est e poi nord, approdo nella baia di Mossel il 3 febbraio 1488: voce 13 (Axelson 1973; Ravenstein 1900).
- Arresto della spedizione per sfinimento e mancanza di scorte, dopo la colonna di Kwaaihoek: voce 14 (Pacheco Pereira, c. 1506-1508; Axelson 1940). Nel capitolo si mostra solo l'arresto della spedizione, non la colonna di pietra, per restare nella fascia di parole della scena.
- Portolani come strumenti empirici, senza coordinate celesti: voce 15 (Campbell 1987).
- Dettagli sensoriali (scricchiolio del fasciame, melma di sentina, grasso rancido sulle sartie): [SHADOW] Beat 2, Axelson 1973.
- Punta dell'Africa e Capo di Buona Speranza: il testo dice che le navi hanno superato "la punta del continente" e "con lei" il Capo di Buona Speranza, senza far coincidere i due punti (l'estremità meridionale è il Capo Agulhas; voce 13 parla di "estremità meridionale dell'Africa"; `images_chapter_1.md` colloca il Capo di Buona Speranza all'estremità sud-occidentale).
- Nome del Capo di Buona Speranza: il capitolo non scioglie l'attribuzione del nome, come richiesto da [CONFLICT] "Attribuzione del nome al Capo di Buona Speranza" (Barros 1552 contro Pacheco Pereira/Colombo 1488); il luogo è indicato solo come "il capo che oggi chiamiamo Capo di Buona Speranza".
- MEMO iniziale: convenzione `[RECONSTRUCTED]` per i dialoghi di bordo; approdo e decisione di tornare sono documentati (voce 13-14).

## Scena 3 — Il mare arriva sul fiume (Maja, Lubiana, 1489)

- Guerra del sale del 1463 tra Venezia e Trieste, ricordata da Maja solo come antecedente (Venezia voleva impedire che il sale triestino rifornisse la Carniola e difendere il proprio monopolio): voce 27 (Scussa 1863; Babudieri 1989). Nessun carico del 1463 compare nella scena del 1489.
- Lubiana come snodo tra la via dei muli (Trieste/Istria → Vrhnika) e la Ljubljanica verso Sava, Danubio, Ungheria: voce 32 (Gestrin 1965; Vilfan 1970).
- Privilegi del 1489 ai barcaioli (*čolnarji*) e capacità delle chiatte grandi, fino a 16 tonnellate: voce 34 (Suhadolnik 1978; Mihelič 1999).
- Ufficio daziario (*mitnica*), tassa sulle merci in transito (*mitnina*): voce 35 (Vilfan 1961; Koropec 1979).
- Diglossia linguistica (tedesco/latino negli atti scritti, sloveno nella lingua parlata): voce 36, con la correzione `[NO SOURCE]` — la cifra "circa il 70%" non ha fonte verificabile per il 1489; il capitolo usa "la maggior parte della gente", come indicato dal dossier.
- Interpreti bilingui al banco del dazio nelle controversie quotidiane: voce 39, marcata `[RECONSTRUCTED]`.
- Dettagli sensoriali (pece, segatura di abete, carrucole, cavalli infangati): [SHADOW] Beat 5, Gestrin 1965.
- Life-hack dell'alaggio da riva con cavalli/buoi e delle pertiche di frassino per risalire la corrente: [SHADOW] Beat 5, Suhadolnik 1978; Melik 1946.
- Statuto politico di Lubiana (centro della Carniola asburgica, non capitale di uno Stato sloveno): [CONFLICT] "Ruolo politico e statuto di Lubiana nel 1489", risolto secondo Štih, Rajšp, Vilfan, Mihelič.
- Nessun carico collega questa scena a quella di Zaule 1463: applicazione della correzione `[CORRETTO storia_c2]` in [CONFLICT] "Il 'carico di sale' tra Zaule (1463) e Lubiana (1489)". Il capitolo lega le due scene solo in modo generico (il sale della costa continua a salire verso l'entroterra), senza uno stesso carico attraverso 26 anni.

## Cosa devi ricordare

1. Caduta di Costantinopoli e continuità dei commerci: voce 3; voce 6 (Ashtor 1983; Braudel 1953).
2. Umanesimo e Rinascimento, sfericità della Terra: voce 9, con correzione `[CORRETTO storia_c2]`.
3. Cronologia delle esplorazioni (Ceuta 1415, Dias 1488, Colombo 1492, da Gama 1498): voci 12, 13, 16, 20.
4. Continuità delle reti locali (sale, Lubiana): voci 27, 32, 34, 35.

## Documento vero

- **Opera:** *Planisfero di Cantino*, 1502, cartografo portoghese anonimo.
- **Conservatore:** Biblioteca Estense Universitaria, Modena.
- **Identificatore:** segnatura C.G.A.2 (da confermare sul catalogo dell'Estense prima della stampa, come indicato in `IMAGES.md`).
- **Riproduzione di riferimento:** file `Cantino_planisphere_(1502).jpg`, Wikimedia Commons, riproduzione fotografica di un'opera in pubblico dominio per decorso dei termini di tutela.
- **Licenza:** pubblico dominio (opera del 1502); verificare comunque la pagina della riproduzione su Wikimedia Commons per l'informazione di licenza della scansione specifica prima della stampa.
- **Nota didattica:** il planisfero è successivo alle tre scene (1459-1489): mostra al lettore come le informazioni dei viaggi atlantici aggiornarono le carte nel giro di pochi decenni. Non attribuire al documento fatti non trattati dal dossier.

## Checkpoint e debriefing

- Le due opzioni (A: le rotte oceaniche riducono il valore dei nodi mediterranei; B: lo aumentano) sono entrambe plausibili sulle prove mostrate nelle tre scene, come richiesto da `chapter_1_struttura.md`.
- **Esito:** nessuna delle due (neither). Motivazione: voce 12 (le rotte portoghesi iniziano prima del 1453); voce 25 (Braudel 1953; Lane 1966) — l'economia mediterranea non collassa subito; voci 32-35 — la rete tra costa e Lubiana resta attiva nel 1489. Il dossier non misura un aumento o un calo immediato del valore delle due città.
- Prima registrazione dell'esito nel libro: nessuna ripetizione da controllare, come annotato in `chapter_1_struttura.md` (sezione "Varietà").

## Il filo del mistero

- Scena del segno sulla botte (campanello di famiglia): oggetto di famiglia inventato, non il documento vero del capitolo e non presente in alcun registro reale, secondo la regola D4/§5 della Style Bible.
- Ancoraggio ai lavori del porto (cavalli da tiro che trainano la chiatta): voce 34 e [SHADOW] Beat 5, Gestrin 1965.
- Controllo cronologico tra Zaule 1463 e Lubiana 1489 (26 anni di distanza, nessuna stessa botte): applicazione della correzione in [CONFLICT] "Il 'carico di sale' tra Zaule (1463) e Lubiana (1489)".
- La registrazione di Zaule viene da un "salto lampo" di Alex, fatto da solo e raccontato solo nel filo: saline e salinai dalle voci 27-29 e da [SHADOW] Beat 4 (Maran 1984); muli della via del sale dalla voce 32. Il segno non compare a Zaule.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 2: La frattura religiosa

Questa appendice raccoglie, per ogni scena e riquadro del capitolo, le fonti del dossier usate e i crediti completi delle immagini. Nessuna nota a piè di pagina compare nel capitolo: tutte le fonti sono qui.

## Pagina d'apertura

- Catena causale del manuale e domanda guida: sintesi redazionale a partire da Beat 1 e Beat 3 del dossier.
- Mappa e linea del tempo: dati verificati in `images_chapter_2.md` (sezioni MAP e TIMELINE), a loro volta tratti da Beat 1, 2, 3, 5 del dossier (date di Lutero, Trubar, Concilio di Trento, Indici).

## Scena 1 — Il foglio che scappa di mano (Lipsia, fine 1517; cronaca di Maja)

- Lettera e 95 tesi di Lutero all'arcivescovo di Magonza (31 ottobre 1517): Martin Lutero, *Epistola ad Albertum archiepiscopum Moguntinum*, 31 ottobre 1517 (WA Br 1, n. 48, pp. 110-112); WA 1, pp. 233-238.
- Diffusione non autorizzata delle tesi tramite stampa, senza manifesto rivoluzionario: Andrew Pettegree, *Brand Luther: 1517, Printing, and the Making of the Reformation*, Penguin Books, 2015, pp. 68-95; Volker Leppin & Timothy J. Wengert, "Sources for and against the Posting of the Ninety-Five Theses", *Lutheran Quarterly*, 29/4 (2015), pp. 373-398.
- **[ESTIMATE]** Prime edizioni stampate a Lipsia, Norimberga, Basilea, fine 1517-inizio 1518; tirature stimate: Andrew Pettegree, *Brand Luther*, 2015; Mirjam van Veen, *The Early Print History of the Theses*, 2017. Nel testo resa come "centinaia di copie", senza cifra secca.
- Dottrina della giustificazione per sola fede: Thomas Kaufmann, *Geschichte der Reformation*, Verlag der Weltreligionen, 2009; Heiko A. Oberman, *Luther: Man Between God and the Devil*, Yale University Press, 1989.
- Necessità della protezione politica di principi e città per il successo della Riforma: Euan Cameron, *The European Reformation*, Oxford University Press, 2012, pp. 210-245.
- **[CONFLICT]** Affissione delle 95 tesi alla porta della Schlosskirche: tradizione (Philipp Melanchthon, prefazione al tomo II delle opere di Lutero, 1546) contro assenza di testimoni contemporanei (Erwin Iserloh, 1961; Volker Leppin, 2015; Timothy Wengert, 2015). Nel capitolo trattata come "tradizione discussa", mai mostrata come fatto.
- Dettaglio sensoriale (inchiostro, torchio, carta di stracci) e life-hack dell'umettatura della carta: Philip Gaskell, *A New Introduction to Bibliography*, Oxford University Press, 1972, pp. 118-135; Lucien Febvre & Henri-Jean Martin, *L'apparition du livre*, Albin Michel, 1958.
- Riga MEMO sulla ricostruzione della giornata in tipografia: nessuna fonte, dichiarata come scena ricostruita secondo § 7 della Style Bible.

## Scena 2 — Il libro senza città (Schwäbisch Hall, 1550; cronaca di Maja)

- Trubar al servizio del vescovo Pietro Bonomo a Trieste dal 1524 e ambiente plurilingue della casa vescovile: *Slovenska biografija*, voce "Trubar, Primož", ZRC SAZU; France Kidrič, *Ogrodje za biografijo Primoža Trubarja*, Razprave Znanstvenega društva za humanistične vede, Ljubljana, 1923; Mirko Rupel, *Primož Trubar: Življenje in delo*, Mladinska knjiga, 1962; Lilijana Žnidaršič Golec, "Bonomo, Peter (1458–1546)", *Novi Slovenski biografski leksikon*, ZRC SAZU, 2013.
- Persecuzione del vescovo Urban Textor dal 1547 ed esilio di Trubar dal 1548: Kozma Ahačič, "Nova odkritja o slovenski protestantiki", *Slavistična revija*, 61/4 (2013), pp. 543-555; Mirko Rupel, 1962.
- Pubblicazione anonima e pseudonima del *Catechismus* per eludere l'Interim di Augusta (1548): Helmut Claus, "Die ersten slowenischen Drucke: Schwäbisch Hall statt Tübingen", *Gutenberg-Jahrbuch*, 88 (2013), pp. 127-138; Kozma Ahačič, 2013.
- **[CONFLICT] risolto in storia_c2:** officina reale di Peter Frentz a Schwäbisch Hall (non Ulrich Morhart a Tubinga, attribuzione tradizionale superata): Helmut Claus, 2013; Kozma Ahačič, 2013; *Digitalna knjižnica Slovenije* (dLib.si). Nel capitolo la mappa marca Tubinga solo per le ristampe del 1555.
- Formato dell'*Abecedarium* (8 fogli, 16 pagine) e unico esemplare superstite: Narodna in univerzitetna knjižnica (NUK), Lubiana; Digitalna knjižnica Slovenije (dLib.si, URN:NBN:SI:DOC-ZE4UEJL0); Österreichische Nationalbibliothek (ÖNB), Vienna, segnatura 393.181-B.
- Comparsa del termine "Slovenci" nel *Catechismus* e nell'*Abecedarium* del 1550: frontespizio e proemio, citati da Primož Trubar, *Abecedarium* (1550).
- Esistenza di manoscritti sloveni precedenti (Monumenti di Frisinga, Manoscritto di Celovec, Manoscritto di Stična): Kozma Ahačič, *Zgodovina misli o jeziku na Slovenskem*, ZRC SAZU, 2012; Bogo Grafenauer, *Zgodovina slovenskega naroda*, Kmečka knjiga, 1954.
- **[ESTIMATE]/[NO SOURCE]** Alfabetizzazione nelle terre slovene a metà Cinquecento: Mirko Rupel, 1962; Boris Paternu, *Pogledi na slovensko protestantiko*, ZRC SAZU, 2008. Le sotto-percentuali urbane/rurali non hanno fonte propria nelle opere citate: nel capitolo si usa la dicitura prudente indicata dal dossier, "pochissimi sapevano leggere, qualcuno in più in città, quasi nessuno in campagna".
- Life-hack della correzione a vista da parte di un correttore che non conosce lo sloveno, e del trasporto in botti e balle di lana: Helmut Claus, 2013; Kozma Ahačič, 2013; Primož Trubar, prefazione a *Ta pervi deil Tiga noviga testamenta* (1557: A4a); Bogo Grafenauer, *Kmečki upori na Slovenskem*, 1962; Branko Berčič, *Trubarjeva tiskarna v Urachu*, 1968.
- Il segno delle "tre tacche e una croce" sul fianco del carro: elemento del filo narrativo familiare di finzione, non documentato in alcuna fonte storica. Non è un reperto né un documento d'archivio reale (vedi `images_chapter_2.md`, voce "Botte con segno delle tre tacche e della croce").

## Scena 3 — La rete e il filtro (Roma, primavera 1564; cronaca di Alex)

- Cronologia distinta di Gesuiti (1540), Inquisizione romana (1542), Concilio di Trento (1545-1563) e Indici (1559, 1564): Hubert Jedin, *Storia del Concilio di Trento*, 4 voll., Morcelliana, Brescia, 1973-1981; John W. O'Malley, *Trent and All That: Renaming Catholicism in the Early Modern Era*, Harvard University Press, 2000.
- Distinzione storiografica fra riforma cattolica interna e Controriforma repressiva: Hubert Jedin, *Katholische Reformation oder Gegenreformation?*, Lucerna, 1946; Adriano Prosperi, *Tribunali della coscienza: Inquisitori, confessori, missionari*, Einaudi, 1996.
- Obbligo di residenza dei vescovi, seminari diocesani, collegi gesuitici e Bibbie in volgare con licenza: Concilio di Trento, Sessione XXIII, Canone XVIII (*De reformatione*), 15 luglio 1563; John W. O'Malley, *The First Jesuits*, Harvard University Press, 1993.
- Procedura di controllo delle librerie (inventario alfabetico, visite a campione, confronto con l'Indice, correzione o ritiro dei volumi): Paul F. Grendler, *The Roman Inquisition and the Venetian Press, 1540-1605*, Princeton University Press, 1977; Ugo Rozzo, *Lineamenti per una storia dell'editoria religiosa in Italia*, Forum, 1993.
- Dettaglio sensoriale (penne d'oca, ceralacca, roghi pubblici in piazza): Hubert Jedin, *Storia del Concilio di Trento*, 1973; Adriano Prosperi, *L'Inquisizione romana*, Il Mulino, 2003.
- Riga MEMO sulla ricostruzione della bottega e dei dialoghi: nessuna fonte, dichiarata come scena ricostruita; la procedura stessa è documentata dalle fonti sopra.

## Riquadro MEMO GLOSSARIO

Definizioni di indulgenza, giustificazione per sola fede, Riforma, catechismo e Controriforma: sintesi redazionale di Beat 1 e Beat 5 del dossier (fonti citate sopra per le scene 1 e 3).

## Riquadro COSA DEVI RICORDARE

I quattro punti riprendono rispettivamente: Beat 1 (indulgenze e disputa accademica), Beat 1 e Beat 3 (stampa più protezione politica), Beat 3 e Beat 4 (Trubar a Schwäbisch Hall e manoscritti preesistenti), Beat 5 (doppia natura della risposta cattolica).

## Documento vero

- **Opera:** Primož Trubar, *Abecedarium vnd der klein Catechismus in der Windischen Sprach*, 1550.
- **Holder:** Österreichische Nationalbibliothek (ÖNB), Vienna. Segnatura: **393.181-B** (unico esemplare originale superstite al mondo, riscoperto nel 1935).
- **Identificatore digitale:** Digitalna knjižnica Slovenije (dLib.si), **URN:NBN:SI:DOC-ZE4UEJL0**. Scheda: https://www.dlib.si/details/URN:NBN:SI:DOC-ZE4UEJL0
- **File digitale proposto:** Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Primo%C5%BE_Trubar_-_Abecedarium.jpg — file diretto: https://upload.wikimedia.org/wikipedia/commons/0/0d/Primo%C5%BE_Trubar_-_Abecedarium.jpg (3557 × 5550 px).
- **Licenza:** pubblico dominio (PD-old-100 / PD-scan); digitalizzazione dLib.si rilasciata CC0 1.0 Universal / Public Domain Dedication. Nessuna attribuzione obbligatoria per legge; credito riportato per correttezza scientifica.
- **Trattamento AI ammesso:** solo pulizia tecnica della scansione (raddrizzamento, ritaglio margini, contrasto). Vietato alterare caratteri gotici, xilografie o aggiungere elementi non presenti nell'originale.
- **Cosa mostra l'immagine (verificato sul file Commons):** il solo frontespizio. La riga slovena citata nel riquadro ("…is tih se ty Mladi inu preprosti Slouenci mogo lahku v kratkim zhasu brati nauuzhiti…") sta sul frontespizio, sotto il titolo gotico. Nell'immagine non c'è alcun proemio.
- **BLOCCO PER LA STAMPA:** Commons indica solo "fonte dlib.si, autore Trubar, 1550", **senza detentore né segnatura**. La segnatura ÖNB 393.181-B va confermata sul catalogo ÖNB prima della stampa. Va confermato anche che il file riproduca l'esemplare ÖNB e non un facsimile successivo (la scansione ha carta uniforme e inchiostro pieno). Vedi `images_chapter_2.md`.

## Mappa e linea del tempo

Coordinate e date verificate in `images_chapter_2.md` (sezioni MAP e TIMELINE), derivate da Beat 1, 2, 3, 5 del dossier. Nessun luogo o data non presente nel dossier è stato aggiunto.

## Filo del mistero — "Il segno sul carro"

- Il segno delle tre tacche e della croce è un elemento inventato della trama familiare (lo stesso simbolo del campanello di famiglia introdotto nel capitolo 0), coerente con la regola D4: gli oggetti di famiglia non sono mai il documento vero del capitolo e non compaiono in nessun documento o reperto archivistico reale. Non richiede fonte storica.
- Riferimento D9 (interesse contemporaneo di Maja per il k-pop) collocato esclusivamente a Mission Control, mai in scena storica.

## Immagini candidate non usate (per riferimento futuro)

Elencate in `images_chapter_2.md`, sezione OTHER CANDIDATES:
1. Primož Trubar, *Catechismus* (1550) — Biblioteca Apostolica Vaticana; copia digitale anche BSB/Deutsche Digitale Bibliothek; Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Primo%C5%BE_Trubar_-_Catechi%C5%BFmus.jpg — pubblico dominio (CC0).
2. Martin Lutero, 95 tesi (*Disputatio pro declaratione virtutis indulgentiarum*, Norimberga, Hieronymus Höltzel, fine 1517) — Staatsbibliothek zu Berlin / Germanisches Nationalmuseum Nürnberg; Wikimedia Commons: https://commons.wikimedia.org/wiki/File:95Thesen.jpg — pubblico dominio.
3. Indice tridentino dei libri proibiti (1564, Roma, Paulus Manutius) — Biblioteca Casanatense / BnF (Gallica); Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Index_librorum_prohibitorum_1564.jpg — pubblico dominio.

Nessuna di queste immagini è stata usata nel capitolo: il documento scelto è solo l'*Abecedarium* del 1550, secondo la regola del libro di un solo documento vero per capitolo.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 3: Assolutismo e rivoluzione scientifica

> Fonti del dossier (`dossier_chapter_3.md`) usate in ogni parte del capitolo. Nessuna nota a piè di pagina compare nel testo per la lettrice: questa appendice è la sede delle fonti.

## Apertura

- Datazione del salto (1609-1689) e quadro generale della Guerra dei Trent'anni: Peter H. Wilson, *The Thirty Years War: Europe's Tragedy*, Harvard University Press, 2009; Geoffrey Parker, *The Thirty Years' War*, Routledge, 1997 (Beat 3).
- Guerra di Gradisca come sfondo del secolo: Gherardo Ortalli (a cura di), *Guerra e pace nel Friuli del Seicento: la guerra di Gradisca*, Istituto Veneto di Scienze, Lettere ed Arti, 1998 (Beat 2).
- Stima dei morti della Guerra dei Trent'anni ("si stima che uccida milioni di persone"): Quentin Outram, "The Demographic Impact of the Thirty Years' War", *German History*, 20/4 (2002), pp. 407-436 — **[ESTIMATE]** 4,5-8 milioni di morti complessivi; nel capitolo resa con la parola "milioni", senza cifra secca (Beat 3).
- La crepa dell'ipotesi ("L'uomo che mette in dubbio i vecchi libri sul cielo dà alle sue scoperte il nome di una famiglia potente"): dedica dei satelliti di Giove ai Medici (*Medicea Sidera*), Stillman Drake, *Galileo at Work*, 1978; Mario Biagioli, *Galileo, Courtier*, 1993 (Beat 1).

## Scena 1 — Le ombre sulla Luna

- Pubblicazione del *Sidereus Nuncius* (marzo 1610) e osservazioni della Luna e dei satelliti di Giove tra l'autunno 1609 e il gennaio 1610: Galileo Galilei, *Sidereus Nuncius*, Venezia, Thomas Baglioni, 1610; Museo Galileo di Firenze, Archivio Digitale (Beat 1).
- Galileo non inventore del cannocchiale; brevetto di Hans Lipperhey all'Aia, 2 ottobre 1608; perfezionamento galileiano da 3x a 20x: Albert Van Helden, *The Invention of the Telescope*, "Transactions of the American Philosophical Society", 67/4 (1977), pp. 20-36 (Beat 1; vedi anche tabella [CONFLICT] "Invenzione del telescopio: Galileo vs inventori olandesi").
- Presentazione del cannocchiale al Senato veneziano in cima al campanile di San Marco (21-25 agosto 1609), vele avvistate due ore prima che a occhio nudo, cattedra a vita con stipendio aumentato: Archivio di Stato di Venezia, *Senato Terra*, Registro 1609; Mario Biagioli, *Galileo, Courtier*, 1993, pp. 54-68 (Beat 1). Nel capitolo lo stipendio è detto "più alto", senza la cifra dei 1.000 fiorini.
- Scoperta dei quattro satelliti di Giove fra il 7 e il 13 gennaio 1610, e dedica ai Medici (*Medicea Sidera*): Stillman Drake, *Galileo at Work: His Scientific Biography*, University of Chicago Press, 1978 (Beat 1).
- Il patronato come condizione per la circolazione di una scoperta scientifica (il dialogo di Galileo sul nome "di una famiglia potente di Firenze"): **[RECONSTRUCTED]** Mario Biagioli, *Galileo, Courtier: The Practice of Science in the Culture of Absolutism*, University of Chicago Press, 1993 (Beat 1).
- "Filosofo naturale"/assenza della parola "scienziato" nel Seicento: Paolo Rossi, *La nascita della scienza moderna in Europa*, Laterza, 1997 (Beat 1); divieto esplicito in [ANACHRONISM-WATCH] Beat 1.
- Dettagli sensoriali della bottega (pece calda, smeriglio, polvere di lucidatura, tubo di cartone rivestito di cuoio): Albert Van Helden, *The Invention of the Telescope*, 1977; Stillman Drake, *Galileo at Work*, 1978; Mario Biagioli, 1993 ([SHADOW] Beat 1).
- Life-hack della candela schermata e del metodo osservativo a un occhio: Stillman Drake, *Galileo at Work*, 1978; Albert Van Helden, *Galileo's Telescopic Observations of the Moon*, 1995 ([LIFE-HACK] Beat 1).
- Guardrail rispettati: nessuna menzione di Galileo come "inventore del telescopio" o come "scienziato"; nessuna frase "Eppur si muove" (apocrifa, prima attestazione nel 1757 secondo Giuseppe Baretti, *The Italian Library*, Londra, 1757); il processo del 1633 non viene narrato in questa scena, resta nel riquadro "Cosa devi ricordare" e nella linea del tempo.

## Scena 2 — Il re passa nel corridoio

- Trasferimento della corte a Versailles il 6 maggio 1682: Gérard Sabatier, *Versailles ou la figure du roi*, Albin Michel, 1999; Alexandre Maral, *Le Roi-Soleil et Dieu*, Perrin, 2012 (Beat 3).
- Governo personale di Luigi XIV dal 1661, ministri di toga, intendenti revocabili, esercito permanente ("un esercito che resta in armi sempre, anche in tempo di pace"; nessuna cifra nel capitolo): William Beik, *Absolutism and Society in Seventeenth-Century France*, Cambridge University Press, 1985; Peter Burke, *The Fabrication of Louis XIV*, Yale University Press, 1992; François Bluche, *Louis XIV*, 1986 (Beat 3).
- Nobili obbligati a vivere a corte e cerimoniale quotidiano (*lever*, *coucher*, *grand couvert*: nel capitolo "lo guardano alzarsi al mattino, mangiare, andare a letto"); la Fronda (1648-1653) come ribellione dei grandi nobili durante la minore età del re: Gérard Sabatier, *Versailles ou la figure du roi*, 1999 (Beat 3).
- Limiti dell'assolutismo (venalità delle cariche, privilegi fiscali, stati provinciali, lentezza dei dispacci: 5-12 giorni a cavallo verso il sud del regno): William Beik, 1985; Sharon Kettering, *Patronage in Sixteenth- and Seventeenth-Century France*, 2002 (Beat 3).
- "L'État, c'est moi" come apocrifo (attribuzione del 1818 a Pierre-Édouard Lémontey; frase autentica sul letto di morte nel 1715): Pierre-Édouard Lémontey, *Essai sur l'établissement monarchique de Louis XIV*, Parigi, 1818; François Bluche, *Louis XIV*, Fayard, 1986 (Beat 3; [CONFLICT] "La frase di Luigi XIV").
- Dettagli sensoriali (cipria, muschio, lavanda, sego, cera d'api) e rito della *Viande du Roi*: Gérard Sabatier, 1999; Louis de Saint-Simon, *Mémoires*; William Beik, 1985 ([SHADOW] Beat 3).
- Life-hack del trasporto del cibo reale (campane metalliche, casse coibentate, bracieri portatili) e dicitura sulla distanza delle cucine: François Bluche, *Louis XIV*, 1986; Saint-Simon, *Mémoires* ([LIFE-HACK] Beat 3). La distanza numerica delle cucine è marcata **[NO SOURCE]** nel dossier (due cifre incoerenti fra loro): nel capitolo si usa solo la dicitura autorizzata "in un edificio separato, lontano dalla tavola del re", senza numero.
- Guardrail rispettati: nessuna cifra di distanza; "L'État, c'est moi" presentata e subito smentita da MEMO, non trattata come battuta storica autentica; nessun riscaldamento centrale, bagno con scarico, illuminazione a gas.
- **Da verificare prima della stampa:** il *Grand Commun*, l'edificio delle cucine indicato dal dossier, risulta costruito tra il 1682 e il 1684. Controllare che il 6 maggio 1682 le cucine fossero già in un edificio separato (anche provvisorio). Se non lo erano, spostare la scena di qualche anno o togliere la riga sulle cucine.

## Scena 3 — Il lago non obbedisce

- Valvasor, barone di Bogenšperk, ricerche sul lago di Cerknica tra il 1684 e il 1685, indebitamento per finanziare viaggi e officina calcografica: Janez Vajkard Valvasor, *Die Ehre deß Hertzogthums Crain*, Norimberga, 1689, Libro IV; Branko Reisp, *Janez Vajkard Valvasor: monografija*, Mladinska knjiga, Ljubljana, 1983 (Beat 4).
- Appunti in tedesco e latino; il latino come lingua comune degli studiosi europei del Seicento ("la lingua degli studiosi di tutta Europa"): dossier, Beat 5, [ANACHRONISM-WATCH] (latino o francese per le comunicazioni tra studiosi; Valvasor scrive in tedesco e corrisponde in latino e tedesco); Michael Hunter, *Establishing the New Science*, 1989.
- I tre nomi del lago, incluso il toponimo sloveno *Zjirknisko Jeſero*: Janez Vajkard Valvasor, "An extract of a letter written to the Royal Society out of Carniola...", *Philosophical Transactions*, vol. 16, issue 191 (1687), pp. 411-427; Digitalna knjižnica Slovenije (dLib.si) (Beat 4).
- Metodo di Valvasor: misure a fune, esplorazione degli inghiottitoi, raccolta di testimonianze dei pescatori e contadini locali: Branko Reisp, 1983; Boris Gombač, "Valvasorjevo življenje in delo", *Geografski obzornik*, 38/4 (1991); Notranjski muzej Postojna (Beat 4).
- La massima slovena sulle pratiche agricole e ittiche del lago ("V enem letu in na enem kraju ribariš, loviš in žanješ"): Janez Vajkard Valvasor, *Die Ehre deß Hertzogthums Crain*, 1689, Libro IV; Inštitut za raziskovanje krasa ZRC SAZU, *Acta Carsologica* (Beat 4).
- Modello dei sifoni di Valvasor e idrologia carsica moderna (il modello è oggi considerato errato): Andrej Kranjc, "Historical overview of karst research in Slovenia", *Acta Carsologica*, 30/2 (2001); Trevor R. Shaw, *Foreign Travellers in the Slovene Karst, 1537-1900*, ZRC SAZU, 2008 (Beat 4; [CONFLICT] "Spiegazione idrologica di Valvasor vs Idrologia carsica moderna").
- Pubblicazione della memoria a Londra (dicembre 1687) ed elezione a Fellow of the Royal Society il 14 dicembre 1687, senza che Valvasor viaggiasse mai a Londra: *Philosophical Transactions*, vol. 16, issue 191 (1687); The Royal Society Archives, Londra, MS Journal Book Original, vol. 8; Branko Reisp, 1983; Stanislav Južnič, "Valvasor — član Kraljeve družbe v Londonu", *Vakuumist*, 28/2 (2008) (Beat 5; [CONFLICT] "Presenza fisica di Valvasor a Londra nel 1687" — vietato narrativamente, rispettato nel capitolo tramite la riga di MEMO).
- Ruolo di Edmond Halley come traduttore e curatore della memoria: Marie Boas Hall, *Promoting Experimental Learning: Experiment and the British Royal Society, 1660-1727*, Cambridge University Press, 1991; Stanislav Južnič, 2008 (Beat 5).
- Dettagli sensoriali del lago (rombo sotterraneo, fango, canne marce, drevak): Janez Vajkard Valvasor, 1689; Branko Reisp, 1983; Notranjski muzej Postojna ([SHADOW] Beat 4).
- Life-hack del drevak a pertica e delle tavolette cerate per i rilievi: Janez Vajkard Valvasor, 1689, Libro IV; Branko Reisp, 1983; Boris Gombač, 1991 ([LIFE-HACK] Beat 4).
- Guardrail rispettati: nessun termine geologico moderno in bocca a Valvasor; nessuna unità del sistema metrico decimale; la Carniola non è presentata come Stato sloveno; il modello a sifoni non è mai validato come corretto; Valvasor non compare mai a Londra.

## MEMO GLOSSARIO

- **Assolutismo, Intendente**: William Beik, *Absolutism and Society in Seventeenth-Century France*, 1985 (Beat 3).
- **Rivoluzione scientifica, Filosofo naturale**: Paolo Rossi, *La nascita della scienza moderna in Europa*, 1997; Alexandre Koyré, *Études galiléennes*, 1939 (Beat 1: processo plurale e collettivo; *sensate esperienze* e *necessarie dimostrazioni*). La voce *Osservazione empirica* della struttura è stata sostituita alla revisione: il termine non compariva nel testo, mentre *rivoluzione scientifica* è la parola del manuale.
- **Società scientifica**: Michael Hunter, *Establishing the New Science: The Experience of the Early Royal Society*, Boydell Press, 1989; Thomas Sprat, *The History of the Royal-Society of London*, 1667 (Beat 5). Nel testo il termine compare nel MEMO finale della terza scena ("una società scientifica, la Royal Society").

## Cosa devi ricordare

- Punto 1 (Guerra dei Trent'anni: comincia nel Sacro Romano Impero tra la politica cattolica e asburgica dell'imperatore e i principi protestanti, poi diventa europea): Peter H. Wilson, 2009; Geoffrey Parker, 1997 (Beat 3).
- Punto 2 (Pace di Vestfalia: due trattati, Münster e Osnabrück; ridistribuzione di poteri e territori; convivenza tra confessioni; non crea in un giorno lo Stato moderno): *Instrumentum Pacis Monasteriense* e *Instrumentum Pacis Osnabrugense*, 24 ottobre 1648; Andreas Osiander, "Sovereignty, International Relations, and the Westphalian Myth", *International Organization*, 55/2 (2001), pp. 251-287; Derek Croxton, *Westphalia: The Last Christian Peace*, Palgrave Macmillan, 2013 (Beat 3; [CONFLICT] "Il mito di Vestfalia").
- Punto 3 (assolutismo di Luigi XIV con limiti): William Beik, 1985 (Beat 3).
- Punto 4 (rivoluzione scientifica come processo collettivo, Galileo e Valvasor come casi europei; processo a Galileo del 1633 per la difesa della tesi copernicana nel *Dialogo* del 1632): Paolo Rossi, 1997; Alexandre Koyré, *Études galiléennes*, Hermann, 1939; Archivio Apostolico Vaticano, *Miscellanea Armadi X*, vol. 204; Sergio Pagano (a cura di), *I documenti del processo di Galileo Galilei*, 1984 (Beat 1 e 4). Il riquadro dà solo il fatto, senza la contrapposizione "scienza contro fede" vietata dal dossier.

## Checkpoint

- Prove richiamate in A/B tratte direttamente dalle scene 2 e 3, già documentate sopra: per A, la riverenza al piatto del re e Valvasor pronto a cambiare il disegno; per B, ministri e lettere a cavallo, i debiti di Valvasor (Reisp 1983, Beat 4). Esito **B**: `chapter_index.md` registra **neither** nei capitoli 1 e 2; l'esito B in questo capitolo rispetta la regola di varietà (§1.5 della Style Bible) interrompendo la sequenza.

## Documento vero — credito per l'insegnante e per l'editore immagini

- **Oggetto:** tavola incisa e ripiegata con la pianta del lago di Cerknica e la sezione dei sifoni ipotizzati da Valvasor.
- **Fonte originale:** Janez Vajkard Valvasor, "An extract of a letter written to the Royal Society out of Carniola, by Mr. John Weichard Valvasor R. Soc. S. being a full and accurate description of the wonderfull lake of Zirknitz in that country", *Philosophical Transactions of the Royal Society*, vol. 16, issue 191 (dicembre 1687), pp. 411-427.
- **Holder:** The Royal Society, Londra.
- **Identificatore:** Picture Library Royal Society **RS.18850** (*Lake Cerknica*, 1687); DOI **10.1098/rstl.1686.0074**; *Philosophical Transactions*, vol. 16, issue 191 (dicembre 1687), pp. 411-427 e tavola annessa.
- **Scansione:** Royal Society Picture Library (scheda RS.18850) oppure Internet Archive, https://archive.org/details/Philosophicaltr16Roya (scansione Smithsonian Libraries / BHL, 300 PPI).
- **Licenza:** pubblico dominio (opera del 1687, autore morto nel 1693); credito alla Royal Society, Londra.
- **Trattamento ammesso:** solo pulizia di macchie e pieghe e bilanciamento del contrasto, nessun intervento generativo.

## Filo del mistero — "Il segno sulla pertica"

- Posizione e lunghezza conformi a `chapter_3_struttura.md`: tra CHECKPOINT e DEBRIEFING, nessun quarto episodio storico.
- Il segno di famiglia (tre tacche e una croce sulla pertica) è invenzione narrativa secondo `MYSTERY.md`: non compare nella memoria di Valvasor, nella tavola del 1687 né in alcun registro reale, come richiesto da D4 e D5.
- Interesse D9 (natura/animali): i pesci nelle pozze e la lettura dell'acqua e del fango da parte del barcaiolo sono gli stessi elementi già documentati nel Beat 4 del dossier, non un'aggiunta.

## Debriefing

- Sintesi del verdetto e richiamo a reti, denaro e prestigio come condizioni comuni a potere assoluto e nuova scienza: Mario Biagioli, 1993; Branko Reisp, 1983 (Beat 1 e 4). Valvasor costretto a vendere gran parte dei suoi castelli: Branko Reisp, 1983; Boris Gombač, 1991 (Beat 4).
- Aggancio al capitolo successivo (porto multietnico e salotto di studiosi, sovrani che "vogliono comandare da soli, ma usando la ragione", cioè il dispotismo illuminato): domanda guida del capitolo 4 in `PRD.md`, senza anticipare contenuti del dossier 4.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 4: Il secolo dei Lumi

> Fonti del dossier (`dossier_chapter_4.md`) usate in ogni parte del capitolo. Nessuna nota a piè di pagina compare nel testo per la lettrice: questa appendice è la sede delle fonti.

## Apertura

- Quadro generale dell'Illuminismo e separazione dei poteri di Montesquieu, *De l'esprit des loix*, Ginevra, 1748: Robert Shackleton, *Montesquieu: A Critical Biography*, Oxford University Press, 1961; Catherine Volpilhac-Auger, *Montesquieu*, Gallimard, 2017 (Beat 1).
- *Dei delitti e delle pene* di Cesare Beccaria, pubblicato anonimo a Livorno nel 1764: Franco Venturi, *Settecento riformatore: Da Muratori a Beccaria*, Einaudi, 1969 (Beat 4).
- La crepa dell'ipotesi ("la mano che apre le porte tiene ancora la chiave"): sintesi del dossier [CONFLICT] "Cronologia Porto Franco vs. Borgo Teresiano" e dei limiti della tolleranza asburgica, Lois C. Dubin, *The Port Jews of Habsburg Trieste*, Stanford University Press, 1999 (Beat 2).

## Scena 1 — La città non nasce da una firma

- Patente del porto franco firmata da Carlo VI il 18 marzo 1719, e non da Maria Teresa (allora di due anni): Archivio di Stato di Trieste, Fondo *Cesareo Regio Governo in Trieste*; Attilio Tamaro, *Storia di Trieste*, vol. II, Roma, 1924 (Beat 2; [CONFLICT] "Cronologia Porto Franco vs. Borgo Teresiano").
- Bonifica delle saline e cantieri del Borgo Teresiano avviati tra il 1749 e il 1751, sotto Maria Teresa: Archivio di Stato di Trieste, Mappe e disegni, fasc. *Borgo Teresiano*; Diana Barillari, *Trieste: Le nuove forme della città dal Settecento al Novecento*, Carocci, 2007 (Beat 2).
- Scavo del Canal Grande tra il 1754 e il 1756, a opera del perito idraulico Matteo Pirona: relazioni di scavo, Archivio di Stato di Trieste; Enrico Halupca, *Il Canal Grande di Trieste*, Lint, 2004 (Beat 2).
- Palificazione in rovere o larice fino allo strato solido, pavimenti rialzati e graticci di legno contro l'umidità: Matteo Pirona, relazioni idrauliche (1754-1756), AST; Roberto Finzi, Loredana Panariti, Giovanni Panjek (a cura di), *Storia economica e sociale di Trieste*, vol. I, Lint, 2001 ([LIFE-HACK] Beat 2).
- Patente del 20 febbraio 1751 per i mercanti ortodossi greci e illirici (culto privato, esenzione dal servizio militare, chiesa comune sulle saline bonificate): Sovrana Patente di Maria Teresa, 1751; Marco Dogo, *Una nazione di pio transito*, IRSML, 1986 (Beat 2).
- Limiti concreti della tolleranza asburgica (niente campane pubbliche, niente cariche politiche superiori): Lois C. Dubin, 1999, pp. 95-132 (Beat 2).
- "Trieste non era un borgo di pescatori": rigetto del mito divulgativo, Attilio Tamaro, 1924; SIUSA, fondo *Comunità ebraica di Trieste* (Beat 2; [CONFLICT] "Natura iniziale di Trieste nel 1719").
- Popolazione: "poche migliaia di abitanti" per il 1719 (stima 3.500-4.000) e "supera di molto i diecimila abitanti" per gli anni Ottanta, dicitura imposta dal dossier perché i censimenti citati si fermano al 1775 (10.470 abitanti): Archivio Generale del Comune di Trieste, Registri dei censimenti teresiani; Pasquale Villani, "La popolazione di Trieste nel secolo XVIII", *Quaderni Storici*, 1974 (Beat 2; **[NO SOURCE]** risolto con la dicitura prudente indicata dal dossier).
- Dettagli sensoriali (fango salmastro, tonfo della battipalo, polvere di calcare del Carso) e vele quadre dei trabaccoli: Matteo Pirona, perizia tecnica per il Consiglio di Commercio di Trieste, 1754, AST ([SHADOW] Beat 2).
- Guardrail rispettati: nessuna cifra demografica non autorizzata; nessun "Venezia Giulia"; la patente del 1719 non è mai confusa con la città già costruita; i pali, le carriole e i blocchi di calcare restano manuali, senza gru a motore né cemento.

## Scena 2 — Il sigillo e la prova

- Decreto aulico del 2 gennaio 1776, abolizione della tortura giudiziaria nei domini austriaci e boemi: Hofdekret di Maria Teresa, 2 gennaio 1776, Archivio di Stato di Vienna (HHStA); Ernst Wangermann, *The Austrian Achievement 1700-1800*, Thames and Hudson, 1973 (Beat 4).
- *Dei delitti e delle pene*, pubblicato anonimo a Livorno nel 1764 (tipografia di Marco Coltellini), e argomento della tortura come "criterio di robustezza" e non di verità: Cesare Beccaria, *Dei delitti e delle pene*, cap. XII; Gianni Francioni, *Cesare Beccaria: Dei delitti e delle pene. Edizione critica*, Mediobanca, 1984 (Beat 4).
- Ruolo del consigliere di corte Joseph von Sonnenfels e del co-reggente Giuseppe II nella pressione per l'abolizione: Joseph von Sonnenfels, *Über die Abschaffung der Tortur*, 1775; Paul Bernard, *Jesuits and Jacobins*, University of Illinois Press, 1971 (Beat 4).
- *Constitutio Criminalis Theresiana* del 1768, che regolamenta e illustra la tortura con tavole incise, firmata dalla stessa sovrana otto anni prima dell'abolizione: *Constitutio Criminalis Theresiana*, Wien, 1768; Martin Schennach, *Das Strafrecht der Theresiana*, Böhlau, 2008 (Beat 4; [CONFLICT] "Origine dell'abolizione della tortura nel 1776").
- Motivazione dell'abolizione come calcolo politico-giudiziario (confessioni false, errori processuali) e non slancio di bontà: Ernst Wangermann, 1973; Helmut Reinalter, *Joseph von Sonnenfels*, Böhlau, 1988 (Beat 4; [CONFLICT] "Sensibilità morale di Maria Teresa vs calcolo politico").
- Procedura di sigillatura (ceralacca, capsula, cordoni di seta) e trasmissione postale con ricevuta a ogni stazione, lettura pubblica da parte del parroco: Archivio di Stato di Vienna (HHStA), Registri della Cancelleria Aulica di Giustizia; Archivio di Stato di Gorizia, fondo *Cesareo Regio Tribunale Provinciale* ([LIFE-HACK] Beat 4).
- Dettagli sensoriali (penna d'oca, sabbia sull'inchiostro, ceralacca riscaldata): Archivio di Stato di Vienna, Registri della Cancelleria Aulica di Giustizia, 1776-1787 ([SHADOW] Beat 4).
- Guardrail rispettati: nessuna cifra o citazione apocrifa attribuita a Beccaria; l'abolizione della tortura non è mai presentata come pietà materna della sovrana; nessuna tecnologia giudiziaria posteriore (impronte, macchina da scrivere, carcere a celle individuali).

## Scena 3 — La biblioteca senza statuto

- Žiga Zois, ritorno a Lubiana nella primavera 1780 dopo il viaggio di studi e il primo attacco di gotta a Roma: *Slovenska biografija*, voce "Zois pl. Edelstein, Žiga (1747-1819)", ZRC SAZU; Zmago Šmitek, *Kristalni spomin: Žiga Zois in njegov čas*, Mladinska knjiga, 1997 (Beat 3).
- Anton Tomaž Linhart, introdotto nella casa di Zois attorno al 1781, residente nella casa Gasparini accanto al palazzo di Zois tra il 1788 e il 1792: *Slovenska biografija*, voce "Linhart, Anton Tomaž (1756-1795)", ZRC SAZU; Janko Kos, *Anton Tomaž Linhart*, Partizanska knjiga, 1986 (Beat 3).
- *Versuch einer Geschichte von Krain*, primo volume pubblicato in tedesco a Lubiana nel 1788, popolo slavo unito dalla lingua oltre i confini provinciali: Anton Tomaž Linhart, *Versuch einer Geschichte von Krain und den übrigen Ländern der südlichen Slaven Oesterreichs*, vol. I, Johann Friedrich Eger, Laibach, 1788; Bogo Grafenauer, *Linhartovo zgodovinopisno delo*, SAZU, 1979 (Beat 3).
- Linhart come illuminista bilingue e funzionario asburgico, non nazionalista ottocentesco: Janko Kos, *Razsvetljenstvo na Slovenskem*, Cankarjeva založba, 1980; Peter Štih, *Linhartov Poskus zgodovine Kranjske v luči sodobnega zgodovinopisja*, ZRC SAZU, 1996 (Beat 3; [CONFLICT] "Nazionalità e appartenenza linguistica di Anton Tomaž Linhart").
- Rete commerciale del ferro usata per acquistare libri (fattori a Vienna, Trieste, Venezia), casse di pino foderate di latta, collocazione al secondo piano lontano dalle piene, catalogo tascabile: France Kidrič, *Zoisova korespondenca 1785-1804*, Ljubljana, 1939; Zmago Šmitek, 1997 ([LIFE-HACK] Beat 3).
- "Una collezione privata di alcune migliaia di libri": dicitura imposta dal dossier per il conflitto numerico fra il Beat 3 (circa 4.000 volumi, catalogo Korn 1821) e il dossier del capitolo 5 (circa 5.000 volumi); nessuna cifra secca usata nel testo: Wilhelm Korn, *Verzeichnis der Zoisischen Bibliothek*, 1821; Narodna in univerzitetna knjižnica (NUK), fondo *Zoisova knjižnica* (Beat 3; [CONFLICT tra dossier] "biblioteca di Zois", vedi anche dossier 5 — **[ESTIMATE]**).
- Circolo di Zois come rete informale di patronato, senza atto di fondazione né statuto: Bogo Grafenauer, 1979; *Slovenska biografija*, voce "Zois pl. Edelstein, Žiga" (Beat 3; [CONFLICT] "Natura del Circolo di Zois").
- Riforme scolastiche di Maria Teresa (1774) e allentamento della censura di Giuseppe II (1781) come varco usato dal circolo oltre le intenzioni burocratiche di Vienna: Helmut Reinalter, *Aufgeklärter Absolutismus und Revolution*, Wien, 1980 (Beat 3).
- Dettagli sensoriali (stufa di maiolica verde, cera d'api sui dorsi, luce invernale dalla Ljubljanica, minerali su velluto): Wilhelm Korn, 1821; Zmago Šmitek, 1997 ([SHADOW] Beat 3). La sedia a tre ruote di Zois non compare: nel 1788 la paralisi alle gambe non era ancora completa (diventa tale verso il 1793), come vincolato dall'[ANACHRONISM-WATCH] del Beat 3.
- Guardrail rispettati: mai "accademia" o "società segreta" per il circolo; Linhart non propone mai uno Stato sloveno; nessuno sloveno standard moderno; nessuna sedia a rotelle prima del tempo.

## MEMO GLOSSARIO

- **Illuminismo, Separazione dei poteri**: Robert Shackleton, 1961; Catherine Volpilhac-Auger, 2017; Montesquieu, *De l'esprit des loix*, Libro XI, cap. VI (Beat 1).
- **Dispotismo illuminato**: Franco Venturi, 1969; Helmut Reinalter, *Die Aufklärung in Österreich*, Peter Lang, 1991 (Beat 2 e 3: riforme dall'alto che non trasferiscono sovranità).
- **Porto franco**: patente di Carlo VI del 18 marzo 1719, Archivio di Stato di Trieste (Beat 2).
- **Mecenatismo**: uso del patrimonio di Zois per sostenere Linhart e la rete di studiosi, France Kidrič, 1939 (Beat 3).

## Cosa devi ricordare

- Punto 1 (Montesquieu e separazione dei poteri; Beccaria e la tortura come criterio di robustezza, non di verità): Robert Shackleton, 1961; Cesare Beccaria, 1764, cap. XII (Beat 1 e 4).
- Punto 2 (dispotismo illuminato: riforma dall'alto senza sovranità ai sudditi): Lois C. Dubin, 1999; Helmut Reinalter, 1991 (Beat 2, 3 e 4).
- Punto 3 (porto franco del 1719; Borgo Teresiano e Canal Grande come lavoro di decenni sotto Maria Teresa): Attilio Tamaro, 1924; Enrico Halupca, 2004 (Beat 2).
- Punto 4 (circolo di Zois come rete privata e informale): Bogo Grafenauer, 1979; *Slovenska biografija* (Beat 3).

## Checkpoint

- Prove richiamate in A/B tratte dalle tre scene, già documentate sopra: per A, la patente del 1719 e le riforme scolastiche e di censura di Vienna; per B, il lavoro di pali e mercanti a Trieste e la rete di Zois e Linhart a Lubiana. Esito **A**: `chapter_index.md` registra **neither** nei capitoli 1 e 2 e **B** nel capitolo 3; l'esito A in questo capitolo introduce una variante ancora assente nella sequenza e rispetta la regola di varietà (§ 1.5 della Style Bible).

## Documento vero — credito per l'insegnante e per l'editore immagini

- **Oggetto:** *Pianta della Ces.a Reg.a Maritima Città e Porto franco di Trieste* (così nel cartiglio), pianta manoscritta acquerellata, **circa 1780**. Il cartiglio di sinistra ha la legenda a-x (a "Citta Vecchia", b "Citta Teresiana", l "Canal Grande", f "Progettato Molo per finimento del Porto", o "Progettao Basino per Depositorio de Legnami di Rovere") e la "Scala di Klaffteri 150 Vienesi". Il cartiglio di destra ("Spiegazione dell'Operazioni fatte da me Carlo D[ini?], Proto dell'Imp.[le] Fab.[ca] e de Progeti coloriti di Gialo") divide i lavori in due colonne, **"Operazioni"** e **"Progetti"**: è la base della domanda del capitolo. La data "(1780 circa)" è solo un'annotazione a matita, posteriore, accanto al titolo. In basso a sinistra c'è un numero d'inventario a mano, "3363", di un detentore non identificato. Lettura fatta dal revisore sulla riproduzione di Commons (1920 × 1191 px), 6 novembre 2026.
- **Autore:** incerto. Il cognome del "proto" nel cartiglio di destra va letto su una scansione ad alta risoluzione prima della stampa. **[CORRETTO in revisione]** La versione precedente attribuiva la pianta a "Pietro Stroll (*Petrus Stroll*), 1781", citando un cartiglio *"disegniata l'anno 1781. Petrus Stroll fecit"*. Quella scritta non compare sulla riproduzione e la pagina di Commons non la riporta: l'attribuzione non va usata.
- **Holder e segnatura:** **NON VERIFICATI, bloccante per la stampa.** La pagina di Wikimedia Commons dà "circa 1780" e "Unknown author", e come fonte solo un'immagine del sito informatrieste.eu, senza istituzione né segnatura. La voce precedente ("Archivio Generale del Comune di Trieste / Civici Musei di Storia ed Arte", "Archivio del Magistrato Civico di Trieste, Sezione Cartografia Urbana, serie Piante e Mappe del Borgo Teresiano") non ha riscontro sulla pagina: non usarla. Il photo researcher deve trovare l'originale, partendo dal numero "3363", e averne la segnatura.
- **Riproduzione digitale:** Wikimedia Commons, `File:Pianta_della_Ces.a_Reg.a_Marittima_Città_e_Porto_franco_di_Trieste.jpg` — https://commons.wikimedia.org/wiki/File:Pianta_della_Ces.a_Reg.a_Marittima_Citt%C3%A0_e_Porto_franco_di_Trieste.jpg
- **Licenza:** pubblico dominio (PD-old-100-expired, Public Domain Mark 1.0, secondo la pagina di Commons).
- **La pianta della BnF non è la stessa:** *Pianta del Ces. Reg. porto franco di Trieste*, manoscritto a colori su tela, 63 × 91 cm, "Scalla di 200 Klaffter", datato "[ca 17..]", senza autore. Parigi, BnF, Cartes et plans, GE SH 18 PF 90 DIV 18 P 9 (catalogue.bnf.fr ark:/12148/cb48586845q, letto il 6 novembre 2026). Titolo e scala sono diversi: è un'altra pianta, non una scansione migliore di questa. Se l'originale della pianta di Commons non si trova, la si può sostituire con questa, che ha una segnatura verificata. In quel caso vanno riscritti la didascalia e la domanda del capitolo, perché la colonna "Progetti" è solo nella pianta di Commons.
- **Trattamento AI ammissibile:** solo pulizia del fondo (gore d'umidità, pieghe) e regolazione dei contrasti per la leggibilità delle legende; vietato aggiungere edifici o alterare la forma del Canal Grande.
- **Nota per l'impaginazione:** nessuna segnatura da inventare. Finché holder e segnatura non sono verificati, la didascalia resta quella del capitolo ("verso il 1780", autore incerto).

## Mappa e linea del tempo — credito per l'insegnante

- **Mappa** (`[MAPPA — LE RIFORME E LE LORO RETI NEL SETTECENTO]`): coordinate e dati verificati nel dossier per Trieste, Lubiana, Vienna, Milano e Livorno; nessun confine nazionale moderno; il punto di Breznica non è stato inserito perché i dati su Anton Janša e i frontali d'arnia non sono ancora entrati nel dossier (`images_chapter_4.md`, sezione MAP).
- **Linea del tempo** (`[LINEA DEL TEMPO — RIFORME DALL'ALTO, CAMBIAMENTI SUL CAMPO (1719–1788)]`): le otto ancore cronologiche (1719, 1754-1756, 1764, 1768, 1776, 1780, 1781, 1788) sono tutte verificate nel dossier, elencate in `images_chapter_4.md`, sezione TIMELINE.

## Filo del mistero — "Il segno sul carro"

- Posizione e lunghezza conformi a `chapter_4_struttura.md`: nel debriefing, dopo il verdetto e prima dell'ultima domanda; nessun quarto episodio storico.
- Continuità delle opzioni del mistero: `chapter_4_struttura.md` registra le opzioni A già rese canoniche nei capitoli 0-3 (campanello, botte di sale a Lubiana 1489, carro a Schwäbisch Hall, pertica del barcaiolo a Cerknica); questo capitolo prosegue con l'opzione A.
- Il segno delle tre tacche e la croce, inciso sul fianco di un carro di pietra carsica al cantiere di Trieste del 1755, è invenzione narrativa secondo `MYSTERY.md`: non compare in alcun documento reale né nella pianta di Trieste di circa 1780, come richiesto da D4 e D5. Il dossier del Beat 2 documenta i carri di pietra e i carrettieri dalle cave di Monrupino e Aurisina, ma non il marchio, che resta fittizio.
- L'indizio dell'arnia previsto da `chapter_4_struttura.md` (Anton Janša, frontali d'arnia dipinti) non è stato usato perché il dossier non contiene ancora la cronologia verificata di Janša né la datazione dei frontali in Alta Carniola; la struttura segnala il gap tra i `RESEARCHER GAPS`. Il segno è stato spostato sul carro di pietra del Beat 2, già documentato, per non introdurre un fatto non verificato.
- Scommessa invariata secondo `chapter_index.md`: Maja 1, Alex 0. Alex consegna la pista senza vantarsene; Maja applica i tre dati (è un carro di pietra, il segno è inciso nel legno come sul campanello, non è prova di parentela) senza che Alex la corregga: passo coerente con la "prima piccola fiducia" già raggiunta nel capitolo 3.
- Interesse D9 (natura/animali): nessuno in questo filo; i tratti del presente di Maja (cuffie, k-pop) restano fuori dalla scena storica, solo nel debriefing a Mission Control.

## Debriefing

- Sintesi del verdetto A e della correzione B, con richiamo alle tre tappe (decreto sigillato da Vienna, cantiere di Trieste, circolo di Lubiana): sintesi delle fonti già citate per le tre scene (Beat 2, 3 e 4).
- Una cosa non sappiamo ancora (fin dove si sarebbero spinti gli studiosi di Lubiana senza la censura di Vienna): domanda aperta coerente con Helmut Reinalter, 1980, sul rapporto dialettico fra il circolo e l'Impero (Beat 3).
- Aggancio al capitolo successivo (potere che sale dal popolo, dall'altra parte dell'Atlantico): domanda guida del capitolo 5 in `PRD.md`, senza anticipare contenuti del dossier 5.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 5: Rivoluzione americana e rotte atlantiche

> Fonti del dossier (`dossier_chapter_5.md`) usate in ogni parte del capitolo. Nessuna nota a piè di pagina compare nel testo per la lettrice: questa appendice è la sede delle fonti.

## Apertura

- Catena manualistica e crepa iniziale (biblioteca di Zois con libri sull'America ma senza traccia dei due testi politici): dossier, Beat 4, "IL POSTO VUOTO DOCUMENTARIO", Luka Vidmar, "Zois in cenzura", in Tanja Žigon et al. (ur.), *Slovenski literati in cesarska cenzura v dolgem 19. stoletju*, Založba ZRC, 2023 (righe 109, 114-115 del dossier).
- Nomina del primo console statunitense a Trieste nel 1797, citata solo nella linea del tempo d'apertura, non come scena: U.S. Department of State, Office of the Historian; U.S. National Archives, RG 59 (righe 85-89 del dossier, Beat 3).
- Posizione cronologica rispetto al capitolo 4 (chiuso a Lubiana nel 1788): `chapter_5_struttura.md`, sezione OPENING PAGE.

## Scena 1 — Il tè che costa meno

- Il *Tea Act* del 10 maggio 1773 non introduce una nuova tassa: riduce il prezzo del tè della Compagnia britannica delle Indie Orientali mantenendo il dazio Townshend di 3 penny a libbra: UK Parliament (*parliament.uk*, Act 13 Geo. III c. 44); Benjamin L. Carp, *Defiance of the Patriots: The Boston Tea Party and the Making of America*, Yale University Press, 2010, pp. 24-48 (riga 23 del dossier).
- Le due ragioni del rifiuto coloniale (tassazione senza rappresentanza; monopolio che esclude i mercanti indipendenti): Benjamin L. Carp, 2010; Massachusetts Historical Society (riga 24).
- Cronologia della notte del 16 dicembre 1773 a Griffin's Wharf, le tre navi *Dartmouth*, *Eleanor* e *Beaver*: Massachusetts Historical Society; Old South Meeting House (*december16.org* / *nps.gov*) (righe 27-31).
- 342 casse distrutte in circa tre ore, nessun ferito grave tranne John Crane, nessun altro carico toccato: East India Company Records, British Library; Benjamin L. Carp, 2010 (riga 32).
- Valore del tè distrutto: usata solo la dicitura "un carico di grande valore", come impone il dossier perché la conversione in valuta odierna non ha fonte **[NO SOURCE, risolto con la dicitura indicata]**; numero dei partecipanti reso con l'intervallo prudente "tra sessanta e più di centotrenta": Benjamin L. Carp, 2010; Alfred F. Young, *The Shoemaker and the Tea Party*, Beacon Press, 1999 (riga 34).
- Il nome "Boston Tea Party" è posteriore (anni 1830) e non compare nei dialoghi del 1773, in base al divieto dell'[ANACHRONISM-WATCH] del Beat 1: Alfred F. Young, 1999 (righe 33 e 177).
- Risposta britannica della primavera 1774 (Coercive Acts: nel testo solo la chiusura del porto e il divieto delle assemblee senza permesso del governatore, dopo la revisione) e convocazione del Primo Congresso Continentale a settembre: UK Parliament; Peter D. G. Thomas, *Tea Party to Independence*, Oxford University Press, 1991 (righe 36-41).
- Il monopolio "minacciava" i mercanti indipendenti: nel testo "rischiano di restare senza lavoro", non "perdono il lavoro" (riga 26).
- Dettagli sensoriali (quercia bagnata, pece, alghe, fuliggine, colpi di scure) e la fodera di piombo saldata delle casse come [LIFE-HACK]: Benjamin L. Carp, 2010; Alfred F. Young, 1999; Philip D. Curtin, *Cross-Cultural Trade in World History*, Cambridge University Press, 1984 (righe 131-132).
- Guardrail rispettati: nessun costume nativo da film; nessuna espressione moderna in bocca ai partecipanti; nessuna gru o container (righe 172-178 dell'[ANACHRONISM-WATCH]).

## Scena 2 — Due fogli, un noi troppo stretto

- Cronologia distinta del 2 luglio (voto), 4-5 luglio (stampa del *Dunlap broadside*, circa 200 copie) e 2 agosto 1776 (pergamena firmata dalla maggioranza): U.S. National Archives (*archives.gov*); Pauline Maier, *American Scripture: Making the Declaration of Independence*, Alfred A. Knopf, 1997 (righe 46-49, 52).
- Principio della sovranità popolare e del consenso dei governati, testo della Dichiarazione: Pauline Maier, 1997; Garry Wills, *Inventing America*, Doubleday, 1978 (riga 53).
- Riconoscimento britannico solo il 3 settembre 1783 (Trattato di Parigi), dopo sette anni di guerra, e debolezza degli Articoli di Confederazione: Richard B. Morris, *The Peacemakers*, Harper & Row, 1965; Gordon S. Wood, *The Creation of the American Republic, 1776-1787*, University of North Carolina Press, 1969 (righe 57-58).
- Firma della Costituzione il 17 settembre 1787 da 39 delegati su 42; federalismo e separazione dei poteri: U.S. National Archives; Richard Beeman, *Plain, Honest Men*, Random House, 2009 (righe 59-61, 66-71).
- Requisiti di voto non uniformi, esclusione delle donne, compromessi sulla schiavitù (clausola dei tre quinti): Alexander Keyssar, *The Right to Vote*, Basic Books, 2000; David Waldstreicher, *Slavery's Constitution*, Hill and Wang, 2009 (righe 72-78).
- Popoli nativi non contati per seggi e tasse, cittadinanza solo con l'Indian Citizenship Act del 1924: formulazione corretta imposta dal dossier dopo la correzione **[CORRETTO storia_c2]** della voce precedente, errata ("esplicitamente esclusi dalla cittadinanza"); U.S. Constitution, Art. I, sez. 2; Indian Citizenship Act, 43 Stat. 253 (1924) (riga 79).
- Frazione di aventi diritto al voto (6-8%) resa nel testo come "piccola frazione", senza cifra secca: Alexander Keyssar, 2000 **[ESTIMATE]** (riga 80).
- Dettagli sensoriali del torchio di John Dunlap e della sala chiusa della Convenzione, e il broadside come [LIFE-HACK] per far viaggiare l'idea più in fretta di un libro: Richard Beeman, 2009; Rollo G. Silver, *The American Printer, 1787-1825*, University Press of Virginia, 1967 (righe 135-138).
- Guardrail rispettati: non si dice che tutti firmano il 4 luglio; non si usa "Stati Uniti" prima del 2-4 luglio 1776; nessun suffragio universale o cabina di voto moderna (righe 186-189 dell'[ANACHRONISM-WATCH]).

## Scena 3 — Il libro che non c'è

- Žiga Zois e il suo circolo sul Breg, con Jernej Kopitar segretario e bibliotecario dal 1797: Luka Vidmar, *Zoisova literarna republika*, Založba ZRC, 2010; *Slovenska biografija*, voce "Zois, Žiga", ZRC SAZU (riga 105).
- Consistenza della biblioteca resa come "alcune migliaia di libri", dicitura imposta dal **[CONFLICT tra dossier]** fra questo dossier (2.296 titoli, circa 5.000 volumi, acquisto 1823) e il dossier 4 (circa 4.000 volumi, acquisto 1827): Luka Vidmar (ur.), *Zois: Študije*, Založba ZRC, 2025; Sonja Svoljšak, "Zoisova knjižnica: rekonstrukcija v COBISS+", *Knjižnica*, 63/3-4 (2019) (riga 107).
- Catalogazione per lingue (latino, tedesco, francese, italiano, inglese) e per materie, cataloghi del 1780, 1782, 1797, 1810, 1821: Arhiv Republike Slovenije (ARS); Sonja Svoljšak, 2019 (riga 108).
- Opere geografiche sull'America presenti in biblioteca (Robertson, Chastellux, Adair, Long): Luka Vidmar & Sonja Svoljšak, *In vendar so jih brali*, NUK / ZRC SAZU, 2018 (righe 109-113).
- **IL POSTO VUOTO DOCUMENTARIO**: nessuna traccia della Dichiarazione o della Costituzione nei cataloghi o nella corrispondenza superstite, nessuna menzione nel *Wöchentlicher Auszug von Zeitungen* / *Laibacher Zeitung*: Luka Vidmar, "Zois in cenzura", 2023; dLib.si (righe 114-115).
- Censura preventiva asburgica dopo la congiura giacobina del 1794: Luka Vidmar, "Zois in cenzura", 2023; Helmut Reinalter, *Jakobiner in der Habsburgermonarchie*, Vienna, 1977 (righe 116-119).
- Rete libraria di Zois (fiere tedesche, libraio Viljem Henrik Korn, corrispondenti a Vienna, Trieste, Venezia; fornitori paralleli, non una catena di passaggi: il testo non dice più chi scrive a chi) e canale delle casse di minerali per far passare i volumi sensibili alla dogana, come [LIFE-HACK]: Luka Vidmar, *Zoisova literarna republika*, 2010; Luka Vidmar, "Zois in cenzura", 2023 (righe 120, 149-152).
- Condizione fisica di Zois nel 1797 (gotta, paralisi delle gambe, sedia a rotelle): Luka Vidmar, 2010; *Slovenska biografija* (riga 123).
- Dialoghi e seduta di catalogazione dichiarati ricostruiti, come impone il dossier **[RECONSTRUCTED]**: Luka Vidmar, 2010, 2023 (riga 124). Il catalogo del 1797 documentato è quello dei libri slavi (riga 108); il registro generale che Kopitar compila nella seduta è ricostruito, e la riga di MEMO dice "I cataloghi di Zois", non "il catalogo del 1797". Il posto vuoto vale per tutti i cataloghi (1780, 1782, 1797, 1810, 1821: riga 114).
- Guardrail rispettati: nessun dibattito americano inventato nel circolo; nessuna cifra secca sulla biblioteca; nessun concetto di "Slovenia" come Stato; nessuna lampada a petrolio o schedario moderno (righe 199-205 dell'[ANACHRONISM-WATCH]).

## MEMO GLOSSARIO

- **Mercantilismo**: catena dei provvedimenti fiscali 1764-1770 e logica dello Stato che usa le colonie per arricchirsi, John R. Alden, *A History of the American Revolution*, Knopf, 1969, pp. 85-120 (Beat 1, riga 16).
- **Monopolio**: concessione del *Tea Act* alla Compagnia britannica delle Indie Orientali, Benjamin L. Carp, 2010 (Beat 1, riga 23).
- **Sovranità popolare**: principio della Dichiarazione d'Indipendenza, Pauline Maier, 1997 (Beat 2, riga 53).
- **Federale**: architettura costituzionale del 1787, Gordon S. Wood, *The Idea of America*, Penguin, 2011 (Beat 2, riga 66).
- **Censura preventiva**: regime di polizia asburgico dopo il 1794, Helmut Reinalter, 1977 (Beat 4, riga 118).

## Cosa devi ricordare

- Punto 1 (Tea Act, monopolio, tassazione senza rappresentanza): righe 23-24 del dossier.
- Punto 2 (Dichiarazione e consenso dei governati): righe 46, 53 del dossier.
- Punto 3 (Costituzione, federalismo, voto ristretto, schiavitù): righe 59-78 del dossier.
- Punto 4 (libri di Zois sull'America, nessuna prova dei due testi politici): righe 109, 114-115 del dossier.

## Checkpoint

- Domanda del checkpoint, dopo la revisione: "Nel 1797 le parole di Filadelfia erano già arrivate nel circolo di Zois?" (prima: "l'idea di sovranità popolare"). Le prove del capitolo riguardano i due testi americani; l'idea in sé, nel 1797, circolava nella monarchia anche per la via francese, come mostrano la congiura giacobina del 1794 e la censura che ne segue (righe 116-119).
- Prove richiamate in A/B già documentate sopra: per A, la rete libraria di Zois (righe 120, 149-152) e la censura del 1797 (righe 116-119); per B, il posto vuoto nei cataloghi (riga 114) e l'assenza nel giornale cittadino (riga 115).
- Esito **open question**: `chapter_index.md` registra neither nei capitoli 1 e 2, B nel capitolo 3, A nel capitolo 4; l'esito aperto di questo capitolo introduce il quarto tipo ancora mancante nella sequenza e non ripete nessuno degli ultimi due, come richiesto da `chapter_5_struttura.md`, sezione CHECKPOINT.

## Documento vero — credito per l'insegnante e per l'editore immagini

- **Oggetto:** *In Congress, July 4, 1776. A Declaration by the Representatives of the United States of America, in General Congress Assembled* (*Dunlap Broadside*, esemplare del "secondo stato", secondo la classificazione di Frederick R. Goff, 1976), manifesto a stampa a foglio singolo, composto e impresso nella notte tra il 4 e il 5 luglio 1776, tiratura originaria stimata in circa 200 copie.
- **Autori:** testo del Secondo Congresso Continentale, comitato di redazione (Thomas Jefferson, John Adams, Benjamin Franklin, Roger Sherman, Robert R. Livingston); firme di autenticazione a stampa di John Hancock (Presidente) e Charles Thomson (Segretario); tipografo John Dunlap (1747-1812), Filadelfia, angolo tra Market e Second Street.
- **Holder e segnatura:** Washington, D.C., Library of Congress, Rare Book and Special Collections Division, Printed Ephemera Collection. Call Number *Broadside portfolio 39b*; LCCN **2003576546**. Collezione Peter Force, acquistata dalla Library of Congress nel 1867.
- **URL:** https://www.loc.gov/item/2003576546/
- **Riproduzione digitale:** Wikimedia Commons, `File:Dunlap broadside copy of the United States Declaration of Independence, LOC.jpg`.
- **Licenza:** pubblico dominio pieno (dichiarazione della Library of Congress: "No known restrictions on publication"; PD-scan / PD-US-expired / PD-old-100).
- **Avvertenza sui metadati:** il file di Wikimedia Commons riporta per errore di caricamento l'anno "1774" nel campo cronologico. Non va usato: la stampa è della notte del 4-5 luglio 1776. (`images_chapter_5.md`, sezione DOCUMENT.)
- **Didascalia usata nel capitolo:** dice che è un manifesto a foglio singolo tirato in circa duecento copie, e non la pergamena firmata dalla maggioranza dei delegati il 2 agosto 1776, come richiesto da `chapter_5_struttura.md`.
- **Domanda al lettore (cambiata in revisione):** "il titolo è a lettere grandi, il testo a lettere piccole e fitte. A chi serviva il titolo, e a chi il testo?" La domanda della struttura ("perché un foglio e non un libro?") aveva già la risposta nella seconda scena e nella didascalia. Risposta attesa: il titolo si legge da lontano, sul foglio affisso alla porta della taverna; il testo lo legge da vicino chi lo legge ad alta voce agli altri (Life-Hack, riga 138). Nell'impaginazione il titolo e le righe di testo devono essere leggibili: se serve, un riquadro ingrandito della testata e di qualche riga.
- **Verifica del revisore (6 novembre 2026), bloccante per la stampa:** la pagina di Wikimedia Commons conferma solo che l'esemplare è "held at the Library of Congress", che è in pubblico dominio negli Stati Uniti (con l'avvertenza che potrebbe non esserlo fuori) e che la fonte è la vecchia pagina LoC `lcweb2.loc.gov ... rbc0001_2004pe76546`; riporta ancora l'anno sbagliato 1774. La scheda https://www.loc.gov/item/2003576546/ ha rifiutato l'accesso automatico (HTTP 403): **segnatura "Broadside portfolio 39b", LCCN 2003576546, provenienza Peter Force, "secondo stato" di Goff e dichiarazione dei diritti non sono verificati.** Vanno letti a mano sulla scheda LoC prima della stampa, come chiedeva già `chapter_5_struttura.md`; se l'LCCN non corrisponde, usare l'esemplare NARA (NAID 301682) indicato in `images_chapter_5.md` e rifare la scheda.
- **Trattamento AI ammissibile:** solo regolazione di contrasto e punto di bianco per leggibilità, e ritaglio dei margini neutri; vietato ogni intervento generativo o di inpainting sul testo o sulla carta.

## Mappa e linea del tempo — credito per l'insegnante

- **Mappa** (`[MAPPA — DALLE COLONIE ALLE TERRE ASBURGICHE]`): coordinate verificate nel dossier per Boston, Filadelfia, Trieste e Lubiana; legenda "rotte commerciali e librarie possibili" per le rotte atlantiche verso Londra e Amsterdam, perché non è l'itinerario provato della Dichiarazione o della Costituzione; nessuna coordinata di Londra o Amsterdam, non ancora presenti nel dossier (`images_chapter_5.md`, sezione MAP).
- **Linea del tempo** (`[LINEA DEL TEMPO — DAL TÈ AL CATALOGO (1773-1797)]`): le sei ancore cronologiche (16 dicembre 1773; 2-4 luglio 1776; 3 settembre 1783; 17 settembre 1787; 4 marzo 1789; 1797) sono tutte verificate nel dossier, elencate in `images_chapter_5.md`, sezione TIMELINE.

## Filo del mistero — "La cassa nel cortile"

- Posizione e lunghezza conformi a `chapter_5_struttura.md`, sezione THREAD: in chiusura, dopo il verdetto e prima della domanda sul capitolo 6; non è una quarta parte storica.
- La cassa di campioni minerali con tre tacche e una croce è invenzione narrativa: non compare in alcun documento reale, come richiesto da D4 e D5 e confermato da `images_chapter_5.md`, voce "OTHER CANDIDATES" n. 7 ("elemento narrativo fittizio"). Il canale delle casse di minerali per i libri di Zois è invece documentato (righe 149-152 del dossier), ma il contenuto della cassa specifica resta "non visto", senza collegarla alla famiglia di Maja.
- Scommessa invariata secondo `chapter_index.md`: Maja 1, Alex 0. Alex accetta il limite della prova senza che Maja lo umili, un passo coerente con la fiducia reciproca già avviata nei capitoli precedenti.
- Interesse D9: solo il casco della bicicletta di Maja alla base, nel presente; nessuna bicicletta nelle scene storiche di 1773, 1776, 1787 o 1797.

## Debriefing

- Sintesi del verdetto aperto, con richiamo alle tre tappe (Boston, Filadelfia, Lubiana): sintesi delle fonti già citate per le tre scene.
- Una cosa non sappiamo ancora (se i testi siano arrivati senza lasciare traccia, o non siano arrivati affatto): righe 114-115 del dossier, "IL POSTO VUOTO DOCUMENTARIO".
- Aggancio al capitolo successivo (la notizia della fine di Venezia e come la ricevono un mercante di porto e un contadino): `PRD.md`, senza anticipare contenuti del dossier 6. La riga che lo precede ("nel 1797 Vienna ha paura soprattutto di un altro Paese, la Francia della rivoluzione, con cui è in guerra") viene dal dossier 5, righe 118-119.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 6: La Rivoluzione francese

> Fonti del dossier (`dossier_chapter_6.md`) usate in ogni parte del capitolo. Nessuna nota a piè di pagina compare nel testo per la lettrice: questa appendice è la sede delle fonti.

## Apertura

- Catena manualistica e crepa iniziale (chi legge un trattato dalla banchina non lo pesa come chi ha visto i soldati entrare nel granaio): sintesi editoriale a partire dai Beat 1, 3 e 4 del dossier; nessuna fonte singola, per costruzione della domanda guida.
- Cause strutturali e fiscali della Rivoluzione, crisi del pane 1788-1789, conflitto sulla rappresentanza negli Stati Generali: dossier, Beat 1, righe 16-18 (Jean Tulard, *Histoire et dictionnaire de la Révolution française*, 1987; Ernest Labrousse, 1933; Archives Nationales de France).
- Posizione cronologica rispetto al capitolo 5 (chiuso a Lubiana nell'autunno 1797): `chapter_6_struttura.md`, sezione OPENING PAGE.

## Scena 1 — La polvere dietro le torri

- Cronologia documentata della presa della Bastiglia (assalto agli Invalides, trasferimento della polvere da sparo nei sotterranei il 12-13 luglio, negoziati con il governatore de Launay, resa alle 17:00): dossier, Beat 1, riga 19 (BnF Gallica; Jacques Godechot, *La prise de la Bastille*, 1965).
- Prigionieri effettivi (7 detenuti: quattro falsari, due malati di mente, un nobile) e guarnigione (82 Invalides, 32 soldati svizzeri): dossier, Beat 1, riga 24 (Archives Nationales; Frantz Funck-Brentano, 1903).
- Conflitto risolto nel testo — "fortezza colma di martiri politici vs carcere semivuoto": dossier, sezione [CONFLICT], prima riga della tabella. Risoluzione usata nella scena: l'assalto cercava polvere da sparo, non prigionieri.
- Testimonianza dell'orologiaio Jean-Baptiste Humbert: dossier, Beat 1, riga 19 e riga 134 (Jean-Baptiste Humbert, *Journée de Jean-Baptiste Humbert, horloger*, 1789; copie conservate a BnF e Newberry Library, v. `images_chapter_6.md`, candidato 3).
- Prezzo del pane (9 soldi nel 1787, 14,5-15 soldi il 14 luglio 1789) e quota del reddito giornaliero assorbita: dossier, Beat 1, riga 17 (Ernest Labrousse, 1933; Jean Tulard, 1987).
- Conflitto sulla rappresentanza per ordine/per testa e nascita dell'Assemblea Nazionale (17 giugno 1789): dossier, Beat 1, riga 18.
- Dettaglio sensoriale (odore di polvere nera e calce, fumo di paglia, pietre che cadono, coccarde blu e rosse) e [LIFE-HACK] della staffetta notturna con la corda di canapa alla coda del pane: dossier, sezione [SHADOW], Beat 1, righe 148, 150.1 (Siméon-Prosper Hardy, *Mes Loisirs*, 1789; Steven L. Kaplan, 1996).
- Guardrail rispettati: nessuna ghigliottina, Marsigliese o bandiera tricolore nazionale nel luglio 1789; solo le coccarde blu e rosse documentate; nessuna cifra sulle vittime, non necessaria alla domanda del capitolo (dossier, [ANACHRONISM-WATCH], Beat 1, righe 197-199).
- Riga MEMO iniziale conforme al dossier: giornata e testimonianza di Humbert documentate, presenza dei cronoriporter e dialoghi ricostruiti (`chapter_6_struttura.md`, scena 1).

## Scena 2 — La libertà chiede il fieno

- Cronologia della prima occupazione francese di Lubiana e della Carniola (28 marzo-8 maggio 1797, 41 giorni, divisione Bernadotte): dossier, Beat 4, riga 115 (Janko Prunk, 2008; Peter Vodopivec, 2006).
- Proclami bilingui (tedesco e sloveno) che promettono rispetto di religione, persone e proprietà, insieme alla richiesta di carne, pane, avena e fieno: dossier, Beat 4, riga 125 (Arhiv Republike Slovenije, *Zbirka razglasov 1797*; Patrizia Farinelli e Irena Samide, 2026). Nessun esemplare del manifesto è digitalizzato in pubblico dominio: `images_chapter_6.md`, candidato 6 ("posto vuoto documentario"); il testo riprende solo il contenuto documentato, senza mostrare il manufatto.
- La *tlaka* e la condizione contadina, non abolite dall'occupazione: dossier, Beat 4, riga 139 (Ignac Voje, 1988; Jože Mlinarič, 1994; Peter Vodopivec, 2006).
- Conflitto risolto nel testo — "ricezione della Rivoluzione in Carniola: entusiasmo popolare vs reazione complessa": dossier, sezione [CONFLICT], penultima riga della tabella. Risoluzione usata nella scena: nessuna adesione popolare uniforme; per i contadini la Francia è soprattutto requisizioni.
- Dettaglio sensoriale (fango, stalla, letame, tamburi, zoccoli) e [LIFE-HACK] dello sgombero degli armenti nelle faggete con cavezze morbide e fieno continuo per non farli muggire: dossier, sezione [SHADOW], Beat 4, righe 170, 173.2 (Ignac Voje, 1988; Patrizia Farinelli e Irena Samide, 2026).
- Guardrail rispettati: nessuno Stato chiamato Slovenia, nessuna capitale nazionale, nessuna Provincia Illirica nel 1797; nessuna abolizione di servitù o *tlaka*; nessun giornale di massa (dossier, [ANACHRONISM-WATCH], Beat 4, righe 221-225).
- Riga MEMO iniziale conforme al dossier: occupazione, proclami, requisizioni e nascondigli documentati, famiglia e dialoghi ricostruiti (`chapter_6_struttura.md`, scena 2).

## Scena 3 — Il prezzo di una firma

- Clausole territoriali del Trattato di Campoformio (Venezia, Istria, Dalmazia e Terraferma veneta all'Austria): dossier, Beat 3, riga 97 (Clive Parry, *The Consolidated Treaty Series*; Felix Markham, *Napoleon*, 1963). Firmatari: vedi la sezione del documento vero più sotto (il dossier cita Waldeck, ma sul foglio firmano Gallo, Cobenzl, Merveldt e Degelmann per l'imperatore). Nel 1797 il sovrano asburgico non porta ancora il titolo di "imperatore d'Austria" (dal 1804): il trattato lo chiama "l'Empereur et Roi de Hongrie et de Bohême", e il capitolo dice "l'Austria" o "l'imperatore, che regna a Vienna".
- Luogo e datazione materiale della firma (nome ufficiale Campoformido, firma reale a Villa Manin, Passariano, notte tra il 17 e il 18 ottobre 1797): dossier, Beat 3, riga 101 e sezione [CONFLICT], penultima riga della tabella ("Campoformido vs Villa Manin a Passariano").
- Reazioni documentate del ceto mercantile triestino (vantaggio dell'azzeramento dei dazi veneziani; allarme per una possibile concorrenza di Venezia protetta da Vienna): dossier, Beat 3, riga 105 (Roberto Finzi, Loredana Panariti, Giovanni Panjek, *Storia economica e sociale di Trieste*, vol. I, 2001).
- Cinque mesi tra la fine della Repubblica (12 maggio 1797) e Campoformio (17 ottobre 1797), le due date da non fondere: dossier, Beat 3, righe 82 e 97.
- Dettaglio sensoriale (catrame, aringhe salate, polvere di grano, ceralacca, penne d'oca, carrucole) e [LIFE-HACK] del protocollo delle tre copie su rotte divergenti e della verifica incrociata al caffè della Borsa: dossier, sezione [SHADOW], Beat 3, righe 162, 164 (Roberto Finzi, 2001; Silvia Marzagalli, *De l'utilité commerciale des consuls*, 2017).
- Guardrail rispettati: solo velieri, nessun Lloyd austriaco, ferrovia o Porto Vecchio ottocentesco; le due date del 12 maggio e del 17 ottobre restano distinte (dossier, [ANACHRONISM-WATCH], Beat 3, righe 213-217).
- Riga MEMO iniziale conforme al dossier: reazioni della comunità mercantile documentate, mercante, lettera e dialogo ricostruiti (`chapter_6_struttura.md`, scena 3).

## MEMO GLOSSARIO

- **Antico Regime**: cornice generale del dossier, Beat 1, riga 16.
- **Terzo Stato**: dossier, Beat 1, riga 16 (Jean Tulard, 1987).
- **Privilegio**: dossier, Beat 1, riga 16, esenzioni fiscali di nobiltà e clero.
- **Requisizione**: dossier, Beat 4, riga 141, requisizioni militari francesi in Carniola (*rekvizicije*).
- **Tlaka**: dossier, Beat 4, riga 139 (Ignac Voje, 1988).

## Cosa devi ricordare

- Punto 1 (debiti, tasse diseguali, pane caro, voto per persona): righe 16-18 del dossier.
- Punto 2 (Bastiglia, polvere da sparo, Dichiarazione del 26 agosto): righe 19, 31 del dossier.
- Punto 3 (vittorie di Bonaparte, repubbliche sorelle, requisizioni): righe 65-72 del dossier.
- Punto 4 (fine di Venezia il 12 maggio, Campoformio il 17 ottobre, *tlaka* in Carniola): righe 82, 97, 139 del dossier.

## Checkpoint

- Domanda: "Il 1797, l'anno in cui finisce Venezia, fu soprattutto un'apertura o una nuova imposizione?", posta dopo il documento, prima del debriefing. La struttura (`chapter_6_struttura.md`, sezione CHECKPOINT) chiedeva "La fine di Venezia fu...": la revisione l'ha allargata all'anno, perché le prove della campagna (proclami, requisizioni, *tlaka*) sono della primavera 1797, prima della fine della Repubblica, e non riguardano Venezia.
- Prove richiamate in A/B già documentate sopra: per A, l'azzeramento dei dazi veneziani per Trieste (riga 105) e i proclami francesi sul rispetto delle proprietà (riga 125); per B, il timore mercantile di una Venezia concorrente (riga 105) e le requisizioni con la *tlaka* intatta in Carniola (righe 125, 139).
- Esito **neither**: `chapter_6_struttura.md`, sezione CHECKPOINT, registra la sequenza capitoli 1-2 neither, capitolo 3 B, capitolo 4 A, capitolo 5 open question, capitolo 6 neither. L'esito non ripete quello del capitolo precedente (open question) e rispetta la regola per cui lo stesso esito non compare in più di due capitoli di fila.

## Documento vero — credito per l'insegnante e per l'editore immagini

- **Oggetto:** *Traité de Campo-Formio* (foglio 12 di 12), ultima pagina dell'esemplare francese del trattato di pace tra la Repubblica Francese e "Sa Majesté l'Empereur et Roi de Hongrie et de Bohême", con firme autografe e **cinque sigilli in ceralacca rossa** su un cordone intrecciato (quattro a sinistra per i plenipotenziari imperiali, uno a destra con la legenda "République française"). Formula di chiusura sul foglio: "Fait et signé à Campo Formio près d'Udine le dix sept Octobre mil sept cent quatre vingt dix sept (vingt-six Vendémiaire, an six...)"; sottoscritto materialmente a Villa Manin, a Passariano, nella notte tra il 17 e il 18 ottobre 1797 (dossier, Beat 3, riga 104).
- **Firmatari visibili sul foglio (verificati sull'immagine in revisione, 6 novembre 2026):** a destra "Bonaparte"; a sinistra "Le Marquis de Gallo" (Marzio Mastrilli, marchese di Gallo), "Louis Comte Cobenzl", "Le Comte de Merveldt", "Le Baron de Degelmann". La descrizione delle Archives nationales su Wikimedia Commons elenca gli stessi cinque nomi. **Correzione:** la versione precedente di questa appendice (e il dossier, Beat 3, riga 98) ometteva Gallo e citava il conte von Waldeck come plenipotenziario; Waldeck non firma questo foglio. Da verificare prima della stampa: la nota su Waldeck "nominato nel preambolo" e la "copia conforme firmata da Joseph de la Valette", che non compaiono su questo foglio.
- **Ratifica sullo stesso foglio:** in basso, senza sigilli, il Direttorio esecutivo "arrête et signe le présent traité de paix" al "Palais National du Directoire exécutif", il 5 brumaio anno VI (26 ottobre 1797, lettura della data da confermare sull'originale); firme di François (de Neufchâteau), Merlin, Reubell, L.-M. Revellière-Lépeaux. Il capitolo ne dà conto senza date ("qualche giorno dopo, a Parigi, dicono sì al trattato"). Timbro d'archivio ottocentesco "Empire français – Direction générale des Archives" al centro.
- **Holder e segnatura:** Parigi, Archives nationales de France, Section diplomatique, cote **AE/III/50bis** (ancienne cote AF/III/59/235/1).
- **URL:** http://www.culture.gouv.fr/Wave/image/archim/Pages/03604.htm (scheda istituzionale Base Archim, Ministère de la Culture / Archives nationales); https://commons.wikimedia.org/wiki/File:Trait%C3%A9_de_Campo-Formio_12_sur_12_-_Archives_Nationales_-_AE-III-50bis.jpg (pagina Wikimedia Commons).
- **Riproduzione digitale:** Ministère de la Culture / Archives nationales de France / Wikimedia Commons, `File:Traité_de_Campo-Formio_12_sur_12_-_Archives_Nationales_-_AE-III-50bis.jpg` (1241 × 1996 px, JPEG, 355 KB).
- **Licenza:** pubblico dominio pieno (Public Domain Mark 1.0 / PD-old-100-expired / PD-scan). Atto diplomatico del 1797, autori deceduti da oltre due secoli.
- **Trattamento AI ammissibile:** solo calibrazione tonale di contrasto e punto di bianco per la leggibilità del corsivo cancelleresco e dei sigilli; vietato qualsiasi intervento generativo che ricostruisca margini, attenui abrasioni o aggiunga elementi non presenti nell'originale (`images_chapter_6.md`, sezione DOCUMENT).
- **Didascalia usata nel capitolo:** conforme alla formula imposta da `chapter_6_struttura.md`: il trattato porta il nome di Campoformido ma fu negoziato e firmato a Villa Manin, a Passariano.
- **Domanda al lettore:** "chi decide il futuro di Venezia, e quale voce manca dal foglio?", come richiesto da `chapter_6_struttura.md`, sezione DOCUMENT. Risposta attesa: decidono Francia e Austria (cinque firme e cinque sigilli, più l'approvazione del governo francese in basso); la voce assente è quella di Venezia, non presente al tavolo delle firme. Il testo del riquadro non dà più la risposta prima della domanda (revisione del 6 novembre 2026).

## Mappa e linea del tempo — credito per l'insegnante

- **Mappa** (`[MAPPA — DALLA BASTIGLIA A CAMPOFORMIO]`): coordinate verificate nel dossier per Parigi, Venezia, Trieste, Lubiana, Leoben e Campoformido; richiamo distinto a Villa Manin a Passariano senza coordinate proprie; ombreggiatura della campagna carniolina intorno a Lubiana, senza villaggi o coordinate non presenti nelle fonti (`images_chapter_6.md`, sezione MAP).
- **Linea del tempo** (`[LINEA DEL TEMPO — DAI DIRITTI AL TRATTATO (1789-1797)]`): le sette ancore cronologiche (14 luglio 1789; 26 agosto 1789; settembre 1793-luglio 1794; marzo 1796; 28 marzo-8 maggio 1797; 12 maggio 1797; 17 ottobre 1797) sono tutte verificate nel dossier, elencate in `images_chapter_6.md`, sezione TIMELINE.

## Immagini di confronto non usate nel testo (candidati del photo researcher)

- Jean-Pierre Houël, *Prise de la Bastille*, acquerello coevo del 1789, BnF, Département des Estampes, RESERVE FOL-VE-53 (C), pubblico dominio: `images_chapter_6.md`, candidato 1. Non inserita nel capitolo: il documento scelto per il capitolo è il trattato di Campoformio; questa resta una risorsa per l'editore immagini se servirà un secondo apparato visivo.
- Jean-Jacques-François Le Barbier, *Déclaration des Droits de l'Homme et du Citoyen de 1789*, Musée Carnavalet, inv. P147, CC0: `images_chapter_6.md`, candidato 2.
- Valentin Vodnik, *Lublanske novize*, NUK, dLib.si, pubblico dominio: `images_chapter_6.md`, candidato 4. Usata solo come fonte testuale per il Beat 2 del dossier (non citata nel capitolo, che non include una scena a Lubiana con Vodnik).
- Veduta di Villa Manin a Passariano, fotografia di GhePeU (2007), Wikimedia Commons, licenza CC BY-SA 3.0: `images_chapter_6.md`, candidato 5. **Non in pubblico dominio**: se usata in futuro per un apparato visivo aggiuntivo, richiede l'attribuzione «Foto: GhePeU / Wikimedia Commons, licenza CC BY-SA 3.0» o la sostituzione con un'incisione settecentesca.
- Proclama bilingue originale dell'occupazione di Lubiana: **non trovato** in scansione libera ad alta risoluzione (`images_chapter_6.md`, candidato 6). Il contenuto testuale è riportato nella scena 2 senza mostrare il manufatto.

## Filo del mistero — "Il giogo nel fermo immagine"

- Posizione e lunghezza conformi a `chapter_6_struttura.md`, sezione THREAD: in chiusura, dopo il verdetto e prima della domanda sul capitolo 7; non è una quarta parte storica.
- Il giogo di legno con il segno delle tre tacche e una croce è invenzione narrativa: non corrisponde ad alcun reperto d'archivio o manufatto musealizzato reale, come richiesto da D4 e D5 e confermato da `images_chapter_6.md`, candidato 7 ("elemento narrativo fittizio"). Il carrettiere e i buoi requisiti sono invece coerenti con le requisizioni documentate (dossier, Beat 4, riga 141), ma il legame con la famiglia di Maja resta non provato.
- Scommessa secondo `chapter_index.md`: Maja 1, Alex 0 (invariata dal capitolo 5). Lo stadio del rapporto è **complementarità**: Alex fa parlare un testimone che Maja non avrebbe avvicinato; Maja riconosce il merito e aggiunge il limite della prova, senza sminuirlo.
- Interesse D9: ginocchiere da pallavolo di Maja solo alla base, nel presente; buoi, cavezze, fieno e faggeta nella scena storica perché documentati dal dossier (righe 170, 173.2); nessuna bicicletta o k-pop nel 1797.

## Debriefing

- Sintesi del verdetto "neither", con richiamo alle tre tappe (Parigi, campagna carniolina, Trieste): sintesi delle fonti già citate per le tre scene.
- Una cosa non sappiamo ancora (come un contadino della Carniola abbia ricevuto, in ottobre, la notizia di Campoformio): il dossier non documenta reazioni contadine individuali alla notizia di ottobre, solo le reazioni mercantili triestine (riga 105) e la condizione contadina di primavera (riga 139); l'assenza è trattata come limite della fonte, non riempita con un'invenzione. Le due cose che il testo dice di sapere: la Carniola resta asburgica prima e dopo il trattato (dossier, Beat 4, riga 118: amministrazione riconsegnata alle autorità asburgiche l'8 maggio; Beat 3, riga 99: Campoformio non tocca la Carniola); requisizioni della primavera (Beat 4, righe 127 e 141).
- Aggancio al capitolo successivo (i francesi tornano e per quattro anni fanno di Lubiana una capitale): `PRD.md` e `chapter_6_struttura.md`, sezione DEBRIEFING, senza anticipare contenuti del dossier 7.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 7: Le Province Illiriche

Fonti del dossier usate per ogni parte del capitolo. Nessuna fonte compare come nota nel testo del capitolo stesso.

## Briefing (mappa, linea del tempo, ipotesi iniziale)

- Décret impérial du 14 octobre 1809 (Schönbrunn); Décret organique du 15 avril 1811 (Bulletin des lois de l'Empire français) — nascita e territori delle Province Illiriche.
- François Crouzet, *L'économie britannique et le blocus continental (1806-1813)*, Economica, Paris, 1987 — Decreto di Berlino, 21 novembre 1806.
- Peter Vodopivec, *Od Pohlinove slovnice do samostojne države*, Modrijan, Ljubljana, 2006 — decreti scolastici del 4 luglio 1810 e 12 febbraio 1811.
- Jean-Luc A. Chartier, *Le Code civil en Illyrie*, Revue historique de droit français et étranger, 2004 — entrata in vigore del Codice civile, 1° gennaio 1812.
- Thomas Fremantle, *The Fremantle Letters: 1800–1814*; Roberto Finzi, *Storia economica e sociale di Trieste*, vol. I, LINT, Trieste, 2001 — caduta di San Giusto, 29 ottobre 1813.

## Scena 1 — Il porto chiuso da due lati (Maja)

- Silvia Marzagalli, *Les boulevards de la fraude*, Presses Universitaires du Septentrion, Villeneuve d'Ascq, 1999; Michael Broers, *Europe Under Napoleon 1799–1815*, Arnold, London, 1996 — natura doganale, non navale, del Blocco continentale.
- Roberto Finzi, Loredana Panariti, Giovanni Panjek, *Storia economica e sociale di Trieste*, vol. I, LINT, Trieste, 2001; Melitta Pivec-Stelé, *La vie économique des Provinces Illyriennes (1809-1813)*, Bossard, Paris, 1930; Archivio di Stato di Trieste, *Fondo Cesareo Regio Governo in Trieste* — sospensione de facto del porto franco.
- William James, *The Naval History of Great Britain*, Vol. 5, Richard Bentley, London, 1837 — blocco navale della Royal Navy, base di Lissa (Hoste).
- Roberto Finzi, 2001; Aleksander Panjek, *Trgovina in pomorstvo na severnem Jadranu v novem veku*, Zgodovinski časopis, 2003 — [ESTIMATE] crollo dell'80-90% del traffico d'alto mare.
- Roberto Finzi, 2001; Archivio di Stato di Trieste, *Fondo Commercio e Finanze 1809-1813* — [RECONSTRUCTED] reazione delle famiglie mercantili e dei facchini (*bastasi*) disoccupati.
- Eli F. Heckscher, *The Continental System*, Clarendon Press, Oxford, 1922; Silvia Marzagalli, 1999 — [LIFE-HACK] il doppio corredo di polizze e giornali di bordo.
- Dicitura "dazi altissimi" e "zucchero e caffè diventano un lusso": rese delle due cifre [NO SOURCE] del dossier (Tariffa di Trianon; prezzi dello zucchero per città).
- Dicitura "blocco navale armato", non "embargo britannico": risoluzione del conflitto storiografico registrato nel dossier, § 3.

## Scena 2 — La lingua dell'ordine (Alex)

- Arhiv Republike Slovenije, *Decreti del Governatore Generale Marmont*; Janez Šumrada, *Državnopravni in politični status Ilirskih provinc (1809-1813)*, Zgodovinski časopis, 1999 — decreti scolastici del 4 luglio 1810 e 12 febbraio 1811, sloveno lingua ufficiale d'insegnamento.
- *Slovenska biografija*, voce "Vodnik, Valentin"; Mirko Rupel, *Valentin Vodnik*, Slovenska matica, Ljubljana, 1953 — nomina di Vodnik a direttore e ispettore scolastico.
- Digitalna knjižnica Slovenije (dLib.si); Jože Pogačnik, *Zgodovina slovenskega slovstva*, Maribor, 1968 — *Pismenost ali gramatika sa perve shole*, 1811, prima grammatica scritta interamente in sloveno. Titolo letto sul frontespizio (Commons, `File:Valentin Vodnik - Pismenost ali gramatika sa perve shole.pdf`, dLib PBCMYHL7): in grafia bohoričica è *sa*, non *za* come scrive il dossier (Beat 4).
- Ivan Vrhovnik, *Ljubljančani v času Ilirskih provinc*, Kronika, Ljubljana, 1935; Auguste de Marmont, *Mémoires du maréchal Marmont*, Perrotin, Paris, 1857 — [LIFE-HACK] la staffetta a cavallo della posta imperiale, stazioni ogni 10-14 km, valigia cerata.
- Janez Šumrada, 1999; Fran Zwitter, *O slovenskem narodnem vprašanju*, Slovenska matica, Ljubljana, 1990 — [RECONSTRUCTED] motivazione pragmatica, non nazionale, della politica linguistica francese.
- Peter Vodopivec, 2006; Vlado Schmidt, *Zgodovina šolstva in pedagogike na Slovenskem*, Delavska enotnost, Ljubljana, 1988 — [ESTIMATE] frequenza scolastica reale, 20-30% d'inverno, sotto il 10% in primavera/estate.
- Risoluzione del conflitto "prima volta in classe" vs "prima volta come lingua ufficiale d'insegnamento": dossier, § 3.

## Scena 3 — Uguali, ma non nei campi (Alex)

- Décret organique du 15 avril 1811; Arhiv Republike Slovenije, *Fond Francoska uprava v Ilirskih provincah — Pravosodje* — entrata in vigore del Codice civile il 1° gennaio 1812, gerarchia giudiziaria uniforme.
- Jean Tulard, *Code civil*, in *Dictionnaire Napoléon*, Fayard, Paris, 1999; Robert Badinter (dir.), *Le Code civil: 1804-2004*, Dalloz, Paris, 2004 — soppressione dei tribunali feudali, stato civile laico.
- Code Napoléon (1804), Liv. I, Tit. V, artt. 213, 215, 217 — limiti legali per le donne sposate (consenso del marito per vendere o ipotecare beni).
- Peter Vodopivec, 2006; Bogo Grafenauer, *Kmečki upori na Slovenskem*, Ljubljana, 1962; Ignac Voje, 1988 — mancato annullamento della *tlaka*, riscatto solo a pagamento. Il lavoro concreto (portare la legna del signore con i propri buoi, in gennaio) è ricostruito: il dossier non dice quali lavori; la *tlaka* con le braccia o con i buoi è canone del capitolo 6.
- Peter Vodopivec, 2006 (dossier, Beat 3) — imposta fondiaria, tasse personali, dazi sui consumi e coscrizione: le tasse e il figlio chiamato soldato.
- Arhiv Republike Slovenije, *Fondo Ilirske province — Sodstvo*; Helmut Slapnicka, *Österreichs Rechtspflege in den Illyrischen Provinzen*, 1985 — [LIFE-HACK] l'atto di notorietà con testimoni giurati.
- Dicitura "carta bollata": resa della cifra [NO SOURCE] del dossier (valore del bollo).

## Riquadro MEMO GLOSSARIO e "Cosa devi ricordare"

Sintesi dei fatti documentati di tutti i beat del dossier (§ 1), nessun termine supera i 5 della soglia.

## Documento

- **Titolo:** *Provinces Illyriennes, Servie et Bosnie*, carta geografica, 1812.
- **Autori:** sul foglio, in basso a sinistra, *"Gravé par Chamouin, rue de la Harpe, N° 35"* (Parigi); in basso a destra *"Écrit par Giraldon"*: Giraldon ha inciso le scritte, non ha disegnato la carta. Il catalogo dLib lo chiama "kartograf"; la didascalia segue il foglio. Il nome Jean-Baptiste-Marie e l'anno 1812 vengono dal catalogo dLib (sul foglio il 1812 è solo annotato a matita sul margine).
- **Detentore:** Narodna in univerzitetna knjižnica (NUK), Lubiana, segnatura G Z 282.6 - 281, collezione *Zemljevidi slovenskega ozemlja*; 29 × 22 cm su foglio 35 × 26 cm; COBISS.SI-ID 238414080 (verificato sulla scheda dLib, URN:NBN:SI:img-6EZTJ9C0, 6 novembre 2026).
- **Identificatore:** rif. 6EZTJ9C0.
- **Licenza:** pubblico dominio secondo Wikimedia Commons (`File:Provinces_Illyriennes_Servie_et_Bosnie_1812.jpg`); il campo "Pravice" della scheda dLib è vuoto: confermare con NUK prima della stampa.
- **Fonte della scelta:** `IMAGES.md` e `images_chapter_7.md`.

## Checkpoint

- Domanda riformulata in revisione ("Fare di Lubiana la capitale…"). Il lettore motiva con una prova presa da una delle tre scene: la struttura chiedeva una prova di Trieste e una di Lubiana, ma a Trieste non c'è nessuna prova per A.
- Esito pianificato: B. Motivazione nel dossier, § 3 (risoluzione del conflitto "prestigio culturale vs logica militare") e Beat 3 (Peter Vodopivec, 2006; Janez Šumrada, 1999; *Mémoires* di Marmont, 1857).
- Varietà degli esiti: cap. 4 A, cap. 5 domanda aperta, cap. 6 neither, cap. 7 B — nessuna ripetizione negli ultimi due capitoli.

## Debriefing e filo del mistero

- "Una cosa che non sappiamo": variabilità stagionale della frequenza scolastica, Vlado Schmidt, 1988.
- Filo del mistero (segno sulla valigia, errore di Alex, conseguenza con Maja): invenzione narrativa secondo `MYSTERY.md`, opzione A "Il segno sulla botte". Nessun oggetto di famiglia è il documento del capitolo né compare in un atto reale, secondo D4-D5.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 8: Dal bosco al mare

> Fonti del dossier (`dossier_chapter_8.md`) e dell'apparato visivo (`images_chapter_8.md`) usate per ogni parte del capitolo. Nessuna nota è presente nel testo del capitolo: tutte le fonti sono qui.

## Pagina d'apertura

- Napoleone in esilio all'Elba, la fuga e il ritorno in Francia (i "Cento Giorni"), che non fermano il Congresso: dossier, Beat 1, prima voce (Atto finale; Treccani; Lentz). Il testo non dà la data della fuga.
- Anno e situazione politica (fine delle Province Illiriche, rioccupazione asburgica 1813-1814): Peter von Radics, *Die Rückkehr der Illyrischen Provinzen zu Österreich* (1888); R. R. Palmer, *The Age of the Democratic Revolution*; *Enciclopedia Italiana*, voce "Illiria".
- Mappa: i tre poli (Vienna, Bassa Carniola con Pleterje/Krakovski gozd, Trieste) e le coordinate di Vienna (48,21° N, 16,37° E) e Trieste (45,65° N, 13,78° E) sono verificate in `images_chapter_8.md`. Per la Bassa Carniola non esistono coordinate puntuali attestate nel dossier: l'area è segnata come poligono, non come marcatore puntuale, secondo la prescrizione di `chapter_8_struttura.md`.
- Linea del tempo: tutte le date derivano dal dossier, Beat 1-4 e dalla sezione "Recapitolazione epigrafica".
- Esclusioni cartografiche motivate: Mannheim e la macchina di Karl Drais (1817) non sono inserite perché non documentate nel dossier di questo capitolo, pur proposte in `IMAGES.md` (vedi `images_chapter_8.md`, sezione MAP).

## Scena 1 — "La carta non torna indietro" (Vienna, 9 giugno 1815)

- Data di firma dell'Atto finale e rapporto con Waterloo: *Atto finale del Congresso di Vienna* (9 giugno 1815); Treccani, voce "Vienna, Congresso di"; Thierry Lentz, *Le Congrès de Vienne* (2013).
- Principi di legittimità ed equilibrio delle potenze: Henry Kissinger, *A World Restored: Metternich, Castlereagh and the Problems of Peace 1812-1822*; Treccani.
- Mancata restaurazione integrale (Venezia, Genova, fine del Sacro Romano Impero, nascita della Confederazione Germanica di 39 Stati): Enno E. Kraehe, *Metternich's German Policy: The Congress of Vienna*; Mark Jarrett, *The Congress of Vienna and its Legacy*.
- Ruolo di Friedrich von Gentz come primo segretario e redattore capo: Karl Otmar von Aretin, *Friedrich von Gentz*; G. Mann, *Secretary of Europe*.
- Le battute private di Gentz sulle "parole d'ordine vuote" sono `[RECONSTRUCTED]` nel dossier, basate su: *Memoirs of Friedrich von Gentz*; Klemens von Metternich, *Aus Metternich's nachgelassenen Papieren*. Nel capitolo sono rese come dialogo ricostruito, con la riga MEMO iniziale che lo dichiara.
- Dettagli sensoriali (cera lacca, inchiostro ferrogallico, candele di sego/cera d'api, sabbia asciugante, carrozze sul selciato): Harold Nicolson, *The Congress of Vienna*; David King, *Vienna, 1814*; Mary Henderson, *Diplomatic Style and Material Culture*.
- Life-hack dell'apertura e risigillatura dei dispacci con lama riscaldata: Karl Otmar von Aretin; *Memoirs of the Black Cabinet* (Geheime Kabinettskanzlei Wien); Ken MacNeil, *Postal Espionage in the 18th and 19th Century*.
- Articolo 93 dell'Atto finale (ritorno delle ex Province Illiriche all'Impero d'Austria): Peter von Radics (1888); *Enciclopedia Italiana*, voce "Illiria".

## Scena 2 — "Misurare il bosco, immaginare la spinta" (Krakovski gozd, 1817)

- Biografia e incarico forestale di Josef Ressel a Pleterje dal 16 marzo 1817: *Slovenska biografija* (sbi503632, "Josef Ressel"); Vladimir Murko, *Josip Ressel: Življenje in delo* (1957); Arhiv Republike Slovenije (Fondi gozdarske uprave).
- Apprendimento dello sloveno e uso del tedesco nei registri d'ufficio: *Slovenska biografija*; Murko (1957); Sandi Sitar, *Sto slovenskih znanstvenikov in izumiteljev* (1987).
- Rilievo del Krakovski gozd con il geometra Franc Škola e manuale di calcolo rapido delle aree (1817): Josef Ressel, *Anleitung zur schnellen und richtigen Flächen-Inhalts-Berechnung für Forst- und Landesvermesser* (Wien: Carl Gerold, 1817); Skoberne, *Krakovski gozd*.
- Tecnica del rilievo con tavoletta pretoriana, triangolazione e compasso forestale: Josef Ressel, *Anleitung...* (1817); Franz von Zallinger, *Forstvermessung im Kaiserthum Oesterreich*; Murko (1957).
- Alimentazione dei boscaioli (žganci, strutto, lardo in foglie di verza): tradizione contadina della Carniola (Etnografski muzej Ljubljana); Janez Bogataj, *Prehrana na Slovenskem v 19. stoletju*.
- Il racconto locale della barchetta sulla Krka come tradizione orale, senza documento coevo: dossier, sezione `[CONFLICT]`, riga "Esperimenti sulla Krka a Pleterje" — Murko (1957); Sitar (1987), contro la tradizione locale di Kostanjevica na Krki e Pleterje.
- Assenza di un documento che collega esplicitamente il lavoro forestale all'idea dell'elica (inferenza storiografica, non frase di Ressel): dossier, Beat 2, `[RECONSTRUCTED]`; Murko (1957); *Memorie autografe* di Ressel (Archivio di Trieste/Vienna); Sitar (1987).

## Scena 3 — "L'elica gira, la caldaia cede" (golfo di Trieste, estate 1829)

- Costruzione della *Civetta* al Cantiere Panfili e finanziamento di Carlo Ottavio Fontana: Civico Museo del Mare di Trieste, fondo "Josef Ressel"; Aldo Cherini, *La Civetta e l'invenzione dell'elica*; *Slovenska biografija*.
- Dimensioni e stazza della nave (resi nel testo come "circa sedici metri", "le misure riportate cambiano un po' da fonte a fonte"): dossier, `[ESTIMATE]`, Beat 3 — Cherini; Museo del Mare Trieste; Archivio di Stato di Trieste (range 15,80 m di lunghezza, 33-48 tonnellate).
- Motore da 6 CV, elica in bronzo a due pale di Francesco Hermann: Cherini; *Allgemeine Automobil-Zeitung* (retrospettiva Ressel, 1907); Museo del Mare di Trieste.
- Data della prova ("estate 1829", resa senza giorno certo per `[CONFLICT/ESTIMATE]`): dossier, Beat 3 — Gazzetta di Trieste (agosto 1829); *Slovenska biografija*; Murko (1957); Cherini.
- Avanzamento spinto unicamente dall'elica, cedimento della tubazione della caldaia, arresto senza vittime: Rapporto ufficiale di polizia e sanità marittima (Trieste, 1829); Cherini; Murko (1957).
- Manovra con vele di riserva e ancora di posta dopo l'avaria (resa nel testo senza affermare quale fu effettivamente usata): dossier, `[LIFE-HACK]`, Beat 3 — Manuali marittimi dell'Adriatico (1820-1835); Cherini, *La navigazione mista a vapore e a vela*; Archivi Marittimi di Trieste.
- Divieto di nuove prove da parte delle autorità portuali e ritiro dei capitali di Fontana: Atti del Governo Marittimo di Trieste (agosto 1829); Cherini; *Slovenska biografija*.
- Le battute di Ressel e Fontana dopo il guasto sono `[RECONSTRUCTED]`: Corrispondenza Ressel-Fontana; Cherini.
- Privilegio n. 746 (11 febbraio 1827, durata biennale): *K.k. Privilegienarchiv Wien*; Österreichisches Patentamt, Privilegium Nr. 746; *Slovenska biografija*.
- Domanda di privilegio presentata a Trieste il 28 novembre 1825 (nel testo: "L'ha chiesto proprio da qui, due anni prima"; è anche la prova per la lettura B del checkpoint): dossier, Beat 2, stesse fonti del privilegio. Ressel che "adesso vive a Trieste": dossier, tabella `[CONFLICT]`, riga "Rapporto Ressel – Lloyd Austriaco" ("visse a Trieste come impiegato forestale di marina fino alla pensione"); il dossier non dà l'anno del trasferimento, e il testo non lo dice.
- "Nessuno si fa male sul serio": il dossier dice "non vi furono morti né feriti gravi", non che non ci fu nessun ferito.
- Formula obbligatoria sul primato ("brevettò e collaudò uno dei primi sistemi funzionanti..."): dossier, tabella `[CONFLICT]`, riga "Ressel ha inventato l'elica"; Carlton, *Marine Propellers and Propulsion*; Oxford DNB ("Francis Pettit Smith"); Encyclopedia Britannica ("John Ericsson").

## Riquadro "Cosa devi ricordare"

- Punto 1 (Congresso di Vienna, legittimità ed equilibrio senza restaurazione integrale): dossier, Beat 1, come sopra.
- Punto 2 (Ressel funzionario forestale dal 1817, nessun documento sul luogo/momento dell'idea): dossier, Beat 2, come sopra.
- Punto 3 (privilegio 1827, prova della *Civetta* 1829, guasto e divieto): dossier, Beat 3, come sopra.
- Punto 4 (Lloyd Austriaco 1836, navi a ruote, nessun legame tecnico con Ressel): dossier, Beat 4 — *Atto costitutivo della Sezione di Navigazione* (Trieste, 2 agosto 1836); Decreto I.R. Cancelleria Aulica di Vienna; Astori, *Il Lloyd Triestino: 1836-1936*; *Ressel Giuseppe, primo applicatore dell'elice alla navigazione a vapore* (Trieste: Tipografia del Lloyd Austriaco, 1858).

## Riquadro "MEMO GLOSSARIO"

Le cinque definizioni (Restaurazione, Principio di legittimità, Equilibrio delle potenze, Privilegio d'invenzione, Propulsione a elica) sintetizzano i fatti già documentati per le scene 1 e 3, elencati sopra (Kissinger; Kraehe; Jarrett; *K.k. Privilegienarchiv Wien*/Österreichisches Patentamt).

## Documento vero

- **Titolo:** *Congrès de Vienne : [estampe]* (titolo del catalogo BnF), gennaio 1815. Titolo inciso sul foglio: *Der grosse Wiener Friedens-Congres zur Wiederherstellung von Freiheit und Recht in Europa*. Stampa celebrativa, non satirica: `images_chapter_8.md` la chiama "satirico-politica" e "colorata a mano", ma la scansione BnF/Commons è in bianco e nero e non ha tratti satirici.
- **Legenda incisa sotto l'immagine (letta sulla scansione, 6 novembre 2026):** 1. Kaiser Franz; 2. Kaiser Alexander; 3. König v. Preussen; 4. Lord Castlereagh für England; 5. König v. Dänemark; 6. König v. Baiern; 7. König v. Würtemberg; 8. Churfürst v. Hessen; 9. Herzog v. Braunschweig; 10. Talleyrand für Frankreich; 11. Mediatisirte Fürsten und Staatsminister; 12. Die Gerechtigkeit. In alto a destra: "No 611". La domanda del capitolo usa i numeri 1-10 (al tavolo) e 11 (dietro, in piedi: i principi "mediatizzati", che avevano perso la sovranità sui loro territori, e ministri), senza nominare le persone. Si collega al dato del dossier (Beat 1) sulla Confederazione di 39 Stati al posto degli oltre 300 di prima.
- **Autore:** anonimo. Sul foglio non c'è il nome di un disegnatore o di un incisore; su Commons i campi "artist" e "author" sono vuoti.
- **Editore:** Friedrich Campe, Norimberga (sul foglio: "Nürnberg bei Fr. Campe"; le date di vita 1777-1846 vengono da `images_chapter_8.md` e non sono state verificate).
- **Detentore:** Bibliothèque nationale de France (BnF), Département des estampes et de la photographie.
- **Segnatura:** *Collection Hennin. Estampes relatives à l'Histoire de France*, Tome 156 (Pièces 13623-13721, période 1814-1815, secondo la pagina Commons), riferimento Hennin 13670 (numero scritto anche a matita sul margine della scansione); segnatura RESERVE FOL-QB-201 (156); notice du catalogue BnF ark:/12148/cb41510478q, notice de recueil ark:/12148/cb41090080z (dalla pagina Commons, verificata il 6 novembre 2026; Gallica blocca l'accesso automatico). `images_chapter_8.md` dava "FRBNF41517597" e "Pièces 13626-13725": numeri non confermati, non usarli.
- **Identificatore persistente (Gallica):** ark:/12148/btv1b8413942q — https://gallica.bnf.fr/ark:/12148/btv1b8413942q
- **Riproduzione:** Wikimedia Commons, `File:Congrès_de_Vienne_-_estampe_-_btv1b8413942q.jpg` — https://commons.wikimedia.org/wiki/File:Congr%C3%A8s_de_Vienne_-_estampe_-_btv1b8413942q.jpg
- **Licenza:** pubblico dominio (Wikimedia Commons, modello PD-France); stampa del 1815.
- **Trattamento ammesso:** solo calibrazione tonale, rimozione del rumore del supporto cartaceo e bilanciamento dei mezzitoni; nessuna aggiunta generativa di figure o elementi non presenti nella stampa originale.
- Fonte della scelta e della domanda per il lettore: `images_chapter_8.md`, sezione DOCUMENT, confermata da `chapter_8_struttura.md`.

## Checkpoint

- Esito: domanda aperta, pianificato in `chapter_8_struttura.md` per rispettare la varietà degli esiti nel libro (cap. 5 domanda aperta, cap. 6 neither, cap. 7 B, cap. 8 domanda aperta: nessuna ripetizione dello stesso esito per più di due capitoli di fila).
- Le due letture (A: dai boschi; B: dal mare) sono entrambe sostenute da fatti documentati nel dossier (Beat 2 e Beat 3; per B, la domanda di privilegio presentata a Trieste nel 1825) e nessuna fonte risolve la questione del momento in cui nacque l'idea: dossier, `[RECONSTRUCTED]`, Beat 2.

## Debriefing

- Verdetto e collegamento tra Restaurazione, lavoro forestale e nascita del Lloyd: dossier, Beat 1, 2, 3, 4, come sopra.
- "Una cosa non la sappiamo" (momento e luogo esatti dell'idea): dossier, Beat 2, `[RECONSTRUCTED]`.

## Filo del mistero — "Tre tacche nel fango"

- Il legno squadrato con tre tacche e una croce è un elemento narrativo di finzione, non ricercato negli archivi: `images_chapter_8.md`, sezione OTHER CANDIDATES, punto 5 ("Elemento narrativo fittizio"). Non compare in alcun documento reale né nel documento del capitolo.
- Il contesto in cui è inserito (misurazione del legname alla luce del giorno, davanti al funzionario forestale) è documentato: dossier, Beat 2, come per la scena 2.

## Immagini candidate non usate nel capitolo

Per completezza, immagini verificate ma escluse dal capitolo (`images_chapter_8.md`, sezione OTHER CANDIDATES):

1. **Ritratto di Josef Ressel**, incisione di R. R. Marina, XIX secolo. Washington D.C., Smithsonian Libraries, Dibner Library of the History of Science and Technology, collezione *Scientific Identity*, collocazione SIL14-R002-10a. Wikimedia Commons: `File:Josef_Ressel.jpg`. Pubblico dominio (PD-Art/CC-PD-Mark). Da indicare, se usata altrove, come ritratto celebrativo ottocentesco, non contemporaneo al 1817.
2. **Ritratto di Josef Ressel**, litografia di Vincenzo Poiret (disegnatore) e B. Linassi (stampatore), Trieste, 1868. Smithsonian Libraries, Dibner Library. Wikimedia Commons: `File:Josef_Ressel_1868.jpg`. Pubblico dominio (PD-Art/PD-old-70). Opera postuma, successiva di undici anni alla morte di Ressel (1857) e di circa quarant'anni ai fatti della *Civetta*.
3. **Disegno tecnico del Privilegio n. 746 (1827):** non reperito in scansione di pubblico dominio ad alta risoluzione (Österreichisches Staatsarchiv, Vienna; Technisches Museum Wien). Non sostituito con ricostruzioni o immagini generate.
4. **Laufmaschine di Karl Drais (1817), Deutsches Museum Verkehrszentrum:** esclusa perché la fotografia dell'esemplare è in licenza CC BY-SA 3.0 (non pubblico dominio) e perché Drais e Mannheim non sono documentati nel dossier di questo capitolo.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 9: La città e chi la nutre

> Fonti del dossier (`dossier_chapter_9.md`) e dell'apparato visivo (`images_chapter_9.md`) usate per ogni parte del capitolo. Nessuna nota è presente nel testo del capitolo: tutte le fonti sono qui.

## Pagina d'apertura

- Chiusura del capitolo 8 nel 1829 con la prova della *Civetta* e passaggio all'Ottocento industriale (1833-fine secolo): dossier, Beat 1-2, come richiamo narrativo, senza nuove fonti.
- Mappa: i due poli Manchester (53,48° N, 2,24° O) e Trieste (45,65° N, 13,78° E); inserto con Opicina (45,69° N, 13,79° E), freccia di discesa delle *mlekarice* (6-12 km, 300-380 m di dislivello) e freccia di contesto Buzet (45,41° N, 13,97° E) – Capodistria (45,55° N, 13,73° E): `images_chapter_9.md`, sezione MAP, coordinate e didascalia verificate su `chapter_9_struttura.md`.
- Linea del tempo: tutte le sei ancore (1821-1848 Trieste; 29 agosto 1833 Factory Act; 21 marzo 1840 Cantiere San Marco; 2 settembre 1840 varo; 1857 Vidmar/Šavrinke; 1891 Spinčić) derivano da `images_chapter_9.md`, sezione TIMELINE, e dal dossier, Beat 1, 2, 4.
- Ipotesi iniziale e crepa (il latte arriva a piedi da donne fuori dalla fabbrica, i registri le chiamano solo "venditrici"): dossier, Beat 3, Repinc (2000); Renčelj (2011); Ledinek Lozej (2008).

## Scena 1 — "L'orologio del padrone" (Manchester, 1834)

- Factory Act del 29 agosto 1833 (divieti per età, orari, scuola obbligatoria): dossier, Beat 1 — *The 1833 Factory Act: 3 & 4 Will. IV, c. 103*, UK Parliament Archives/The National Archives.
  **Da verificare prima della stampa sul testo della legge:** il dossier dà "massimo 8 ore giornaliere (o 48 settimanali)" per i ragazzi dai 9 ai 13 anni, e il capitolo dice "al massimo otto ore al giorno". Il testo della legge va controllato sul limite giornaliero (alcune sintesi danno 9 ore al giorno e 48 alla settimana) e sull'entrata in vigore graduale dei limiti per età tra il 1834 e il 1836. Se serve, la frase sul foglio affisso si può rendere con "al massimo quarantotto ore alla settimana".
- Quattro ispettori per tutto il regno, certificati d'età falsificati: dossier, Beat 1 — *Reports of the Inspectors of Factories* (1834).
- Giornate di 14-16 ore prima della legge, testimonianze di operaie: dossier, Beat 1 — *Sadler Committee Report* (1832); *Royal Commission on the Employment of Children in Factories* (1833).
- Perdita del controllo del tempo e degli strumenti nel sistema di fabbrica, orologio del padrone, campana: dossier, Beat 1 — Thompson, *The Making of the English Working Class* (1963); Rule, *The Labouring Classes in Early Industrial England* (1986).
- *Knocker-up*: dossier, `[LIFE-HACK]`, Beat 1 — Thompson, *Time, Work-Discipline, and Industrial Capitalism* (1967).
- Microclima della filatura (24-30°C, finestre sbarrate, vapore, polvere di cotone sulle ciglia), zoccoli con ferri sotto la suola, "mee-mawing" a labbra per comunicare nel frastuono: dossier, `[SHADOW]`, Beat 1 — Gaskell, *The Manufacturing Population of England* (1833); Ashworth, *Cotton: Its Cultivation, Manufacture, and Uses* (1858); Engels, *Die Lage der arbeitenden Klasse in England* (1845).
- Crescita della popolazione di Manchester ("più che raddoppiati in trent'anni"): dossier, `[ESTIMATE]`, Beat 1 — Great Britain Census Office (1801-1851); resa prudente, nessuna cifra secca nel testo.
- Il dialogo con l'operaia (battute; l'operaia non ha nome) è `[RECONSTRUCTED]`: la riga MEMO in apertura della scena lo dichiara, in coerenza con le testimonianze di Elizabeth Bentley e Matthew Crabtree citate nel dossier come modello di realismo, senza nominarle nel testo.
- Errore e conseguenza di Maja (crede che la legge basti, poi cambia la domanda da "che cosa vieta?" a "chi la fa rispettare?"): costruito sulle stesse fonti del Beat 1 (Sadler/Royal Commission + Reports of Inspectors), secondo l'indicazione di `chapter_9_struttura.md`.

## Scena 2 — "Legno e ferro nello stesso cantiere" (Trieste, 2 settembre 1840)

- Fondazione del Cantiere San Marco (Gaspare Tonello, tra Sant'Andrea e Servola, inaugurazione 21 marzo 1840): dossier, Beat 2 — Museo del Mare di Trieste, *Fondo Cantieristica e Nautica*; Archivio di Stato di Trieste.
- Varo della prima imbarcazione il 2 settembre 1840 (alcune cronache: 1° settembre): dossier, Beat 2 — *L'Osservatore Triestino* (settembre 1840); Museo del Mare di Trieste. Il nome della goletta (*Primogenito*) resta fuori dal testo del capitolo per non appesantire la scena, come prescritto da `chapter_9_struttura.md`; compare qui e in `images_chapter_9.md`, TIMELINE, punto 6.
- Cantiere come prima transizione industriale (scali in muratura, officine di forgiatura, commesse misto legno-ferro): dossier, Beat 2 — De Franceschi, *La cantieristica a Trieste e nell'Alto Adriatico*; Cherini, *I cantieri navali di Trieste*.
- Lloyd Austriaco (1833/1836) e necessità di officine di riparazione per i piroscafi: dossier, Beat 2 — Archivio del Lloyd Triestino; Coons, *Steamships, Statesmen, and Bureaucrats* (1975).
- Popolazione di Trieste da 45.390 (1821) a 81.939 (1848), manodopera da Friuli, Istria, Carso, Carniola: dossier, Beat 2 — Civico Museo di Storia Patria; Magistrato Civico di Trieste, *Tabelle demografiche e sanitarie 1821-1848*.
- Finanziatori (mercanti, banchieri, assicuratori: Assicurazioni Generali 1831, RAS 1838) e Porto Franco: dossier, Beat 2 — Cova, *Commercio e industria a Trieste per la navigazione a vapore* (1983).
- Odore di pece, calafataggio (stoppa di canapa, ferro scanalato, pece e sego): dossier, `[SHADOW]`/`[LIFE-HACK]`, Beat 2 — Cherini, *Navi e cantieri a Trieste*; Valussi, *Della condizione economica e sociale del litorale austriaco* (1846).
- Contrasto sonoro legno/ferro, fucinatori e calderai al lavoro accanto ai maestri d'ascia: dossier, `[SHADOW]`, Beat 2 — Archivio Lloyd Austriaco/Museo del Mare.
- Risoluzione obbligatoria "prima transizione industriale, non Manchester sull'Adriatico": dossier, tabella `[CONFLICT]`, riga "Grado di industrializzazione di Trieste nel 1840" — Cova; De Franceschi.
- Le battute del calafato sono `[RECONSTRUCTED]`, dichiarate dalla riga MEMO in apertura di scena.
- Errore e conseguenza di Alex (sente il ferro, si aspetta una fabbrica come Manchester, lo scafo di legno smentisce il modello, cancella "Manchester dell'Adriatico" dal taccuino): costruito sulle fonti del Beat 2 sopra, secondo `chapter_9_struttura.md`.
- Anacronismi evitati: niente Austria-Ungheria (si usa Impero austriaco), niente Stabilimento Tecnico Triestino o Arsenale del Lloyd (posteriori), niente scafi d'acciaio, niente corone (si userebbero fiorini/carantani, non nominati nel testo per non appesantirlo): dossier, `[ANACHRONISM-WATCH]`, Beat 2.

## Scena 3 — "Il latte prima della città" (dal Carso a Trieste, fine Ottocento)

- Le *mlekarice*, contadine dei villaggi del Carso (Opicina e dintorni) che scendono a piedi a Trieste ogni mattina: dossier, Beat 3 — Renčelj, *Mlekarice, potovke in prevozniki na poti v Trst* (2011).
- Orari (sveglia 3:30-4:30, partenza prima dell'alba, arrivo 6:00-7:00), percorso di 6-12 km con 300-380 m di dislivello: dossier, Beat 3 — Repinc, *Mlekarice iz tržaške okolice* (2000).
- Filtraggio con panno di lino, raffreddamento nella cisterna di pietra, panno bagnato sulle brocche durante il cammino (raffreddamento evaporativo): dossier, `[LIFE-HACK]`, Beat 3 — Repinc; Timeus, *Il latte fornito alla città di Trieste* (1906).
- Cesto piatto (*plenir*), cercine (*svitek*), 3-4 brocche per 20-30 kg: dossier, Beat 3 — Kamra.si; Archivio Diplomatico via Renčelj. La formula "un carico pesante quanto una buona parte di lei" è la dicitura prescritta dal dossier per il dato `[NO SOURCE]` sul peso corporeo delle mlekarice: non si usa alcuna cifra di peso della persona, solo il carico documentato (20-30 kg).
- Scarponi chiodati, pietra scaldata nelle ceneri per le mani, Bora: dossier, `[SHADOW]`, Beat 3 — Kamra.si, *Zbirka pričevanj Trebče*.
- Il fazzoletto scuro annodato sotto il mento è un dettaglio ricostruito (il dossier non descrive il vestiario delle *mlekarice*), coperto dalla riga MEMO in apertura di scena; serve a preparare l'indizio del filo.
- La spesa con le monete dell'ultima casa del giro: il dossier (Repinc) dà il saldo settimanale o mensile e la spesa in città con il contante ricavato; che il saldo cada proprio quel giorno è ricostruito.
- Libretto di conto, clienti fissi, saldo settimanale o mensile, spesa di ritorno (farina, zucchero, sale, petrolio, aghi, filo): dossier, Beat 3 — Repinc, *op. cit.*
- Il latte come unica entrata monetaria liquida regolare della famiglia contadina, custodita dalla donna: dossier, Beat 3 — Ledinek Lozej, *Kmečko gospodarstvo na Krasu in vloga žensk* (2008).
- Scena condivisa Alex/Maja: Alex segue il peso e il corpo, Maja il libretto e i clienti; l'errore di Alex (si aspetta un pagamento immediato) è smentito dal libretto, Maja lo richiama; Alex a sua volta corregge la lettura di Maja facendole notare che è la donna a gestire il denaro, non solo a "fare un giro": costruito sulle stesse fonti del Beat 3, secondo le istruzioni di `chapter_9_struttura.md` su errori asimmetrici con conseguenza.
- Le battute della donna sono `[RECONSTRUCTED]`, dichiarate dalla riga MEMO in apertura di scena.
- Anacronismi evitati: nessun confine statale moderno, nessuna *premca* né recipienti zincati (posteriori al periodo), nessun tram di Opicina, nessuna pastorizzazione industriale: dossier, `[ANACHRONISM-WATCH]`, Beat 3; tabella `[CONFLICT]`, riga "Prima attestazione e cronologia delle Mlekarice" (non retrodatare oggetti tardi).

## Riquadro "Cosa devi ricordare"

- Punto 1 (orologio del padrone, sistema di fabbrica): dossier, Beat 1, come sopra.
- Punto 2 (Factory Act 1833, quattro ispettori): dossier, Beat 1, come sopra.
- Punto 3 (Trieste città mercantile, prima transizione industriale): dossier, Beat 2 e tabella `[CONFLICT]`, come sopra.
- Punto 4 (*mlekarice*, latte ed entrata monetaria regolare): dossier, Beat 3, come sopra.

## Riquadro "MEMO GLOSSARIO"

Le quattro definizioni (Inurbamento, Sistema di fabbrica, Borghesia imprenditoriale, Mlekarica) sintetizzano i fatti già documentati per le tre scene, elencati sopra (Census Office 1801-1851; Thompson/Rule; Cova 1983; Repinc 2000/Renčelj 2011).

## Documento vero

- **Titolo:** *Power-loom Weaving*, interno di una tessitura meccanica di cotone. L'identificazione con la fabbrica Swainson, Birley & Co. (Fishwick Mills, Preston), data da `images_chapter_9.md`, **non è confermata** dalla pagina Commons: da verificare prima della stampa, e da non mettere in didascalia finché non è verificata.
- **Disegnatore dal vero:** Thomas Allom (1804-1872). **Incisore:** James Tingle (c. 1800-1860). **Autore dell'opera a stampa:** Sir Edward Baines (1800-1890), in *History of the Cotton Manufacture in Great Britain*, Londra, Fisher, Son & Co., 1835.
- **Detentori:** volume a stampa, University of California Libraries (copia digitalizzata su Internet Archive). Il disegno preparatorio al Science Museum Group (inv. **1928-242**) viene solo da `images_chapter_9.md` e non è confermato: **da verificare prima della stampa**.
- **Verifica sull'immagine (revisione del 6 novembre 2026):** autore ("Illustrator T. Allom, Engraver J. Tingle"), data (1835), fonte (Baines, Internet Archive `historyofcottonm00bainrich`) e licenza (`PD-scan`, `PD-old-100-expired`) confermati dal wikitext di Commons. L'immagine mostra file di telai, alberi con grandi pulegge sotto il soffitto, cinghie che scendono a ogni telaio, operaie in piedi tra le macchine, un uomo al centro con una cinghia in mano e una donna accucciata che lavora agli ingranaggi di un telaio. Il file Commons è **ritagliato**: le scritte incise sotto la tavola (titolo, nomi, editore) non si vedono. Per la stampa usare la tavola completa dalla scansione di Internet Archive e controllare lì il titolo inciso.
- **Identificatori:** Internet Archive **`historyofcottonm00bainrich`** (https://archive.org/details/historyofcottonm00bainrich); Wikimedia Commons **`File:Powerloom_weaving_in_1835.jpg`** (https://commons.wikimedia.org/wiki/File:Powerloom_weaving_in_1835.jpg); scansione ad alta risoluzione: https://upload.wikimedia.org/wikipedia/commons/d/dc/Powerloom_weaving_in_1835.jpg.
- **Licenza:** pubblico dominio pieno (PD-old-100-expired / Public Domain Mark 1.0); stampa del 1835, autori deceduti da oltre 130-150 anni.
- **Trattamento ammesso:** solo livellamento tonale, rimozione di artefatti di scansione, bilanciamento dei mezzitoni; nessuna aggiunta generativa.
- Fonte della scelta e della domanda per il lettore: `images_chapter_9.md`, sezione DOCUMENT, confermata da `chapter_9_struttura.md`.

## Checkpoint

- Esito: **A**, pianificato in `chapter_9_struttura.md` per rispettare la varietà degli esiti nel libro (esiti precedenti: neither, neither, B, A, domanda aperta, neither, B, domanda aperta; A non compariva dal capitolo 4 e non crea una serie di tre esiti uguali).
- Le due letture (A: anche dal lavoro fuori fabbrica; B: soprattutto da macchine e capitali) sono entrambe sostenute da prove documentate nel dossier (Beat 1-2 per B; Beat 3 per A), come richiesto da `chapter_9_struttura.md`.

## Debriefing

- Verdetto (A regge meglio, ma B colpisce un aspetto vero sull'inurbamento: fabbriche a Manchester, porto e cantieri a Trieste): dossier, Beat 1, 2, 3, come sopra; per Trieste la crescita legata al porto e al commercio, tabella `[CONFLICT]`, riga "Grado di industrializzazione di Trieste nel 1840".
- "Una cosa non la sappiamo" (nomi delle *mlekarice* assenti dai registri, che le indicano solo come "venditrici di latte"): dossier, Beat 3 — Repinc (2000); Renčelj (2011).

## Filo del mistero — "Tre tacche sul fazzoletto"

- Il fazzoletto con tre tacche e una croce cucite è un elemento narrativo di finzione della famiglia inventata di Maja, non un reperto reale: `images_chapter_9.md`, sezione OTHER CANDIDATES, punto 6. Non compare in alcun documento d'archivio né coincide con il documento vero del capitolo (l'incisione del 1835).
- Il contesto in cui è inserito (il lavoro, gli attrezzi e il percorso delle *mlekarice*) è documentato: dossier, Beat 3, come per la scena 3.

## Immagini candidate non usate nel capitolo

Per completezza, immagini e fonti verificate ma escluse dal testo (`images_chapter_9.md`, sezione OTHER CANDIDATES):

1. **Fotografia storica di mlekarice o Šavrinke prima del 1920:** **NOT FOUND** in repertori digitali con licenza di pubblico dominio verificata (Wikimedia Commons, Gallica, Europeana, dLib.si). L'unica immagine reperibile delle Šavrinke su Commons è una fotografia a colori del 2019 di una sfilata folcloristica contemporanea, non coeva e quindi esclusa. Istituzioni da interrogare per un'eventuale ricerca futura: Slovenski etnografski muzej (Lubiana), Narodna in študijska knjižnica di Trieste, Pokrajinski muzej Koper, Fototeca dei Civici Musei di Trieste.
2. **Rilievo planimetrico del Cantiere San Marco (1840):** **NOT FOUND** su banche dati digitali aperte. Istituzioni per ricerca futura: Archivio di Stato di Trieste (Fondo Imperial Regio Governo del Litorale), Civico Museo del Mare di Trieste, Archivio Storico del Lloyd Triestino. Avvertenza: non sostituire con immagini dello Stabilimento Tecnico Triestino (1857) o dell'Arsenale del Lloyd (1853-1861), posteriori e non pertinenti al 1840.
3. **Vjekoslav Spinčić, *Volksleben der Slaven in Istrien* (1891):** VERIFICATO, non usato come documento del capitolo (riservato come fonte di sfondo per il Beat 4, non impiegato nelle tre scene). Österreichische Nationalbibliothek; Internet Archive `dieoesterreichis10aust` (https://archive.org/details/dieoesterreichis10aust); pubblico dominio (PD-old-80).
4. **Fran Vidmar, *Potopis po Istri od Tersta do Pazina* (1857):** VERIFICATO, non usato come documento del capitolo. Narodna in univerzitetna knjižnica, Lubiana; Digitalna knjižnica Slovenije, dLib.si (URN:NBN:SI:DOC-4G2J7P4W); pubblico dominio (PD-old-100).

## CREDIT LINES

- **Documento guida del capitolo:** Thomas Allom (disegnatore), James Tingle (incisore), Edward Baines (autore), *Power-loom Weaving*, incisione su acciaio, in *History of the Cotton Manufacture in Great Britain*, Londra, Fisher, Son & Co., 1835. Disegno preparatorio: Science Museum Group, Londra (inv. 1928-242). Volume a stampa: University of California Libraries. Digitalizzazione: Internet Archive (`historyofcottonm00bainrich`) / Wikimedia Commons (`File:Powerloom_weaving_in_1835.jpg`). Pubblico dominio (PD-old-100-expired / Public Domain Mark 1.0).

- **Elaborazione cartografica e ancore topografiche:** coordinate WGS84 verificate per Manchester (53,48° N, 2,24° O), Trieste (45,65° N, 13,78° E), Opicina (45,69° N, 13,79° E), Buzet (45,41° N, 13,97° E), Capodistria (45,55° N, 13,73° E); fonti geografiche: ZRC SAZU (Lubiana), Ordnance Survey Great Britain, Archivio di Stato di Trieste.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 10: Il 1848 e la primavera dei popoli

Questa appendice indica, per ogni parte del capitolo, le fonti del dossier usate e, per il documento, la segnatura completa con detentore, identificatore, URL e licenza. Nel testo del capitolo non ci sono note: le fonti stanno solo qui.

## Apertura (mappa, linea del tempo, domanda, ipotesi)

- Berger & Spoerer, *Economic Crises and the European Revolutions of 1848* (2001); Bairoch, *Economics and World History* — crisi agricola e industriale 1846-1847.
- *Le Moniteur Universel* (23-26 febbraio 1848); Agulhon, *1848 ou l'apprentissage de la République* (1973) — sequenza parigina e nascita della Seconda Repubblica.
- Flamm, *Die Post- und Telegraphenverbindungen im Revolutionsjahr 1848* — tempo di percorrenza Parigi-Vienna (5-6 giorni).
- Rath, *The Viennese Revolution of 1848* (1957); Häusler, *Das Jahr 1848* (1998) — Vienna, 13 marzo 1848.
- Archivio di Stato di Trieste, *Atti di Polizia e Governo del Litorale 1848*; *L'Osservatore Triestino* (marzo 1848) — nascita della Guardia Nazionale di Trieste (16-17 marzo).
- Archivio di Stato di Venezia, *Presidenza di Governo 1848*; Ginsborg, *Daniele Manin and the Venetian Revolution of 1848-49* (1979) — proclamazione della Repubblica di San Marco (22 marzo).
- Zwitter, *O izvoru programa Zedinjene Slovenije* (1948); Prunk, *Slovenski narodni programi* (1986) — nascita del programma di *Zedinjena Slovenija* (29 marzo - primi di aprile).
- Arhiv Republike Slovenije (ARS), *Fondo Peticijsko gibanje 1848*; Melik, *Peticije za Zedinjeno Slovenijo 1848* (1988) — campagna delle petizioni (metà maggio-luglio).
- *Reichsgesetzblatt für das Kaiserthum Oesterreich*, RGBl. Nr. 112/1848; *Patent vom 7. September 1848* — decreto imperiale sull'abolizione della servitù feudale.
- Coordinate di mappa e punti verificati: `images_chapter_10.md`, sezione MAP.

## Scena 1 — "Il foglio nella fodera" (Maja, Vienna 13 marzo 1848)

- Rath, *The Viennese Revolution of 1848* (1957); Häusler, *Das Jahr 1848* (1998) — radunata al Landhaus, lettura del discorso di Kossuth in traduzione tedesca, richieste della folla.
- Archivio di Stato di Vienna, *Polizeihofstelle 1848* — scontri e vittime del 13 marzo (dato documentato: 5 morti nel cortile del Landhaus e nelle vie vicine; il bilancio più ampio di 35-50 morti nei sobborghi è una stima [ESTIMATE] e non è stato usato nella scena).
- Palmer, *Metternich: Councillor of Europe* (1972); Siemann, *Metternich: Strategist and Visionary* (2019) — dimissioni e fuga di Metternich (13-14 marzo).
- K.k. Hofkanzlei, proclami imperiali di Ferdinando I (14-15 marzo 1848) — abolizione della censura e promessa di costituzione.
- Flamm, *Die Post- und Telegraphenverbindungen 1848* — tempo di percorrenza della notizia da Parigi (5-6 giorni).
- `[LIFE-HACK]` Flamm, *op. cit.* — fogli politici piccoli e sottili nascosti nei vestiti o nei bagagli; dicitura prudente usata come indicato dal marcatore `[NO SOURCE]` del dossier ("fogli piccoli e sottili nascosti nei vestiti o nei bagagli"), senza la tecnica della "carta da Bibbia" né misure di spessore, segnalate come anacronistiche o senza fonte.
- `[SHADOW]` Rath, *The Viennese Revolution* — dettagli sensoriali (aria fredda, loden, scarponi, vetri rotti); temperatura e numero esatto della folla non usati, per rispetto del marcatore `[NO SOURCE]` ("aria fredda di marzo, migliaia di persone").
- `[ANACHRONISM-WATCH]` Beat 1 — nessun telegrafo elettrico transcontinentale, nessuna "Austria-Ungheria", nessun suffragio universale austriaco nel 1848.
- `[RECONSTRUCTED]`: il corriere e le sue battute.

## Scena 2 — "La coccarda che non diventa tricolore" (Alex, Trieste fine maggio 1848)

- Archivio di Stato di Trieste, *Atti di Polizia e Governo del Litorale 1848*; *L'Osservatore Triestino* — nascita della Guardia Nazionale (16-17 marzo), uniforme e coccarda municipale bianca e rossa.
- Civico Museo di Storia Patria di Trieste, *Fondo Risorgimento* — *tschako*, daga, dotazioni della Guardia Nazionale.
- Kandler, *Scritti storici e municipali* — il Consiglio ferdinandeo e l'autonomia municipale; lealismo dinastico.
- Cova, *Commercio e finanza a Trieste nel secolo XIX*; Coons, *Steamships, Statesmen, and Bureaucrats* (1975) — il porto franco e il mercato imperiale (35 milioni di consumatori, non ripetuto nel testo come richiesto dalla struttura: nel capitolo si usa "il grande mercato dell'Impero").
- Ministero della Difesa, Ufficio Storico, *Operazioni navali nel 1848*; Caimi, *La flotta sarda nelle acque dell'Adriatico* — il blocco navale dell'ammiraglio Giuseppe Albini (23 maggio 1848).
- Archivio della Camera di Commercio di Trieste, *Rapporti annonari 1848* — conseguenze sociali del blocco (dato documentato: oltre 4.000 facchini disoccupati, reso nel testo con la dicitura prudente "migliaia", come da `[NO SOURCE]`; farina raddoppiata di prezzo, dato documentato).
- `[LIFE-HACK]` Archivio Generale del Lloyd Triestino; Dogana di Trieste — requisizione della farina, pane d'ordinanza unico, contrassegno nominativo; il prezzo in carantani non ha fonte puntuale ed è stato reso con "a un prezzo fissato dal Comune", come indicato dal marcatore `[NO SOURCE]`.
- `[CONFLICT]` tabella — il lealismo di Trieste presentato come scelta economica razionale, non come viltà né come destino nazionale.
- `[ANACHRONISM-WATCH]` Beat 4 — nessuna "Venezia Giulia" (1863), nessun "irredentismo" (dopo il 1877), nessuna Guardia Nazionale in tricolore.
- `[RECONSTRUCTED]`: il milite e il facchino e le loro battute.

## Scena 3 — "Un regno su un foglio" (Maja, Lubiana e Carniola, maggio 1848)

- Zwitter, *O izvoru programa Zedinjene Slovenije* (1948); Prunk, *Slovenski narodni programi* (1986) — nascita e policentrismo del programma (Majar a Celovec, *Društvo Slovenija* di Miklošič a Vienna, Bleiweis a Lubiana).
- Melik, *Volitve v državni zbor leta 1848 na Slovenskem* (1970); Vodopivec, *Od Pohlinove slovnice do samostojne države* (2006) — le tre richieste di *Zedinjena Slovenija*.
- Enciklopedija Slovenije, vol. 15 — rifiuto del Parlamento di Francoforte.
- Ahačič, *Zgodovina misli o jeziku na Slovenskem* — condizione linguistica effettiva (tedesco nei tribunali superiori e nelle università; sloveno non vietato per legge, ma marginale).
- Arhiv Republike Slovenije, *Fondo Peticijsko gibanje 1848*; Melik, *Peticije za Zedinjeno Slovenijo 1848* (1988) — `[ESTIMATE]` circa 11.000 firme individuali e collettive, 51 fogli superstiti.
- Melik, *op. cit.*; Vodopivec, *Živeti z mejo* (2018) — profilo sociologico dei firmatari (parroci, maestri, sindaci; firme collettive "a nome di tutta la parrocchia"; tre croci dei capifamiglia analfabeti; esclusione quasi totale delle donne); la quota di analfabetismo (70-80%) non è stata ripetuta come cifra nel testo, reso con "la grande maggioranza non sa scrivere" come da `[NO SOURCE]`.
- Kacin Wohinz & Verginella, *Primorski kmet in revolucija 1848*; Vilfan, *Pravna zgodovina Slovencev* (1961) — priorità contadine: fine della *tlaka*, della decima, dei monopoli signorili.
- `[SHADOW]` Arhiv Republike Slovenije; Majar, *Kaj Slovenci terjamo?* — materiali di scrittura (inchiostro ferrogallico, penna d'oca, ceralacca, carta straccia).
- `[LIFE-HACK]` Melik, *Peticije za Zedinjeno Slovenijo* — copisti seminaristi, tubi di latta e tela cerata, sigillo parrocchiale come protezione legale.
- `[ANACHRONISM-WATCH]` Beat 5 e 6 — nessuno Stato sloveno indipendente, nessuna lingua slovena "vietata per legge", nessun confine del 1991 retroproiettato.
- `[RECONSTRUCTED]`: il seminarista, il carrettiere, il parroco, il contadino e i loro dialoghi.

## "Cosa devi ricordare"

Riprende i fatti documentati delle quattro fonti principali già citate per l'apertura e le tre scene (Agulhon 1973; Rath 1957/Häusler 1998; Ginsborg 1979 e Comandini/Della Peruta per Milano e Venezia; Melik 1970/1988 e Prunk 1986 per *Zedinjena Slovenija*).

## Documento: Petizione per la Slovenia unita

Dati verificati il 6 novembre 2026 sul wikitext delle due pagine di Wikimedia Commons, sulla scheda del Posavski muzej Brežice e sulle immagini stesse (scaricate e guardate). Dove `images_chapter_10.md` dice altro, valgono questi.

- **Titolo:** *Petizione per la Slovenia unita* (*Peticija za Zedinjeno Slovenijo*), sottoscritta a Brežice (in tedesco Rann, circolo di Celje, Stiria meridionale) il 18 maggio 1848. Due pagine; nel capitolo si riproduce la prima.
- **Che cosa si vede (pagina 1):** il testo è **stampato**, non scritto a mano, su due colonne: a sinistra in sloveno (*"Vaše c. k. veličanstvo!"*), a destra in tedesco, in caratteri gotici (*"Euere k. k. Majestät!"*). Cita la patente del 25 aprile 1848 (la costituzione promessa, § 4: tutela di nazionalità e lingua) e chiede tre cose numerate: 1) unire gli sloveni dei tre governatorati di Lubiana, Graz e Trieste in un regno chiamato "Slovenija", con una propria Dieta; 2) introdurre lo sloveno nella scuola e negli uffici; 3) non unire la Slovenia alla Confederazione germanica. Sotto, a mano, luogo e data (*"V Brežcah v celjskim kroju"*; *"Rann im Cillier Kreise 18. Mai 1848"*) e le firme, spesso con il mestiere accanto. In alto a destra un timbro tondo dello *Staatsarchiv* di Vienna. **Pagina 2:** solo firme a mano su due colonne.
- **Chi firma:** secondo la scheda del Posavski muzej Brežice, 104 cittadini di Brežice, alcuni abitanti di Krško, contadini stimati e quasi tutti i preti del decanato di Videm; i mestieri sono scritti in tedesco e, spesso, anche in sloveno.
- **Che cosa non si può affermare:** alla risoluzione dei file Commons non si distinguono serie di tre croci né firme "a nome di tutta la parrocchia" (al più uno o due segni isolati in pagina 2). Per questo la didascalia del capitolo non parla di croci né di firme collettive: quelle sono documentate per il movimento delle petizioni in generale (Melik 1988, vedi Scena 3), non verificate su questo foglio. La differenza tra i tre governatorati del documento e le sei province del capitolo è solo di livello amministrativo (i governatorati riunivano più province).
- **Autore del testo:** ignoto (Commons: *Unknown author*). La "commissione patriottica locale di Brežice" indicata in `images_chapter_10.md` non ha fonte e non va stampata.
- **Conservazione dell'originale:** Haus-, Hof- und Staatsarchiv (HHStA), oggi Österreichisches Staatsarchiv (ÖStA), Vienna. Lo conferma la scheda del Posavski muzej Brežice (*"Izvirnik podpisane peticije hrani Hišni, dvorni in deželni arhiv na Dunaju"*), e il timbro sulla pagina 1 è coerente. **Segnatura dell'originale: non trovata (bloccante per la stampa).**
- **Fonte della scheda e della riproduzione:** Posavski muzej Brežice (PMB), rubrica *Posavska stoletja*, https://www.pmb.si/posavska-stoletja/18-maja-1848-podpisali-peticijo-za-zdruzeno-slovenijo ; la scheda cita Stane Granda, *Majavi vogel nemškega trikotnika*, in *Župnija sv. Lovrenca v Brežicah. Ob 220-letnici župnijske cerkve*, Brežiške študije 1, a cura di Jože Škofljanec, Brežice 2003.
- **Archivio di riferimento per le altre petizioni del 1848:** Arhiv Republike Slovenije (ARS), *Fondo Peticijsko gibanje 1848* (51 fogli superstiti, studiati da Vasilij Melik). Questo foglio di Brežice non è tra quelli: è a Vienna.
- **File Wikimedia Commons:**
  - Pagina 1: `File:Zedinjena Slovenija - peticija (18. maj 1848, 1-2).png` — https://commons.wikimedia.org/wiki/File:Zedinjena_Slovenija_-_peticija_(18._maj_1848,_1-2).png (362 × 600 pixel)
  - Pagina 2: `File:Zedinjena Slovenija - peticija (18. maj 1848, 2-2).png` — https://commons.wikimedia.org/wiki/File:Zedinjena_Slovenija_-_peticija_(18._maj_1848,_2-2).png (386 × 600 pixel)
- **Licenza:** `PD-Slovenia` (template del wikitext di Commons).
- **Citazione completa:** *Petizione per la Slovenia unita* (*Peticija za Zedinjeno Slovenijo*), testo a stampa in sloveno e tedesco con firme autografe, Brežice, 18 maggio 1848; autore del testo ignoto. Originale: Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv, Vienna (segnatura da confermare). Riproduzione: Posavski muzej Brežice / Wikimedia Commons, PD-Slovenia.
- **Nota per la stampa tipografica:** la risoluzione dei file Commons basta solo per un riquadro piccolo; per una riproduzione leggibile (anche delle firme) serve una scansione ad alta definizione dall'ÖStA o dal Posavski muzej Brežice.
- **Trattamento ammesso:** solo pulizia del rumore digitale, contrasto, ritaglio dei bordi. Nessun intervento generativo che completi firme, inventi nomi o aggiunga segni.

## Checkpoint e debriefing

- Esito pianificato "nessuna delle due" (*neither*), coerente con la sequenza cap. 7 B, cap. 8 domanda aperta, cap. 9 A indicata in `chapter_10_struttura.md`.
- Fonti del verdetto: le stesse di Beat 2-3 (Milano, Venezia) e Beat 4-6 (Trieste, *Zedinjena Slovenija*, petizioni) già citate per le scene.
- Prove usate nel verdetto (riscritto in revisione): contro A, il lealismo della Guardia Nazionale di Trieste e la rimozione delle coccarde tricolori (Beat 4, *[CONFLICT]* sul lealismo); contro B, le priorità contadine diverse dal programma nazionale (Kacin Wohinz & Verginella; Vilfan 1961). Il "regno dentro l'Impero" è il *Kraljestvo Slovenija* del Beat 5; la "repubblica fuori dall'Impero" è la Repubblica di San Marco (Beat 3).
- Gancio: "Questa primavera non porta l'unità d'Italia": Custoza e l'armistizio Salasco (agosto 1848), resa di Venezia (agosto 1849), Beat 3 del dossier.
- Dato richiamato nel debriefing: RGBl. Nr. 112/1848, *Patent vom 7. September 1848* — abolizione della *tlaka* e delle decime con indennizzo rateale su vent'anni.

## Filo del mistero ("Tre croci e un segno")

Elemento interamente di finzione narrativa: il carrettiere della famiglia inventata, il foglio di prova e il segno con tre tacche e una croce non compaiono in alcun fondo archivistico e non devono essere attribuiti a reperti reali. La tecnica delle croci dei firmatari analfabeti è invece documentata (Melik, *Peticije za Zedinjeno Slovenijo*, 1988).


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 11: Il Risorgimento e la questione adriatica

Questa appendice indica, per ogni parte del capitolo, le fonti del dossier usate e la provenienza del documento reale. Nel capitolo non ci sono note a piè di pagina: tutte le citazioni sono qui.

## Pagina d'apertura (mappa, linea del tempo, ipotesi iniziale)

- Mappa: coordinate e toponimi da `IMAGES.md`; confine del 1866 sul torrente Judrio da dossier [PUBLIC] 31; "Litorale austriaco" come unica etichetta amministrativa corretta, non "Venezia Giulia" (dossier [PUBLIC] 32, [ANACHRONISM-WATCH] Beat 4).
- Linea del tempo: Solferino e San Martino, [PUBLIC] 3; Marsala, [PUBLIC] 9; titolo di re d'Italia, [PUBLIC] 17; proposta di Ascoli, [PUBLIC] 32; Sadowa, [PUBLIC] 28; battaglia di Lissa, [PUBLIC] 19; Trattato di Vienna, [PUBLIC] 29; plebiscito, [PUBLIC] 30.
- Catena causale del manuale e crepa (Italia perde la battaglia ma ottiene il Veneto; molti vincitori sul mare non parlano tedesco): [PUBLIC] 28, 26.

## Scena 1 — "La bandiera che cambia nave" (Alex)

- Composizione e navi delle due flotte: [PUBLIC] 20, 21.
- Trasbordo di Persano dalla *Re d'Italia* all'*Affondatore* senza issare il segnale di comando: [PUBLIC] 22.
- Formazione austriaca a cuneo e apertura della linea italiana: [PUBLIC] 23, 24.
- Speronamento e affondamento della *Re d'Italia* in meno di tre minuti; esplosione del *Palestro*: [PUBLIC] 24. Il testo dice "più tardi" e non "poco dopo": il dossier dà le 14:30 per il *Palestro*, ore dopo l'affondamento della *Re d'Italia*.
- Riga di MEMO: documentati il cambio di nave, la bandiera di comando non issata ([PUBLIC] 22) e l'affondamento; ricostruiti la posizione di Alex, le battute a bordo e il segnale con cui un capitano chiede quale sia l'ammiraglia (coerente con [PUBLIC] 22, non documentato come singolo segnale).
- Cifra delle vittime (381 uomini sulla *Re d'Italia*): [PUBLIC]/[ESTIMATE] 25 — nel testo resa con "centinaia di uomini" per evitare una cifra secca su un dato comunque documentato ma pesante per il registro del capitolo.
- Sistema di segnalazione a bandiere, trombe e fischi a vapore prima della radio: [SHADOW] [LIFE-HACK] 52.
- Boato e tremito metallico dello speronamento: [SHADOW] 50.
- Qualificazione su "prima battaglia tra corazzate": risolta secondo [CONFLICT] "Lissa prima battaglia tra corazzate" — non usato il primato assoluto, riservato per il riquadro "Cosa devi ricordare".
- Anacronismi evitati: niente radio/telegrafo senza fili, niente acciaio Krupp, corazze in ferro battuto su quercia — [ANACHRONISM-WATCH] Beat 3.

## Scena 2 — "Lo stesso urto, dall'altro ponte" (Maja, scena condivisa con Alex)

- Scafi neri e fasce colorate di riconoscimento, ordine di speronare le navi grigie: [SHADOW] [LIFE-HACK] 52.
- Formazione a tre cunei: [PUBLIC] 23.
- Tegetthoff sul ponte di comando, nascita a Maribor, sei comandanti su ventisette di origine o lingua slovena: [PUBLIC] 27. Il dossier non dice che Tegetthoff parlasse sloveno o fosse di famiglia slovena: il testo dice solo dove nacque e non lo conta tra i sei.
- "In pochi minuti, va giù": coerente con "in meno di tre minuti" della prima scena ([PUBLIC] 24).
- Tedesco come lingua dei comandi scritti; dialetto veneto come lingua franca di bordo; presenza di sloveno e croato tra i marinai: [PUBLIC] 26.
- Lettura critica dell'identità degli equipaggi (lingua franca operativa, non dichiarazione di nazionalità): [CONFLICT] "Identità nazionale degli equipaggi di Tegetthoff" — usata per costruire lo scambio Alex/Maja sul limite dell'ipotesi "marinai italiani costretti a combattere per l'Austria".
- Timoniere, fischio a vapore, tromba, speronamento della *Re d'Italia*: [SHADOW] 50, 51 (nessuna citazione letterale della battuta al timone, perché il dossier conserva due varianti non verificabili).
- Anacronismi evitati: mai "Austria-Ungheria" o "flotta austro-ungarica", sempre "Impero austriaco" — [ANACHRONISM-WATCH] Beat 1 e Beat 3.

## Scena 3 — "Una vittoria, due notizie" (Alex, con Maja)

- Giornale *Novice* ("il principale giornale sloveno", come "principale organo di informazione sloveno" del dossier; nessun dato sulla tiratura), direzione di Janez Bleiweis, articolo sulla vittoria di Lissa e appellativo "naš vitez Tegetthoff": [PUBLIC] 34.
- Sala di lettura nazionale di Lubiana, arredi, telegrammi in tedesco sulla sconfitta di Sadowa: [SHADOW] 57.
- Carta, caratteri a piombo, odore di inchiostro all'olio di lino: [SHADOW] 56.
- Sollievo delle terre slovene per la protezione delle coste adriatiche, non per astio verso gli italiani: [PUBLIC] 36.
- Delusione della corrente liberale (Mladoslovenci) per la mancata autonomia dopo Lissa: [PUBLIC] 37, 38.
- Lettura slovena non unanime della vittoria: [CONFLICT] "Ricezione slovena di Lissa (Protezione vs Illusione)".
- Diffusione orale del giornale nelle campagne (lettura domenicale al villaggio): [SHADOW] [LIFE-HACK] 58.
- Anacronismi evitati: nessuno Stato sloveno nel 1866; non citato *Slovenski narod* (nato nel 1868) — [ANACHRONISM-WATCH] Beat 5.

## Riquadro "Cosa devi ricordare"

Fatti 1-2: [PUBLIC] 4, 9, 17. Fatto 3 (prima grande battaglia navale in mare aperto tra flotte intere in cui le corazzate ebbero un ruolo decisivo): formula qualificata da [CONFLICT] "Lissa prima battaglia tra corazzate". Fatto 4 (Custoza sulla terraferma, Veneto ottenuto lo stesso, Gorizia, Trieste e Istria all'Austria): [PUBLIC] 28, 31. Il fatto 4 non dice più perché l'Austria cedette il Veneto: prima della revisione lo diceva, e così dava la risposta B subito prima del checkpoint. La causa (Sadowa, Trattato di Vienna) sta nel verdetto.

## Riquadro MEMO GLOSSARIO

Termini scelti perché necessari alla domanda del capitolo (Risorgimento, Corazzata, Speronamento, Plebiscito, Lingua franca); nessun termine oltre i cinque consentiti. "Irredentismo" e "Venezia Giulia" come etichetta amministrativa sono stati volutamente esclusi: appartengono a dopo il 1866 ([PUBLIC] 32, 33; [ANACHRONISM-WATCH] Beat 4).

## Documento reale

- **Opera:** Anton Romako, *Tegetthoff in der Seeschlacht bei Lissa II* ("Tegetthoff nella battaglia navale di Lissa II"), circa 1880-1882.
- **Detentore:** Österreichische Galerie Belvedere, Vienna.
- **Identificatore:** inv. 2198; scheda Belvedere `objects/7998`.
- **Licenza/credito:** opera in pubblico dominio (autore morto da oltre 70 anni); riproduzione fotografica indicata in `IMAGES.md` su Wikimedia Commons, da attribuire con licenza CC BY-SA 4.0 al Belvedere.
- **Verifica:** autore, data ("between circa 1880 and circa 1882"), fonte (`digital.belvedere.at/objects/7998`) e licenza (`Licensed-PD-Art|PD-old-auto-1923|cc-by-sa-4.0`) controllati sulla pagina Commons il 6 novembre 2026; l'inventario 2198 è nel nome del file e nei metadati EXIF dell'immagine. La scheda del Belvedere non si è lasciata leggere in modo automatico: confermare a mano supporto e misure (olio su tavola, 24 × 18 cm secondo `images_chapter_11.md`) prima della stampa.
- **Che cosa si vede:** Tegetthoff in alto, al centro, fermo dietro la ringhiera, tra due ufficiali (uno con la sciabola, uno con il binocolo); in basso, nel fumo, i marinai alla ruota del timone, uno con il berretto alzato; firma "A. Romako / Lissa" in basso a destra. Nessuna figura della nave italiana. La domanda al lettore chiede proprio questo: chi sta in alto e chi in basso, e di quale nave non c'è nessuno.
- **Nota didattica:** il dipinto fu realizzato circa quindici anni dopo la battaglia; va presentato come memoria e interpretazione asburgica dell'evento, non come immagine presa sul momento. Nessun oggetto della famiglia di Maja compare nel dipinto, nella didascalia o nella domanda, come richiesto da D4/D5.

## Checkpoint

- Prove richiamate: [PUBLIC] 24 e 28 (Lissa e Custoza), 28 (Sadowa), 29 (Trattato di Vienna). Il plebiscito (voto palese e senza alternativa reale: [PUBLIC] 30 e [CONFLICT] "Regolarità e valore del plebiscito del Veneto e della Benečija") è presentato come "un'ultima prova, nuova", perché nessuna scena lo mostra.
- La consegna chiede una prova presa "dal capitolo: una scena, la linea del tempo o queste righe". Prima chiedeva una prova "presa dalla battaglia", che per A non esiste.
- Esito pianificato e realizzato: **B**. Sequenza degli esiti nei capitoli precedenti: cap. 8 domanda aperta, cap. 9 A, cap. 10 neither; B non compariva dal capitolo 7, rispettando la regola di varietà del § 1.5 della Style Bible.

## Debriefing

- Verdetto basato su [PUBLIC] 24, 28, 29, 30. "La Francia consegnò il Veneto all'Italia a patto che la popolazione lo approvasse": [PUBLIC] 29 (la consegna subordinata al consenso mediante plebiscito); è la prova che rende A plausibile.
- Risposta alla domanda guida (tre punti di vista sulla stessa battaglia): nave italiana [PUBLIC] 22; nave austriaca [PUBLIC] 26 e [SHADOW] [LIFE-HACK] 52; Lubiana [PUBLIC] 36, 38 e [CONFLICT] "Ricezione slovena di Lissa".
- "Una cosa non sappiamo ancora" (come i marinai definivano la propria appartenenza): coerente con la risoluzione di [CONFLICT] "Identità nazionale degli equipaggi di Tegetthoff", che esclude di poter attribuire un'identità nazionale certa a partire dalla sola lingua di bordo.

## Filo del mistero — "Il carro sullo Judrio"

- Il nuovo confine sullo Judrio, il sistema dei cartellini di transito locale per i residenti di confine e il passaggio di carri da lavoro con fieno e attrezzi: [SHADOW] [LIFE-HACK] 55.
- Dicitura obbligata dal dossier: la cifra "fascia di 5 km" e le sigle "K.I./K.K." sono marcate [NO SOURCE] in [SHADOW] 55 (la sigla "K.I." non risulta mai usata dal Regno d'Italia). Nel testo si usa solo "chi abitava vicino al nuovo confine" e "cartellino di transito locale", come prescritto.
- Il carro, la famiglia, il segno con le tre tacche e la croce sono ricostruiti e appartengono alla famiglia inventata del filo narrativo (MYSTERY.md); non compaiono in nessun registro, trattato, cippo reale o nel documento del capitolo, nel rispetto di D4.
- Lunghezza del filo: 248 parole, entro il limite 150-250 di D4.


<div style="page-break-after: always;"></div>

# Appendice per l'insegnante — Capitolo 12: La porta d'Oriente

Questa appendice raccoglie, per ogni scena e riquadro, le fonti del dossier usate e, per il documento e le immagini, la segnatura completa con detentore, identificatore e licenza. Nel capitolo non ci sono note a piè di pagina: tutte le fonti sono qui.

## Pagina d'apertura (mappa e linea del tempo)

- Dati di mappa (coordinate, tracciato della Ferrovia meridionale, rotte Trieste-Bombay) e linea del tempo: dossier, voci 13, 14, 23, 29, 36, 43, 47, 57; `IMAGES.md` per le coordinate.
- Ipotesi iniziale e crepa (la ferrovia precede il canale): voci 14, 23. La crescita graduale dei traffici (voce 39) non è più detta nella crepa: la scopre la seconda scena.
- Austria-Ungheria dal 1867 ("un impero fatto di due metà"): [ANACHRONISM-WATCH] del Beat 2 (Compromesso del 1867) e Beat 6 (la metà austriaca).
- "Porta d'Oriente" come slogan diffuso dopo l'apertura di Suez, non titolo ufficiale: tabella [CONFLICT], riga "Origine dell'espressione 'Porta d'Oriente'" ("in seguito all'apertura di Suez e alle linee del Lloyd verso l'India"). Il dato torna nel checkpoint come prova a favore di B.

## Scena 1 — La strada d'acqua ha sete (Maja, Istmo di Suez, autunno 1869)

- Avvio dei lavori nel 1859, canale a livello marino senza chiuse: voci 23, 24.
- Canale d'Acqua Dolce (scavato nel 1861-1863, con tubature verso Port Said) e, prima di esso, carovana di cammelli e dissalatori di Port Said: voci 25, 69. Nel 1869 il lavoratore beve acqua del Nilo; cammelli e acqua dissalata "dal sapore di ferro" sono un ricordo, perché la voce 69 li colloca prima del completamento del canale d'acqua dolce.
- Sistema della *corvée* (20.000-25.000 contadini egiziani al mese) e abolizione del lavoro coatto nel 1863-1864, passaggio alle draghe a vapore: voci 26, 27, 28.
- Dettagli sensoriali (sabbia, caldo, fango grigio-bluastro, conchiglie fossili, scivoli di latta): voci 67, 68.
- Riduzione della rotta Trieste-Bombay di oltre il 60%: voce 29 (nel testo resa come "meno della metà della strada", dicitura prudente).
- **Cautela applicata:** il bilancio dei morti del cantiere (voce 31, [ESTIMATE] 1.500-4.000, a fronte del mito dei 120.000) non è stato usato nella scena, come indicato dalla struttura.
- **Riga MEMO:** dichiara ricostruiti il lavoratore, il suo turno e le sue battute; documentati il lavoro coatto, le draghe e il problema dell'acqua.

## Scena 2 — Il porto che doveva essere pronto (Alex, Trieste, 1883)

- Cronologia del Porto Nuovo: lavori dal 1868, uso parziale dal 1877, prima grande fase completata nel 1883: voce 36.
- Denominazione storica "Porto Nuovo"; "Porto Vecchio" è un nome posteriore, nato a inizio Novecento: voce 37 e tabella [CONFLICT], riga "Denominazione di 'Porto Vecchio' a Trieste". "Punto Franco Nord" (voce 37) è stato tolto dalla scena in revisione: fino al 1891 tutta la città era porto franco (voce 40), quindi un "Punto Franco" distinto dal resto della città è molto probabilmente una denominazione posteriore al 1891. **Da verificare** sugli atti del 1868-1883 prima di usarlo.
- Crescita graduale dei traffici dopo Suez, non un boom immediato: voce 39.
- Sistema della doppia chiave doganale, doppia muratura, pavimenti rialzati e ventilati: voce 72 [LIFE-HACK].
- Dettagli sensoriali (caffè crudo, pece, carbone, salsedine, bitte di ferro): voce 70.
- **Cautela applicata:** il costo stimato dei lavori (voce 41, [ESTIMATE]) non è stato usato nella scena.
- **Errore e conseguenza:** l'uso anacronistico di "Porto Vecchio" da parte di Alex e la sua correzione sul campo riflettono la tabella [CONFLICT] citata sopra e la voce [ANACHRONISM-WATCH] del Beat 4 ("Chiamare il porto 'Porto Vecchio'").
- **Riga MEMO:** dichiara ricostruiti il mercante, il doganiere e la balla seguita; documentati date, magazzini e sistema delle due chiavi.

## Scena 3 — La balla che non si ferma (Maja con Alex, stazione merci di Lubiana, 1890)

- Lubiana come stazione tecnica di transito (acqua, carbone, cambio personale, carichi regionali), non grande emporio coloniale: voce 55 e tabella [CONFLICT], riga "Ruolo di Lubiana sulla ferrovia: snodo o transito?".
- Predilnica Litija, filanda della Carniola fondata nel 1886: voce 54.
- Lettera di vettura ferroviaria e sigillo doganale di piombo: voci 56, 78 [LIFE-HACK].
- Officine e deposito locomotive di Šiška, centinaia di meccanici e calderai: voce 17.
- Il ferroviere ricorda i carri del padre: "Da Trieste a Vienna, due settimane e più" (voce 15, 14-20 giorni Vienna-Trieste con i *furmani*).
- Differenza di alcuni minuti tra l'ora ferroviaria di Vienna e l'ora locale di Lubiana: voce 57 [CORRETTO storia_c2] — il dossier originale indicava 16 minuti senza fonte verificabile; la correzione, calcolata dalla longitudine (4 minuti per grado), dà circa 7 minuti per Lubiana. Nel testo si usa la dicitura prudente "alcuni minuti di differenza", come richiesto dalla correzione stessa.
- Dettagli sensoriali (tela di iuta, cerchi di ferro, polvere di cotone): voce 76.
- **Cautele applicate:** il volume di merci della voce 20 ([ESTIMATE]/[NO SOURCE]) non è stato citato; nel testo compare solo "un traffico di merci in rapida crescita", come prescritto dal marcatore. Il tempo di transito del convoglio (voce 59, [ESTIMATE] 36-48 ore) è stato omesso.
- **Riga MEMO:** dichiara ricostruiti la balla, gli addetti e il dialogo tra i cronoriporter; documentati merci, sosta tecnica, sigilli e lettere di vettura.

## Riquadro "Cosa devi ricordare"

Sintesi delle voci 1, 8, 14, 23, 29, 36, 39, 55 del dossier: seconda rivoluzione industriale dal 1870 circa ed età delle reti, Ferrovia meridionale completata nel 1857, apertura di Suez nel 1869 senza chiuse, moli e magazzini del Porto Nuovo (1868-1883) e crescita graduale dei traffici, ruolo di transito di Lubiana. In revisione il punto 4 non dice più "Suez da solo non provocò un boom": il riquadro sta prima del checkpoint e quella frase era il verdetto.

## Riquadro MEMO GLOSSARIO

- **Seconda rivoluzione industriale:** voce 16 (periodizzazione dal 1870 circa).
- **Corvée:** voce 26.
- **Catena logistica:** voce 8 (concetto di rete integrata di trasporti e comunicazioni).
- **Lettera di vettura:** voce 56.
- "Canale a livello marino" è stato tolto in revisione: il termine non compariva nel testo, che spiega l'assenza di chiuse con le parole del lavoratore (voce 24).

## Documento vero

- **Titolo nel capitolo:** "Il ponte prima del canale".
- **Opera:** fotografia della costruzione del viadotto ferroviario di Borovnica, Carniola, 1855.
- **Autore:** Johann Bosch.
- **Detentore/provenienza:** riproduzione pubblicata in *Geschichte der Eisenbahnen der Österreichisch-Ungarischen Monarchie*, vol. I/1 (Vienna, 1898), p. 288.
- **Copia digitale consultata:** Internet Archive, identificatore `geschichtedereis11aust`, p. 288.
- **Identificatore alternativo:** Wikimedia Commons, `File:Borovnica_viaduct_construction-by_Johann_Bosch.jpg`.
- **Licenza:** pubblico dominio (opera e riproduzione anteriori al 1923, secondo `IMAGES.md`).
- **Verifica:** autore, data (1855), fonte (p. 288 del volume del 1898) e licenza `PD-old` confermati sul wikitext di Commons il 6 novembre 2026. Il file Commons misura 640 × 417 pixel: per la stampa serve la scansione di Internet Archive (la "leaf 318" indicata da `images_chapter_12.md` non è stata verificata).
- **Che cosa si vede:** il viadotto a due ordini di arcate, coperto di impalcature di legno; blocchi di pietra sparsi in primo piano; una casa di legno in basso a sinistra; la collina boscosa dietro. Alla risoluzione disponibile **non si distinguono operai**: il testo non dice più "gli uomini al lavoro".
- **Domanda per il lettore:** "quante file di arcate ha il ponte? Nel 1855 lo scavo di Suez non è ancora cominciato: per che cosa serviva tanta fatica?" (scavo iniziato il 25 aprile 1859, voce 23). Risposta attesa: per collegare il porto di Trieste a Vienna anche senza il canale.
- **Nota didattica:** la fotografia è del 1855, quattordici anni prima dell'apertura del Canale di Suez (1869) e quattro prima dell'inizio dello scavo: mostra che la ferrovia Lubiana-Trieste era già in costruzione, a sostegno della crepa segnalata nell'ipotesi iniziale del capitolo.
- **Vincolo rispettato:** nessun oggetto della famiglia di Alex e Maja compare nella fotografia, nella didascalia o nella domanda.

## Checkpoint

- **Prove richiamate:** riduzione della rotta Trieste-Bombay (voce 29) e slogan "porta d'Oriente" nato dopo Suez (tabella [CONFLICT]), a favore di B; anticipo della ferrovia rispetto al canale (voci 14, 23) e crescita graduale legata al Porto Nuovo (voci 36, 39), a favore di A.
- **Esito:** A (l'integrazione di canale, porto e ferrovia). Coerente con la sequenza degli esiti dei capitoli precedenti indicata nella struttura (cap. 9 A, cap. 10 neither, cap. 11 B): l'esito A non si ripete rispetto al capitolo immediatamente precedente.

## Debriefing e filo del mistero

- Verdetto basato sulle voci 14, 23, 36, 39, come sopra.
- Risposta alla domanda guida: "Senza binari e senza moli, le navi potevano scegliere altri porti" (voce 34: Revoltella, 1862, temeva la concorrenza di Marsiglia, Genova e Venezia).
- Imperialismo: occupazione britannica dell'Egitto e controllo di fatto della rotta nel 1882 (voci 47, 48).
- Filo di famiglia ("Il nome accanto al segno"): declino del trasporto carrettiero e lavoro dei fuochisti documentati dalla voce 16; il foglio privato, il nome "Andrej" e la scena del campanello sono una ricostruzione di famiglia inventata, come dichiarato nel capitolo 0 e ribadito dalla riga MEMO della scena. Nessun oggetto di famiglia compare in un documento reale.
- Il tratto D9 di Maja (la borsa di pallavolo) resta confinato al presente, fuori dalla scena storica.

## Equilibrio delle voci narranti

Con una scena di Alex e due di Maja in questo capitolo, il bilancio finale del volume è Alex 19, Maja 20 (differenza di una sola scena su tutto il libro), secondo il conteggio della struttura del capitolo.


<div style="page-break-after: always;"></div>


# NARRATIVE LEDGER: Quindici

> **Che cos'è questo file.** Il registro di ciò che è stato **davvero scritto**, capitolo per capitolo: non di ciò che le strutture prevedevano. Lo aggiorna `ralph_state.py`, con i contributi del Book-level Reviewer, quando un capitolo è approvato (passaggio leggero; mai prima del verdetto) e lo rilegge, con il testo reale dei capitoli, nella revisione globale ogni 3-4 capitoli (`INSTRUCTION.md` § Book-level Reviewer). Serve a vedere le ripetizioni fra capitoli (aperture, strutture, chiusure, metafore, costruzioni abusate) e a non spiegare due volte la stessa cosa. Gli Architect lo leggono prima di progettare un capitolo.
>
> Non contiene giudizi di qualità: quelli stanno in `book_review.md`.

## Riepilogo della varietà

| # | Architettura usata | Apertura | Struttura temporale | Scala | Chiusura | Stato |
|---|---|---|---|---|---|---|
| 1 | Biografia retrospettiva, dall'istituzione all'uomo: sei paragrafi d'apertura senza titolo, poi nove sezioni titolate che risalgono uno strato di prove alla volta, con 41 note | Documento datato con la data in testa, un atto di Stato che chiude un'istituzione alla fine della seconda vita: «Il 2 settembre 1905 la corte Qing chiuse gli esami di Stato, la lunga scala di prove che sotto i Ming e i Qing portava fino al grado di *jinshi*.» | All'indietro, dal 1905 al 479 a.C., dichiarato in apertura («bisogna risalire all'indietro, un passaggio alla volta»); un'anticipazione dell'uomo nel sesto paragrafo (*Lunyu* 11.22); una deviazione laterale su Vietnam e Corea (958-1919) prima del salto ai Tang; l'ultima frase torna in avanti, dal 479 a.C. al 1905 | Un giorno (2 settembre 1905), circa ventiquattro secoli di seconda vita, quasi un millennio di esami in Corea e in Vietnam, una vita (552/551-479 a.C.) ridotta a pochi dati | In cerchio, sull'apertura e sul titolo: l'autoritratto attribuito («trasmetto e non creo»), poi chi trasmise dopo di lui fino alla corte del 1905: «Dopo di lui, a trasmettere furono altri: [...], fino alla corte che nel 1905 chiudeva gli esami e teneva i Classici.» | APPROVATO |
| 6 | Inchiesta economica e tecnologica: la vita per atti di denaro e di giustizia, l'invenzione per oggetti, le conseguenze per stime; otto blocchi separati da stacchi, senza titoli né note (passaggio editoriale da fare) | Documento datato letto per chi pagava chi (le deposizioni del processo Dritzehn): «Il 12 dicembre 1439, a Strasburgo, il giudice Cune Nope chiuse con una sentenza una causa nata da una società d'affari.» | In avanti, dopo un passo indietro breve e non dichiarato fino alla nascita (1398-1432); una digressione di cinque secoli sui precedenti asiatici (868-1378); un tratto parallelo locale dal 1457 al 1468 («due registri»); poi le conseguenze fino al 1530 e la memoria dal 1474 al 2006 | Un'ora (6 novembre 1455, fra le undici e mezzogiorno), una vita documentata per atti (1434-1468), ottant'anni di mercato (1450-1530, con stime fino al 1800), cinque secoli di stampa in Asia orientale, cinque secoli di memoria | Su un dibattito aperto fra storici, senza scegliere: «Il dibattito su che cosa sia stata la «rivoluzione della stampa» resta aperto.» | APPROVATO |
| 13 | Narrazione parallela asimmetrica (il pane e il gas), in dieci sezioni titolate, con note a piè di pagina | Scena datata costruita su un'assenza: «Carl Bosch non vide l'ammoniaca.» | In avanti. Il filo industriale arriva al 1923 prima del passo indietro dichiarato sulla vita (1868-1911); il pane salta, dichiaratamente, al 1999-2024; il gas va dagli anni Venti al 1941-1946; l'ultimo paragrafo risale dal dopoguerra al 1935 | Un giorno (2 luglio 1909), un pomeriggio (22 aprile 1915), una notte (1°-2 maggio 1915), una vita (1868-1934), un secolo d'industria | Su un'altra persona e su un atto di memoria contro un divieto: «Il discorso lo pronunciò Otto Hahn, lo stesso Hahn che era stato fra gli scienziati dei reparti speciali del gas.» | APPROVATO |

## Voce per capitolo (modello)

Copiare questo blocco per ogni capitolo approvato.

```markdown
## Capitolo N — <titolo>

- **Architettura usata:** (e se diverge da BOOK_ARCHITECTURE.md, perché)
- **Tipo di apertura:** (scena datata / documento / istituzione / domanda / oggetto / lacuna) — prima frase citata
- **Struttura temporale:** (cronologica / retrospettiva / parallela / per conseguenze / ...)
- **Scala:** (un giorno / una vita / secoli)
- **Tipo di chiusura:** — ultima frase citata
- **Metafore e immagini ricorrenti:**
- **Espedienti e costruzioni usati più di una volta:** (antitesi, paradossi, domande retoriche, frasi brevi a effetto, ...)
- **Concetti e fatti già spiegati al lettore:** (che i capitoli successivi non devono rispiegare)
- **Fonti principali usate:**
- **Contributo al libro:** (che cosa questo capitolo aggiunge che gli altri non hanno)
- **Collegamenti con altri capitoli:**
- **Domande aperte:**
- **Storia delle revisioni:** (data, fase, che cosa è cambiato)
```

<!-- ralph:ledger:chapter_13 -->
## Capitolo 13 — Haber. Il pane e il gas

- **Architettura usata:**
  - **Il parallelo.** Narrazione parallela, come suggerisce `BOOK_ARCHITECTURE.md`, ma asimmetrica:
    - nel filo del pane Haber c'è all'inizio e poi ne esce: i contratti del 1908, la prova del 1909, i compensi per chilo dal 1913, la liquidazione del 1923;
    - nel filo del gas manca all'inizio e ne diventa il centro: il comitato del settembre 1914 senza di lui, la proposta del cloro, Ypres, l'istituto militarizzato, la difesa del 1920-1923.
  - **La forma, dopo il passaggio editoriale dell'11 dicembre.** Quattro paragrafi d'apertura senza titolo, poi dieci sezioni titolate: «L'azoto», «Dall'osmio al ferro», «Breslavia, Karlsruhe, Dahlem», «Il comitato e le bombole», «1° e 2 maggio 1915», «Salnitro e cloro», «Il premio, la difesa, l'oro», «Il pane senza di lui», «Gli anelli», «La commemorazione». In 32 note a piè di pagina vanno fonti, pagine, serie di cifre, varianti e nomi secondari.
  - **Titoli e note sono il nuovo default.** `STYLE_BIBLE.md` § Forma li prescrive per tutto il libro. I capitoli 1 e 6 hanno ancora gli stacchi `---` e nessuna nota, e li riceveranno nel loro passaggio editoriale.
  - **Che cosa è cambiato dal 10 dicembre:**
    - il filo industriale («Dall'osmio al ferro») viene prima della biografia;
    - la memoria ha una sezione propria;
    - la chiusa è passata da von Laue a Hahn.
- **Tipo di apertura:** scena datata costruita su un'assenza.
  - **Primo paragrafo:** la scena; data e luogo arrivano solo alla fine («Era il 2 luglio 1909.»).
  - **Secondo:** la lettera del 3 luglio alla BASF, riassunta dal narratore, con il passo che Smil ha pubblicato in inglese messo in nota.
  - **Terzo:** la posta in gioco, prima dei dati. Ci sono le due affermazioni correnti, nutrire metà dell'umanità e Ypres, e l'assenza di Bosch ripresa.
  - **Prima frase:** «Carl Bosch non vide l'ammoniaca.»
- **Struttura temporale:** in avanti.
  1. La scena del 1909, i contratti del 1908 e il problema: Crookes nel 1898, Le Chatelier nel 1901, Frank e Caro, Birkeland ed Eyde, Nernst fra il 1905 e il 1908.
  2. Il filo industriale fino al 1923.
  3. Solo dopo, un passo indietro dichiarato («Torniamo indietro») sulla vita dal 1868 al 1911. Si chiude su Dahlem, e da lì si passa al gas.
  4. Il gas nel 1914-1915, Clara Immerwahr nel 1915, i due fili nella guerra (1914-1918), il dopoguerra (1919-1926).
  5. Il pane salta al 1999-2024, e il salto è dichiarato («Saltiamo gli ottant'anni»).
  6. Il gas torna al 1917-1926 (TASCH, Degesch, Zyklon) e arriva al 1941 e al 1946.
  7. L'ultima sezione va dal 1933 al dopoguerra. L'ultimo paragrafo risale al 1935 per finire sulla commemorazione.
- **Scala:**
  - un giorno (2 luglio 1909);
  - un pomeriggio (22 aprile 1915);
  - una notte (1°-2 maggio 1915);
  - una vita (1868-1934);
  - un secolo d'industria dell'azoto, in una sezione di numeri.
- **Tipo di chiusura:** su un'altra persona e su un atto di memoria.
  - **La sequenza:** le dimissioni del 1933, la morte a Basilea nel 1934, Hermann e i parenti morti nella Shoah, l'istituto che dopo la guerra prende il nome di Haber per iniziativa di Max von Laue. Poi il passo indietro al 29 gennaio 1935: Planck tiene la commemorazione vietata dal ministero di Rust, e il discorso lo pronuncia Otto Hahn.
  - **Che cosa fa:** la chiusa accosta due fatti attestati senza commento e torna alla domanda dell'apertura, chi c'era a ogni passo dei due fili. Non contiene frasi sul grado di certezza e non lascia un dibattito aperto.
  - **Ultima frase:** «Il discorso lo pronunciò Otto Hahn, lo stesso Hahn che era stato fra gli scienziati dei reparti speciali del gas.»
- **Metafore e immagini ricorrenti:**
  - il pane e il gas, nel titolo, nel terzo paragrafo, in «Salnitro e cloro» e in «Il pane senza di lui»;
  - la catena e gli anelli, ormai solo nel titolo di sezione «Gli anelli». È la stessa immagine del capitolo 1 («molti anelli, ciascuno con il suo soggetto»): qui serve per una catena di conseguenze e non viene spiegata di nuovo;
  - le «mani», due volte: «non sempre per le stesse mani» al terzo paragrafo, «non passarono per le stesse mani» in «Salnitro e cloro»;
  - per il resto, la prosa sta sugli oggetti: il bullone, le gocce, l'osmio, il ferro, i *Bosch holes*, le bombole.
- **Espedienti e costruzioni usati più di una volta:**
  - **L'assenza, come attacco e come principio.**
    - Le occorrenze: «Carl Bosch non vide l'ammoniaca.»; «Il 2 luglio 1909 mancava l'uomo che avrebbe dato il secondo nome al processo.»; «conta chi c'era e chi no, a ogni passo»; «[...] Haber non c'era.»; il titolo «Il pane senza di lui»; «Haber era morto da più di sette anni.»
    - È un'eco del capitolo 6 («Gutenberg non c'è»).
    - Il passaggio editoriale ha tolto «Haber non vide la Germania di quegli anni.»
    - Ora la usano due capitoli: non deve tornare una terza volta.
  - **«Lo stesso» come richiamo.**
    - Le occorrenze: «lo stesso Haber» a Ypres; «Alwin Mittasch, lo stesso che il 2 luglio 1909 aveva assistito alla riuscita»; «Otto Hahn, lo stesso Hahn che [...]» nell'ultima frase. Intorno ci sono «la stessa persona», «le stesse mani» due volte, «gli stessi mesi e gli stessi bisogni» e «Negli stessi anni». Il Reviewer conta quattordici «stesso».
    - Negli altri capitoli: il capitolo 1 ha «è lo stesso Zilu che il *Zuozhuan* fa rifiutare la richiesta dei Ji»; il capitolo 6 ha «la stessa comunità nel cui refettorio si era rogato l'atto del 1455» e «lo stesso Adolfo II».
  - **La frase breve che attribuisce un atto a qualcuno, a fine paragrafo.** Qui: «La promessa del salnitro fu stretta da Bosch.»; «La decisione non fu sua.» Il capitolo 1 ha «La decisione era della corte.»
  - **La lacuna della fonte, detta con una dislocazione («X, [la fonte] non lo dice»).**
    - Le occorrenze: «Quanta ammoniaca, in quel passo, non lo dice.»; «Un processo economicamente praticabile per farlo, però, Crookes non lo indicava.»; «Un movente solo, quelle carte non lo danno»; «Quante persone mangino grazie a essa, le tonnellate non lo dicono.» Della stessa famiglia: «Che cosa sarebbe accaduto senza Haber è una domanda a cui questi fatti non rispondono.»
    - Il capitolo 6 la usa almeno cinque volte: «i verbali non lo spiegano», «il documento non lo dice», «il documento non lo scrive», «l'atto non lo dice», «non lo spiegano».
    - Il capitolo 1 la usa due volte: «da quando, non lo dicono»; «i manoscritti non lo dicono».
  - **Lo statuto di una cifra nella forma «X, non Y».** Qui: «Sono stime, non misure». Il capitolo 1 ha «Sono ricostruzioni fatte su quote e registri, non conteggi»; il capitolo 6 ha «nessuna è un conteggio» e «Sono stime econometriche».
  - **Il «noi» del narratore per i salti dichiarati.**
    - Le occorrenze: «Torniamo indietro»; «Saltiamo gli ottant'anni»; «Sul perché, non proveremo a indovinare.»
    - Prende il posto dei cinque «qui» della versione del 10 dicembre, che sono stati tutti tolti.
    - I capitoli 1 e 6 hanno ancora la famiglia del «qui»: «resta fuori», «qui se ne dice soltanto», «un'altra storia, che qui non si racconta».
  - **Il contratto come prova del controllo.** Qui: i contratti del 1908, il 40% a Le Rossignol, i pfennig per chilo, la liquidazione del 1923. Il capitolo 6 ha i fiorini di Fust.
- **Concetti e fatti già spiegati al lettore:**
  - **L'azoto e i processi prima di Haber.**
    - Che cosa vuol dire fissare l'azoto: l'azoto dell'aria non nutre i campi, serve azoto legato in composti, e l'ammoniaca è uno di quei composti (Crookes, 1898).
    - Perché i processi di Frank e Caro e di Birkeland ed Eyde restarono piccoli: nel 1913 davano il 3% e il 2% del consumo mondiale.
    - La disputa fra Haber e Nernst sulle rese all'equilibrio, e il contratto segreto di Nernst con la Griesheim-Elektron.
  - **Dal laboratorio alla fabbrica.**
    - La differenza fra la prova di laboratorio del 1909 (osmio, circa 175 atmosfere, circa cinque ore) e il processo industriale: il reattore a doppia parete con i *Bosch holes*, l'idrogeno dal gas d'acqua, il catalizzatore di ferro di Mittasch (oltre 20.000 prove), Oppau dal 9 settembre 1913.
    - Il legame economico di Haber con il processo: i contratti del 1908, i pfennig per chilo dal 1913, la riduzione del 1919, la liquidazione del 1923.
    - Il *Salpeterversprechen* e Leuna. Nel 1917-1918 il processo Haber-Bosch dava circa il 40% dell'azoto tedesco.
  - **La guerra chimica.**
    - L'avvio, con Bauer, Falkenhayn e gli irritanti del 1914, distinto dalla proposta del cloro di Haber.
    - Ypres, 22 aprile 1915, con la forbice dei morti: da alcune centinaia a circa 5.000.
    - L'istituto di Dahlem trasformato in centro militare (fosgene, iprite) e l'opposizione di Haber a Ludendorff sull'iprite nel 1917.
    - Il peso del gas sui morti della prima guerra mondiale: circa 90.000, meno dell'1% dei caduti militari (Prentiss 1937, ripreso da Friedrich e James).
  - **Il dopoguerra.**
    - Il Nobel per il 1918, conferito nel 1919, e le proteste.
    - La massima «in pace all'umanità, in guerra alla patria», con l'esempio di Archimede.
    - La difesa del 1920-1923: la responsabilità giuridica scaricata su Falkenhayn, il gas difeso come arma «più umana».
    - L'oro dal mare (1920-1926).
    - Il Protocollo di Ginevra (1925, in vigore dal 1928), che vieta l'uso, non la produzione né lo stoccaggio.
  - **Clara Immerwahr.** La storia della tradizione sul suicidio (testimonianze del 1957-1973, von Leitner nel 1993) e la conclusione di Friedrich e Hoffmann: le fonti coeve non permettono di ridurlo a un solo movente.
  - **I numeri del pane.**
    - Le quote di popolazione nutrita: circa il 40% per Smil; il 44% nel 2000 e il 48% nel 2008 per Erisman e colleghi. Sono stime di modelli, non misure.
    - Le tonnellate di ammoniaca di Smil (1999) e quelle di azoto contenuto di USGS e FAO non si confrontano.
    - L'azoto reattivo e i suoi costi nell'UE-27 (European Nitrogen Assessment, 2011).
  - **La catena dello Zyklon.** Il TASCH, la Degesch, lo Zyklon A e lo Zyklon B (Heerdt; brevetto depositato nel 1922, concesso nel 1926). Tesch. Il primo uso omicida: settembre 1941, Auschwitz I, Blocco 11. Il processo e l'esecuzione di Tesch nel 1946. Il capitolo 14 la dà per nota.
  - **La fine.** Le dimissioni del 30 aprile 1933, l'esilio, la morte a Basilea il 29 gennaio 1934, i parenti morti nella Shoah.
- **Fonti principali usate:**
  - Benjamin Johnson, *Making Ammonia* (2022);
  - Bretislav Friedrich e Jeremiah James, «From Berlin-Dahlem to the Fronts of World War I» (2017);
  - Bretislav Friedrich e Dieter Hoffmann su Clara Immerwahr (2016, 2017);
  - Vaclav Smil, «Detonator of the population explosion», *Nature* (1999), e la Hignett Lecture (1999);
  - le lezioni Nobel di Haber (2 giugno 1920) e di Bosch (21 maggio 1932), e la biografia della Fondazione Nobel (1966);
  - il discorso di Crookes del 1898, nella citazione di Johnson;
  - Haber, *Fünf Vorträge aus den Jahren 1920-1923* (1924);
  - Werner Abelshauser e altri, *Die BASF* (2002);
  - Erisman e colleghi (*Nature Geoscience*, 2008) e Ritchie (*Our World in Data*);
  - Sutton e van Grinsven (European Nitrogen Assessment, 2011);
  - USGS e FAO;
  - per lo Zyklon il brevetto DE 438818, Stoltzenberg, Szöllösi-Janze e Hayes;
  - per Ypres il Canadian War Museum, Visit Flanders Fields e l'Encyclopædia Britannica;
  - per la famiglia le schede di Yad Vashem, del Leo Baeck Institute, del Davidson Institute e di Geni;
  - per la commemorazione la documentazione della Max-Planck-Gesellschaft.
- **Contributo al libro:**
  - **La prova morale e causale.** È il primo capitolo in cui la stessa persona sta all'origine di due conseguenze opposte. La sua parte si misura in direzioni contrarie negli stessi anni: nel pane si restringe dopo il 1909, nel gas si allarga dopo il settembre 1914.
  - **Le distinzioni del metodo.** Tiene distinti contributo causale, merito, influenza e responsabilità, senza fare un bilancio fra i due fili.
  - **Due attribuzioni smontate.** «Haber nutrì metà dell'umanità», con le stime e con chi le ha fatte. «Haber inventò il gas di Auschwitz», con gli anelli e i loro nomi.
  - **La forma.** È il solo capitolo pilota con un'architettura parallela per tutta la lunghezza. È anche il primo scritto nella forma nuova del libro (sezioni titolate, note, il «noi» del narratore) e la prova del passaggio editoriale (`INSTRUCTION.md` § 0).
- **Collegamenti con altri capitoli:**
  - capitolo 6:
    - l'assenza come attacco («Gutenberg non c'è»);
    - il contratto come prova del controllo (i fiorini di Fust, i marchi e i pfennig della BASF);
    - il tratto parallelo locale («due registri»);
    - la memoria come ultima sezione;
  - capitolo 1:
    - la catena e i suoi anelli, ciascuno con il suo soggetto. Lì l'immagine serve contro un merito gonfiato (un programma d'esame chiamato «Confucio»), qui contro una colpa gonfiata;
    - la frase che attribuisce la decisione («La decisione era della corte.»);
  - capitolo 14 (Hitler): qui lo sterminio non è raccontato. Il capitolo 14 riceve lo Zyklon B come anello tecnico già dato, con la data del primo uso omicida;
  - capitolo 16: tre catene da confrontare:
    - dalla prova del 1909 al 48%;
    - dalla proposta del cloro ai morti di tutta la guerra;
    - dallo Zyklon A all'uso delle SS.
- **Domande aperte:**
  - **Haber e i nitrati nel 1914.** «non passarono per le stesse mani» esclude un ruolo che il registro non esclude: Friedrich e James (pp. 29-30) lo danno come consulente su quella crisi. Sono la proposta 1 del Reviewer all'autore e la proposta 20 per il Researcher.
  - **«Haber non c'era» nel settembre 1914.** Può essere inesatta se Haber era già consulente del ministero della Guerra (proposta 2). Toglierla eliminerebbe anche un'occorrenza dell'assenza.
  - **La frase del terzo paragrafo che enuncia il metodo** («conta chi c'era e chi no, a ogni passo»): proposta 8.
  - **«lo stesso Hahn» nell'ultima frase.** La proposta 18 tiene il fatto e toglie la sottolineatura. Toglierebbe anche il doppio «lo stesso» delle ultime due frasi («la tenne lo stesso»; «lo stesso Hahn»).
  - **Le Rossignol, Nernst e Ostwald** (proposte 21-22, per il Researcher).
  - **Due verifiche** (proposta 23): la cronologia di Tesch e la grafia di Dieter Freyhahn (forse *Freyhan*).
  - **La lunghezza:** 3.290 parole di testo, note escluse, contro le circa 6.500 indicative.
- **Storia delle revisioni:**
  - 2026-12-10, Researcher e Architect fase 2. La struttura validata sceglie il parallelo asimmetrico e apre sulla scena di Karlsruhe invece che sulla lettera, per non avere tre capitoli pilota su tre aperti su un atto scritto datato. Poi Writer fase 1 e fase 2;
  - 2026-12-10, Adversarial Reviewer BLOCKING. La revisione mirata a cricchetto converge a zero rilievi;
  - 2026-12-10, Editor PASS. Reviewer in sola verifica PASS (49/60), con 21 proposte all'autore. Book-level Reviewer, passaggio leggero: PASS. Il capitolo è `APPROVED`;
  - 2026-12-11, passaggio editoriale (Writer) su `reader_review_13.md`:
    - il testo scende da 3.823 a circa 3.300 parole, con 32 note;
    - la posta in gioco passa al terzo paragrafo, e il filo industriale viene prima della biografia;
    - nasce la sezione «La commemorazione», e la chiusa passa da von Laue a Hahn;
    - spariscono i cinque «qui», «i due fili di questa storia» e «Haber non vide la Germania di quegli anni»;
  - 2026-12-11, controllo delle regressioni: BLOCKING, con 9 rilievi, quasi tutti sui localizzatori delle note nuove; gli 11 rilievi chiusi il 10 dicembre restano tutti `kept`. Il cricchetto converge in due iterazioni;
  - 2026-12-11, Editor PASS. Reviewer in sola verifica PASS (51/60: 8, 8, 9, 9, 9, 8), testo invariato, 24 proposte all'autore in `review_chapter_13_verifica.md`;
  - 2026-12-11, Book-level Reviewer, passaggio leggero: PASS, con avvisi per la revisione globale (`book_review.md`).
<!-- /ralph:ledger:chapter_13 -->

<!-- ralph:ledger:chapter_6 -->
## Capitolo 6 — Gutenberg. Il debitore di Magonza

- **Architettura usata:**
  - **L'inchiesta.** Inchiesta economica e tecnologica, come suggerisce `BOOK_ARCHITECTURE.md`. Ogni parte usa il tipo di prova che ha: la vita si conosce da atti di denaro e di giustizia scritti da altri, l'invenzione dagli oggetti, le conseguenze dalle stime degli economisti, la fama dalle attestazioni posteriori.
  - **Otto blocchi, separati da stacchi `---`, senza titoli e senza note:**
    1. Strasburgo: il prezzo di un segreto (le deposizioni del 1439, gli atti dal 1434 al 1444), poi in un paragrafo la nascita e la giovinezza;
    2. il denaro di Magonza: Gelthus nel 1448, Fust nel 1450 e nel 1452, il contratto conosciuto solo attraverso la lite;
    3. gli strumenti: il sistema ricostruito dagli oggetti, la pagina di Siviglia misurata da Rangel e Alabert, i precedenti asiatici ed europei, la trasmissione, l'argomento dell'alfabeto;
    4. la Bibbia: la lettera di Piccolomini, le cifre come stime, gli altri stampati senza nome;
    5. il refettorio, 6 novembre 1455: l'unica scena del capitolo, tenuta dentro l'atto Helmasperger;
    6. dopo il 1455, «due registri»: la stampa con nomi altrui, l'uomo che si assottiglia nei documenti; il sacco del 1462, il vitalizio del 1465, la morte, la ricevuta di Humery, il nome assente;
    7. il mercato: la prima generazione di stampatori, l'ISTC e Dittmar, le copie, i prezzi, le città, Manuzio, Lutero, «Perché l'Europa?»;
    8. il nome nella memoria: le prime attestazioni, Trithemius, Coster, i monumenti, poi il dibattito fra Eisenstein e Johns.
  - **Il movimento dei conti.** La linea si sposta dentro la stessa vita: a Strasburgo Gutenberg è creditore e vende i suoi segreti ai soci; a Magonza lavora con il capitale di Fust; finisce cortigiano pagato in grano e vino; alla morte i suoi strumenti risultano di un altro.
  - **Rispetto alla struttura del 9 dicembre.** L'ipotesi apriva sulla lacuna. La struttura validata apre invece sulle deposizioni di Strasburgo e porta la lacuna al blocco 6, davanti ai libri senza nome.
  - **La forma è ancora quella di prima del 10 dicembre.** `STYLE_BIBLE.md` § Forma prescrive titoli e note, e il capitolo li riceverà nel passaggio editoriale. Il Reviewer propone otto titoli (proposta E2): «Il prezzo di un segreto», «Il denaro di Fust», «Punzoni e precedenti», «Fascicoli a Francoforte», «Il refettorio», «Due registri», «Le città e i prezzi», «Il nome».
- **Tipo di apertura:** documento datato, un atto privato all'inizio della vita documentata.
  - **Primo paragrafo:** data, luogo, giudice e sentenza; poi la frase che dà la chiave del capitolo: le deposizioni parlano del lavoro di Gutenberg «attraverso il denaro».
  - **Secondo e terzo:** il contratto dei 410 fiorini per «tutti i suoi segreti»; gli oggetti nominati dai testimoni (la pressa con quattro pezzi tenuti da due bottoni, le forme fuse o disfatte, *zurlossen*, i 100 fiorini a Dünne per *dem Trucken*).
  - **Quarto:** ciò che i verbali non dicono (che cosa fossero le forme) e ciò che dicono chiaramente: chi pagava chi.
  - **L'eco con il capitolo 1 è dichiarata.** La struttura validata la motiva: là un atto di Stato che chiude un'istituzione nel 1905 e da cui si risale all'indietro, qui un atto privato da cui si va in avanti. La prima frase ha però la stessa forma della prima frase del capitolo 1: la data in testa, poi un'autorità che emette un atto.
  - **Prima frase:** «Il 12 dicembre 1439, a Strasburgo, il giudice Cune Nope chiuse con una sentenza una causa nata da una società d'affari.»
- **Struttura temporale:** in avanti, con quattro deviazioni.
  1. Dal 1439 al 1434-1444 di Strasburgo, poi un passo indietro non dichiarato («Il suo nome completo era…») fino alla nascita, verso il 1398-1400, e agli atti del 1420-1432.
  2. Avanti dal 1448 al 1455: i prestiti, gli strumenti, la Bibbia, il refettorio.
  3. Dentro il blocco 3, una digressione all'indietro: dall'868 al 1378 in Asia orientale, dal 1379 al 1450 circa in Europa.
  4. Dal 1457 al 1468 un tratto parallelo locale, annunciato («Dopo il 1455 i documenti tengono due registri, che corrono paralleli e di rado si toccano»).
  5. Le conseguenze, dalla prima generazione di stampatori alla Riforma (1530), con stime dal 1450 al 1800.
  6. La memoria dal 1474 al 1900, poi gli storici dal 1979 al 2006.
- **Scala:**
  - un'ora (6 novembre 1455, fra le undici e mezzogiorno);
  - una vita documentata per trentaquattro anni di atti (1434-1468);
  - ottant'anni di mercato degli incunaboli e delle prime conseguenze (1450-1530);
  - cinque secoli di stampa in Asia orientale (868-1378), in un solo paragrafo;
  - cinque secoli di memoria (1474-2006).
- **Tipo di chiusura:** su un dibattito aperto fra storici, senza scegliere.
  - **La sequenza:** le prime attestazioni del nome (1474-1499), Trithemius su parola di Schöffer, la leggenda di Coster, i monumenti di Magonza. Il penultimo paragrafo chiude la domanda dell'apertura: «È la memoria successiva ad averlo fatto inventore della stampa in assoluto, più di quanto i documenti e i precedenti asiatici permettano.» L'ultimo apre una domanda nuova: Eisenstein (1979), Johns (1998, 2006), McKitterick (2003).
  - **Che cosa fa:** non chiude sulla morte, che il capitolo 1 usa come chiusa e che qui cade nel blocco 6. Non chiude su una persona, come il 13.
  - **Ultima frase:** «Il dibattito su che cosa sia stata la «rivoluzione della stampa» resta aperto.»
  - **Può cambiare.** Il Reviewer (R10, proposta E1) giudica che la chiusa apra un tema nuovo, contro `STYLE_BIBLE.md` § Principi editoriali, e propone di spostare il dibattito fra le conseguenze e di finire sul paragrafo della memoria. Se l'autore l'accoglie, la riga di questo capitolo va riscritta alla nuova approvazione.
- **Metafore e immagini ricorrenti:**
  - quasi nessuna metafora. Le sole immagini sono i «due registri, che corrono paralleli e di rado si toccano», l'uomo che «si assottiglia» nei documenti, il conto («Ciò che l'atto registra è un conto: quanto denaro, a quale interesse, per quale opera.») e la vita «in bianco» di De Vinne;
  - niente catena con gli anelli (capitoli 1 e 13) e niente «mani» (capitolo 13);
  - la prosa sta sugli oggetti: la pressa e i due bottoni, le forme, il punzone e la matrice, la *m* e la *i*, le pelli di vitello, il refettorio, il grano e il vino del vitalizio, la lapide, la ricevuta di Humery.
- **Espedienti e costruzioni usati più di una volta:**
  - **Il silenzio della fonte.** Circa dodici frasi. Cinque hanno la dislocazione «X, [la fonte] non lo dice»: «Che cosa fossero quelle forme, e che cosa si premesse con quella pressa, i verbali non lo spiegano.»; «Perché Gutenberg non andasse di persona, il documento non lo dice.»; «Che quel giorno Gutenberg perdesse l'officina, il documento non lo scrive.»; «Chi facesse che cosa dentro l'officina, prima di quel giorno, l'atto non lo dice.»; «come i due fatti si leghino, non lo spiegano.» Altre hanno la forma diretta: «L'atto non dice a che cosa servissero quei 150 fiorini.»; «La ricevuta non dice come fossero diventati suoi.» È la densità più alta del pilota; il capitolo 13 ne ha quattro, il capitolo 1 due.
  - **Le antitesi sullo statuto di un'affermazione («X, non Y»).** Otto: «lo danno le biografie, non un atto del tempo»; «è una sua lettura, non un dato del documento»; «non una legge storica»; «Le filigrane datano la carta stampata, non il momento in cui fu intagliato il legno»; «è un'interpretazione, non un fatto scritto»; «Le edizioni sono censite; le copie, no.»; «nessuna è un conteggio»; «dice che le due cose vanno insieme, non dimostra quale causi l'altra». Il capitolo 13 ha «Sono stime, non misure», il capitolo 1 «Sono ricostruzioni fatte su quote e registri, non conteggi».
  - **Il nome assente.** «Gutenberg non c'è.» nel refettorio; poi «I nomi sono i loro due; Gutenberg non è nominato.»; «Nessuno di questi stampati porta il nome di Gutenberg.»; «Nessuno dei due libri porta il suo nome.»; «L'assenza del nome dai libri non comincia nel 1455.»; «un colophon in cui Gutenberg non c'era»; «Il nome che manca dai libri non manca dalla memoria dei contemporanei.» Il capitolo 13 riprende l'attacco sull'assenza («Carl Bosch non vide l'ammoniaca»; «Haber non c'era»). Due capitoli la usano: non torni in un terzo.
  - **«Lo stesso» come richiamo.** Sei richiami: «lo stesso Adolfo II»; «la stessa comunità nel cui refettorio si era rogato l'atto del 1455»; «lo stesso atto»; «Le stesse due fonti»; «Dalla stessa Magonza»; «nella stessa cittadina». Più gli usi neutri («lo stesso Dritzehn», «nello stesso anno», «nello stesso 1499»). Il capitolo 13 chiude su «lo stesso Hahn»; il capitolo 1 ha «lo stesso Zilu».
  - **La frase breve che attribuisce.** «I segreti erano di Gutenberg, e i soci si erano obbligati a pagare per impararli.»; «Gelthus fa da tramite e da garante: il denaro non è suo.»; «I nomi sono i loro due; Gutenberg non è nominato.»; «Sono scelte di un editore veneziano, mezzo secolo dopo.» Il capitolo 1 ha «La decisione era della corte.», il 13 «La decisione non fu sua.»
  - **La dichiarazione di perimetro con il «qui».** Una: «è un'altra storia, che qui non si racconta». `./ralph.sh 6 lint` non la trova, perché l'elenco del runner copre «qui se ne dice» ma non questa forma.
  - **«Appartiene alla tradizione»**, due volte: l'anno di nascita e il giorno della morte.
  - **Due domande esplicite in apertura di paragrafo:** «Resta la domanda della trasmissione: la tecnica arrivò dall'Asia?»; «Perché l'Europa?». È il primo capitolo del pilota a usarle.
  - **L'accostamento senza commento** (§ Ironia): le truppe di Adolfo II saccheggiano Magonza nel 1462, e «lo stesso Adolfo II» nomina Gutenberg cortigiano nel 1465; Trithemius scrive su parola di Schöffer, «l'uomo che nel 1457 aveva firmato con Fust un colophon in cui Gutenberg non c'era».
  - **La coppia parallela:** «Della persona restano atti di denaro e di giustizia [...]. Dell'opera restano oggetti senza firma.»
  - **Tre citazioni inglesi non tradotte:** «quite evolved», «a crude book», «very limited evidence».
- **Concetti e fatti già spiegati al lettore:**
  - **Le carte della vita.**
    - Il processo Dritzehn (1439): il contratto dei 410 fiorini per i segreti, le forme, la pressa, *dem Trucken*.
    - Gli atti di Strasburgo e del Capitolo di San Tommaso, con le date di De Vinne corrette su Schorbach per il 1441 e il 1442.
    - L'anno di nascita come tradizione; gli esili; l'atto del 1420.
  - **Il denaro di Magonza.**
    - Il prestito garantito da Gelthus (1448).
    - Gli 800 + 800 fiorini di Fust al 6% (1450, 1452), con le due versioni della lite (*sin geczuge*, *das werck volnbrengen*, *keins soltes noch wuchers*) e il pegno sugli strumenti.
    - L'atto Helmasperger del 6 novembre 1455: una sentenza parziale e condizionata sul primo articolo; il giuramento di Fust sui 1.550 fiorini; il credito di circa 2.020 fiorini; Gutenberg assente; Gunther, Keffer e Bertolf von Hanau «per sentire e per vedere»; Schöffer fra i testimoni. L'atto non dice che Gutenberg perse l'officina.
  - **La tecnica.**
    - Il sistema ricostruito a ritroso dagli oggetti, entro il 1470: contropunzone e punzone d'acciaio, matrice di rame, forma a mano regolabile, lega di piombo, stagno e antimonio, inchiostro oleoso, torchio a vite.
    - La misura di Rangel e Alabert sulla pagina di Siviglia (più matrici per la stessa lettera), contro Zedler.
  - **I precedenti.**
    - Il *Sutra del Diamante* (868, Wang Jie), i caratteri d'argilla di Bi Sheng (1041-1048, descritti da Shen Kuo), il *Jikji* (1377, metallo; 1378, legno).
    - Il *San Cristoforo* di Buxheim (1423), le carte da gioco, i libri xilografici datati da Stevenson con le filigrane (le filigrane datano la carta, non il legno).
    - Nessuna prova di una trasmissione dall'Asia; l'argomento dell'alfabeto, con il suo limite.
  - **La Bibbia di 42 righe.** 1.282 pagine; finita entro l'agosto 1456; 180-200 copie stimate (145-150 su carta, 30-35 su pergamena); circa 170 pelli per esemplare; 48-49 superstiti, 21 completi. La lettera di Piccolomini del 12 marzo 1455. Gli stampati minori (*Donatus*, lettere d'indulgenza). L'attribuzione all'officina di Gutenberg è una ricostruzione.
  - **Dopo il 1455.** Il Salterio di Fust e Schöffer (1457), primo colophon con data e stampatori; il *Catholicon* e la Bibbia di 36 righe, contesi; il sacco di Magonza (1462); il vitalizio di Adolfo II (1465); i Bechtermuntz a Eltville; la morte (febbraio 1468; il giorno 3 è tradizione); la ricevuta di Humery.
  - **La diffusione e il mercato.**
    - La prima generazione di stampatori legata a Gutenberg (Keffer, i Bechtermuntz, Pfister) o a Schöffer (Zell); Sweynheym e Pannartz; poi Venezia, Parigi, Westminster.
    - L'ISTC (27.873 edizioni in 196 o 197 città); le 205 città di Dittmar; le copie stimate (4,88, circa 8, più di 12 milioni), che nessuno ha contato.
    - I prezzi (-65% per Dittmar; quasi -90% per Baten e van Zanden; circa -85% per Rubin); l'effetto della concorrenza fra stampatori (Dittmar e Seabold); la crescita delle città (almeno +60%); i titoli per milione di abitanti.
    - Lutero (più di 300.000 copie; un quinto dei *Flugschriften*); la stima di Rubin sulla Riforma (+52,1 punti).
  - **Due distinzioni di metodo, spiegate qui per la prima volta fra i capitoli scritti.** Un'associazione statistica non dice quale cosa causi l'altra. Una stima econometrica poggia su ipotesi d'identificazione (la distanza da Magonza, la morte degli stampatori). Gli altri capitoli non le rispieghino.
  - **La memoria.** Le prime attestazioni del nome (de Lignamine e Palmer nel 1474, la lapide di Adam Gelthus, Trithemius, la *Cronaca di Colonia* del 1499 con la testimonianza di Zell); la leggenda di Coster (Junius) smontata da van der Linde; Thorvaldsen (1837) e il Gutenberg-Museum (1900).
  - **La storiografia.** Eisenstein (1979) sulla stampa come agente di fissità; Johns (1998) e McKitterick (2003) sulla stabilità dei testi come conquista collettiva.
- **Fonti principali usate:**
  - Theodore Low De Vinne, *The Invention of Printing* (1876);
  - Karl Schorbach, «Die urkundlichen Nachrichten über Johann Gutenberg» (1900);
  - le biografie moderne di Stephan Füssel e Albert Kapr, nelle sintesi della Gutenberg-Gesellschaft;
  - Seymour de Ricci, voce «Gutenberg, Johann», *Enciclopedia Italiana* (1933);
  - l'atto Helmasperger (Niedersächsische Staats- und Universitätsbibliothek Göttingen) e la sua scheda;
  - Luz Rangel e Aureli Alabert sulla pagina della Bibbia di 42 righe di Siviglia; Zedler (1929);
  - la British Library per il *Sutra del Diamante*; la scheda UNESCO della Repubblica di Corea per il *Jikji* (2001); Shen Kuo per Bi Sheng;
  - Allan Stevenson sulle filigrane (1965-1967);
  - le descrizioni bibliografiche della lettera di Piccolomini a Carvajal (1455);
  - l'*Incunabula Short Title Catalogue*; Jeremiah Dittmar; Dittmar e Seabold; Jared Rubin; Eltjo Buringh e Jan Luiten van Zanden; Joerg Baten e van Zanden;
  - la supplica di Bussi a Sisto IV (1472);
  - Trithemius, la *Cronaca di Colonia* (1499), Junius, van der Linde;
  - Elizabeth Eisenstein (1979), Adrian Johns (1998, 2006), David McKitterick (2003).
- **Contributo al libro:**
  - **La prova tecnica ed economica del pilota.** Una persona nota solo da atti di denaro e di giustizia redatti da altri, e un'opera nota solo da oggetti senza firma. Il capitolo fa della condizione documentaria il proprio metodo e lo applica senza dichiararlo.
  - **La linea che si sposta dentro una sola vita.** Creditore che vende i suoi segreti, debitore che lavora con il capitale altrui, cortigiano pagato in natura, strumenti che alla morte sono di un altro.
  - **L'invenzione scomposta.** Separa l'idea di stampare (Asia, dall'868), i caratteri mobili (Bi Sheng), il metallo (*Jikji*) e la combinazione di strumenti di Magonza. Lascia aperto, con le sue ragioni, se Gutenberg sia l'inventore di un sistema o il perfezionatore di una tecnica antica.
  - **La diffusione separata dall'uomo.** Prima gli stampatori legati a lui per nome, poi quelli legati a Schöffer, poi le città senza legami documentati. La scala la misurano gli economisti, con stime che hanno autori e ipotesi; la Riforma resta una stima, non un effetto della stampa da sola.
  - **Il nome assente dai libri e presente nella memoria.** La memoria è un'attribuzione contesa: Trithemius scrive su parola di Schöffer, la leggenda olandese fa di Coster l'inventore.
  - **Un'officina con lavoranti che hanno un nome** (Keffer, Bertolf von Hanau): il lavoro collettivo documentato al minimo, senza inventarlo.
- **Collegamenti con altri capitoli:**
  - capitolo 13:
    - la formula dell'assenza («Gutenberg non c'è»), che il 13 riprende come attacco e come principio;
    - il contratto come prova del controllo (i fiorini di Fust, i contratti della BASF);
    - il tratto parallelo locale («due registri»), contro il parallelo per tutta la lunghezza del 13;
    - la memoria come ultima sezione;
    - le stime con i loro autori (le copie degli incunaboli; la popolazione nutrita dall'azoto);
  - capitolo 1:
    - l'apertura su un atto scritto datato, con la data in testa alla prima frase (eco dichiarata nella struttura validata);
    - la cultura del libro cinese, che il capitolo 1 non racconta: fra i capitoli scritti, i precedenti asiatici entrano solo qui;
  - capitolo 9 (Watt): la stessa domanda, inventore di un sistema o perfezionatore di una tecnica, in un'opera collettiva. Il capitolo 9 non la riponga con le stesse parole;
  - capitolo 12 (Pasteur): qui l'immagine la costruiscono altri (Schöffer, Trithemius, Magonza), là la costruisce l'uomo stesso;
  - capitolo 0: Gutenberg è il caso estremo della visibilità storica, un nome che manca dalla propria opera;
  - capitolo 16: la linea si sposta più volte dentro la stessa vita.
- **Domande aperte:**
  - **Due date prese da De Vinne**, da controllare su Schorbach prima che altri capitoli le riprendano: il 6 ottobre 1448 (la Gutenberg-Gesellschaft dà il 17 ottobre) e il 12 marzo 1434 (la lettera è datata «la domenica dopo San Gregorio», cioè il 14 marzo). Sono le proposte A1 e A2 del Reviewer.
  - **Tre affermazioni da rivedere:** «Un prestito proprio, Gutenberg lo prese una volta sola», che isolata dice il falso (A3); le indulgenze come «entrate minori», senza fonte nel registro (A4); i «circa 500 morti» del 1462, non dati come cifra di cronaca (A5).
  - **«inventore della stampa in assoluto».** La *Cronaca di Colonia* del 1499 lo chiama già «primo inventore della stampa» (C29), e il capitolo non lo dice (proposta C8).
  - **La chiusa** apre un tema nuovo (R10, proposta E1): decide l'autore.
  - **Il passaggio editoriale** è da fare: titoli, note, il «noi» del narratore, il silenzio della fonte diradato, le antitesi e la dichiarazione col «qui» riviste, le citazioni inglesi tradotte, i primi stampatori raccontati una volta sola.
  - **La lunghezza:** 4.720 parole contro le 5.500 indicative.
- **Storia delle revisioni:**
  - 2026-12-09, Researcher e Architect fase 2. La struttura validata apre sulle deposizioni di Strasburgo invece che sulla lacuna, sceglie un tratto parallelo locale (1457-1468) e chiude sul dibattito degli storici. Poi Writer fase 1 e fase 2. Adversarial Reviewer BLOCKING;
  - 2026-12-10, revisione mirata a cricchetto su 17 rilievi bloccanti: 17 → 2 → 2 (fermo), poi ripresa con `--resume` e 2 → 0;
  - 2026-12-10, Editor PASS. Reviewer PASS (48/60) con 14 interventi sul testo; il testo cambiato torna all'Adversarial Reviewer, che dà BLOCKING (10 rilievi bloccanti, 6 consultivi, 4 claim invalidati). Secondo cricchetto: 10 → 1 → 1 (fermo);
  - 2026-12-11, ripresa con `--resume`: chiuso l'ultimo rilievo (B-04 su P06). Editor PASS (10/10, nessun cancello violato). Reviewer in sola verifica PASS (48/60: 8, 7, 9, 7, 9, 8), testo invariato, 38 proposte all'autore in `review_chapter_6_verifica.md`;
  - 2026-12-11, Book-level Reviewer, passaggio leggero: PASS, con condizioni per il passaggio editoriale (`book_review.md`).
<!-- /ralph:ledger:chapter_6 -->

<!-- ralph:ledger:chapter_1 -->
## Capitolo 1 — Confucio. Il trasmettitore

- **Architettura usata:**
  - **La retrospettiva.** Biografia retrospettiva, come suggerisce `BOOK_ARCHITECTURE.md`. Si parte dall'istituzione che finisce, gli esami di Stato chiusi nel 1905, e si risale verso l'uomo. Ogni strato ha il suo tipo di prova, e scendendo la prova si fa più lontana dai fatti:
    - un editto coevo;
    - storie ufficiali compilate secoli dopo sugli archivi (*Mingshi*, *Yuanshi*, *Xin Tangshu*);
    - le steli di Hanoi, un inviato Song presso i Goryeo, una cronaca vietnamita del 1479;
    - lo *Shiji* quasi coevo per l'imperatore Wu, lo *Hanshu* per Gaozu;
    - il primo biografo, le copie del *Lunyu* chiuse in tomba, i manoscritti di detti del 300 a.C. circa;
    - i testi della scuola e dei suoi avversari;
    - una cronaca di Lu, il *Zuozhuan*.

    La distanza dal presente coincide con il cambio del tipo di prova.
  - **La forma.** Sei paragrafi d'apertura senza titolo, poi nove sezioni titolate: «Chi scelse i libri», «Pietre e templi», «Il primo posto», «L'imperatore Wu e i letterati», «Gaozu a Lu», «Il primo biografo», «Il libro dei detti», «La scuola prima dell'impero», «L'uomo». In 41 note vanno fonti, capitoli delle storie, varianti, serie di cifre e omonimie sciolte (i due Gaozu, i tre Wu). È la forma di `STYLE_BIBLE.md` § Forma, la stessa del capitolo 13. Circa 6.530 parole di testo e 1.810 di note.
  - **La linea.** È la più lontana dalla persona fra i capitoli scritti. Istituzioni, controllo e memoria hanno tutti un autore con nome: Zhu Xi, Xu Heng, il Segretariato e Renzong, Hongwu e Liu Ji, la corte di Yongle, la corte Qing, Gaozu, Sima Qian, la scuola. Alla persona la lega soltanto l'attribuzione, e anche quella è opera d'altri.
  - **Che cosa ha cambiato il giro del lettore (11 dicembre, dopo il primo passaggio leggero):**
    - la prima frase: la data gregoriana in testa, la corte come soggetto, «chiuse gli esami di Stato». La data cinese è uscita dal testo (in nota 2 resta l'anno *bingwu*). L'editto passa alla seconda frase, e il destino dei Classici entra nel primo paragrafo: «Ma nello stesso editto la corte tenne i libri da cui quegli esami avevano preso i temi: i Classici.»;
    - la terna che divide proposta, ragioni e decisione è diventata un paragrafo a sé;
    - «Chi scelse i libri» si apre sulle attribuzioni tradizionali dei libri del programma (*Lunyu*, *Daxue*, *Chunqiu*, *Mutamenti*), per legare subito il programma alle parole del maestro;
    - i programmi Yuan e Ming sono alleggeriti, con il dettaglio in nota;
    - «Pietre e templi» distingue le due prove descritte da Xu Jing;
    - Gaozu entra come Liu Bang, «il bisnonno di Wu»;
    - Dingzhou diventa il caso principale, e la differenza fra una raccolta di detti e una copia del *Lunyu* è detta già in «Il libro dei detti»;
    - *junzi* ha uno spazio proprio; *ren* e *xiao* sono usciti dal testo;
    - la morte viene prima dell'autoritratto di *Lunyu* 7.1, e l'ultima frase del capitolo è diventata quella che torna al 1905;
    - spariscono «Il nome di Confucio la catena lo tocca in più di un punto», «bisogna passare dagli atti alle storie ufficiali» e la data dell'era Guangxu.
- **Tipo di apertura:** documento datato, un atto di Stato che chiude un'istituzione alla fine della seconda vita.
  - **Primo paragrafo:** la data, la corte, la chiusura degli esami con la scala dei gradi fino al *jinshi*; l'editto e il memoriale di «Yuan Shikai e altri», con la lacuna su chi fossero gli altri (in nota la risposta di Elman); i Classici che restano.
  - **Secondo e terzo:** l'editto letto per quello che dice («Poi parla la corte, con la sua voce»), poi, in un paragrafo a sé, gli atti divisi fra chi li fece: «La proposta di accelerare era dei governatori. Le ragioni contro gli esami erano dei governatori e della corte insieme. La decisione era della corte.»
  - **Quarto:** l'ultima sessione del 1904 e le stime di Elman.
  - **Quinto:** il paradosso, detto una seconda volta («Gli esami finivano; i Classici restavano.»), l'ingresso di Confucio e la posta in gioco: «Fra lui e i regolamenti del 1905 c'erano molte mani».
  - **Sesto:** il maestro all'opera come lo mostra il *Lunyu* (11.22: Zilu e Ran You), e la domanda «che aspetta in fondo alla risalita».
  - **Eco con il capitolo 6, più stretta di prima.** Dopo il giro del lettore, la prima frase ha la data in testa, un'autorità come soggetto e lo stesso verbo della prima frase del 6, e l'atto arriva con «con»: «Il 2 settembre 1905 la corte Qing chiuse gli esami di Stato [...] Lo fece con un editto» contro «Il 12 dicembre 1439, a Strasburgo, il giudice Cune Nope chiuse con una sentenza una causa [...]». Nell'ordine del libro il capitolo 1 viene prima e tiene la sua forma: qui «chiuse» è il contenuto stesso dell'atto da cui parte la risalita. **Nel suo passaggio editoriale il capitolo 6 cambi la prima frase:** apra su chi pagava chi (i 410 fiorini per «tutti i suoi segreti»), dia la data dopo, e non usi il verbo «chiuse». Se il 6 non la cambia, si applichi al capitolo 1 la proposta C6 del Reviewer (`review_chapter_1_verifica.md`).
  - **Prima frase:** «Il 2 settembre 1905 la corte Qing chiuse gli esami di Stato, la lunga scala di prove che sotto i Ming e i Qing portava fino al grado di *jinshi*.»
- **Struttura temporale:** all'indietro, uno strato alla volta, dichiarata in apertura.
  1. Il 1905 e il 1904.
  2. Le attribuzioni tradizionali dei libri del programma; il programma dei Ming e dei Qing (*Mingshi*, terminato nel 1739; Hongwu e Liu Ji; Yongle).
  3. Gli Yuan (1313-1315), Xu Heng sotto Qubilai, Zhu Xi (1130-1200) e i maestri dell'XI secolo.
  4. I templi e le steli: gli Yuan (1306-1307, 1315), poi una deviazione laterale, non all'indietro, in Vietnam (esami dal 1075 al 1919, steli dal 1484, il tempio del 1070 descritto nel 1479) e in Corea (esami dal 958 al 1894, Xu Jing nel 1124).
  5. Il salto dichiarato ai Tang («bisogna fare due salti insieme»): dal 619 al 739, con due notizie più vecchie (59 d.C., 246).
  6. L'imperatore Wu (dal 135 a.C.; il 124 a.C.), con uno sguardo all'apparato nato dalle riforme del IV e del III secolo a.C. e ai due allievi di Xunzi.
  7. Gaozu a Lu (inverno 196-195 a.C.) e il culto locale di oltre due secoli.
  8. Sima Qian (circa 100-90 a.C.) e i testi più vecchi che ordina (*Mengzi*, *Mozi*, *Lüshi chunqiu*, *Xunzi*, *Liji*).
  9. Il *Lunyu*: il catalogo dello *Hanshu*, le tombe del I secolo a.C., i manoscritti di detti del 300 a.C. circa.
  10. La scuola prima dell'impero, dal 479 al III secolo a.C.
  11. L'uomo: il *Zuozhuan*, Jiagu nel 500 a.C., la nascita nel 552 o nel 551, gli allievi dal 484 al 480, le parole attribuite, la morte nel 479 a.C.
  12. Nell'ultima frase il tempo torna in avanti: l'elenco di chi trasmise va dalla scuola al 1905, nell'ordine inverso a quello della risalita. È l'unico movimento in avanti del capitolo, e chiude il cerchio sull'apertura.

  Una sola anticipazione, in apertura: il passo del *Lunyu* che mostra il maestro con due allievi.
- **Scala:**
  - un giorno (2 settembre 1905);
  - circa ventiquattro secoli di seconda vita (479 a.C.-1905), ripercorsi di nuovo in una sola frase alla fine;
  - quasi un millennio di esami in Corea (958-1894) e in Vietnam (1075-1919);
  - una vita (552/551-479 a.C.) ridotta ai pochi dati di una cronaca.
- **Tipo di chiusura:** in cerchio, sull'apertura e sul titolo.
  - **La sequenza:**
    - la registrazione della morte nel *Zuozhuan* e l'elogio del duca come «testo attribuito, forse rielaborato»; il paragrafo finisce su «La data della morte è il dato più solido che si abbia della sua vita.», che fino al giro del lettore era l'ultima frase;
    - l'autoritratto di *Lunyu* 7.1, «trasmetto e non creo», con due letture: «Può essere modestia retorica; può essere la descrizione di un programma.»;
    - l'ultima frase, che elenca chi trasmise dopo di lui fino alla corte del 1905.
  - **Che cosa fa:** riporta il lettore alla prima scena e al titolo. È il terzo elenco delle «mani» del capitolo, dopo il paragrafo della posta e la catena di «Chi scelse i libri», e la terza volta del paradosso dei Classici, dopo il primo e il quinto paragrafo. Il Reviewer la giudica costruita per l'effetto e propone di chiudere sul passo di 7.1 (C1), con una variante minima che tiene il ritorno al 1905. Nessun altro capitolo pilota chiude in cerchio sull'apertura. Come quella del 13, però, l'ultima frase sposta lo sguardo dal protagonista ad altri e accosta due fatti attestati («chiudeva gli esami e teneva i Classici»). La chiusa non misura più quanto si sa: lo fa il paragrafo prima.
  - **Ultima frase:** «Dopo di lui, a trasmettere furono altri: i lignaggi che si contendevano il suo nome, chi raccolse i detti, il biografo, i commentatori, le corti che scelsero i testi e incisero i nomi dei promossi, fino alla corte che nel 1905 chiudeva gli esami e teneva i Classici.»
- **Metafore e immagini ricorrenti:**
  - la catena e gli anelli, una volta sola: «La catena che si comprime [...] ha dunque molti anelli, ciascuno con il suo soggetto». Qui l'immagine nasce ed è spiegata; il capitolo 13 la riprende nel titolo «Gli anelli» senza spiegarla di nuovo;
  - le «mani», una volta, nel paragrafo che pone la posta: «Fra lui e i regolamenti del 1905 c'erano molte mani». Il capitolo 13 le usa due volte («non sempre per le stesse mani»; «non passarono per le stesse mani»). L'ultima frase ne è un terzo elenco, senza la parola;
  - la risalita: «bisogna risalire all'indietro», «Risalendo ancora», «in fondo alla risalita»;
  - la scala degli esami: «la lunga scala di prove» nella prima frase, «il gradino più alto di una scala»; da qui l'ambiguità di «sulla stessa scala» (proposta C3 del Reviewer);
  - per il resto la prosa sta sui documenti e sugli oggetti: l'editto, le steli sul dorso di una tartaruga di pietra, la sala-tempio con i carri, le vesti e i vasi, le listelle di bambù, il *qilin*, la ciotola di riso e la zucca d'acqua di Yan Hui.
- **Espedienti e costruzioni usati più di una volta:**
  - **La lacuna della fonte con la dislocazione («X, [la fonte] non lo dice»).**
    - Nel testo sono cinque: «chi fossero gli altri, il testo non lo dice», seconda frase del capitolo; «quanto, Eno, che insiste sulla continuità, e lo storico Brian Lander, che segnala le modifiche fiscali, non lo dicono allo stesso modo», nata nel giro del lettore; «Che cosa significasse quel sacrificio, né lo *Shiji* né lo *Hanshu* lo dicono»; «Come e quando il *Lunyu* prese la forma che conosciamo, gli studiosi non l'hanno stabilito.»; «Chi lo facesse parlare, e con quanta fedeltà, i manoscritti non lo dicono.» In nota 12: «Da quando valesse l'uso, non lo dicono.»
    - Nella forma diretta: «il testo non dice se il nome o il lignaggio»; «il motivo reale della partenza non si conosce»; «non si può dire»; «non si può separare».
    - Il capitolo 6 la usa almeno cinque volte, il 13 quattro.
  - **Le antitesi epistemiche («X, non Y»).**
    - Nel testo: «Zhu Xi era il nome che ritornava più spesso, non l'intero programma.»; «Sono le cose che la biografia contiene, non eventi che essa provi.»; «un materiale discorde, non un vuoto»; «il più antico che si sia conservato, non necessariamente il primo che sia esistito»; «le varianti provano che esistevano versioni con lezioni diverse, non che il libro fosse ancora incompleto»; «un ruolo da maestro di cerimonie, non da ministro»; «provano gli atti; non provano che fossero eseguiti in ogni contea»; «I Tang, dunque, non cominciarono il legame [...]: cominciarono con una retrocessione»; «Non prova che ne avesse tremila.»
    - Sulle cifre, in nota 4: «Sono ricostruzioni fatte su quote e registri, non conteggi». Il capitolo 13 ha «Sono stime, non misure», il 6 «nessuna è un conteggio».
  - **La frase breve che attribuisce.** La terna, ora paragrafo a sé: «La proposta di accelerare era dei governatori. Le ragioni contro gli esami erano dei governatori e della corte insieme. La decisione era della corte.»; poi «per mano d'altri» e «Il giudizio è di Eno.» Il capitolo 13 ha «La decisione non fu sua.»
  - **«Lo stesso» come richiamo.** Due forti: «è lo stesso Zilu che il *Zuozhuan* fa rifiutare la richiesta dei Ji, e lo stesso che il maestro, negli *Analecta*, voleva trattenere», che riporta al passo dell'apertura; «il capitolo 121 dello *Shiji*, lo stesso che racconta come la corte di Wu chiamò a sé i letterati». Nel primo paragrafo, «Ma nello stesso editto». Gli altri sono neutri («Lo stesso regolamento», «lo stesso *Hanshu*», «lo stesso compendio», «Nello stesso 1313», «gli stessi gesti», «Gli stessi testi», «allo stesso maestro»): circa venti «stesso» nel testo.
  - **I cartelli di percorso con «bisogna».** Tre: «bisogna risalire all'indietro, un passaggio alla volta»; «bisogna fare due salti insieme»; «Prima di arrivarci bisogna fermarsi»; poi «Risalendo ancora si trova». Il «noi» del narratore compare una volta sola: «Prima, però, guardiamolo all'opera». Il capitolo 13 usa «Torniamo indietro» e «Saltiamo».
  - **Il «dunque» che tira le somme**, otto volte: «ha dunque molti anelli»; «La cronaca descrive dunque»; «Il resoconto lega dunque»; «I Tang, dunque,»; «Il *sikou*, dunque,»; «Lo *Shiji* va dunque letto», e altre.
  - **Più letture tenute aperte, e contate.** Tre letture del sacrificio di Gaozu. I «due ritratti» della scuola, che «non coincidono» e poi «Su un punto [...] concordano». Tre letture di `論語弟子問` (nota 27). Due versioni della partenza da Lu. Hunter contro Poli e Li. Due letture di «trasmetto e non creo».
  - **L'inventario di ciò che resta dell'uomo.** «Dell'uomo, dietro la scuola, restano i pochi dati di una cronaca e le parole che molti testi gli attribuiscono, la cronaca compresa.» Il capitolo 6 ha «Della persona restano atti di denaro e di giustizia [...]. Dell'opera restano oggetti senza firma.»
  - **L'accostamento senza commento** (§ Ironia):
    - il *Lüshi chunqiu* gli fa incontrare «oltre ottanta sovrani» e dice che «arrivò soltanto a *sikou* di Lu»;
    - «Gli esami finivano; i Classici restavano.»;
    - il sacrificio di Gaozu e, il mese dopo, i custodi per la tomba del Primo Imperatore;
    - Han Fei, l'avversario dei *ru*, allievo di Xunzi: «L'avversario, del resto, non era un estraneo»;
    - l'ultima frase: la corte che «chiudeva gli esami e teneva i Classici».
  - **Ripetizioni interne:**
    - il paradosso dei Classici tre volte (primo paragrafo, quinto paragrafo, ultima frase; proposta C2 del Reviewer);
    - tre elenchi delle «mani» (proposta C1);
    - «che in Occidente si chiama», nel quinto e nel sesto paragrafo;
    - «Le fonti e gli storici non dicono la stessa cosa» e, tre paragrafi dopo, «non lo dicono allo stesso modo»;
    - i manoscritti del 300 a.C. presentati due volte come raccolte di detti e non copie del *Lunyu*;
    - «il terzo Wu di questa storia» in nota 19, la formula che il capitolo 13 ha tolto nel suo passaggio editoriale («i due fili di questa storia»).
- **Concetti e fatti già spiegati al lettore:**
  - **Gli esami di Stato.** La scala dei gradi fino al *jinshi*, i candidati stimati da Elman, l'ultima sessione (1904), l'editto del 1905.
  - **Il programma.**
    - Le attribuzioni tradizionali dei libri del programma (*Lunyu*, *Daxue*, *Chunqiu*, *Mutamenti*), che la critica moderna in gran parte respinge o mette in dubbio.
    - I Quattro Libri e i Cinque Classici.
    - Che cosa fece Zhu Xi (la sintesi, i Quattro Libri, i commenti) e che cosa non fece: farne la base di un programma d'esame.
    - Il regolamento Yuan del 1313, quello Ming, i *Daquan* di Yongle.
  - **Il culto.**
    - Il tempio e i titoli di re Wenxuan (739, 1307).
    - I nomi dei *jinshi* incisi su pietra, il Văn Miếu e le sue 82 steli.
    - I «quattro associati», attestati in Cina dal 1267.
    - Le due prove dei Goryeo descritte da Xu Jing (1124): una nel tempio, senza contenuto; l'altra con il contenuto, senza il tempio.
    - La contesa Tang sul primo posto (624-657).
  - **L'«ortodossia confuciana» degli Han**, scomposta in tre: il favore della corte, il reclutamento, l'apparato.
    - Lo *Shiji* 121 e Gongsun Hong.
    - I giudizi di Eno, Loewe e Hunter.
    - L'apparato rimasto quello di Qin (Eno, Lander).
    - Li Si e Han Fei allievi di Xunzi.
  - **Gaozu a Lu** e le tre letture del sacrificio.
  - **Il biografo.**
    - Che cosa lo *Shiji* 47 contiene e che cosa prova.
    - Il *sikou*, carica meglio attestata perché la confermano un nemico (*Mozi*) e un compendio che ridimensiona la carriera; le altre cariche, solo nei testi della scuola.
    - L'elenco dei settantasette discepoli; la morte messa in scena.
  - **La formazione del *Lunyu*.**
    - Le versioni di Qi e di Lu; le copie in tomba (Dingzhou, 55 a.C.; Haihun; Lelang); il disaccordo fra Hunter e Poli e Li; i manoscritti di detti del 300 a.C. circa (*Zhongni yue*, *Kongzi yue*).
    - Una raccolta di detti attribuiti non è una copia di un libro; le varianti di una copia datata provano che esistevano versioni diverse, non che il libro fosse incompleto.
  - **Lo strumento che il libro dà al lettore:** «Di nessuna frase del *Lunyu* si può dire «Confucio disse» nel senso in cui si dice che l'editto del 1905 sospese gli esami.» Attribuire non è dire. Gli altri capitoli lo applichino senza spiegarlo di nuovo.
  - **La conferma della fonte ostile.** Una notizia confermata da un avversario e da un compendio che ridimensiona pesa più di una notizia dei soli testi della scuola. È applicata qui per la prima volta. Il capitolo 3 (Gesù) ne avrà bisogno e non la rispieghi come principio.
  - **La scuola prima dell'impero.** Le otto correnti dello *Han Feizi*, i moisti, Mencio e Xunzi sulla natura umana, i settanta e i tremila allievi.
  - **L'uomo.**
    - Il *Zuozhuan*: circa cinquantacinque menzioni, una ventina di «Zhongni disse».
    - Jiagu (500 a.C.); la nascita nel 552 o nel 551.
    - Gli allievi al lavoro: Ran Qiu, Zilu.
    - *junzi*, dal rango all'ideale morale (Eno); *li*; *you jiao wu lei*.
    - La morte nel 479.
- **Fonti principali usate:**
  - l'editto del 2 settembre 1905; Benjamin A. Elman (2013); Ting Chen, James Kai-sing Kung e Chicheng Ma (2016); il National Palace Museum di Taipei;
  - le storie ufficiali: *Mingshi* (cap. 70), *Yuanshi* (capp. 22, 76, 81), *Song shi* (cap. 105), *Xin Tangshu* (cap. 15), *Hanshu* (capp. 1b, 6, 30); il *Wenxian tongkao* di Ma Duanlin (cap. 43);
  - per Corea e Vietnam: Liu Haifeng (2007); Xu Jing, *Xuanhe fengshi Gaoli tujing* (cap. 40); il *Đại Việt sử ký toàn thư*;
  - Sima Qian, *Shiji* (capp. 47, 67, 74, 121);
  - Robert Eno (2010, e la sua traduzione degli *Analecta*), Michael Loewe, Michael Hunter, Brian Lander (2023); Mark Csikszentmihalyi (*Stanford Encyclopedia of Philosophy*, 2020, revisione 2024); la voce «Zhu Xi» della stessa enciclopedia (2015);
  - Maddalena Poli e Yumeng Li, *Early China* 47 (2024); E. Bruce e A. Taeko Brooks (1998);
  - i testi antichi: *Lunyu*, *Mengzi*, *Mozi*, *Xunzi*, *Han Feizi* (capp. 49-50), *Lüshi chunqiu*, *Huainanzi*, *Liji*, *Zuozhuan*, *Gongyang*, *Guliang*.
- **Contributo al libro:**
  - **La prova epistemica del pilota.** Una vita mal documentata, una seconda vita lunghissima e ben documentata. La distinzione fra documento, tradizione e ricostruzione non è spiegata: il lettore la sente cambiare mentre scende, da un editto coevo a una cronaca scritta un secolo e mezzo dopo la morte.
  - **Gli strumenti, nell'ordine del libro.** È il primo capitolo, e il lettore impara qui ciò che gli altri applicano:
    - attribuire non è dire;
    - una catena ha anelli, ciascuno con il suo soggetto;
    - una fonte ostile che conferma pesa;
    - le storie ufficiali provano gli atti, non che fossero eseguiti;
    - una raccolta di detti non è una copia del libro.
  - **La linea più lontana dalla persona** fra i capitoli scritti. Istituzioni, controllo e memoria appartengono ad altri, con il loro nome e spesso con la ragione che dichiararono.
  - **L'ingrandimento prima dell'impero.** La scuola fa crescere il maestro prima di ogni Stato: le cariche, i settanta e i tremila, le otto correnti che si contendono il nome. Contro il mito delle forze impersonali, una scuola con nomi; contro quello del genio, un maestro che dice di trasmettere.
  - **L'«ortodossia» degli Han scomposta in tre**, con gli storici che non concordano.
  - **La seconda vita fuori dalla Cina**: Corea e Vietnam, con fonti di peso diverso.
  - **La forma.** È il solo capitolo retrospettivo del libro, e il solo del pilota che chiude in cerchio sulla scena d'apertura.
- **Collegamenti con altri capitoli:**
  - capitolo 6:
    - l'apertura su un atto scritto datato, con la data in testa, un'autorità come soggetto e lo stesso verbo («chiuse»). **Nel suo passaggio editoriale il 6 cambi la prima frase**: apra su chi pagava chi (i 410 fiorini per «tutti i suoi segreti»), come la sua struttura validata già prevede, dia la data dopo e non usi «chiuse». Altrimenti, proposta C6 del Reviewer sul capitolo 1;
    - l'inventario di ciò che resta della persona: qui «Dell'uomo, dietro la scuola, restano [...]», nel 6 «Della persona restano [...]. Dell'opera restano [...]». Nessun terzo capitolo lo usi;
    - la Corea in due modi che non si sovrappongono: qui gli esami dei Goryeo e Xu Jing, là il *Jikji*;
    - la lacuna della fonte e le antitesi epistemiche, che il 6 dirada nel suo passaggio editoriale;
    - la chiusa: se l'autore accoglie la proposta C1 intera, il capitolo 1 finirà su due letture aperte, vicino al dibattito aperto con cui finisce il 6;
  - capitolo 13:
    - la catena e i suoi anelli: qui nasce ed è spiegata, contro un merito gonfiato (un programma d'esame detto «Confucio»); il 13 la usa contro una colpa gonfiata. Nessun terzo capitolo la usi;
    - le «mani» e il passo per passo nel paragrafo che pone la posta: qui «molte mani [...] un passaggio alla volta», nel 13 «non sempre per le stesse mani [...] a ogni passo» (proposta 8 del Reviewer del 13);
    - la frase che attribuisce la decisione: qui «La decisione era della corte.», nel 13 «La decisione non fu sua.» (proposta 10 del Reviewer del 13);
    - l'ultima frase che passa dal protagonista ad altri e accosta due fatti: qui chi trasmise fino alla corte del 1905, nel 13 Otto Hahn;
    - l'ultimo paragrafo che rompe la direzione del tempo: qui in avanti fino al 1905, nel 13 indietro al 1935;
    - la forma con titoli e note;
  - capitolo 2 (Aristotele): la biografia di un corpus. Il *Lunyu* ne è già un caso piccolo: recensioni, copie in tomba, datazioni contese. Il 2 non rispieghi che una copia datata fisicamente non data la formazione del testo, né la differenza fra una raccolta di detti e una copia del libro. È il prossimo capitolo nell'ordine del libro: non apra su un atto datato con la data in testa;
  - capitolo 3 (Gesù): una vita raccontata per la prima volta secoli dopo, da dentro la tradizione, e la conferma che viene da una fonte ostile. Non riprenda l'inventario «Dell'uomo restano [...]»;
  - capitolo 10 (Napoleone): istituzioni che sopravvivono a chi le firmò. Qui un'istituzione sopravvive a dinastie e si lega al nome di uno che non la firmò;
  - capitolo 11 (Marx): un'idea e gli Stati che ne presero il nome. Qui l'«ortodossia confuciana» degli Han, che è una lettura degli storici;
  - capitolo 0: Confucio è il caso estremo della visibilità storica, un nome rimasto su un'istituzione di cui non fu autore;
  - capitolo 16: la linea più lontana dalla persona fra i capitoli pilota.
- **Domande aperte:**
  - **Correzioni del Reviewer prima della pubblicazione** (`review_chapter_1_verifica.md`):
    - *tailao* invece di *taolao* (A1). Va corretto anche in C56, nel dossier e nella struttura validata, perché nessun altro capitolo riprenda la grafia sbagliata;
    - il *Lunyu* come «il libro che gli attribuisce più parole» e fonte della «maggior parte» delle sue parole, che il registro non sostiene (A2);
    - la scena del *qilin* presentata come scena della morte (A3);
    - Zilu fra i discepoli dispersi dopo la morte del maestro, che il capitolo fa morire un anno prima di lui, e i due Wei (A5).
  - **Precisione e lettura:** A4, A6-A8; B1-B6 (B2, Ran Qiu e Ran You, aspetta il Researcher).
  - **La chiusa** (C1): chiudere sul passo di 7.1, o la variante minima «Dopo di lui, a trasmettere furono altri, fino alla corte che nel 1905 chiudeva gli esami e teneva i Classici.» Va decisa insieme a C2, il paradosso detto una volta sola. Decide l'autore.
  - **La prima frase** (C6): solo se il passaggio editoriale del 6 non cambia la sua.
  - **Formule da variare, proposte dai passaggi leggeri** (`book_review.md`):
    - la seconda frase, perché il capitolo non si apra sulla lacuna dislocata;
    - «quanto, Eno [...] e [...] Lander [...], non lo dicono allo stesso modo»;
    - in nota 4, «non conteggi»;
    - «che in Occidente si chiama», due volte;
    - «di questa storia», in nota 19.
  - **La lunghezza:** circa 6.530 parole di testo contro le 5.500 indicative; il lettore indicava come obiettivo circa 5.500 nel corpo.
- **Storia delle revisioni:**
  - 2026-12-09, Researcher, Architect fase 2 e Writer in sette giri (da 48 a 56 claim). L'Adversarial Reviewer dà BLOCKING nove volte. L'Editor boccia due volte: 6,67/10 con 8 cancelli, poi 3,33/10 con 16;
  - 2026-12-11, estrazione dei 5 rilievi bloccanti dell'ultimo Adversarial. La revisione mirata a cricchetto corregge C10, C29, C36, C37 e C55 nel registro e chiude i 5 rilievi in un'iterazione (P03, P10, P11, P14, P39, P65);
  - 2026-12-11, lettore indipendente sul testo chiuso dal cricchetto: BLOCKING (6/10; 3 rilievi di gravità alta, 9 media), in `reader_review_1.md`;
  - 2026-12-11, passaggio editoriale (Writer):
    - da 7.777 a 6.475 parole, 41 note, nove sezioni titolate;
    - l'apertura arriva prima al paradosso e anticipa il maestro con un passo del *Lunyu*;
    - spariscono il «qui» e «resta fuori»;
    - la data gregoriana passa in testa alla prima frase;
  - 2026-12-11, controllo delle regressioni: BLOCKING, con 7 rilievi, fra cui «nella capitale» per l'esame del 1904, «da cui tutto prende il nome», «Dopo Yongle» e «Le cariche più alte». I 5 rilievi chiusi prima restano tutti `kept`. Il cricchetto chiude i 7 in un'iterazione;
  - 2026-12-11, Editor PASS (10/10, nessun cancello). Reviewer in sola verifica PASS (49/60), testo invariato. Book-level Reviewer, passaggio leggero: PASS, con una condizione per il passaggio editoriale del capitolo 6;
  - 2026-12-11, lettore indipendente sul testo approvato: BLOCKING (7/10; 1 rilievo di gravità alta, 10 media, 1 bassa), in `reader_check_1.md`. Il cricchetto del lettore chiude gli 11 rilievi bloccanti in tre iterazioni (11 → 5 → 3 → 0): prima frase, attacco di «Chi scelse i libri», programmi Yuan e Ming, raccordo verso i Tang, apparato di Qin, Gaozu, tombe del *Lunyu*, numeri dei seguaci, *junzi*, ordine della chiusa;
  - 2026-12-11, Editor PASS (10/10, nessun cancello). Reviewer in sola verifica PASS (49/60: 8, 8, 9, 7, 9, 8), testo invariato, proposte A1-A8, B1-B6 e C1-C6 all'autore in `review_chapter_1_verifica.md`;
  - 2026-12-11, Book-level Reviewer, passaggio leggero sul testo del giro del lettore: PASS. La condizione sulla prima frase del capitolo 6 si fa più stretta, perché ora le due frasi hanno lo stesso verbo; cinque proposte all'autore e avvisi per la revisione globale (`book_review.md`).
<!-- /ralph:ledger:chapter_1 -->

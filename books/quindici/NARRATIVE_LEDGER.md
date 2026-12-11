# NARRATIVE LEDGER: Quindici

> **Che cos'è questo file.** Il registro di ciò che è stato **davvero scritto**, capitolo per capitolo: non di ciò che le strutture prevedevano. Lo aggiorna `ralph_state.py`, con i contributi del Book-level Reviewer, quando un capitolo è approvato (passaggio leggero; mai prima del verdetto) e lo rilegge, con il testo reale dei capitoli, nella revisione globale ogni 3-4 capitoli (`INSTRUCTION.md` § Book-level Reviewer). Serve a vedere le ripetizioni fra capitoli (aperture, strutture, chiusure, metafore, costruzioni abusate) e a non spiegare due volte la stessa cosa. Gli Architect lo leggono prima di progettare un capitolo.
>
> Non contiene giudizi di qualità: quelli stanno in `book_review.md`.

## Riepilogo della varietà

| # | Architettura usata | Apertura | Struttura temporale | Scala | Chiusura | Stato |
|---|---|---|---|---|---|---|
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

# Revisione di verifica del capitolo 13 — «Haber. Il pane e il gas»

**Revisore:** THE REVIEWER (editor senior), modalità VERIFY, sola lettura
**Data:** 11 dicembre 2026
**Testo letto:** `chapter_13.md` dopo il giro del lettore indipendente (`reader_check_13.md`, BLOCKING 7,5/10, dieci rilievi) e il cricchetto che li ha chiusi in due iterazioni; sha256 `cd6f48e3…2bddac`. Secondo `./ralph.sh 13 lint` il corpo conta 3.488 parole e le note sono 32, senza frasi sul processo di ricerca e senza errori di numerazione. Il testo **non è stato modificato**.
**Confrontato con:** `PRD.md` (§ 4.1, § 7), `STYLE_BIBLE.md` (persona «Lo storico narratore», voce decisa l'11 dicembre, checklist), `chapter_13_struttura_validata.md`, `evidence_chapter_13.yaml` (C01-C32), `NARRATIVE_LEDGER.md`, la versione approvata prima di questo giro (`git diff` su `chapter_13.md`), i rilievi del lettore (`.ralph/chapter_13/findings.json`), le note di rilettura avversaria delle due iterazioni del cricchetto e la mia revisione precedente (51/60, 24 proposte).
**Esito:** PASS, 50/60. Le modifiche che suggerisco sono nella sezione 6, «Proposte per l'autore».

---

## 1. Sintesi

Il giro del lettore ha migliorato il capitolo proprio dove era più faticoso. Il lettore ora vede come funzionava l'apparato di Karlsruhe, alla maniera di Angela: «Il resto non andava perso: separata l'ammoniaca, che usciva liquida, il gas rimasto tornava sul catalizzatore per un altro giro, e poi per un altro ancora.» Prima riceveva una lista. Le Rossignol ha finalmente un contributo tecnico con nome e fonte: «le valvole a spillo per dosare i gas le aveva costruite lui, da zero». Il capoverso sui concorrenti mette in testa ciò che conta («Nel 1909 l'azoto dell'aria si fissava già in fabbrica, ma poco e a caro prezzo») e manda in nota le coppie di inventori. Sackur e la Degesch sono spiegati, e la catena dello Zyklon si apre dichiarando che tipo di legame è. Le dimissioni e la morte arrivano prima del 1941, e il ritorno al 1935 è segnalato. Sei delle mie 24 proposte precedenti risultano accolte, del tutto o in parte (sezione 1.1).

Sui fatti il testo regge. Non ho trovato errori di data, di cifra o di attribuzione rispetto al registro, e i paragrafi riscritti sono stati riscontrati dal cricchetto sulle fonti originali. Il giro, però, ha introdotto tre problemi, tutti di formulazione o di posizione:
- **«Prima delle due eredità, la fine dell'uomo.»** La frase chiama «eredità» di Haber anche la catena che porta allo Zyklon B. È la fusione che la sezione «Gli anelli» smonta subito dopo («Fra il cloro di Ypres e lo Zyklon B non c'è una discendenza diretta»), e in più annuncia l'architettura del capitolo (proposta 1).
- **Il paragrafo sulla famiglia ora segue direttamente lo Zyklon B ad Auschwitz.** Prima li separava il paragrafo delle dimissioni del 1933, che il giro ha spostato. Ora, dopo il titolo «La commemorazione», la prima parente nominata è morta «ad Auschwitz». La struttura validata chiede che il testo non lo lasci intendere (proposta 2).
- **«Era azoto per le munizioni»** dà per destinate alle munizioni tutte le 105.000 tonnellate del 1917-1918. Il registro (C13) documenta lo scopo degli accordi, non l'uso di tutto l'azoto prodotto (proposta 3).

C'è poi un punto aperto sulle rese del 2 luglio 1909, che il cricchetto ha sollevato e non risolto: secondo la sua nota, una citazione più ampia della lettera, in Smil 2001, darebbe una resa (proposta 6). Alcune formulazioni già segnalate restano: «non passarono per le stesse mani», «Haber non c'era», «ne seguì», «le leggi razziali». Il giro ha anche aggiunto ridondanze:
- la produzione continua del 2 luglio è detta cinque volte;
- dopo la conclusione di Friedrich e Hoffmann su Clara Immerwahr seguono tre frasi che la ripetono;
- il paragrafo sui costi dell'azoto ha quattro avvertenze;
- le forme di «stesso» sono salite a sedici.

### 1.1 Che cosa è cambiato rispetto alla mia revisione precedente

Delle 24 proposte dell'11 dicembre mattina:
- **accolte:** la 14 (Sackur ora è presentato: «lì, nel dicembre 1914, un'esplosione uccise il chimico Otto Sackur»), la 15 (la Degesch è glossata) e la 16 (è tolta la frase «Gli anni di Karlsruhe sono quelli…»);
- **accolte in parte:** la 5 (è caduto «c'è chi l'ha stimato» e il paragrafo ora delimita le stime; resta un eccesso di avvertenze), la 7 (le dimissioni sono spostate, ma la frase dice ancora «non passava più per lui») e la 21 (le valvole di Le Rossignol, senza la sua testimonianza tarda);
- **non accolte:** tutte le altre. Le ripropongo quando valgono ancora; l'ultima frase su Clara Immerwahr (proposta 9) ora pesa di più.

---

## 2. Punteggi

| Dimensione | Voto | Motivazione in una riga |
|---|---|---|
| narrative_structure | 8 | Il parallelo asimmetrico tiene, e il nuovo ordine fa arrivare la fine dell'uomo prima del 1941. Pesano il cartello «Prima delle due eredità», la fine della vita collocata sotto il titolo «Il pane senza di lui» e la famiglia attaccata alla catena dello Zyklon. |
| language_voice | 8 | Guadagna la spiegazione «come funzionava» del ciclo del gas, di registro orale e concreto. Pesano le glosse e le avvertenze aggiunte (la continuità detta cinque volte, la coda su Clara, i caveat sui costi), «le due eredità», «Il gas era un'altra filiera» e le sedici forme di «stesso». |
| factual_accuracy | 9 | Nessun errore di data, cifra o attribuzione rispetto al registro. Restano formulazioni che dicono più del registro («Era azoto per le munizioni», «non passarono per le stesse mani», «Haber non c'era», «ne seguì») e un punto aperto sulle rese del 1909 (Smil 2001), da far chiudere al Researcher. |
| reader_alignment | 9 | È il guadagno di questo giro: la chimica necessaria è spiegata, il limite dei concorrenti arriva per primo, Sackur e la Degesch sono presentati, le cifre fuori scala sono in nota. |
| concreteness_integrity | 8 | Due scene, entrambe dentro le fonti; le lacune sono raccontate. Scende di un punto per la vicinanza fra Auschwitz-Birkenau e i parenti morti «ad Auschwitz», contro una guardia della struttura, e per due fatti presi dal dossier e non dal registro (Sackur, la casa a Dahlem), che il cricchetto ha comunque riscontrato sulle fonti. |
| originality_contribution | 8 | Resta il solo capitolo in cui una persona esce da un filo mentre entra nell'altro, con la catena dello Zyklon data anello per anello. Le Rossignol ora ha un contributo tecnico documentato; Nernst e Ostwald restano poveri. |
| **Totale** | **50/60** | Tutti i minimi rispettati. |

---

## 3. Verifica fattuale

**Metodo.** Ho confrontato con `evidence_chapter_13.yaml` ogni frase del testo e delle note che contiene un fatto. Per i diciassette paragrafi cambiati in questo giro ho letto anche le note avversariali delle due iterazioni del cricchetto, che li hanno riscontrati sulle fonti originali: la lezione Nobel di Haber, Johnson 2022, Friedrich e James 2017, Friedrich e Hoffmann 2017 e il brevetto DE 438818. Sul punto delle rese ho cercato la citazione estesa di Smil 2001 senza trovarla (vedi «Punto aperto»).

**Controlli puntuali che tornano:**
- «circa il 5%» del consumo mondiale nel 1913: è la somma del 3% e del 2% di C08 (39.000 tonnellate su circa 750.000, secondo Johnson, p. 89, nella verifica del cricchetto). Il «circa» è dichiarato.
- «dove rimase diciassette anni»: dal 1894 al 1911 (C02).
- «Lo avrebbe diretto fino al 1933» (C28, C29).
- «affiorò tardi, più di quarant'anni dopo»: la prima testimonianza della tabella di Friedrich e Hoffmann è di Krassa, nel 1957 (C23, nota 20).
- «nella settimana successiva»: Edith Hahn il 5 maggio, Lise Meitner il 6 e il 9 maggio 1915 (C23, nota 21).
- «Oppau, nel 1914, ne aveva prodotte circa 8.000», nella stessa unità (azoto) delle 105.000 tonnellate del 1917-1918 (C12, C13).
- «quando Haber si era già ritirato dalla gestione della società»: il ritiro è del 1920, il deposito del brevetto del 20 giugno 1922 (C26).
- «Haber era morto da più di sette anni»: dal gennaio 1934 al settembre 1941.
- La spiegazione di pressione, catalizzatore e ricircolo coincide con la lezione Nobel del 1920, pp. 335-338, secondo il riscontro del cricchetto. Il principio di Le Chatelier non è nominato, come chiedeva la struttura.
- Le Rossignol e le valvole a spillo: C10, `limitations` (Johnson, cap. 11.1.6, p. 137).
- Le 32 note sono numerate nell'ordine del primo richiamo, e ogni richiamo ha la sua definizione (lint pulito).

**Formulazioni che dicono più del registro** (proposte nella sezione 6):
1. **«Era azoto per le munizioni, cresciuto con i prestiti e le garanzie dello Stato.»** (§ Salnitro e cloro) È nuova. C13 documenta lo scopo degli accordi, cioè convertire e ingrandire Oppau per i nitrati e poi costruire Leuna, e documenta il totale prodotto. Non dice che tutto l'azoto del 1917-1918 andasse alle munizioni. La rilettura avversariale l'ha accettata senza discuterla. → proposta 3.
2. **«ma non passarono per le stesse mani»** (§ Salnitro e cloro), ora rafforzata da «Il gas era un'altra filiera». È una negazione che C13 non sostiene, perché C13 su Haber tace. La contraddice anche il capitolo: dal 1913 al 1919 a Haber spettava un compenso per ogni chilo di ammoniaca. → proposte 3 e 4.
3. **«Haber non c'era»** (§ Il comitato e le bombole). Il registro dice una cosa più stretta, e la frase seguente la dice esattamente: «un comitato di cui Haber non faceva parte». → proposta 5.
4. **«e ne seguì un isolamento accademico»** (§ Il premio): C24 accosta le proteste e l'isolamento, ma non ne fa una conseguenza del premio. → proposta 16.
5. **«dopo le leggi razziali»** (ora in § Il pane senza di lui): per un lettore italiano sono le leggi del 1938, o quelle di Norimberga del 1935. → proposta 1.

**Fatti presi dal dossier e non dal registro.** Il giro ha aggiunto due fatti che la struttura validata metteva fra quelli «nel dossier, ma non nel registro»:
- «lì, nel dicembre 1914, un'esplosione uccise il chimico Otto Sackur»;
- «A Dahlem c'era anche la casa della famiglia», coperta in parte da C23 («nel giardino di casa, a Dahlem»).

Il cricchetto li ha riscontrati su Friedrich e James (2017, p. 31) e su Friedrich e Hoffmann (2017, p. 54), e sono esatti. Il registro però non ha un claim per Sackur. Va aggiunto, perché il capitolo e il frammento d'indice ora lo usano (proposta 7).

**Punto aperto: le rese del 2 luglio 1909.** Nella prima iterazione del cricchetto la rilettura avversariale ha respinto la variante «non dalla lettera», e nel motivarlo ha scritto che Smil, in *Enriching the Earth* (MIT Press, 2001), cita la lettera del 3 luglio più a lungo. Nel punto tagliato dall'ellissi del 1999, Haber darebbe una resa di 2 cm³ al minuto, che si poteva portare a 2,5. Due centimetri cubi al minuto fanno 120 millilitri l'ora, cioè proprio i «circa 125 millilitri» che la nota 3 attribuisce ad «Alcune sintesi più recenti». Non sono riuscito a verificare la citazione. Se è esatta:
- «nel passo che se ne conosce» è sbagliato, perché i passi pubblicati sono due;
- «le cifre di resa che circolano per quel giorno vengono da altrove» è sbagliato almeno per una cifra, che verrebbe dalla lettera stessa;
- nella nota 3, «nessuno dei due dà per quel giorno una cifra oraria» vale solo per l'articolo di Smil del 1999.

Il testo è coerente con C31, che si ferma al passo del 1999. Per questo non lo conto come errore, ma va chiuso prima della pubblicazione (proposta 6).

---

## 4. Rilievi con citazioni

### 4.1 Struttura

- **L'apertura resta la parte migliore**, e il secondo paragrafo è più stretto: «L'apparato, dice, aveva «prodotto ammoniaca liquida di continuo», e tutte le parti avevano tenuto, così che «era facile concludere che l'esperimento poteva essere ripetuto».» Subito dopo, però, il narratore spiega le due citazioni: «Non un colpo riuscito una volta, dunque, ma una produzione che non si interrompeva e una prova che si poteva rifare.» Le citazioni lo hanno già detto (proposta 10).
- **«L'azoto» ora ha una catena causale leggibile.** Il limite dei concorrenti viene prima dei nomi. Le Chatelier è un esempio («fra gli altri») e non tutta la concorrenza. Il paragrafo sul ricircolo collega la fisica alle gocce dell'incipit e alla lettera.
- **La fine dell'uomo è nel posto giusto della cronologia, ma sotto il titolo sbagliato.** Il lettore chiedeva di sapere della morte prima delle due continuazioni (R-02), e ora lo sa. Il paragrafo però apre la sezione «Il pane senza di lui» con un cartello: «Prima delle due eredità, la fine dell'uomo.» La sezione precedente finisce sull'oro dal mare (1920-1926). Le dimissioni del 1933 e la morte del 1934 ne sarebbero il seguito naturale, e il pane comincerebbe dalla liquidazione del 1923 (proposta 1).
- **«Gli anelli» ora si apre con la propria conclusione:** «Fra il cloro di Ypres e lo Zyklon B non c'è una discendenza diretta […] Il legame è istituzionale.» La struttura voleva nomi e date senza una frase di sintesi. Qui però la sintesi va contro la fusione «Haber inventò il gas di Auschwitz», che la struttura validata vieta, l'ha chiesta il lettore (R-01) e prepara gli anelli invece di sostituirli. La tengo per buona.
- **La chiusa è invariata nella sostanza**, e il ritorno al 1935 ora è segnalato: «e per vederlo bisogna tornare al 29 gennaio 1935». Ma lo spostamento delle dimissioni ha lasciato la sezione aperta sulla famiglia, subito dopo Auschwitz (4.3 e proposta 2).

### 4.2 Voce

- **Il far vedere funziona.** «Alzarono la pressione, fino alle 175 atmosfere del 1909, perché a pressione più alta si forma più ammoniaca, e fecero passare il gas su un catalizzatore, l'osmio, perché la reazione avvenisse abbastanza in fretta.» È il registro deciso l'11 dicembre: prima del «chi aveva ragione», il «come funzionava».
- **Il metodo enunciato e la struttura nominata.** Restano «per sapere che cosa fu suo conta chi c'era e chi no, a ogni passo» (terzo paragrafo) e «In questo filo». Si aggiungono «Prima delle due eredità» e «Il gas era un'altra filiera». → proposte 1, 3, 8 e 11.
- **Ridondanze nate dal giro.**
  - La produzione continua del 2 luglio è detta cinque volte nei primi mille parole: «per circa cinque ore, senza interruzione»; «di continuo»; «una produzione che non si interrompeva»; «le gocce non si fermarono per circa cinque ore»; «Ne uscì, in laboratorio, una produzione continua». → proposta 10.
  - Su Clara Immerwahr, dopo «concludono che le fonti coeve non permettono di ridurre il suicidio a un solo movente» e l'elenco dei fattori, che comprende «anche la guerra», seguono: «La guerra, dunque, non la escludono. Un movente solo, quelle carte non lo danno, e non c'è ragione di proporne un altro.» → proposta 9.
  - Nel paragrafo sui costi le avvertenze sono quattro: «nel suo insieme, non un solo processo»; «due conti che non misurano la stessa cosa»; «da ogni settore e non solo dai campi»; «e il danno non viene solo dai fertilizzanti». L'ultima ripete la terza. → proposta 14.
  - «Le statistiche più recenti contano un'altra cosa, l'azoto contenuto, e le loro cifre non si mettono in fila con questa.» È un'avvertenza su cifre che il corpo del testo non dà più. → proposta 13.
  - «in fabbrica» torna tre volte in quattro frasi nel secondo paragrafo di «L'azoto». → proposta 19, facoltativa.
- **«Stesso».** Le forme sono sedici, contro le quattordici di prima. Sono nuove «nasce dalla stessa cosa che lo rende utile» e «due conti che non misurano la stessa cosa», nello stesso paragrafo. Restano le due «stesse mani» e il doppio «lo stesso» delle ultime due frasi («la tenne lo stesso»; «lo stesso Hahn»). → proposte 4, 14 e 18.
- **Frasi che restano, e per la sostanza:** «Carl Bosch non vide l'ammoniaca.»; «Ripeterlo in un impianto era un'altra cosa, e lo fecero altri.»; «In fabbrica il processo lo avevano portato Bosch e Mittasch; a Haber spettava un compenso per ogni chilo che ne usciva.»; «Le carte scritte vicino ai fatti dicono meno.»; «L'uso per uccidere fu una decisione delle SS.»

### 4.3 Integrità documentale

- **Karlsruhe** resta dentro C10 e C31: presenti, assente, pressione, catalizzatore, durata, il gocciolare, e nessuna reazione dei presenti. La spiegazione del ricircolo è un «come funzionava», non una scena.
- **Ypres** non ha la nube, solo i dati.
- **Clara Immerwahr.** La sezione ora distingue tre gruppi di carte: «Ci sono lettere di Clara […]. Ci sono le lettere di altri […]. E ci sono le carte che mancano». Separa anche la conclusione di Friedrich e Hoffmann dal quadro di fattori che propongono, come aveva chiesto il cricchetto. Il contenuto delle lettere di Clara non è detto, ma il registro non lo dà.
- **La catena dello Zyklon** rispetta le guardie: lo sterminio non è raccontato e non c'è una parte personale di Haber nella Degesch dopo il 1920. Il brevetto è datato rispetto al suo ritiro.
- **La famiglia e Auschwitz.** È la guardia che il giro ha indebolito. Prima il paragrafo delle dimissioni del 1933 stava fra l'ultimo anello e la famiglia. Ora il testo dice «e poi lo adottarono ad Auschwitz-Birkenau. […] Nel 1946 Bruno Tesch fu processato e giustiziato per aver fornito il gas alle SS.», poi il titolo «La commemorazione», poi Hermann e, due frasi dopo, «fra loro Hildegard, figlia della sorellastra Frieda Glücksmann, ad Auschwitz». La struttura validata vuole che il testo non dica e non lasci intendere che i parenti morirono con lo Zyklon B. C30 non dice come morirono, e il frammento d'indice del capitolo lo vieta agli altri capitoli. Il testo non lo afferma, ma lo suggerisce con l'accostamento. → proposta 2.
- **Il controfattuale** resta aperto: «Non dicono chi sarebbe arrivato alla sintesi, né quando.»

### 4.4 Lettore

- **Spiegato bene, e nuovo:** perché il ciclo produce di continuo; che i processi in fabbrica esistevano ma erano piccoli; chi era Sackur; che cos'era la Degesch; che tipo di legame unisce Ypres e lo Zyklon B; quando finisce la vita di Haber rispetto al 1941.
- **Da sistemare:**
  - «È la «circolazione del gas» di cui parla la lettera del 3 luglio»: nel corpo del testo la lettera non usa mai quella formula, che si legge solo nella nota 2. Il lettore che non legge le note la riconosce come una parafrasi, e regge. Non propongo modifiche.
  - «due processi diversi»: senza i nomi, che ora sono in nota, il lettore sa che sono due ma non che cosa facessero. Va bene così: il paragrafo ne usa solo il limite.

### 4.5 Contributo e collaboratori

- **Le Rossignol** guadagna: «Il lavoro di Karlsruhe doveva molto anche alle capacità di costruttore di Le Rossignol». La prima iterazione del cricchetto, però, aveva notato che il passo di Johnson (p. 137) riguarda l'apparato a 30 atmosfere del 1907-1908. Messa subito dopo le 175 atmosfere del 1909, la frase può far credere che le valvole fossero di quell'apparato. Il piuccheperfetto «le aveva costruite» attenua il rischio, e C10 regge la frase. → proposta 25, per il Researcher.
- **Nernst e Ostwald** restano come prima. → proposta 26.

---

## 5. Checklist editoriale (15 domande)

1. **La forma è adatta al materiale, o si riconosce uno schema?** Adatta. Il parallelo asimmetrico nasce da ciò che il registro ha trovato: Haber c'è all'inizio del pane e ne esce, manca all'inizio del gas e ne diventa il centro. Il nuovo ordine rende leggibile anche la fine dell'uomo. Il cartello «Prima delle due eredità» però mostra l'impalcatura (proposta 1).
2. **La persona viene prima del giudizio?** Sì. Haber compare facendo funzionare un apparato e scrivendo una lettera di lavoro. I giudizi sono dei contemporanei (il Nobel, le proteste) o suoi (la difesa al Reichstag), riferiti dal narratore.
3. **L'ordine segue la rilevanza narrativa o il dossier?** La rilevanza: la scena viene prima del problema, il limite dei concorrenti prima dei loro nomi, la fine della vita prima delle continuazioni.
4. **Racconta la storia o il metodo?** La storia, quasi ovunque. Il metodo si vede in «per sapere che cosa fu suo conta chi c'era e chi no, a ogni passo», «Prima delle due eredità», «In questo filo», «Il gas era un'altra filiera» e «non c'è ragione di proporne un altro» (proposte 8, 1, 11, 3 e 9).
5. **Le frasi che restano nascono dalla sostanza o dall'effetto?** Dalla sostanza (4.2). L'ultima frase è un fatto, ma «lo stesso Hahn» la spinge verso l'effetto (proposta 18).
6. **Antitesi, paradossi, metafore o chiusure ripetute?**
   - Nel capitolo: «stesso» sedici volte; le «stesse mani» due volte; l'antitesi esplicativa «Non un colpo riuscito una volta, dunque, ma…», che si aggiunge a «Ne uscì […] Non ne uscì ancora un'industria» e alle due frasi dell'osmio (proposte 10 e 17).
   - Rispetto al registro narrativo: l'attacco sull'assenza è l'eco giustificata del capitolo 6. «Haber era morto da più di sette anni» la ripete, e il registro chiede che non torni in un terzo capitolo. «bisogna tornare al 29 gennaio 1935» riprende i cartelli con «bisogna» del capitolo 1: è un caso isolato e accettabile.
   - La chiusura resta diversa da quelle dei capitoli 1 e 6.
7. **Che cosa è ridondante?** La glossa sulle due citazioni della lettera (proposta 10); la coda su Clara (proposta 9); l'avvertenza sulle statistiche recenti (proposta 13); l'ultima avvertenza sui costi (proposta 14); «Il gas era un'altra filiera» prima di «Il gas, poi.» (proposta 3); «che Haber aveva diretto dal 1911 al 1933», già detto in «Lo avrebbe diretto fino al 1933» (proposta 20, facoltativa); «quanto poco ci fosse da prendere» due volte (proposta 12).
8. **L'incertezza dichiarata è proporzionata?** Quasi sempre: la resa del 1909, la forbice di Ypres, i motivi di Clara, il 40-48% come stima di modelli. Diventa ostentata nella coda su Clara e nel paragrafo sui costi (proposte 9 e 14).
9. **Le conclusioni sono proporzionate alle prove?** Sì, con le eccezioni della sezione 3. La più nuova è «Era azoto per le munizioni». La più vecchia, «non passarono per le stesse mani», contraddice anche le royalties di cui parla il capitolo.
10. **Ogni scena resta dentro ciò che sappiamo?** Sì (4.3). L'eccezione non è una scena ma un accostamento: la famiglia dopo Auschwitz (proposta 2).
11. **Appartiene allo stesso libro senza essere intercambiabile?** Sì: stesso rigore, forma propria, titoli e note come prescrive la STYLE_BIBLE.
12. **La fine è naturale o è una sintesi imposta?** Naturale: un atto di memoria compiuto da altri, sotto un regime che aveva respinto l'uomo. La appesantisce solo «lo stesso Hahn».
13. **Le persone sono individui o strumenti della tesi?** Individui: Clara Immerwahr chimica, allieva di Abegg; Le Rossignol con la sua quota e le sue valvole; Mittasch alla prova e alle 20.000 prove; Sackur con il suo nome e la sua morte; Hahn nei reparti e alla commemorazione. Nernst resta il caso debole (proposta 26).
14. **Se la ricerca ha contraddetto l'ipotesi iniziale, il capitolo ne tiene conto?** Sì: l'iniziativa della guerra chimica, il grado di Haber a Ypres, la resa di 80-90 g/h scartata, il movente di Clara, la data di Leuna, il boicottaggio del Nobel caduto, Peters tolto dallo Zyklon B. Il punto su Smil 2001 potrebbe riaprire la questione delle rese (proposta 6).
15. **Che cosa si può tagliare senza perdere nulla?**
    - «Prima delle due eredità, la fine dell'uomo.» (proposta 1);
    - «Il gas era un'altra filiera.» (proposta 3);
    - «Non un colpo riuscito una volta, dunque, ma una produzione che non si interrompeva e una prova che si poteva rifare.» (proposta 10);
    - «La guerra, dunque, non la escludono. Un movente solo, quelle carte non lo danno, e non c'è ragione di proporne un altro.» (proposta 9);
    - «Le statistiche più recenti contano un'altra cosa, l'azoto contenuto, e le loro cifre non si mettono in fila con questa.» (proposta 13);
    - «e il danno non viene solo dai fertilizzanti» (proposta 14);
    - la seconda metà della terza frase del terzo paragrafo (proposta 8);
    - «È quello, e non l'osmio, il catalizzatore del processo industriale.» (proposta 17).

---

## 6. Proposte per l'autore

Il testo è chiuso dal cricchetto e non l'ho modificato. Ogni proposta riporta la citazione esatta, la formulazione proposta e il motivo. Quelle segnate **[Researcher]** richiedono prima un claim nuovo o corretto in `evidence_chapter_13.yaml`; le altre usano solo ciò che il registro già contiene, oppure tolgono. Fra parentesi, il numero della proposta dell'11 dicembre mattina quando la ripropongo. Ogni paragrafo modificato va riverificato dalla revisione avversariale.

### A. Accuratezza e integrità

**Proposta 1 — § Il pane senza di lui, primo paragrafo: la fine dell'uomo** (nuova; assorbe le vecchie 4 e 7)
- Testo: «Prima delle due eredità, la fine dell'uomo. Il 30 aprile 1933, dopo le leggi razziali, Haber mandò le sue dimissioni al ministro Bernhard Rust e a Max Planck: si rifiutava di licenziare i collaboratori ebrei. Riparò a Cambridge. Morì a Basilea il 29 gennaio 1934. Dalla liquidazione del 1923 la sintesi dell'ammoniaca non passava più per lui. Saltiamo allora gli ottant'anni che separano Leuna dalla fine del Novecento.»
- Proposta:
  - togliere «Prima delle due eredità, la fine dell'uomo.»;
  - spostare il resto, come ultimo paragrafo di «Il premio, la difesa, l'oro» (dopo l'oro dal mare), nella forma: «Il 30 aprile 1933, dopo le prime leggi antiebraiche del regime, Haber mandò le sue dimissioni al ministro Bernhard Rust e a Max Planck: si rifiutava di licenziare i collaboratori ebrei. Riparò a Cambridge. Morì a Basilea il 29 gennaio 1934.»;
  - aprire «Il pane senza di lui» con: «Dalla liquidazione del 1923 la sintesi dell'ammoniaca non passava più per i contratti di Haber. Saltiamo allora gli ottant'anni che separano Leuna dalla fine del Novecento.»;
  - se l'autore lo ritiene utile, cambiare il titolo della sezione che riceve il paragrafo (per esempio «Il premio, la difesa, l'esilio»).
- Motivo:
  - «Le due eredità» mette sullo stesso piano il pane e la catena che arriva allo Zyklon B, e chiama la seconda eredità di Haber. È la fusione che PRD § 7 e la struttura validata vietano («la vicinanza del primo anello del Zyklon non è responsabilità per l'ultimo»), e che la sezione «Gli anelli» smonta subito dopo. La frase inoltre annuncia l'architettura del capitolo.
  - Spostato, il paragrafo prosegue la cronologia (1920-1926, poi 1933, poi 1934) e lascia la fine della vita prima delle due continuazioni, come chiedeva il lettore (R-02).
  - Lo stesso passaggio corregge due formule. «Le leggi razziali», per un lettore italiano, sono quelle del 1938, o quelle di Norimberga del 1935, cioè successive alle dimissioni. «Non passava più per lui» contrasta con il posto nel consiglio della BASF del 1923 (nota 11).

**Proposta 2 — § La commemorazione, primo paragrafo: la famiglia dopo Auschwitz** (nuova)
- Testo: «Hermann Haber, il figlio, visse in Francia negli anni Trenta. […] fra loro Hildegard, figlia della sorellastra Frieda Glücksmann, ad Auschwitz, e Dieter Freyhahn, figlio della sorellastra Else, a Dachau. Hermann si tolse la vita nel novembre 1946, a Watertown, nello Stato di New York.»
- Proposta: spostare l'intero paragrafo, così com'è, subito dopo quello delle dimissioni e della morte nella sua nuova posizione (proposta 1). «La commemorazione» resta con il solo paragrafo finale, che comincia con «Dopo la guerra l'istituto di Dahlem». Se la proposta 1 non è accolta, il paragrafo va comunque spostato dopo quello della morte di Haber, dovunque esso stia, e non deve seguire direttamente «Gli anelli».
- Motivo: prima di questo giro le dimissioni del 1933 stavano fra l'ultimo anello e la famiglia. Spostandole, il giro ha messo «e poi lo adottarono ad Auschwitz-Birkenau» a due frasi da «Hildegard […] ad Auschwitz». C30 non dice come morirono i parenti, e la struttura validata chiede che il testo non lo dica né lo lasci intendere. Accanto alla morte del padre, la storia di Hermann e dei parenti appartiene al tronco della persona, e la chiusa resta sulla memoria fatta da altri.

**Proposta 3 — § Salnitro e cloro, paragrafo sull'azoto, ultime due frasi** (nuova)
- Testo: «Era azoto per le munizioni, cresciuto con i prestiti e le garanzie dello Stato. Il gas era un'altra filiera.»
- Proposta: «Era cresciuto per le munizioni, con i prestiti e le garanzie dello Stato.»
- Motivo: C13 documenta lo scopo degli accordi (i nitrati per gli esplosivi) e il totale prodotto. Non documenta che tutte le 105.000 tonnellate del 1917-1918 andassero alle munizioni, e la frase lo afferma. «Il gas era un'altra filiera» ripete la frase d'apertura della sezione e anticipa «Il gas, poi.», che segue subito.

**Proposta 4 — § Salnitro e cloro, prima frase** (già 1)
- Testo: «Negli anni della guerra il pane e il gas attraversarono gli stessi mesi e gli stessi bisogni dello Stato tedesco, ma non passarono per le stesse mani.»
- Proposta: «Negli anni della guerra il pane e il gas servirono agli stessi bisogni dello Stato tedesco, negli stessi mesi.»
- Motivo: la negazione esclude un ruolo di Haber che C13 non esclude. La revisione avversariale del 10 dicembre (A-03) lo riferisce da Friedrich e James, pp. 29-30. La contraddice anche il capitolo: dal 1913 al 1919 a Haber spettava un compenso per ogni chilo di ammoniaca, anche per quella che diventava nitrati. Ciò che è documentato lo dice già la frase «Fu Carl Bosch […] a stringere con lo Stato l'accordo». Cade anche la seconda delle «stesse mani».

**Proposta 5 — § Il comitato e le bombole, prima frase** (già 2)
- Testo: «Nel settembre 1914, quando l'Alto Comando tedesco cominciò a cercare negli agenti chimici un'arma per la guerra di trincea, Haber non c'era.»
- Proposta: «Nel settembre 1914 l'Alto Comando tedesco cominciò a cercare negli agenti chimici un'arma per la guerra di trincea.»
- Motivo: la frase dopo dice con esattezza ciò che il registro attesta, «un comitato di cui Haber non faceva parte». La formula larga rischia di essere falsa se nel 1914 Haber era già consulente del ministero della Guerra. In più ripete l'attacco sull'assenza, che il registro narrativo chiede di non moltiplicare.

**Proposta 6 — Apertura, secondo paragrafo, e nota 3: le rese del 2 luglio** (nuova) [Researcher]
- Testo: «Quanta ammoniaca, nel passo che se ne conosce, non lo dice: le cifre di resa che circolano per quel giorno vengono da altrove.[^3]» e, in nota 3, «Smil riferisce le cinque ore di produzione continua, Johnson (pp. 151-152) le gocce di liquido per diverse ore; nessuno dei due dà per quel giorno una cifra oraria.»
- Proposta, subito: «Quanta ammoniaca, quel passo non lo dice.[^3]», e in nota 3 «Smil, nel 1999, riferisce…».
- Proposta, dopo la verifica: se il Researcher conferma che *Enriching the Earth* (2001) cita la lettera con la resa di 2 cm³ al minuto, aggiornare C31 e riscrivere la nota 3. Dovrà dire che la lettera, nella versione più lunga pubblicata da Smil nel 2001, dà circa 2 cm³ al minuto, e che i «circa 125 millilitri» l'ora vengono di lì.
- Motivo: la rilettura avversariale della prima iterazione del cricchetto riferisce quella citazione più ampia. Due cm³ al minuto fanno 120 millilitri l'ora, cioè la cifra che la nota 3 attribuisce ad «Alcune sintesi più recenti». Se il dato è esatto, «nel passo che se ne conosce» (i passi noti sarebbero due) e «vengono da altrove» (una cifra verrebbe dalla lettera stessa) sono sbagliati. La formulazione proposta subito è vera in ogni caso.

**Proposta 7 — § Breslavia, Karlsruhe, Dahlem: Sackur** [Researcher] (completa la vecchia 14)
- Testo: «lì, nel dicembre 1914, un'esplosione uccise il chimico Otto Sackur.»
- Proposta: nessun cambiamento al testo. Aggiungere al registro un claim, oppure estendere C04: «Il 17 dicembre 1914 un'esplosione nel laboratorio del KWI di Dahlem uccise il chimico Otto Sackur (Friedrich e James 2017, p. 31).» Nello stesso claim si può registrare la casa della famiglia a Dahlem (Friedrich e Hoffmann 2017, p. 54).
- Motivo: la struttura validata metteva questo fatto fra quelli «nel dossier, ma non nel registro», da non usare prima di registrarlo. Il cricchetto l'ha riscontrato sulla fonte, ed è esatto. Il registro deve seguire il testo, anche perché il frammento d'indice ora lo dà per spiegato.

### B. Il metodo che si vede e le ridondanze

**Proposta 8 — Apertura, terzo paragrafo** (già 8, con la 6)
- Testo: «Il pane e il gas passano per la stessa persona, ma non sempre per le stesse mani, e per sapere che cosa fu suo conta chi c'era e chi no, a ogni passo. Il 2 luglio 1909 mancava l'uomo che avrebbe dato il secondo nome al processo.»
- Proposta: «Al momento della riuscita, a Karlsruhe, mancava l'uomo che avrebbe dato il secondo nome al processo.»
- Motivo: la frase tolta enuncia il metodo del libro (PRD § 4.1: la distinzione «non deve essere annunciata»; STYLE_BIBLE: «Il metodo si applica, non si racconta») e usa il titolo come formula. «Il 2 luglio 1909 mancava» contrasta con il primo paragrafo, dove quel giorno Bosch era venuto ed era ripartito.

**Proposta 9 — § 1° e 2 maggio 1915, ultime due frasi** (già 9, ampliata)
- Testo: «La guerra, dunque, non la escludono. Un movente solo, quelle carte non lo danno, e non c'è ragione di proporne un altro.»
- Proposta: togliere le due frasi. La sezione si chiude su «…e anche la guerra, con le perversioni della guerra chimica.»
- Motivo:
  - la conclusione di Friedrich e Hoffmann è riferita due frasi prima («non permettono di ridurre il suicidio a un solo movente»), e la guerra è appena stata nominata nell'elenco («e anche la guerra»);
  - «dunque» trae una conclusione già scritta;
  - «non c'è ragione di proporne un altro» è il narratore che commenta la propria prudenza.

  La sezione finirebbe sulla guerra, senza farne il movente: è dentro un elenco di cause.

**Proposta 10 — Apertura, secondo paragrafo** (nuova)
- Testo: «Non un colpo riuscito una volta, dunque, ma una produzione che non si interrompeva e una prova che si poteva rifare.»
- Proposta: togliere la frase.
- Motivo: le due citazioni appena lette («prodotto ammoniaca liquida di continuo»; «l'esperimento poteva essere ripetuto») dicono la stessa cosa. La continuità è detta anche nel primo paragrafo e due volte in «L'azoto», dove il giro l'ha legata alle gocce come chiedeva il lettore (R-05). È un'antitesi esplicativa in più.

**Proposta 11 — § Salnitro e cloro, paragrafo sul gas** (già 10)
- Testo: «La decisione non fu sua. In questo filo Haber organizzò e diresse la parte tecnica e scientifica; l'impiego restava ai comandi, e almeno una volta andò contro il suo parere.»
- Proposta: «La decisione non fu sua. Haber organizzò e diresse la parte tecnica e scientifica; l'impiego restava ai comandi.»
- Motivo: «In questo filo» nomina l'impalcatura del capitolo. «Almeno una volta andò contro il suo parere» ripete la frase precedente.

**Proposta 12 — § L'azoto, terzo paragrafo** (già 12)
- Testo: «Il rivale più vicino, però, lavorava sulla stessa reazione di Haber, e la loro disputa mostra quanto poco ci fosse da prendere.»
- Proposta: «Il rivale più vicino, però, lavorava sulla stessa reazione di Haber.»
- Motivo: il paragrafo successivo si apre con «In quelle condizioni c'era ben poco da prendere», cioè la stessa idea con le stesse parole, quattro frasi dopo e dove pesa di più, dopo le cifre.

**Proposta 13 — § Il pane senza di lui, secondo paragrafo** (nuova)
- Testo: «Il mondo produceva allora circa 130 milioni di tonnellate l'anno di ammoniaca, e l'80% andava ai fertilizzanti. Le statistiche più recenti contano un'altra cosa, l'azoto contenuto, e le loro cifre non si mettono in fila con questa.[^28] È la scala dell'industria.»
- Proposta: «Il mondo produceva allora circa 130 milioni di tonnellate l'anno di ammoniaca, e l'80% andava ai fertilizzanti.[^28] È la scala dell'industria.»
- Motivo: la frase avverte il lettore di non confrontare cifre che il corpo del testo non gli dà più. La nota 28 le dà e spiega già le unità. Senza la frase, «È la scala dell'industria» torna a riferirsi senza ambiguità ai 130 milioni.

**Proposta 14 — § Il pane senza di lui, paragrafo sui costi** (già 5, nella forma nuova)
- Testo: «L'azoto di sintesi ha anche un costo, e nasce dalla stessa cosa che lo rende utile.» e «Non è il bilancio del processo Haber-Bosch: sono cifre europee, del 2011, e il danno non viene solo dai fertilizzanti.»
- Proposta: «L'azoto di sintesi ha anche un costo.» e «Non è il bilancio del processo Haber-Bosch: sono cifre europee, del 2011.»
- Motivo: la frase seguente mostra già perché il costo nasce da ciò che rende utile l'azoto («nutre i campi; quando si disperde, danneggia l'ambiente e la salute»). «Il danno non viene solo dai fertilizzanti» ripete «da ogni settore e non solo dai campi», due frasi prima. Si tolgono due delle quattro avvertenze e una delle due «stessa cosa» del paragrafo.

**Proposta 15 — § Il premio, la difesa, l'oro** (già 13)
- Testo: «Che cosa pensasse del gas dopo la guerra, Haber lo disse in pubblico.»
- Proposta: «Dopo la guerra Haber parlò del gas in pubblico.»
- Motivo: le fonti (C20) attestano ciò che disse, non ciò che pensava.

**Proposta 16 — § Il premio, la difesa, l'oro, primo paragrafo** (già 3)
- Testo: «La scelta suscitò costernazione e le proteste di scienziati francesi e britannici, e ne seguì un isolamento accademico all'estero che durò a lungo.»
- Proposta: «La scelta suscitò costernazione e le proteste di scienziati francesi e britannici, e all'estero Haber rimase a lungo isolato negli ambienti accademici.»
- Motivo: C24 accosta le proteste e l'isolamento; «ne seguì» fa del premio la causa dell'isolamento.

**Proposta 17 — § Dall'osmio al ferro** (già 17)
- Testo: «È quello, e non l'osmio, il catalizzatore del processo industriale.»
- Proposta: togliere la frase.
- Motivo: la frase seguente dice la stessa cosa con un'antitesi più ampia («Il reattore, l'idrogeno e il ferro non sono l'apparato di Haber e Le Rossignol ingrandito»).

**Proposta 18 — § La commemorazione, ultima frase** (già 18)
- Testo: «Il discorso lo pronunciò Otto Hahn, lo stesso Hahn che era stato fra gli scienziati dei reparti speciali del gas.»
- Proposta: «Il discorso lo pronunciò Otto Hahn, che durante la guerra era stato fra gli scienziati dei reparti speciali del gas.»
- Motivo: il fatto accostato resta. Cade la sottolineatura, che segue di una frase «Planck la tenne lo stesso» ed è la sedicesima forma di «stesso». «Durante la guerra» non mette Hahn sul campo il 22 aprile.

**Proposta 19 — § L'azoto, secondo paragrafo** (nuova, facoltativa)
- Testo: «la sintesi diretta dell'ammoniaca, la strada che poi fu quella di Haber, in fabbrica non c'era ancora arrivata.»
- Proposta: «la sintesi diretta dell'ammoniaca, la strada che poi fu quella di Haber, non c'era ancora arrivata.»
- Motivo: «in fabbrica» compare tre volte in quattro frasi («si fissava già in fabbrica», «in fabbrica non c'era ancora arrivata», «In fabbrica, intanto»). Il «ci» basta a riprenderlo.

**Proposta 20 — § La commemorazione, ultimo paragrafo** (nuova, facoltativa)
- Testo: «Dopo la guerra l'istituto di Dahlem, che Haber aveva diretto dal 1911 al 1933, prese il suo nome»
- Proposta: «Dopo la guerra l'istituto di Dahlem prese il suo nome»
- Motivo: «Lo avrebbe diretto fino al 1933» è già nella sezione biografica. Se l'autore vuole un richiamo per chi legge solo la fine, basta «l'istituto che aveva diretto».

**Proposta 21 — § Breslavia, Karlsruhe, Dahlem** (già 11, facoltativa)
- Testo: «Sul perché, non proveremo a indovinare.»
- Proposta: togliere la frase.
- Motivo: il narratore annuncia la propria prudenza. Nel registro orale di Barbero si può tenere.

**Proposta 22 — § Il comitato e le bombole** (già 19, facoltativa)
- Testo: «secondo gli storici Bretislav Friedrich e Jeremiah James»
- Proposta: «secondo Bretislav Friedrich e Jeremiah James»
- Motivo: Friedrich è un chimico fisico che studia anche la storia della scienza.

**Proposta 23 — Nota 15** (già 24, minima)
- Testo: «pp. 25-27, in particolare p. 26.»
- Proposta: «pp. 25-27, in particolare p. 26, e p. 40 per le granate francesi dell'agosto 1914.»
- Motivo: nota A-03 della rilettura avversariale.

### C. Da far registrare al Researcher prima di scrivere

**Proposta 24 — § Salnitro e cloro: Haber e i nitrati nel 1914** [Researcher] (già 20)
- Proposta: verificare in Friedrich e James (2017, pp. 29-30) il ruolo di Haber come consulente del ministero della Guerra sulla crisi del salnitro nel 1914. Se il dato è confermato, aggiungere prima di «Fu Carl Bosch» una frase come: «Haber, consulente del ministero della Guerra dall'agosto 1914, fu fra i chimici interpellati sulla crisi del salnitro.»
- Motivo: completa le proposte 3 e 4. Misurare quanto Haber fosse lontano dal pane in guerra è proprio ciò che il capitolo fa.

**Proposta 25 — § L'azoto: Le Rossignol** [Researcher] (già 21, residua)
- Testo: «Il lavoro di Karlsruhe doveva molto anche alle capacità di costruttore di Le Rossignol: le valvole a spillo per dosare i gas le aveva costruite lui, da zero.»
- Proposta: far precisare a C10 a quale apparato si riferisca Johnson (p. 137). Se si tratta dell'apparato a 30 atmosfere del 1907-1908, come annotava la prima iterazione del cricchetto, scrivere: «le valvole a spillo per dosare i gas, già per le misure del 1908, le aveva costruite lui, da zero». Facoltativo: la testimonianza tarda di Le Rossignol sulla divisione del lavoro (la teoria a Haber, la tecnica a lui), data come suo ricordo.
- Motivo: messa subito dopo le 175 atmosfere del 1909, la frase può far credere che le valvole fossero di quell'apparato.

**Proposta 26 — § L'azoto: Nernst e Ostwald** [Researcher] (già 22)
- Proposta: dopo «Nel 1908 Haber e Le Rossignol rifecero le misure e confermarono le proprie.», una o due frasi. I primi dati di Haber, del 1905, erano troppo alti, e fu la polemica con Nernst a riportarlo sul problema e verso le alte pressioni. Accanto a Le Chatelier, Ostwald: la domanda di brevetto del 1900 per la sintesi su ferro, e Carl Bosch, giovane chimico della BASF, che mostrò che quei risultati erano falsati.
- Motivo: Nernst esiste solo come rivale con un contratto, e Ostwald manca. Il PRD (§ 4.1) chiede i contemporanei «con i loro nomi», e Ostwald farebbe entrare Bosch nella storia prima della sua assenza del 2 luglio 1909.

**Proposta 27 — § Gli anelli e § La commemorazione: due verifiche** [Researcher] (già 23)
- Testo: «Bruno Tesch, che dal 1915 al marzo 1920 aveva lavorato nell'istituto come assistente personale di Haber» e «Dieter Freyhahn».
- Proposta: confermare se Tesch fu assistente personale per tutto il periodo o solo alla fine; controllare la grafia *Freyhahn* / *Freyhan*.
- Motivo: il cricchetto le aveva segnalate come non bloccanti, e restano aperte.

---

## 7. Miglioramenti prioritari

1. **Proposte 1 e 2:** togliere «le due eredità» e ricollocare la fine dell'uomo e la famiglia, così che i parenti morti nella Shoah non seguano direttamente lo Zyklon B ad Auschwitz. Sono i due difetti nati in questo giro, e toccano PRD § 7 e una guardia della struttura.
2. **Proposte 3, 4 e 5:** «Era azoto per le munizioni», «non passarono per le stesse mani», «Haber non c'era»: tre frasi che dicono più del registro.
3. **Proposta 6 [Researcher]:** chiudere il punto su Smil 2001 e intanto togliere «nel passo che se ne conosce» e «vengono da altrove».
4. **Proposte 8, 9, 10, 13 e 14:** il metodo enunciato nel terzo paragrafo e le ridondanze aggiunte dal giro (la continuità, la coda su Clara, l'avvertenza sulle statistiche, i caveat sui costi).
5. **Proposta 7 [Researcher]:** registrare Sackur.
6. **Proposte 24-26 [Researcher]:** Haber e i nitrati nel 1914, Le Rossignol, Nernst e Ostwald. Sono il guadagno maggiore per il contributo del capitolo al libro.
7. Le altre quando si torna sul capitolo.

A margine, per il Book-level Reviewer: `NARRATIVE_LEDGER.md` descrive ancora la versione precedente a questo giro. Cita «La promessa del salnitro fu stretta da Bosch.», «Quanta ammoniaca, in quel passo, non lo dice.» e una sezione finale che «va dal 1933 al dopoguerra». Nessuna di queste cose è più vera: le dimissioni e la morte ora aprono «Il pane senza di lui», e «La commemorazione» si apre su Hermann. Il registro va aggiornato anche per le nuove ricorrenze:
- «bisogna tornare», che è il cartello del capitolo 1;
- le sedici forme di «stesso»;
- l'antitesi esplicativa «Non un colpo riuscito una volta, dunque, ma…».

Il frammento per `chapter_index.md` che consegno con questa revisione è già allineato al testo attuale.

---

## 8. Verdetto

**PASS: 50/60** (narrative_structure 8, language_voice 8, factual_accuracy 9, reader_alignment 9, concreteness_integrity 8, originality_contribution 8). Tutti i minimi sono rispettati.

Il testo è approvato così com'è. Rispetto al registro non contiene errori di data, di cifra o di attribuzione. Il giro del lettore lo ha reso più facile da seguire proprio nei punti tecnici, senza perdere rigore.

Il litmus test è superato:
- **La persona.** Il lettore capisce chi era Haber: il chimico di Karlsruhe che con Le Rossignol fece funzionare il ciclo, l'uomo dei contratti con la BASF, il direttore di Dahlem che propose il cloro e diresse Ypres, che si difese al Reichstag e nel 1933 si rifiutò di licenziare i collaboratori.
- **Che cosa è suo e che cosa di altri.** Del pane, la prova di laboratorio è sua e di Le Rossignol; il resto è di Bosch, di Mittasch, della BASF e dello Stato. Del gas, la forma letale è sua; l'avvio è dell'Alto Comando e l'iprite fu decisa dai comandi, contro il suo parere. Lo Zyklon B è della Degesch, il suo uso per uccidere è delle SS.
- **Quanto si può sapere.** La resa del 1909, i morti di Ypres, i motivi di Clara Immerwahr, le stime del 40-48%.

Il capitolo non gli spiega queste distinzioni come metodo, salvo una frase del terzo paragrafo e il nuovo cartello «Prima delle due eredità».

Le proposte della sezione 6 restano all'autore. Consiglio di adottare le prime sei (1-6) prima della pubblicazione: la 1 e la 2 correggono ciò che questo giro ha spostato, la 3, la 4 e la 5 tolgono affermazioni che il registro non sostiene, la 6 mette al riparo il secondo paragrafo da una fonte che potrebbe smentirlo.

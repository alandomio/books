# Capitolo 13 — Struttura validata: «Haber. Il pane e il gas»

**Stato struttura:** RESEARCH_VALIDATED

**Core question (PRD.md § 4, invariata):** Come lo stesso chimico rende possibile nutrire metà dell'umanità e inaugura la guerra chimica, e che cosa della sintesi dell'ammoniaca appartiene a Bosch e alla BASF?
**Come il capitolo può rispondere, sul dossier:**
- **«Rende possibile nutrire metà dell'umanità»: sì, ma la frase va smontata, non ripetuta.** Il 48% del 2008 è una stima modellistica di Erisman e colleghi sulla popolazione che i fertilizzanti azotati di sintesi permettono di nutrire (C15, `ricostruzione`). Riguarda un prodotto industriale e agricolo, non una persona. Fra la dimostrazione di Haber (C10) e quel numero ci sono Bosch, Mittasch, la BASF, lo Stato in guerra e un secolo di industria (C11-C14).
- **«Inaugura la guerra chimica»: no, nella forma assoluta; sì, per la guerra chimica letale a nube.** L'iniziativa tedesca di usare agenti chimici partì dall'Alto Comando (Bauer, Falkenhayn) nel settembre 1914, con un comitato senza Haber, e gli irritanti erano già stati usati da francesi e tedeschi (C17). Il passo al cloro letale rilasciato da bombole fu una proposta di Haber, che convinse i comandanti nelle Fiandre (C17) e diresse sul campo l'attacco del 22 aprile 1915 (C18).
- **«Che cosa appartiene a Bosch e alla BASF»: il registro risponde bene.** Il reattore a doppia parete e l'idrogeno da gas d'acqua sono di Bosch; il catalizzatore industriale al ferro è di Mittasch, dopo oltre 20.000 prove; l'impianto di Oppau è della BASF (C11, C12). Il catalizzatore della dimostrazione era l'osmio (C10): il processo industriale non è l'apparato di Karlsruhe ingrandito.

**Audience tag:** [ALL]
**Target indicativo:** circa 6.500 parole
**Base di prova:** `dossier_chapter_13.md` ed `evidence_chapter_13.yaml` della prima esecuzione del Researcher (10 dicembre 2026). Il registro conta C01-C32, tutti `verificato`. Tre sono `ricostruzione` (C15, C31, C32), uno porta l'etichetta `tradizione` per la parte sul movente (C23). Quattro hanno confidenza media: la massima e la famiglia (C22, C30) e i due conflitti numerici (C31, C32).
**Architettura:** confermata, narrazione parallela; il registro le dà una forma che l'ipotesi non prevedeva (vedi «Architettura validata»): Haber esce presto dal filo del pane ed entra tardi in quello del gas.

## Pre-flight checks

- **Registro narrativo.** `NARRATIVE_LEDGER.md` non ha ancora capitoli approvati. Gli altri due capitoli pilota sono scritti (`chapter_1.md`, `chapter_6.md`), e questo sarà letto accanto a loro:
  - il capitolo 1 apre su un documento di Stato datato (l'editto Qing del 2 settembre 1905), risale all'indietro e chiude sulla registrazione della morte nel *Zuozhuan*, con una frase sul grado di certezza;
  - il capitolo 6 apre su un documento giudiziario datato (la sentenza di Strasburgo del 12 dicembre 1439), procede in avanti con un tratto a forbice e chiude sul disaccordo degli storici.

  Entrambi cominciano con data e luogo nella prima frase, ed entrambi chiudono su una frase che riguarda ciò che si può sapere. Questo capitolo apre su una scena e chiude su un atto di memoria compiuto da altre persone (vedi «Architettura validata»).
- **Glossario.** `NARRATIVE_GLOSSARY.md` contiene solo voci del capitolo 1 (*ru*, *junzi*, Quattro Libri). Nessun conflitto. `chapter_index.md` non esiste.
- **Capitolo 6.** Il suo tratto parallelo (1457-1468) è locale e mostra un uomo che si assottiglia nei documenti. Qui il parallelo regge tutto il capitolo e riguarda due conseguenze della stessa persona: la differenza è di natura, e il Book-level Reviewer la trova scritta qui.
- **Sovrapposizioni.**
  - L'energia e il vapore sono del capitolo 9 (Watt). Qui l'industria è chimica e alimentare; i costi energetici entrano solo come limite dei processi concorrenti (C08).
  - La Shoah è del capitolo 14 (Hitler). Il Zyklon B entra solo come ultimo anello tecnico (C27), e la famiglia di Haber solo con ciò che C30 registra. Nessun racconto dello sterminio.
  - Il laboratorio come luogo è del capitolo 12 (Pasteur). Qui il luogo nuovo è l'impianto (Oppau, Leuna) e l'istituto messo al servizio dell'esercito (C19).
- **Fonti web.** Il corpus del notebook (prefisso `C13 - `, undici fonti) non bastava. Il Researcher ha integrato dal web e lo dichiara:
  - i nomi della madre e delle sorellastre (C01, da schede biografiche e genealogiche);
  - il termine *Salpeterversprechen* e il mese di avvio di Leuna (C13);
  - il numero del *Pionierregiment 35* e le divisioni colpite a Ypres (C18);
  - il Protocollo di Ginevra (C21);
  - Degesch, Heerdt, Tesch e Peters (C26) e l'uso delle SS (C27, dall'USHMM);
  - la lettera a Rust (C28) e la commemorazione del 1935 (C29, schede della Max-Planck-Gesellschaft);
  - la famiglia nella Shoah e la morte di Hermann Haber (C30, solo fonti terziarie);
  - gli studi di Friedrich e Hoffmann su Clara Immerwahr (C23), le *Fünf Vorträge* (C20), Erisman e altri (C15), l'USGS (C14).

  La revisione avversariale potrebbe non riuscire ad aprire queste fonti. Il Writer dà questi dati con il nome dell'istituzione o dello studioso quando reggono un'interpretazione, e non costruisce su C30 nessun passaggio decisivo.
- **Regola delle affermazioni negative** (`ralph.sh`, 9 dicembre 2026). Una frase del tipo «nessuna fonte dice…» nomina le fonti controllate, prese dal claim, e dice solo che quelle tacciono. Qui valgono tre casi:
  - **C23:** che le fonti coeve non provino il suicidio per protesta è la conclusione di Friedrich e Hoffmann (2016, 2017), costruita su lettere coeve di Lise Meitner, Edith Hahn e familiari (C23, `independence`). Il testo la dà come loro conclusione;
  - **C10 e C31:** la lettera del 3 luglio 1909 non dà una resa in grammi. Il testo può dirlo della lettera, che cita; non scrive che «nessuna fonte» dà la cifra;
  - **C26:** il registro non dice se Haber avesse una parte personale nella Degesch, né se Heerdt, Tesch o Peters avessero lavorato nel suo istituto. Il testo non afferma e non esclude legami personali: dà gli anelli che C26 registra, con i loro nomi.

## Revisione dopo la ricerca

Che cosa cambia rispetto a `chapter_13_struttura.md` (SCAFFOLDED), che resta intatta come registro delle ipotesi.

### Sul filo del gas
1. **L'iniziativa non fu di Haber; il cloro letale sì.** L'ipotesi lasciava aperta la questione e tendeva a «fu lui a convincere lo Stato». Il registro separa due passi (C17):
   - nel settembre 1914 l'Alto Comando (Max Bauer, Erich von Falkenhayn) avviò il ricorso ad agenti chimici con un comitato che non includeva Haber; gli irritanti erano già stati usati dai francesi (agosto 1914) e dai tedeschi a Neuve-Chapelle e presso Łódź;
   - falliti gli irritanti, Haber propose il cloro letale rilasciato da bombole e convinse i comandanti nelle Fiandre, contro lo scetticismo iniziale di Falkenhayn.

   La linea dell'origine si sdoppia: lontana da Haber per l'idea di usare la chimica in trincea, vicinissima per la forma che aprì la guerra chimica letale.
2. **Il controllo non fu totale.** L'iprite fu usata per la prima volta dai tedeschi il 13 luglio 1917, nonostante Haber si fosse opposto a Ludendorff temendo la risposta alleata (C19). L'ipotesi («molto il gas fino al 1918») va precisata: Haber organizzò e diresse la parte tecnica e scientifica; la decisione d'impiego restava ai comandi.
3. **A Ypres Haber non era capitano.** Fu promosso capitano dopo l'attacco (C18). L'immagine dell'apertura 3 dell'ipotesi («in uniforme da capitano») cade.
4. **Hahn, Franck, Hertz, e anche Geiger,** sono nel registro come scienziati dei reparti speciali poi diventati *Pionierregiment 35* (C18). Il registro non dice che fossero sul campo il 22 aprile, né che li avesse reclutati Haber (lo dice solo il dossier): il testo non scrive né l'una né l'altra cosa.
5. **Le vittime di Ypres:** la forbice è confermata e precisata. Circa 1.000 morti e 5.000 feriti per Friedrich e James, «centinaia» di morti per Johnson, fino a circa 5.000 nei primi resoconti alleati riportati da Britannica (C32). Il perché della divergenza che il registro consente: mancano conteggi primari univoci delle prime ore (C32, `limitations`).
6. **La proporzione è documentata:** circa 90.000 morti e 1,3 milioni di feriti da gas in tutta la guerra, su almeno 10 milioni di caduti militari, meno dell'1% (C19).
7. **La diffusione del gas agli altri belligeranti non è nel registro.** L'ipotesi diceva «adottato da tutte le parti dopo Ypres». Il registro ha solo il precedente francese degli irritanti (C17), il timore di Haber per la risposta alleata (C19) e i totali di guerra (C19). Il testo non racconta attacchi alleati con il gas (vedi «Punti contesi e materiale da non usare»).
8. **La massima va corretta.** La forma dell'ipotesi («in tempo di pace lo scienziato appartiene al mondo…») non è nel registro. Il registro dà *«Im Frieden der Menschheit, im Kriege dem Vaterland»*, che Haber riferiva all'atteggiamento di Archimede, secondo Friedrich e James che rinviano a Haber (1920) e a Hoffmann (2014); confidenza media, occasione esatta ignota (C22).
9. **La difesa del dopoguerra è documentata:** davanti alla commissione del Reichstag (1920-1923) e nelle *Fünf Vorträge* (1924) Haber non mostrò pentimento, scaricò su Falkenhayn la responsabilità giuridica e difese il gas come arma psicologicamente efficace e più umana dell'artiglieria (C20). Il Protocollo di Ginevra del 17 giugno 1925 è confermato, in vigore dall'8 febbraio 1928, senza divieto di produzione e stoccaggio (C21).

### Sul filo del pane
10. **La resa «80-90 grammi l'ora» cade.** La lettera del 3 luglio 1909 parla di ammoniaca liquida prodotta di continuo per circa cinque ore; le rese orarie riportate dopo variano (C31). Il testo non dà una resa come dato.
11. **La fonte della scena non è «il racconto di Le Rossignol».** Il registro dà la lettera di Haber del 3 luglio 1909 (che nomina Mittasch), Johnson (2022) e Smil (1999), che attestano Kranz e la partenza di Bosch dopo il cedimento del bullone (C10, `limitations`).
12. **I contratti precedono la dimostrazione.** Haber firmò con la BASF il 6 marzo 1908 (C09): Mittasch e Kranz erano a Karlsruhe come uomini di un'impresa che aveva già i diritti. Il controllo del pane passò alla BASF prima che il processo funzionasse.
13. **Le Rossignol: la parte economica è documentata, quella tecnica no.** Haber gli riconobbe il 40% dei profitti tecnici (C09: l'ipotesi lo dava «da verificare»). Fece con Haber le misure del 1908 (C07) e la prova del 1909 (C10). Che abbia progettato e costruito le parti ad alta pressione e le valvole è solo nel dossier: non si usa.
14. **Osmio in laboratorio, ferro in fabbrica.** La dimostrazione usò l'osmio (C10); il catalizzatore industriale al ferro, attivato con allumina e alcali, è di Mittasch, dopo oltre 20.000 prove su 20-24 forni (C11). Il reattore a doppia parete con i *Bosch holes* e l'idrogeno da gas d'acqua sono di Bosch (C11). L'ipotesi lo prevedeva; il registro lo rende concreto.
15. **Le Chatelier e i processi concorrenti, corretti nei dettagli.** Le Chatelier tentò nel 1901 (fino a 100 bar e 600 °C su ferro); un'esplosione distrusse l'apparato; il brevetto francese del 1903 poggiava su dati errati (C06). Frank-Caro produceva dal 1905, Birkeland-Eyde dal 1904; nel 1913 fissavano il 3% e il 2% del consumo mondiale di azoto, vincolati all'energia idroelettrica (C08).
16. **La polemica con Nernst è più grave di una disputa sulle costanti.** Nernst attaccò i dati di Haber al congresso della Società Bunsen del maggio 1907 avendo già dal settembre 1906 un contratto segreto con Griesheim-Elektron; nel 1908 Haber e Le Rossignol confermarono le proprie misure (C07).
17. **La guerra incrocia il pane nel processo, non nelle mani di Haber.** Il blocco del 1914, il *Salpeterversprechen* con Bosch (35 milioni di marchi di prestiti statali), Leuna (cantiere dal maggio 1916, produzione dall'aprile 1917) e le 105.000 tonnellate annue di azoto del 1917-1918, circa il 40% del totale tedesco, sono documentati (C13). Il registro non dà a Haber una parte personale nel programma dei nitrati, e non contiene il claim che l'ammoniaca di sintesi abbia permesso alla Germania di continuare o prolungare la guerra: il testo non lo scrive.
18. **La diffusione dopo il 1918 e dopo il 1945, e la «rivoluzione verde», non sono nel registro.** Il registro dà gli estremi: Oppau e Leuna (C12, C13), poi la produzione di fine anni Novanta e del 2021-2024 (C14). Il secolo in mezzo non si racconta.
19. **Smil 2001 (*Enriching the Earth*) non è nel registro.** Le fonti sono Smil 1999 (*Nature* e Hignett Lecture), Erisman e altri 2008, Ritchie 2017 (C15). Le stime sono tre: circa 40% (1999), 44% (2000), 48% (2008).
20. **I costi ambientali hanno ora fonte e perimetro:** Sutton e van Grinsven (2011), per l'UE-27 (C16). Il raddoppio della fissazione di azoto reattivo è attribuito all'attività umana nel suo insieme, non al solo processo.

### Sul tronco comune e sulla catena
21. **Clara Immerwahr: ipotesi confermata.** Documentati: le lettere d'addio del 1° maggio, lo sparo del 2 maggio 1915 nel giardino di casa con la pistola di servizio di Haber, il ritrovamento da parte del figlio Hermann, la partenza di Haber il 3 maggio per il fronte orientale (C23). Il movente come protesta contro il gas è tradizione tarda (von Leitner 1993) che Friedrich e Hoffmann giudicano non provata dalle fonti coeve; i motivi non sono determinabili (C23). La «rinuncia alla carriera» dell'ipotesi non è nel registro (C03, `limitations`).
22. **Il Nobel:** assegnato nel novembre 1919, con costernazione e proteste di scienziati francesi e britannici e un isolamento accademico durevole all'estero (C24). Il boicottaggio della cerimonia (ipotesi, «da verificare») non è confermato: cade.
23. **L'oro dal mare è documentato con il suo scopo:** 1920-1926, per pagare le riparazioni; il fallimento lo depresse profondamente secondo la biografia della Fondazione Nobel (C25). L'ipotesi dava le motivazioni come tradizione: lo scopo è documentato da quella fonte, lo stato d'animo va dato come suo giudizio.
24. **La catena del Zyklon è confermata e accorciata in un punto.** Il KWI lavorò con la Degesch al fumigante Zyklon A (1917-1920); Walter Heerdt (brevetto 1926), Bruno Tesch e Gerhard Peters, chimici della Degesch, svilupparono il Zyklon B per la disinfestazione (C26). Le SS lo usarono per uccidere dal settembre 1941, ad Auschwitz I (C27): non «dal 1941-1942». Haber era morto dal gennaio 1934 (C28). Il legame fra il suo istituto e la Degesch è istituzionale e documentato (C26): l'anello è più vicino di quanto l'ipotesi supponesse.
25. **Il 1933 ha una data e un rifiuto:** il 30 aprile 1933 Haber mandò le dimissioni a Rust e a Planck, rifiutando di licenziare i collaboratori ebrei (C28). L'esenzione per il servizio al fronte e il contenuto della lettera sono solo nel dossier.
26. **La memoria è più ricca dell'ipotesi.** Oltre alla commemorazione del 29 gennaio 1935 alla Harnack-Haus, voluta da Planck contro il divieto del ministero, con il discorso di Otto Hahn, il registro dà l'intitolazione dell'istituto di Dahlem a Haber dopo la guerra, su iniziativa di Max von Laue (C29).
27. **La famiglia:** discendenti della famiglia allargata, fra cui il ramo della sorellastra Frieda Glücksmann, morirono ad Auschwitz e a Dachau; Hermann Haber, emigrato negli Stati Uniti nel 1935, si uccise nel novembre 1946 (C30). Confidenza media, solo fonti terziarie, nessun nome individuale delle vittime. Il registro non dice come morirono i parenti nei campi.
28. **Cade dall'ipotesi** «l'istituto di Dahlem come centro della chimica fisica mondiale negli anni Venti»: nessun claim lo sostiene.

### Sul disegno
29. **Architettura:** confermata la narrazione parallela, con una forma nuova: Haber è presente all'inizio del filo del pane e ne esce (contratti 1908, prova 1909, liquidazione 1923); è assente all'inizio del filo del gas ed entra con la scelta decisiva (settembre 1914 senza di lui, aprile 1915 al centro). Entrambi i fili proseguono dopo di lui in mani altrui.
30. **Apertura:** resta la scena di Karlsruhe (opzione 1 dell'ipotesi), con le fonti corrette. L'opzione 3 (le due date accostate) non è ammessa; l'opzione 2 (la lettera come documento d'apertura) neppure, per varietà (vedi «Architettura validata»).
31. **Beat:** da sette a dieci, più brevi. Clara Immerwahr ha un beat proprio e non è più la coda di quello su Ypres. Il filo del pane arriva al presente prima della catena del Zyklon, e il capitolo chiude sulla memoria (vedi «Architettura validata»).
32. **NUF:** i fattuali passano da due a tre e portano i claim id; il NUF di comprensione sull'attribuzione si separa da quello su contributo causale e responsabilità; il NUF tecnico si limita a ciò che il registro spiega.

## Esito delle ipotesi

Le etichette H1-H5 sono quelle che il Researcher ha dato alle ipotesi della struttura nel registro (`supports_hypotheses`, `challenges_hypotheses`).

### H1 — Due conseguenze opposte nello stesso uomo
**FINDING: sostenuta, con due correzioni.** Lo stesso Haber fece funzionare la sintesi in laboratorio (C09, C10) e propose, diresse sul campo, organizzò e difese la guerra chimica letale (C17-C20). Le correzioni:
- l'iniziativa chimica tedesca nacque prima di lui e senza di lui (C17);
- sul pane la sua presenza si ferma presto: la scala, l'impianto e il mondo appartengono ad altri (C11-C15).

Non è «una persona su due lati opposti della linea nello stesso decennio» come formula: è una persona la cui parte cresce in un filo mentre cala nell'altro, negli stessi anni (1909-1918).

### H2 — Per il pane la linea passa lontano da Haber
**FINDING: sostenuta per realizzazione, diffusione, controllo e conseguenze; non per l'origine della prova di laboratorio.**
- La dimostrazione del 1909 è sua e di Le Rossignol (C07, C10). Era necessaria: nessun claim dice che altri l'avessero ottenuta.
- Il processo industriale è un altro oggetto: reattore, idrogeno, catalizzatore al ferro, impianti (C11-C13).
- Il controllo era ceduto alla BASF dal marzo 1908 (C09).
- Il 48% è un risultato modellato sui fertilizzanti di sintesi (C15).
- Il controfattuale («senza Haber sarebbe arrivato comunque?») non si risolve sul registro: altri tentavano la via diretta (Le Chatelier, C06; Nernst con il suo contratto, C07) e i processi concorrenti esistevano ma erano piccoli e vincolati all'energia (C08). Nessun claim dice che cosa sarebbe accaduto senza di lui.

### H3 — Per il gas la linea passa vicinissima a Haber
**FINDING: sostenuta per la guerra chimica letale, corretta per l'origine e per il controllo.**
- Vicinissima: la proposta del cloro da bombole e la persuasione dei comandanti (C17), la direzione tecnica sul campo a Ypres (C18), l'istituto militarizzato con 10 dipartimenti e 1.500-2.000 addetti, il fosgene (C19), la difesa pubblica nel dopoguerra (C20).
- Più lontana: l'avvio della guerra chimica (OHL, C17) e la decisione sull'iprite, presa contro il suo parere (C19).

### H4 — Per il Zyklon B la linea torna lontana
**FINDING: sostenuta per l'uso, attenuata per lo sviluppo.**
- L'uso per uccidere è delle SS, dal settembre 1941, sette anni dopo la morte di Haber (C27, C28). Qui la linea è lontanissima.
- Lo sviluppo passa per il suo istituto: il KWI lavorò con la Degesch al Zyklon A (C26). Il Zyklon B è dei chimici della Degesch (C26). Il registro non dice quale fosse la parte personale di Haber nei rapporti con la Degesch.

Il capitolo dà gli anelli uno per uno e rifiuta di collassarli in una colpa, come l'ipotesi chiedeva; ma il primo anello non è lontano.

### H5 — Clara Immerwahr: tradizione contro documenti coevi
**FINDING: sostenuta.** I fatti dal 1° al 3 maggio 1915 sono documentati; il movente politico è tradizione tarda; i motivi non si possono determinare (C23). Clara Immerwahr è anche la prima donna dottore in chimica a Breslavia (C03): il capitolo la presenta come chimica prima che come moglie.

### Ipotesi sulle sei dimensioni (dalla struttura SCAFFOLDED)
- **Origine:** confermata per il pane (C05-C08); corretta per il gas (C17).
- **Realizzazione:** confermata per il pane (C11-C13); per il gas confermata quanto all'istituto e ai reparti (C18, C19), mentre il ruolo dell'industria chimica nella produzione dei gas non è nel registro.
- **Diffusione:** per il pane il registro dà solo gli estremi (C12-C14); per il gas non documenta l'adozione da parte degli altri belligeranti.
- **Controllo:** confermata per il pane (C09) e per il Zyklon B (C27, C28); corretta per il gas (C19).
- **Conseguenze:** confermata, con le cifre (C13-C16, C19, C21, C32).
- **Memoria:** confermata e arricchita (C23, C24, C29); la «lunga ambivalenza tedesca» non è nel registro come tale.

### Punti contesi della struttura
1. «Haber nutre metà dell'umanità»: corretto in C15, con il numero dato come stima di un modello sui fertilizzanti.
2. Bosch: confermato (C11, C12, C13).
3. Le Rossignol: confermato per la quota (C09) e la collaborazione (C07, C10); il suo contributo tecnico specifico resta non attribuibile sul registro.
4. Alternative coeve: dati confermati (C08); il controfattuale resta aperto.
5. Clara Immerwahr: confermato (C23).
6. Ypres: forbice confermata (C32); la precedenza francese con gli irritanti è confermata (C17).
7. Haber e il Zyklon: confermato (C26, C27), con l'anello del KWI più vicino del previsto.
8. Il Nobel: proteste confermate, boicottaggio non confermato (C24).

## La linea, dimensione per dimensione (FINDING)

Qualitativa, senza punteggi. Sono categorie di analisi, non sezioni della prosa: la posizione emerge dall'ordine dei fatti, non da un paragrafo che la dichiara.

| Dimensione | Il pane (sintesi dell'ammoniaca) | Il gas (guerra chimica 1914-1918) | La catena del Zyklon |
|---|---|---|---|
| **Origine** | Condivisa e competitiva. Il problema lo pone Crookes (C05); la via diretta l'hanno già tentata Le Chatelier (C06) e Nernst (C07); esistono processi concorrenti (C08). Di Haber, con Le Rossignol: le misure confermate nel 1908 e la prova a ciclo continuo del 1909 (C07, C10), dopo il libro del 1905 (C02). | Sdoppiata. L'idea di usare agenti chimici è dell'OHL, senza Haber (C17); i precedenti con irritanti sono francesi e tedeschi (C17). La forma letale (cloro da bombole) è una proposta di Haber (C17). | Vicina: il KWI di Haber lavora con la Degesch al Zyklon A (C26). |
| **Realizzazione** | Lontana. Bosch (reattore, idrogeno), Mittasch (catalizzatore al ferro), BASF (Oppau 1913), Stato e BASF in guerra (Leuna) (C11-C13). | Vicinissima. Direzione tecnica sul campo a Ypres, con reparti speciali di pionieri e scienziati (C18); istituto militarizzato (C19). | Lontana. Il Zyklon B è dei chimici della Degesch Heerdt, Tesch, Peters (C26). |
| **Diffusione** | Lontana, e quasi tutta fuori dal registro: dagli impianti tedeschi (C12, C13) alla produzione mondiale di fine Novecento e del 2021-2024 (C14), senza la storia in mezzo. | Non documentata oltre la Germania: precedente francese degli irritanti (C17), timore della risposta alleata (C19), totali di guerra (C19). | Commerciale, per la disinfestazione (C26). |
| **Controllo** | Ceduto dal 6 marzo 1908 per contratto; royalties convertite nel 1913, liquidate nel 1923 con un posto nel consiglio della BASF (C09); in guerra, prestiti dello Stato a Bosch (C13). | Condiviso con i comandi. Haber organizza e dirige la parte tecnica (C18, C19); l'iniziativa è dell'OHL (C17); l'iprite è impiegata contro il suo parere (C19). | Nessuno. L'uso delle SS dal settembre 1941 (C27) viene dopo la morte di Haber (C28). |
| **Conseguenze** | Collettive. Munizioni tedesche (C13), circa 40-48% della popolazione mondiale nutrita secondo i modelli (C15), costi ambientali dell'azoto reattivo (C16). | A Ypres, dirette: da circa 1.000 a circa 5.000 morti secondo le fonti (C32). Nella guerra: circa 90.000 morti e 1,3 milioni di feriti, meno dell'1% dei caduti militari (C19). Dopo: il Protocollo di Ginevra (C21). | L'ultimo anello è lo sterminio: materia del capitolo 14, qui solo nominato (C27). |
| **Memoria** | Il Nobel 1918 a Haber per la sintesi (C24); la lezione Nobel di Bosch del 1932 (fonte di C11); il nome doppio del processo. | Le proteste contro il Nobel (C24); l'autodifesa (C20); la massima riferita ad Archimede (C22). | Nessun claim sulla memoria pubblica della catena. |

**Il tronco comune** non è una dimensione ma lega i tre fili: la conversione (C02), l'istituto di Dahlem (C04), la morte di Clara Immerwahr (C23), il rifiuto del 1933 (C28), la commemorazione del 1935 e l'intitolazione dell'istituto (C29). La memoria della persona è fatta da altri: Planck, Hahn, von Laue (C29); von Leitner, Friedrich e Hoffmann per Clara (C23).

**Che cosa ne risulta.** Due linee che si muovono in direzioni opposte negli stessi anni: nel pane la parte di Haber si restringe dopo il 1909, nel gas si allarga dopo il settembre 1914. Il capitolo lo mostra con l'ordine dei fatti. Non conclude con un bilancio fra le due, e non trasforma la vicinanza del primo anello del Zyklon in una responsabilità per l'ultimo (PRD § 7).

## Grado di certezza e regola d'attribuzione

- **Documentato:** C01-C14, C16-C22, C24-C30 e i fatti dal 1° al 3 maggio 1915 in C23.
  - Primarie nel registro: la lettera del 3 luglio 1909, nella resa inglese citata da Smil (C10); le lezioni Nobel di Haber (1920) e di Bosch (1932) (C06-C08, C10, C11); le *Fünf Vorträge* (C20); il testo del Protocollo di Ginevra (C21); FAO e USGS (C14).
  - Confidenza media: la massima (C22), la famiglia nella Shoah e la morte di Hermann (C30). Il testo le dà con la fonte o con un «secondo».
- **Ricostruzione:** la quota della popolazione nutrita, stima di modelli (C15); la resa oraria della prova del 1909 (C31); i morti di Ypres (C32).
- **Tradizione:** il suicidio di Clara Immerwahr come protesta contro il gas (C23).

**Regola d'attribuzione per il Writer.** Dove un claim viene da una sola fonte o da fonti terziarie e regge un'interpretazione, il testo nomina chi lo dice:
- Johnson per i contratti e la quota di Le Rossignol (C09);
- Friedrich e James per l'iniziativa dell'OHL e la proposta di Haber (C17), per la massima (C22) e per il parere contrario all'iprite (C19);
- Friedrich e Hoffmann per Clara (C23);
- la Fondazione Nobel per lo stato d'animo dopo l'oro dal mare (C25);
- Erisman e colleghi, e Smil, per le quote di popolazione (C15);
- Sutton e van Grinsven per i costi (C16).

Il grado di certezza si rende visibile dove cambia ciò che il lettore capisce (la resa del 1909, Ypres, Clara, il 48%), non a ogni frase.

## Architettura validata

**Confermata: narrazione parallela (il pane e il gas)** (BOOK_ARCHITECTURE.md). Il registro la sostiene meglio dell'ipotesi, perché le dà una forma precisa:
- **nel filo del pane Haber c'è all'inizio e poi ne esce.** Firma con la BASF nel 1908 (C09), fa funzionare la prova nel 1909 (C10); da lì il processo è di Bosch, Mittasch, della BASF e dello Stato (C11-C13), e il suo legame si riduce a royalties, liquidate nel 1923 (C09);
- **nel filo del gas Haber all'inizio non c'è e poi ne diventa il centro.** Il comitato dell'OHL del settembre 1914 è senza di lui (C17); dall'inverno 1914-1915 la proposta del cloro, Ypres, l'istituto militarizzato e la difesa fino al 1923 sono suoi (C17-C20).

I due fili si incrociano negli stessi mesi del 1914-1915 (blocco e *Salpeterversprechen*, C13; OHL e Ypres, C17, C18) e in un solo giudizio, il Nobel del 1919 (C24). Entrambi continuano dopo di lui in mani altrui: il pane fino ai numeri del 2008-2024 (C14, C15), il gas fino alla Degesch e alle SS (C26, C27). Nessuno dei due è epilogo dell'altro.

**Il tronco comune** (la persona) entra a tratti: le origini e la carriera (C01-C04), la morte di Clara Immerwahr (C23), il 1933-1934 (C28), la memoria (C29). Non è un terzo filo con lo stesso peso: è ciò che tiene insieme i due.

**Struttura temporale: parallela, nel complesso in avanti.**
- La scena d'apertura (1909) precede di qualche anno ciò che la spiega (1868-1908): un solo passo indietro, dopo la scena.
- Dal 1909 al 1919 i due fili si alternano con le loro date.
- Dopo il Nobel il pane salta al presente, perché Haber ne è uscito; poi il capitolo torna agli anni Venti per l'ultimo tratto del gas, che arriva al 1941 e al 1946, e chiude con la memoria del dopoguerra.

Il salto in avanti del pane e il ritorno agli anni Venti sono la forma della linea, non un espediente: ciascun filo va fin dove arriva, con i suoi tempi. È diverso dal capitolo 1 (all'indietro) e dal capitolo 6 (in avanti, con un tratto a forbice).

**Scala.** Un giorno (2 luglio 1909) e un pomeriggio (22 aprile 1915) come punti fermi; una vita (1868-1934); un secolo di industria in un beat di numeri. Lo spazio maggiore va al decennio 1909-1919.

**Apertura: la scena di Karlsruhe, 2 luglio 1909** (C10, C31, C09). Nel laboratorio ci sono Haber, Le Rossignol e due uomini della BASF, Mittasch e Kranz. L'apparato a ciclo continuo, a circa 175 atmosfere e con un catalizzatore di osmio, produce ammoniaca liquida di continuo per circa cinque ore. Carl Bosch era venuto anche lui, ma il cedimento di un bullone ha ritardato la prova di ore, ed è ripartito prima della riuscita. Il giorno dopo Haber scrive alla BASF; la lettera nomina Mittasch e non dà una resa in grammi.
- **Perché contiene il problema:** nella stanza c'è già il nome che il processo porterà accanto a quello di Haber, ed è il nome dell'assente; c'è il collaboratore che avrà il 40% (C09); c'è l'impresa che ha i diritti da sedici mesi (C09); c'è un catalizzatore che la fabbrica non userà (C10, C11).
- **Perché una scena e non un documento.** I capitoli 1 e 6 aprono su un atto datato (un editto, una sentenza). Qui il documento (la lettera) è la fonte della scena, ma ciò che il lettore vede per primo sono persone e un apparato. La prima frase non ripete l'attacco con data e luogo dei capitoli 1 e 6: data e luogo arrivano, ma non come formula d'ingresso.
- **Che cosa la scena non contiene:** l'aspetto della stanza, l'altezza dell'apparato, gesti, parole, reazioni dei presenti, il tempo atmosferico, la resa oraria. «Gocciolare» e «gocce» sono ammessi (C31 attesta il gocciolamento continuo); la frase della lettera si cita nella resa di Smil, dichiarandolo.
- **Non ammesse:**
  - le due date accostate (Karlsruhe 1909, Ypres 1915): il contrasto arriverebbe prima dei fatti, come formula; e la metà di Ypres, nel registro, ha ore, bombole e tonnellate ma nessun elemento visivo, quindi inviterebbe a inventare la nube;
  - la lettera del 3 luglio come documento d'apertura: sarebbe il terzo capitolo pilota su tre ad aprire su un atto scritto datato;
  - Crookes a Bristol (1898): un discorso, quindi ancora un documento, e aprirebbe sul problema invece che sulle persone.

**Chiusura: la memoria fatta da altri** (C29, preferita).
- Il 29 gennaio 1935, un anno dopo la morte, Planck tiene la commemorazione alla Harnack-Haus contro il divieto del ministero di Rust, con un discorso di Otto Hahn. Hahn è lo stesso scienziato che il beat 5 ha nominato fra quelli dei reparti speciali del gas (C18): il testo può accostare i due fatti, senza commento e senza attribuire motivi.
- Dopo la guerra l'istituto di Dahlem prende il nome di Haber, su iniziativa di Max von Laue (C29). È lo stesso istituto che il lettore ha visto militarizzato (C19) e al lavoro con la Degesch (C26). Il testo non sottolinea l'accostamento.

È una chiusura su altre persone e su un atto di memoria: diversa dal capitolo 1 (la morte e una frase sul grado di certezza) e dal capitolo 6 (il disaccordo degli storici). Il capitolo 6 ha un paragrafo sui monumenti a Gutenberg, ma non vi chiude, e lì la memoria è un'attribuzione contesa; qui è un atto compiuto da colleghi sotto un regime che aveva respinto l'uomo.
- **Perché il pane non chiude.** Messo dopo la catena del Zyklon e la famiglia, il 48% suonerebbe come un riscatto; messa dopo il pane, la catena suonerebbe come una condanna. Chiudere sulla memoria lascia entrambi i fili interi.
- **Alternativa ammessa:** invertire i beat 9 e 10 e chiudere sul pane, con un fatto datato (la produzione mondiale del 2023 secondo l'USGS, C14), a tre condizioni:
  - il beat del pane contiene i suoi costi (C16) prima della fine;
  - fra la famiglia (C30) e il pane c'è la memoria (C29), non un passaggio diretto;
  - l'ultima frase non è una frase sul grado di certezza della stima (eco non voluta dei capitoli 1 e 6) né un confronto fra le gocce del 1909 e le tonnellate di oggi.

Nessuna sintesi, nessuna frase memorabile per effetto, nessun riassunto della linea, nessuna domanda retorica finale.

## Beat list validata

Ordine e proporzioni sono quelli che il materiale sostiene. Il Writer può fondere beat contigui, scambiare i beat 2 e 3 o spostare un dettaglio; non aggiunge scene. I tag indicano la dimensione analitica prevalente, non sezioni della prosa; la riga **Filo** dice a quale racconto appartiene il beat. Le funzioni di paragrafo sono strumenti di progetto, non regole. Alternanza: pane / pane / tronco / pane / gas / tronco / incrocio / incrocio / pane / gas e tronco.

### Beat 1 — Chi non c'era (Karlsruhe, 2 luglio 1909)
**Tag:** [ALL] [VITA] — origine, controllo
**Filo:** pane
**Target:** circa 750 parole
**Funzione:** Hook. La prova riesce davanti a chi ne farà un'industria, ma non davanti all'uomo che le darà il nome accanto a quello di Haber.
**Materiale (solo dal registro):**
- La prova (C10): Haber e Robert Le Rossignol fanno funzionare per circa cinque ore l'apparato a ciclo continuo, a circa 175 atmosfere, fra 600 e 900 °C, con un catalizzatore di osmio, e ne esce ammoniaca liquida. Presenti Alwin Mittasch e il capo meccanico Julius Kranz della BASF. Carl Bosch è ripartito prima della riuscita, dopo che il cedimento di un bullone ha ritardato la prova di ore (secondo Johnson e Smil, C10 `limitations`).
- Il gocciolamento continuo (C31).
- La lettera alla BASF del 3 luglio 1909, citata da Smil (C10; testo nel [SHADOW] del dossier): «Yesterday we began operating the large ammonia apparatus with gas circulation in the presence of Dr [Alwin] Mittasch, and were able to run it for about five hours without interruption. During this whole time it functioned correctly and produced liquid ammonia continuously … All parts of the apparatus were tight and functioned well, so it was easy to conclude that the experiment could be repeated.» Si cita in tutto o in parte, in traduzione italiana dichiarata come resa della versione inglese di Smil.
- Perché la BASF è lì: i contratti del 6 marzo 1908 (C09), che si possono anticipare qui o lasciare al beat 4.
**Limiti da rispettare:**
- nessuna resa oraria (C31): la lettera dice «di continuo», non quanto;
- la lettera nomina Mittasch; Kranz e la partenza di Bosch vengono da Johnson e Smil;
- nessuna descrizione dell'apparato oltre a «ciclo continuo», pressione, temperatura e catalizzatore; nessuna parte attribuita a Le Rossignol oltre a quella di aver fatto funzionare la prova con Haber;
- nessun pensiero o reazione di Haber, Le Rossignol, Mittasch, Kranz o Bosch.

### Beat 2 — Il problema e i concorrenti (1898-1909)
**Tag:** [GENERAL] [VITA] [SECONDA VITA] — origine
**Filo:** pane
**Target:** circa 750 parole
**Funzione:** Establish. Perché fissare l'azoto contava, chi ci provava, che cosa servì. Qui il NUF tecnico.
**Materiale:**
- Crookes, discorso presidenziale alla British Association, Bristol, 1898 (C05): la scarsità di azoto fissato minaccia l'approvvigionamento alimentare; la via d'uscita è la fissazione chimica dell'azoto dell'aria. Si possono citare le due frasi del [SHADOW] («England and all civilised nations stand in deadly peril of not having enough to eat»; «It is through the laboratory that starvation may ultimately be turned into plenty»), e nessun'altra. Crookes non indicava ancora un processo praticabile (C05, `limitations`).
- Le Chatelier, 1901 (C06): sintesi diretta tentata fino a 100 bar e 600 °C su ferro; un'esplosione distrugge l'apparato; il brevetto francese del 1903 poggia su dati errati.
- I processi concorrenti già industriali (C08): Frank-Caro, calciocianammide a circa 1100 °C, produzione dal 1905, 24.000 tonnellate di azoto nel 1913 (3% del consumo mondiale); Birkeland-Eyde, arco elettrico a 2000-3000 °C dal 1904, al massimo 16 grammi di azoto per kWh, 15.000 tonnellate nel 1913 (2%). Entrambi vincolati a energia idroelettrica a basso costo.
- Haber e Nernst (C07, C02): il libro di Haber del 1905 (*Thermodynamik technischer Gasreaktionen*); il congresso della Società Bunsen del maggio 1907, dove Nernst attacca i dati di Haber (0,0031% contro 0,0048% di ammoniaca a 1000 °C); il contratto segreto di Nernst con Griesheim-Elektron dal settembre 1906; nel 1908 Haber e Le Rossignol, a 22,35-30 atmosfere, confermano le proprie misure.
- La catena tecnica, solo con ciò che il registro dà: a pressione ordinaria e alta temperatura l'equilibrio lascia pochi millesimi per cento di ammoniaca (C07); con pressione più alta, un catalizzatore e il ciclo continuo il laboratorio ottiene una produzione continua (C07, C10). L'acciaio, l'idrogeno e il catalizzatore industriale sono problemi del beat 4 (C11).
**Limiti e guardie:**
- il controfattuale non si risolve: il testo mette accanto i tentativi altrui (C06, C07) e la piccola scala dei concorrenti (C08), e non dice che cosa sarebbe successo senza Haber;
- il contratto di Nernst si dà come fatto, senza attribuirgli un movente;
- nessuna chimica oltre al registro: niente principio di Le Chatelier, niente triplo legame dell'azoto.

### Beat 3 — Breslavia, Jena, Karlsruhe, Dahlem (1868-1911)
**Tag:** [GENERAL] [VITA] — tronco
**Filo:** tronco comune
**Target:** circa 550 parole
**Funzione:** Ritratto. Chi è l'uomo prima della fama, senza psicologia.
**Materiale:**
- Nato il 9 dicembre 1868 a Breslavia da Siegfried Haber, commerciante di coloranti di famiglia ebraica; la madre Paula muore il 31 dicembre 1868; cresce presso parenti fino alle seconde nozze del padre con Hedwig Hamburger, da cui nascono le sorellastre Else, Helene e Frieda (C01). Frieda servirà nel beat 10 (C30).
- Nel 1892 si converte al cristianesimo, a Jena (C02, da Johnson; la Fondazione Nobel la omette).
- Karlsruhe dal 1894 al 1911: abilitazione 1896, *extraordinarius* 1898, ordinario intorno al 1905-1906 (le fonti differiscono di un anno); il libro del 1905 (C02).
- Clara Immerwahr: dottorato in chimica a Breslavia nel 1900 con Richard Abegg, prima donna a ottenerlo in quell'università; matrimonio nel 1901; il figlio Hermann nasce nel 1902 (C03).
- Nel 1911 Haber è direttore fondatore del Kaiser-Wilhelm-Institut für physikalische Chemie und Elektrochemie a Berlino-Dahlem (C04).
**Limiti:** nessun motivo attribuito alla conversione; nessuna «rinuncia alla carriera» di Clara (C03, `limitations`); nessun giudizio sul carattere di Haber.

### Beat 4 — Dall'osmio al ferro (1909-1913, e il contratto fino al 1923)
**Tag:** [GENERAL] [SECONDA VITA] — realizzazione, controllo
**Filo:** pane
**Target:** circa 650 parole
**Funzione:** Passaggio di scala. Il processo industriale è un altro oggetto, fatto da altri.
**Materiale:**
- Bosch (C11): l'idrogeno rende fragile l'acciaio; il reattore a doppia parete, con una camicia interna e un mantello esterno forato (i *Bosch holes*) per lo sfiato dell'idrogeno; la produzione di idrogeno da gas d'acqua. Fonte primaria: la sua lezione Nobel del 21 maggio 1932.
- Mittasch (C11): oltre 20.000 prove su 20-24 forni, fino al catalizzatore al ferro attivato con allumina e alcali. L'osmio della prova (C10) resta in laboratorio.
- Oppau, 9 settembre 1913: il primo impianto industriale di ammoniaca sintetica; nel 1914 circa 36.000 tonnellate l'anno di solfato d'ammonio, circa 8.000 di azoto (C12).
- Il controllo (C09): due contratti con la BASF il 6 marzo 1908; rinegoziati a fine 1908 (23.000 marchi l'anno per dieci anni, 8.000 marchi per la sintesi diretta, 10% dei profitti netti); convertiti nel 1913 in 1-1,5 pfennig per chilo di ammoniaca; liquidati nel 1923, con l'ingresso di Haber nel consiglio della BASF. A Le Rossignol il 40% dei profitti tecnici, per accordo separato (C09, da Johnson).
**Guardie:**
- Bosch e Mittasch hanno lo spazio dell'ingegnerizzazione, con i loro problemi e le loro soluzioni, non una nota;
- il testo non dice che cosa Haber facesse nel consiglio della BASF: il registro non lo dice;
- i primi tubi scoppiati dopo 80 ore sono solo nel dossier: non si usano.

### Beat 5 — Dal comitato alle bombole (settembre 1914 - 22 aprile 1915)
**Tag:** [ALL] [VITA] — origine, realizzazione, controllo
**Filo:** gas
**Target:** circa 950 parole
**Funzione:** Complicate e Scelta. Haber non c'è all'inizio; poi la forma letale è sua.
**Materiale:**
- L'avvio senza di lui (C17): nel settembre 1914 Max Bauer dell'OHL ed Erich von Falkenhayn avviano il ricorso ad agenti chimici, con un comitato che non comprende Haber. Prima: granate francesi con irritanti nell'agosto 1914; irritanti tedeschi a Neuve-Chapelle e presso Łódź.
- La scelta (C17): falliti gli irritanti non letali, Haber propone il cloro letale rilasciato da bombole e convince i comandanti nelle Fiandre, contro lo scetticismo iniziale di Falkenhayn. È il punto in cui la linea del gas si avvicina alla persona.
- Ypres (C18): il 22 aprile 1915, alle 17 ora di Greenwich, presso Langemarck e Gravenstafel, a nord di Ypres, reparti speciali di pionieri (poi *Pionierregiment 35*) aprono 5.730 bombole e rilasciano circa 150 tonnellate di cloro su un fronte di circa 6 chilometri, sotto la direzione tecnica di Haber, presente sul campo. La nube investe la 45ª divisione francese, algerina, e reparti territoriali francesi; accanto c'è la 1ª divisione canadese. Dopo l'attacco Haber è promosso capitano.
- Gli scienziati dei reparti (C18): fra loro James Franck, Otto Hahn, Gustav Hertz e Hans Geiger. Hahn tornerà nel beat 10.
- I morti (C32): da circa 1.000 (Friedrich e James, con circa 5.000 feriti) a «centinaia» (Johnson) a circa 5.000 nei primi resoconti alleati (Britannica); mancano conteggi primari univoci delle prime ore.
- L'istituto (C04): il KWI di Dahlem, diretto da Haber dal 1911, è il luogo da cui parte il lavoro; la sua militarizzazione è materia del beat 7 (C19).
**Limiti e guardie:**
- nessuna immagine della nube (colore, odore, vento, sintomi), nessun racconto dei soldati colpiti: il registro non li dà;
- nessun «capitano Haber» a Ypres; nessun nome di generale oltre a Falkenhayn e Bauer (C17);
- Franck, Hahn, Hertz e Geiger non vanno messi sul campo il 22 aprile, né presentati come reclutati da Haber;
- il testo non scrive che l'attacco violava le Convenzioni dell'Aia (il registro non lo tratta) e non scrive che fu «il primo uso del gas» senza la precisazione degli irritanti (C17);
- la cifra dei morti si dà come forbice, con i nomi delle fonti.

### Beat 6 — Dal 1° al 3 maggio 1915
**Tag:** [ALL] [VITA] — tronco, memoria
**Filo:** tronco comune
**Target:** circa 350 parole
**Funzione:** Il documento e la lacuna. Un fatto privato, detto con il grado di certezza delle sue fonti.
**Materiale:**
- Il 1° maggio 1915 Clara Immerwahr scrive lettere d'addio; la mattina del 2 maggio si spara nel giardino di casa, a Dahlem, con la pistola di servizio di Haber; la trova il figlio Hermann; il 3 maggio Haber parte per il fronte orientale (C23).
- Chi era (richiamo di C03): la prima donna dottore in chimica a Breslavia.
- La tradizione: dalla biografia di Gerit von Leitner (1993) e dal teatro si è affermata la lettura del suicidio come protesta contro la guerra chimica. Friedrich e Hoffmann (2016, 2017), sulle lettere coeve di Lise Meitner, Edith Hahn e familiari, concludono che le fonti coeve non la provano. I motivi non sono determinabili (C23, `limitations`).
**Guardie:**
- il beat sta al suo posto nella cronologia, dopo Ypres, ma non è la coda del beat 5 e non lo chiude: è un beat a sé, e la vicinanza delle date si dice senza farne un nesso;
- nessuna età di Hermann (C03 dà solo l'anno di nascita), nessun «agonizzante», nessuna festa della sera prima, nessuna frase attribuita a Clara contro il marito o contro il gas, nessun contenuto delle lettere d'addio;
- il testo non sostituisce il movente della tradizione con un altro: l'elenco di cause del dossier (depressione, frustrazione, isolamento, lutti) non è nel claim e non si usa;
- Clara non è uno strumento retorico: non si usa per giudicare Haber.

### Beat 7 — Salnitro e cloro (1914-1918)
**Tag:** [ALL] [SECONDA VITA] — conseguenze, controllo
**Filo:** incrocio dei due fili
**Target:** circa 700 parole
**Funzione:** Convergenza. Gli stessi anni, la stessa guerra, due fili che non passano per le stesse mani.
**Materiale:**
- Il pane in guerra (C13): il blocco britannico del 1914 taglia il salnitro cileno; lo Stato e Bosch stringono il *Salpeterversprechen*, con prestiti statali per 35 milioni di marchi; Leuna, presso Merseburg, cantiere dal maggio 1916, in produzione dall'aprile 1917; nel 1917-1918 il processo dà 105.000 tonnellate l'anno di azoto, circa il 40% del totale tedesco. L'ammoniaca di sintesi serve ai nitrati per gli esplosivi (C13, `narrative_usage`).
- Il gas in guerra (C19): il KWI militarizzato fino a 10 dipartimenti e 1.500-2.000 addetti; il fosgene (18.100 tonnellate prodotte dalla Germania); l'iprite, usata per la prima volta dai tedeschi il 13 luglio 1917, nonostante Haber si fosse opposto a Ludendorff temendo la risposta alleata.
- La proporzione (C19): in tutta la guerra circa 90.000 morti e 1,3 milioni di feriti per il gas, su almeno 10 milioni di caduti militari, meno dell'1%.
**Guardie:**
- il registro non dà a Haber una parte personale nel programma dei nitrati: il testo non la inventa e non scrive «Haber diede alla Germania le munizioni»;
- nessun claim dice che l'ammoniaca di sintesi abbia prolungato la guerra o evitato una resa: il testo dà le cifre e si ferma lì;
- la proporzione dei morti da gas si dà senza attenuare la scelta del beat 5 e senza usarla come assoluzione;
- il contratto non si attribuisce all'OHL (il claim dice lo Stato) e non si data oltre «dopo il blocco del 1914».

### Beat 8 — Il premio, la difesa, l'oro (1919-1926)
**Tag:** [ALL] [VITA] [SECONDA VITA] — memoria, conseguenze
**Filo:** incrocio dei due fili
**Target:** circa 550 parole
**Funzione:** Giudizio dei contemporanei, e dell'uomo su sé stesso.
**Materiale:**
- Il Nobel (C24): assegnato nel novembre 1919, come premio per la chimica del 1918, per la sintesi dell'ammoniaca. Costernazione e proteste di scienziati francesi e britannici; un isolamento accademico durevole all'estero. La lezione Nobel di Haber è del 2 giugno 1920 (data della fonte in C06, C07, C10).
- La massima (C22): *«Im Frieden der Menschheit, im Kriege dem Vaterland»*, «in pace all'umanità, in guerra alla patria», che Haber riferiva all'atteggiamento di Archimede; Friedrich e James la riportano rinviando a Haber (1920) e a Hoffmann (2014). Si dà con il suo contesto, non come motto.
- La difesa (C20): davanti alla commissione d'inchiesta del Reichstag (1920-1923) e nelle *Fünf Vorträge* (1924) Haber non mostra pentimento, scarica su Falkenhayn la responsabilità giuridica, difende il gas come arma psicologicamente efficace e più umana dell'artiglieria.
- Il Protocollo di Ginevra, 17 giugno 1925, in vigore dall'8 febbraio 1928: vieta l'uso in guerra dei gas asfissianti e tossici e dei mezzi batteriologici, non la produzione né lo stoccaggio (C21).
- L'oro dal mare (C25): dal 1920 al 1926, per pagare le riparazioni; il fallimento, secondo la biografia della Fondazione Nobel, lo depresse profondamente.
**Guardie:**
- la tesi di Haber su Falkenhayn si dà come sua difesa, non come conclusione del capitolo: il beat 5 ha già mostrato la sua proposta (C17);
- il testo non scrive che il Protocollo fu una risposta a Haber o a Ypres: lo mette in sequenza;
- niente boicottaggio della cerimonia, niente «criminale di guerra», niente liste di estradizione: non sono nel registro.

### Beat 9 — Il pane senza di lui (1999-2024)
**Tag:** [ALL] [SECONDA VITA] — diffusione, conseguenze, memoria
**Filo:** pane
**Target:** circa 550 parole
**Funzione:** Allargamento. Il filo del pane arriva al presente senza Haber; la sua uscita (1923, C09) lo spiega.
**Materiale:**
- La produzione (C14): circa 130 milioni di tonnellate l'anno di ammoniaca a fine anni Novanta, l'80% per i fertilizzanti (Smil); 152 milioni di tonnellate di azoto contenuto nel 2023 e 150-156 stimate nel 2024 (USGS); nel 2021, 119 milioni di tonnellate di fertilizzanti azotati prodotti, il 56% dei 213 milioni di fertilizzanti inorganici, e 109 usati in agricoltura (FAO).
- Le stime (C15): circa il 40% della popolazione mondiale nel 1999 (Smil), il 44% nel 2000 e il 48% nel 2008 (Erisman e colleghi, ripresi da Ritchie). Sono stime controfattuali costruite su modelli di rese e di fabbisogni proteici, non misure; riguardano i fertilizzanti azotati di sintesi.
- I costi (C16): l'attività umana ha più che raddoppiato la fissazione globale di azoto reattivo; per l'UE-27 i danni ambientali e sanitari delle perdite di azoto reattivo sono stimati in 70-320 miliardi di euro l'anno; in agricoltura i danni stimati (20-150 miliardi) superano i benefici diretti (10-100 miliardi) (Sutton e van Grinsven, 2011).
- Facoltativo: il titolo con cui Smil chiamò il processo, *Detonator of the population explosion* (*Nature*, 1999; fonte di C12 e C14), come sua formula.
**Guardie:**
- il secolo fra Leuna e la fine degli anni Novanta non si racconta: il registro non lo contiene. Il testo può dire che salta, non riempirlo (niente «rivoluzione verde», niente impianti in altri Paesi, niente brevetti dopo Versailles);
- unità: l'ammoniaca lorda di Smil e l'azoto contenuto di FAO e USGS non si confrontano come crescita;
- il 48% non diventa «Haber nutre metà dell'umanità»: è il risultato di un prodotto, e il testo lo dice dicendo che cosa misura;
- i costi riguardano l'UE-27 e il 2011, e il raddoppio riguarda l'attività umana nel suo insieme;
- nessun anno presentato come «oggi» senza la sua data.

### Beat 10 — Gli anelli, la rottura, i nomi (1917 - dopoguerra)
**Tag:** [EXPERT] [SECONDA VITA] [VITA] — origine, controllo, memoria
**Filo:** gas e tronco comune
**Target:** circa 800 parole
**Funzione:** Catena anello per anello; la rottura del 1933; la memoria fatta da altri. Chiusura.
**Materiale, in ordine di data:**
- Il primo anello (C26): il KWI lavora con la Degesch al fumigante cianidrico Zyklon A (1917-1920).
- Il secondo (C26): negli anni Venti i chimici della Degesch Walter Heerdt (brevetto del 1926), Bruno Tesch e Gerhard Peters sviluppano il Zyklon B per la disinfestazione commerciale.
- La rottura (C28): il 30 aprile 1933, dopo le leggi razziali, Haber manda le dimissioni al ministro Bernhard Rust e a Max Planck, rifiutando di licenziare i collaboratori ebrei; ripara a Cambridge; muore a Basilea il 29 gennaio 1934.
- La commemorazione (C29): il 29 gennaio 1935, un anno dopo, Planck la tiene alla Harnack-Haus contro il divieto del ministero di Rust, con il discorso di Otto Hahn.
- L'ultimo anello (C27): nel settembre 1941 le SS provano il Zyklon B per uccidere, ad Auschwitz I, nel Blocco 11, su prigionieri di guerra sovietici e detenuti polacchi; poi lo adottano ad Auschwitz-Birkenau. Bruno Tesch è processato e giustiziato nel 1946 per averlo fornito alle SS.
- La famiglia (C30): discendenti della famiglia allargata, fra cui il ramo della sorellastra Frieda Glücksmann, muoiono ad Auschwitz e a Dachau; il figlio Hermann, emigrato negli Stati Uniti nel 1935, si uccide nel novembre 1946. Confidenza media: «secondo le schede genealogiche» o formula equivalente.
- La chiusura (C29): dopo la guerra l'istituto di Dahlem prende il nome di Haber, su iniziativa di Max von Laue.
**Guardie:**
- tra il primo anello e l'ultimo il testo mette nomi e date, non una frase di sintesi («dal suo istituto ad Auschwitz»);
- C30 e C27 non stanno nello stesso paragrafo, né sono legati da «anche», «tra loro» o simili: il registro non dice come morirono i parenti, e il testo non dice né lascia intendere che morirono con il Zyklon B;
- la morte di Hermann non si lega a quella della madre né si commenta;
- lo sterminio non si racconta (capitolo 14): il Zyklon B nei campi è un anello con data, luogo e chi lo usò;
- nessuna parte personale di Haber nella Degesch, affermata o esclusa (vedi «Pre-flight checks»); il «per aggirare Versailles» di C26 è un movente riferito da fonti terziarie: si omette o si attribuisce;
- C26 colloca il Zyklon A «nel dopoguerra» e insieme fra il 1917 e il 1920: il testo usa solo le date, «fra il 1917 e il 1920»;
- niente esenzione per il servizio al fronte, niente parole della lettera a Rust, niente Rehovot né malattia cardiaca: sono solo nel dossier;
- l'ultima frase è un fatto (la commemorazione o l'intitolazione), senza commento.

## Catene da rendere leggibili

Solo dove il registro le sostiene. Gli anelli non documentati restano visibili come tali.
- **Il pane:** problema posto da Crookes (C05) → tentativi di Le Chatelier e Nernst, processi concorrenti piccoli e costosi in energia (C06-C08) → contratti con la BASF (C09) → prova di laboratorio con l'osmio (C10) → reattore di Bosch e ferro di Mittasch (C11) → Oppau (C12) → blocco, *Salpeterversprechen*, Leuna, nitrati per la guerra (C13) → *[1918-fine anni Novanta: assente dal registro]* → produzione mondiale e fertilizzanti (C14) → quota della popolazione nutrita secondo i modelli (C15), con i suoi costi (C16).
- **Il gas:** iniziativa dell'OHL senza Haber e irritanti (C17) → proposta del cloro da bombole e persuasione dei comandanti (C17) → Ypres sotto la sua direzione tecnica (C18, C32) → istituto militarizzato, fosgene, iprite contro il suo parere (C19) → totali di guerra (C19) → difesa del dopoguerra (C20) → Protocollo di Ginevra (C21).
- **Il Zyklon:** KWI con la Degesch, Zyklon A (C26) → chimici della Degesch, Zyklon B per la disinfestazione (C26) → *[la parte personale di Haber nella Degesch: non nel registro]* → morte di Haber (C28) → SS, settembre 1941 (C27). Il testo non la riduce a «Haber inventò il gas di Auschwitz» e non la scioglie in «Haber non c'entra»: dà gli anelli.
- **Il nome:** Nobel per la sintesi e proteste per il gas (C24) → dimissioni e esilio (C28) → commemorazione proibita (C29) → istituto intitolato (C29).

## Reviewer readiness notes

- **Tension points validati:**
  1. L'uomo che darà il nome al processo accanto a Haber non vede la prova (C10).
  2. Il comitato del settembre 1914 è senza Haber; sette mesi dopo Haber dirige Ypres (C17, C18).
  3. Ypres e la morte di Clara Immerwahr a dieci giorni di distanza, e ciò che le fonti permettono di dirne (C18, C23).
  4. Negli stessi anni, Leuna produce azoto per la guerra mentre l'istituto di Haber produce gas; nel 1917 l'iprite è usata contro il suo parere (C13, C19).
  5. Il Nobel per il pane e le proteste per il gas nello stesso premio (C24).
  6. Otto Hahn nei reparti del gas e sul podio della commemorazione proibita (C18, C29).
- **Guardie di proporzionalità:**
  - il gas causò meno dell'1% dei caduti militari della guerra (C19): il testo lo dice senza attenuare la scelta di Haber;
  - l'iniziativa dell'OHL (C17) non sposta su altri la proposta del cloro, e la proposta del cloro non fa di Haber l'inventore della guerra chimica;
  - la vicinanza del primo anello del Zyklon (C26) non è responsabilità per l'ultimo (C27);
  - la vita privata di Clara Immerwahr non si usa per giudicare Haber;
  - le due linee emergono dove il materiale lo permette, non in un paragrafo finale.

## NUF — Narrative Utility Functions

utility(factual) [BLOCCANTE]: Il filo del pane è dato con date, cifre e fonti. Crookes 1898 (C05); Le Chatelier 1901 e il brevetto del 1903 (C06); la polemica con Nernst del 1907 e le misure del 1908 (C07); Frank-Caro e Birkeland-Eyde con le loro quote del 1913 (C08); i contratti del 6 marzo 1908 e la quota di Le Rossignol (C09); la prova del 2 luglio 1909 con presenti, assente, pressione, catalizzatore, durata e le parole della lettera del 3 luglio, senza una resa oraria data come certa (C10, C31); Bosch e Mittasch (C11); Oppau, 9 settembre 1913 (C12); blocco, *Salpeterversprechen*, Leuna e 105.000 tonnellate (C13); la produzione con anni e unità (C14); le quote di popolazione come stime con autore e anno (C15); i costi con il loro perimetro (C16) → score += 1

utility(factual) [BLOCCANTE]: Il filo del gas è dato con date, cifre e fonti. L'avvio dell'OHL nel settembre 1914, gli irritanti francesi e tedeschi e la proposta di Haber del cloro da bombole (C17); Ypres, 22 aprile 1915, con ora, luogo, bombole, tonnellate, fronte, reparti, divisioni colpite, direzione tecnica di Haber e promozione dopo l'attacco (C18); la forbice dei morti con le sue fonti (C32); l'istituto militarizzato, il fosgene, l'iprite del 13 luglio 1917 contro il parere di Haber e i totali di guerra (C19); la difesa del 1920-1923 (C20); il Protocollo di Ginevra (C21); la massima con il suo contesto (C22); il Nobel e le proteste (C24) → score += 1

utility(factual) [BLOCCANTE]: Il tronco comune e la catena del Zyklon sono dati con date, nomi e limiti. Origini, conversione, Karlsruhe e Dahlem (C01, C02, C04); il dottorato e il matrimonio di Clara Immerwahr (C03); i fatti dal 1° al 3 maggio 1915 distinti dalla tradizione sul movente, con Friedrich e Hoffmann (C23); l'oro dal mare (C25); Zyklon A al KWI con la Degesch, Zyklon B di Heerdt, Tesch e Peters, uso delle SS dal settembre 1941, Tesch giustiziato nel 1946, ciascuno con la sua data (C26, C27); dimissioni del 30 aprile 1933, Cambridge, Basilea (C28); commemorazione del 1935 e intitolazione dell'istituto (C29); la famiglia nei campi e la morte di Hermann, senza nessi che il registro non dà (C30) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire, per ciascun filo e per la catena del Zyklon, chi fece che cosa: che cosa fu di Haber; che cosa di predecessori e rivali (Crookes, Le Chatelier, Nernst, Frank e Caro, Birkeland ed Eyde); di Le Rossignol; di Bosch, Mittasch, Kranz e della BASF; dello Stato e dei comandi (Bauer, Falkenhayn, Ludendorff); degli scienziati dei reparti; dei chimici della Degesch e delle SS. Riconosce anche ciò che le fonti non permettono di attribuire, come la parte tecnica di Le Rossignol nell'apparato o il ruolo personale di Haber nella Degesch. Il capitolo non gli suggerisce quanto del risultato spetti a Haber → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può tenere separati, per ciascun anello delle tre catene (dalla prova di laboratorio al 48%, dalla proposta del cloro ai totali di guerra, dal Zyklon A all'uso delle SS), il contributo causale, il merito, l'influenza e la responsabilità per l'uso, senza che il capitolo glieli spieghi come categorie e senza che gli indichi in quale direzione pesarli → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire che cosa è documentato, che cosa è tradizione e che cosa è ricostruzione: la lettera del 1909 e le rese riportate dopo; la forbice dei morti di Ypres; il movente di Clara Immerwahr; il 48% come stima di un modello; la massima e la sua occasione ignota. Sa dove le fonti non permettono di sapere: i motivi di Clara Immerwahr, la parte di Le Rossignol nella costruzione dell'apparato, che cosa sarebbe accaduto senza Haber → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può spiegare in poche frasi perché fissare l'azoto dell'aria contava e che cosa servì, con ciò che il registro dà: la scarsità di azoto fissato e il salnitro cileno (C05, C13); i limiti energetici dei processi concorrenti (C08); le rese minime a pressione ordinaria (C07); pressione, catalizzatore e ciclo continuo in laboratorio (C07, C10); acciaio, idrogeno e catalizzatore al ferro in fabbrica (C11) → score += 1

utility(narrative) [QUALITATIVO]: I due fili restano interi, nessuno epilogo, riscatto o condanna dell'altro; il lettore sente Haber uscire dal pane ed entrare nel gas dall'ordine dei fatti, non da formule. Il contrasto nello stesso uomo emerge dagli accostamenti (Bosch assente, il comitato senza Haber, Hahn nei reparti e alla commemorazione) senza che il testo li indichi. Clara Immerwahr ha un posto proprio e non è usata per un effetto. Nessuna scena oltre Karlsruhe e Ypres nei limiti del registro, nessuna morale in chiusura.

## Punti contesi e materiale da non usare

### Conflitti utilizzabili solo nella forma indicata
- **Resa della prova del 1909** (C31): Haber nel 1920 (circa 5% di ammoniaca, «several grams» l'ora per centimetro cubo di camera riscaldata), Smil e Johnson (solo il gocciolamento continuo per circa cinque ore), fonti secondarie (circa 80 g/h o circa 125 ml/h). Il testo non sceglie e non dà 80-90 g/h; può anche omettere ogni cifra e restare alla lettera.
- **Nernst e Haber** (C07): le due cifre (0,0031% e 0,0048%) nella forma del claim, come cifra di Nernst contro quella di Haber; il «very inaccurate» del dossier non si cita.
- **Iniziativa della guerra chimica** (C17): l'avvio dell'OHL e la proposta di Haber stanno accanto, con Friedrich e James. Il testo non toglie a Haber la proposta e non gli dà l'avvio.
- **Morti di Ypres** (C32): la forbice con le tre fonti; nessuna cifra unica.
- **Movente di Clara Immerwahr** (C23): von Leitner (1993) e il teatro contro Friedrich e Hoffmann (2016, 2017). Il testo dice che cosa è documentato, che cosa è tradizione, e che i motivi non si possono determinare.
- **Popolazione nutrita** (C15): 40% (Smil, 1999), 44% (2000) e 48% (2008) (Erisman e colleghi); le differenze dipendono dall'anno e dai parametri del modello.

### Parti di claim verificati da usare con cautela
- **C01:** i nomi di Paula Haber, di Hedwig Hamburger e delle sorellastre vengono da schede biografiche e genealogiche. Basta la madre morta tre settimane dopo la nascita e il nome di Frieda, che serve a C30.
- **C02:** la nomina a ordinario si dà «intorno al 1905-1906»; la conversione è nota da Johnson.
- **C09:** cifre dei contratti da una sola fonte (Johnson, p. 150): facoltative nel dettaglio; la sostanza (contratti del 1908, royalties, liquidazione del 1923, 40% a Le Rossignol) è il minimo.
- **C10:** «600-900 °C» è un intervallo largo; la lezione Nobel dà 200 atmosfere e 500-600 °C per le condizioni del laboratorio (solo nel dossier). Il testo usa la pressione, il catalizzatore e la durata, e può omettere la temperatura.
- **C13:** *Salpeterversprechen* e aprile 1917 vengono dalle integrazioni web; un refuso isolato di Johnson data Leuna al 1913. Il testo usa 1916-1917.
- **C18:** il numero del reggimento e le divisioni vengono da fonti militari web; «poi *Pionierregiment 35*» è facoltativo.
- **C22:** confidenza media; con «secondo Friedrich e James» e il contesto di Archimede.
- **C24:** «ricevette nel novembre 1919» vale per l'assegnazione; la lezione è del 2 giugno 1920.
- **C25:** lo stato d'animo è un giudizio della biografia della Fondazione Nobel.
- **C26:** Degesch, Heerdt, Tesch e Peters vengono da fonti terziarie; Johnson attesta solo KWI e Zyklon A. Il movente «aggirare Versailles» si omette o si attribuisce.
- **C30:** confidenza media, fonti terziarie, nessun nome individuale delle vittime: una o due frasi, senza elenchi né luoghi oltre ad Auschwitz e Dachau.

### Nell'ipotesi, ma non nel registro
- la resa di 80-90 grammi l'ora;
- l'apparato «alto poco più di un metro»; «il primo litro»;
- il «racconto di Le Rossignol» come fonte della scena;
- Haber «in uniforme da capitano» a Ypres; «con il vento favorevole»;
- «circa 20.000 prove» come cifra da verificare: il registro dà «oltre 20.000» (C11);
- la diffusione del processo dopo il 1918 e dopo il 1945; la «rivoluzione verde»; Smil, *Enriching the Earth* (2001);
- l'adozione del gas da parte di tutti i belligeranti dopo Ypres;
- il boicottaggio della cerimonia del Nobel;
- la massima nella forma «in tempo di pace lo scienziato appartiene al mondo, in tempo di guerra alla patria»;
- l'istituto di Dahlem come «centro della chimica fisica mondiale negli anni Venti»;
- la «rinuncia alla carriera» di Clara Immerwahr;
- la «lunga ambivalenza tedesca» come fatto;
- «Haber inventò il gas di Auschwitz» come frase che circola (il registro non documenta la sua circolazione: il testo dà la catena senza citarla).

### Nel dossier, ma non nel registro
Non si usano finché il Researcher non li aggiunge ai claim, se l'autore lo vuole:
- Paula cugina di primo grado di Siegfried; il lavoro nell'azienda paterna dopo il dottorato (1891); Bunte ed Engler a Karlsruhe;
- le misure di Haber e van Oordt del 1905 (0,012% a 1 atmosfera) e la previsione di Nernst di rese «3-4 volte inferiori»; che Nernst «non avesse raggiunto l'equilibrio»; il sostegno di Nernst alla nomina di Dahlem;
- Le Rossignol progettista e costruttore delle parti ad alta pressione e delle valvole a spillo; lo scambiatore di calore; la prova con l'uranio;
- i tubi Mannesmann scoppiati dopo 80 ore;
- la data del *Salpeterversprechen* («fra la fine del 1914 e l'inizio del 1915») e il suo contraente come OHL; «evitando l'esaurimento delle munizioni già nel 1915»;
- Notodden per Birkeland-Eyde;
- il comitato con Nernst e Duisberg; l'ingresso di Haber con Emil Fischer; l'esplosione del 17 dicembre 1914 al KWI, la morte di Otto Sackur e la mano di Gerhard Just; gli irritanti al KWI nell'autunno 1914; il cloruro di cacodile; i generali Deimling e Ilse; il risparmio di proiettili come ragione delle bombole; «incapacitare permanentemente»;
- i sette rinvii per il vento; 1.600 bombole grandi e 4.130 piccole; le bombole a un metro di distanza; lo stato maggiore del colonnello Peterson e la sua intossicazione del 2 aprile 1915; il grado di partenza di Haber (sergente maggiore) e la promozione «dal Kaiser»; il varco di 4-6,5 chilometri; gli scienziati «reclutati su impulso di Haber»;
- il difosgene (11.600 tonnellate); le 7.600 tonnellate di iprite; i reparti di Wieland e di Flury e le prove sugli animali;
- nella difesa: le Convenzioni dell'Aia e la precedenza francese come argomenti di Haber;
- «agonizzante», «tredicenne» per Hermann; l'elenco delle cause del suicidio secondo Friedrich e Hoffmann; il lutto per Abegg e Sackur;
- «criminale di guerra» nelle proteste del 1919;
- le rinegoziazioni del 1919;
- Tesch comproprietario di *Tesch & Stabenow*;
- l'esenzione di Haber dalle leggi del 1933 per il servizio al fronte; il contenuto della lettera a Rust («criteri razziali incompatibili»); l'invito di William Pope; la malattia cardiaca; Rehovot;
- «circa 4 miliardi» di persone nutrite.

### Nel racconto corrente, ma né nel dossier né nel registro
- la festa per la promozione la sera prima della morte di Clara Immerwahr e le parole che le si attribuiscono contro il marito;
- la barba e la fuga in Svizzera del 1919;
- la frase sui collaboratori scelti «per intelligenza e carattere e non per le nonne»;
- i parenti uccisi «con il gas del suo istituto».

## Guardie per Writer ed Editor

- Nessuna scena, dialogo, pensiero, gesto o ambiente oltre il registro. Le due scene sono Karlsruhe (2 luglio 1909) e Ypres (22 aprile 1915), con solo gli elementi che C10, C31 e C18 danno. La morte di Clara Immerwahr si riferisce, non si mette in scena.
- Le parole si citano solo dove il registro o il [SHADOW] collegato al claim le contiene: la lettera del 3 luglio 1909 (C10), le due frasi di Crookes (C05), la massima (C22). Il resto si parafrasa. Le citazioni da traduzioni inglesi si dichiarano tali.
- Le affermazioni negative nominano le fonti controllate (C23) o si tagliano.
- Nessun controfattuale risolto: né «senza Haber nessuno», né «senza Haber comunque», né «senza Haber-Bosch la Germania si sarebbe arresa».
- Nessuna intenzione o stato d'animo attribuito a Haber, Clara Immerwahr, Bosch, Nernst, Le Rossignol, Planck, Hahn o Hermann Haber, salvo quelli che il registro riporta con la sua fonte: il timore della risposta alleata (C19), la depressione dopo l'oro dal mare (C25), il rifiuto di licenziare i collaboratori (C28).
- Influenza, merito, contributo causale e responsabilità restano distinti (PRD § 7). Il Nobel non prova il merito sul pane più di quanto le proteste provino la colpa sul gas; il 48% non è un merito di Haber; il primo anello del Zyklon non è una responsabilità per l'ultimo.
- I collaboratori, i rivali e i successori sono agenti con nome:
  - il pane: Crookes, Le Chatelier, Nernst, Frank e Caro, Birkeland ed Eyde, Le Rossignol, Bosch, Mittasch, Kranz, la BASF;
  - il gas: Bauer, Falkenhayn, Ludendorff, Franck, Hahn, Hertz, Geiger;
  - il Zyklon: la Degesch, Heerdt, Tesch, Peters, le SS;
  - la memoria: Planck, Hahn, von Laue, von Leitner, Friedrich e Hoffmann;
  - gli studiosi: Johnson, Smil, Friedrich e James, Erisman e colleghi, Ritchie, Sutton e van Grinsven.
- «Seconda vita», «linea» e le etichette di certezza non si annunciano in apertura e non si riassumono in chiusura.
- Nessun ammiccamento al presente (crisi alimentari, armi chimiche recenti, clima), anche se i dati sul pane arrivano al 2024.
- Gli id dei claim non compaiono nella prosa.

## Target finale

- **Estensione:** circa 6.600 parole, indicativa (beat: 750, 750, 550, 650, 950, 350, 700, 550, 550, 800).
- **Apertura:** la scena di Karlsruhe con Bosch assente (C10, C31), senza attacco con data e luogo.
- **Punti centrali:** la scelta del cloro fra il comitato del settembre 1914 e Ypres (C17, C18); il Nobel come giudizio doppio (C24).
- **Chiusura:** la commemorazione del 1935 e l'intitolazione dell'istituto (C29). Alternativa: beat 9 e 10 invertiti, chiusura su un dato datato del pane (C14) alle condizioni indicate. Non su una sintesi, non sul grado di certezza, non su una domanda retorica.

# Capitolo 2 — Struttura validata: «Aristotele. Il catalogo del mondo»

**Stato struttura:** RESEARCH_VALIDATED

**Core question (PRD.md § 4, invariata):** Quanto dell'Aristotele che ha governato le università per due millenni è Aristotele, e quanto è dei suoi editori, commentatori e traduttori?
**Come il capitolo può rispondere, sul dossier:**
- **«Per due millenni»: no, nella forma della domanda.** Le università latine lo rendono obbligatorio nel 1255 (C36) e lo tengono in programma almeno fino al XVII secolo (C39, C40): circa quattro secoli. Prima delle università ci sono circa mille anni di commento: i commentatori greci da Alessandro di Afrodisia, verso il 200 (C25), poi la via siriaco-araba fino ad Averroè (C27, C28). Il testo non scrive che Aristotele «governò le università per due millenni». Può dire che fu letto e commentato per quasi due millenni, e che le università lo resero obbligatorio nel XIII secolo.
- **«Quanto è Aristotele»: il contenuto dei trattati, in un senso forte.** Vengono dalle sue lezioni e ricerche: la critica alle Idee di Platone su tre punti (C03), l'ectocotile del polpo e la regola sulle api (C18, C20), la legge della caduta e il rifiuto del vuoto (C21), le tesi del libro I della *Politica* (C24). Di questi testi sono suoi anche gli errori. La scuola però vi ha lavorato dentro, e i suoi strati non si separano uno per uno (C17); alcune raccolte sono lavoro collettivo del Liceo (C07).
- **«Quanto è dei suoi editori, commentatori e traduttori»: quasi tutto il resto, con i loro nomi.** I libri che Aristotele pubblicò sono perduti (C12). L'ordine e il titolo della *Metafisica* risalgono ad Andronico di Rodi secondo la ricostruzione prevalente (C15), con un peso che gli studiosi discutono (C16). Le più antiche copie greche conservate, salvo rari frammenti, sono bizantine (C26); le vie verso il latino sono due e hanno nomi (C25-C32). Nel XIII secolo il corpus latino conteneva anche un libro che non era suo (C32). L'autorità è opera di sinodi, legati, papi, facoltà, teologi e vescovi (C33-C38), la durata in età moderna di commentatori e stampatori (C39, C40), la numerazione con cui lo si cita di Bekker (C13).

**Audience tag:** [ALL]
**Target indicativo:** circa 6.400 parole di testo, note escluse (BOOK_ARCHITECTURE.md: 6.500).
**Base di prova:** `dossier_chapter_2.md` ed `evidence_chapter_2.yaml`, prima esecuzione del Researcher, 11 dicembre 2026. Il registro conta C01-C40, tutti `verificato`.
- Etichette: 31 `documentato`; 7 `ricostruzione` (C04, C05, C15, C16, C17, C19, C23); 2 `tradizione` (C09, C14).
- Confidenza media: C05, C15, C23. Storiograficamente contesi: C05, C16, C23.

Il corpus NotebookLM ha solo 9 fonti per questo capitolo. Il Researcher ha integrato con fonti web primarie e accademiche, e lo dichiara nel dossier (§ 2).
**Architettura:** confermata la biografia di un corpus. Il registro le dà una forma precisa (vedi «Architettura validata»):
- un'apertura sull'oggetto come lo trova il lettore;
- l'uomo come origine dei testi, dal 384 al 322 a.C.;
- la perdita del controllo e l'ordinamento romano;
- due vie parallele che convergono nel latino;
- il passaggio da libri vietati a libri obbligatori;
- la stampa, e la confutazione del 1638 come ultima conseguenza.

## Pre-flight checks

- **Registro narrativo.** I tre capitoli pilota sono APPROVED (`NARRATIVE_LEDGER.md`, `book_review.md`). Questo è il primo capitolo dopo il pilota nell'ordine di lettura, e i passaggi leggeri gli lasciano condizioni precise.
  - **Apertura:**
    - niente data piena (giorno, mese, anno) nel primo paragrafo, e nessuna data in testa alla prima frase (avvisi ripetuti in `book_review.md`);
    - nessun atto datato in apertura (registro, capitolo 1);
    - nessun attacco sull'assenza, già usato nei capitoli 6 e 13 («Gutenberg non c'è», «Carl Bosch non vide l'ammoniaca»);
    - nessuna scena a metà vita seguita dalla nascita, come nei capitoli 6 e 13.
  - **Chiusura:**
    - non nella memoria postuma, dove chiudono tutti e tre i pilota;
    - non su un accostamento ironico, né sulla parola del titolo;
    - non su una frase che misura quanto si sa (1, 6);
    - non sull'elenco di «chi altro lo fece» né su un elenco introdotto dai due punti (1, e il 6 prima della correzione);
    - non ricopiando la propria posta in gioco;
    - non rompendo la direzione del tempo nell'ultimo paragrafo (1, 13), e non in cerchio sull'apertura (solo il capitolo 1).
  - **Immagini e costruzioni da non riprendere:**
    - la catena con gli anelli e le «mani» (1, 13);
    - l'assenza come attacco (6, 13);
    - l'inventario «Dell'uomo restano [...]» (1, 6);
    - «conta chi» (6, 13);
    - i cartelli con «bisogna» (1, 13);
    - la frase breve «La decisione era/fu di [...]» (1, 13);
    - «lo stesso» nell'ultima frase (6, 13).

    La lacuna della fonte nella forma dislocata («X, [la fonte] non lo dice») ha già cinque occorrenze nel capitolo 1, quattro nel 13 e una nel 6: qui si usa la forma diretta. Il «dunque» che chiude un'antitesi compare una volta in ciascun pilota: qui al massimo una volta.
  - **Già spiegato al lettore (capitolo 1), da applicare senza rispiegarlo:**
    - attribuire non è dire;
    - una copia datata fisicamente non data la formazione del testo;
    - una raccolta di detti non è una copia del libro.

    Valgono qui per il papiro della *Costituzione degli Ateniesi* (C07) e per i codici bizantini (C26).
  - **Già presentati (capitolo 6):**
    - Aldo Manuzio, editore veneziano: si nomina senza presentarlo;
    - la differenza fra associazione statistica e causa: non si rispiega per i numeri della stampa (C39, C40).
- **Glossario.** `NARRATIVE_GLOSSARY.md` contiene solo voci del capitolo 1 (*ru*, *junzi*, Quattro Libri). Nessun conflitto. Candidati: *Liceo*, *meteco*, *asebeia*, *corpus aristotelico*, *commentatore*, *logica vetus*, *libri naturales*, Facoltà delle Arti.
- **Sovrapposizioni.**
  - **Capitolo 8 (Newton):** la rivoluzione scientifica. Qui Galileo entra solo con ciò che dice C22, in un paragrafo, come ultima conseguenza della fisica di *Fisica* IV.8 (C21). Rovelli (C23) entra come lettura della legge di Aristotele, non come storia della meccanica. Il capitolo 8 riceverà la confutazione di IV.8 come già nominata.
  - **Capitolo 4 (Maometto):** l'Islam come religione e Stato. Baghdad e Cordova entrano solo come luoghi di traduzione e di commento (C27, C28).
  - **Alessandro Magno:** fuori dalla rosa (PRD § 8). Mezzo paragrafo al massimo, senza le conquiste (C05).
  - **Capitolo 6 (Gutenberg):** la stampa. Qui solo le pubblicazioni aristoteliche e i commenti (C39, C40), senza rispiegare che cosa la stampa fece al mercato del libro.
  - **Capitolo 1 (Confucio):** un'istituzione che sceglie i libri di un programma (lì il regolamento Yuan del 1313, qui gli statuti di Parigi del 1255, C36). È un'eco di materiale, non di forma. Il testo non disegna il parallelo («come per Confucio») e non intitola una sezione come «Chi scelse i libri».
- **Fonti.** Il registro poggia in parte su sintesi terziarie: Shields, Hasse, Pasnau e Lines nella *Stanford Encyclopedia of Philosophy*. Dove una di queste regge un'interpretazione, il testo nomina chi la sostiene (vedi «Grado di certezza e regola d'attribuzione»).

## Revisione dopo la ricerca

Che cosa cambia rispetto a `chapter_2_struttura.md` (SCAFFOLDED), che resta intatta come registro delle ipotesi.

### Sul corpus come oggetto
1. **L'apertura «Il libro che non scrisse» cambia forma.** Dire per prima cosa ciò che Aristotele non fece sarebbe il terzo attacco sull'assenza del libro. Il registro permette invece di descrivere l'oggetto per ciò che è: un'edizione numerata nel 1831 (C13), fatta di testi di scuola (C12, C17). L'ipotesi apriva poi sul titolo *Metafisica*, che è una ricostruzione di confidenza media (C15): non può essere il primo fatto dato come certo.
2. **Andronico di Rodi: ricostruzione, non fatto piano.** L'ipotesi lo trattava come colui che ordina il corpus. Il registro lo dà come `ricostruzione`, confidenza media, `maggioritaria`: il suo catalogo non ci è arrivato e l'estensione del suo intervento è discussa (C15).
3. **Il disaccordo moderno su Scepsi va corretto.** L'ipotesi metteva Barnes e Primavesi dalla stessa parte («in parte romanzata»). Il registro li mette su fronti diversi (C16). Barnes critica il mito di un'edizione romana unica e salvifica. Primavesi rivaluta su base filologica il ritrovamento di Scepsi e l'ordinamento di Andronico. Plutarco, inoltre, non è una fonte indipendente da Strabone (C14, `limitations`).
4. **«Circa un terzo» cade.** Il registro dà due numeri di unità diverse: 146 titoli e 445.270 righe nel catalogo di Diogene Laerzio, circa 31 trattati nel corpus moderno, su circa 200 opere stimate nell'antichità (C13). I cataloghi antichi variano (141-146 titoli in Diogene Laerzio, altre cifre in Esichio e in Tolomeo al-Gharib). Il testo non calcola una frazione della perdita.
5. **Cicerone è confermato in una forma sola.** Il «fiume d'oro» (*flumen orationis aureum*, *Academica Priora* 38.119) è nel claim (C12). Il paragone con l'«argento» di Platone sta solo nel [SHADOW] del dossier: non si usa.
6. **Nuovo: Bekker.** La numerazione con cui Aristotele si cita oggi è quella dell'edizione di Immanuel Bekker per l'Accademia prussiana, 1831 (C13).
7. **Nuovo: un libro che non era suo.** Moerbeke tradusse nel 1268 gli *Elementi di teologia* di Proclo, e questo permise a Tommaso di riconoscere che il *Liber de causis* non era di Aristotele (C32). È l'unico momento documentato in cui qualcuno, nella seconda vita, pone la domanda del capitolo e risponde per un libro.
8. **Il testamento non nomina i libri.** L'ipotesi lo citava solo come fonte autentica. Il registro ne dà il contenuto (C10): Erpillide, i figli Pizia e Nicomaco, Antipatro esecutore, Teofrasto tra i tutori, alcuni schiavi liberati. Il testo riportato in Diogene Laerzio V.11-16 non menziona né la biblioteca né i libri. Il passaggio della biblioteca a Teofrasto viene da Strabone e Plutarco (C14).

### Sulla persona e sul contenuto
9. **Le date della vita sono confermate** (C01-C08), con due correzioni d'etichetta:
   - Asso e Lesbo sono `ricostruzione` (C04), anche se solida;
   - il precettorato presso Alessandro è `ricostruzione`, conteso: due o tre anni dal 343, contro tradizioni fino a otto (C05).
10. **Nuovo: il meteco.** Tornato ad Atene nel 335, Aristotele non poteva possedere immobili in città, e la scuola nacque in un ginnasio pubblico (C06). È il limite concreto della persona nel suo contesto, insieme ai legami del padre con la corte macedone (C01) e all'accusa di empietà del 323 (C08).
11. **L'accusa ha due nomi:** Eurimedonte e Demofilo (C08).
12. **Il contenuto si restringe a ciò che il registro documenta.** La logica del sillogismo, la classificazione degli animali e l'etica della virtù come abito non sono nel registro. Il testo nomina le opere di logica dove il registro le nomina (*Categorie*, *De interpretatione*, *Analitici posteriori*: C29, C30, C34), ma non ne espone il contenuto. Della rottura con Platone il registro documenta tre punti (C03). Del debito positivo verso l'Accademia documenta solo i vent'anni di formazione (C02).
13. **La scena della laguna cade.** Il registro non lega l'ectocotile del polpo alla laguna di Pirra. Lesbo entra per i toponimi delle opere zoologiche, come ricostruzione di Thompson e Leroi (C19). Nessuna fonte descrive Aristotele sulla riva, e nessuna dice che fosse ospite di Teofrasto.
14. **L'osservazione dell'ectocotile è in parte dei pescatori.** Aristotele la attribuisce in parte a loro, ed è cauto sul meccanismo (C18, `limitations`). Le date ottocentesche sono confermate: Cuvier nel 1829; Vérany, Vogt, Müller e la monografia di Steenstrup fra il 1851 e il 1856 (C18).
15. **La frase sul dubbio esiste, in un'altra forma.** L'ipotesi cercava «su questo non abbiamo ancora visto abbastanza». Il registro dà *De generatione animalium* III.10, 760b27-33, sulle api (C20). I fatti non sono ancora abbastanza accertati; quando lo saranno, si dovrà dar credito all'osservazione più che alle teorie, e alle teorie solo se concordano con i fatti. Il limite del claim: è il metodo dichiarato nella biologia, non sempre applicato nella fisica.
16. **La fisica entra con il testo e con due letture.** Il testo è *Fisica* IV.8 (C21): velocità di caduta proporzionale al peso e inversa alla densità del mezzo, nessun vuoto separato. Le due letture:
    - la confutazione di Galileo del 1638 (C22);
    - la rilettura di Rovelli (C23): la legge descrive la caduta in un fluido a velocità costante; a Aristotele mancano la matematica, il principio di Archimede e la legge dell'accelerazione. È l'interpretazione di un fisico, contesa: si attribuisce.
17. **La *Politica* è confermata con i luoghi** (C24): lo schiavo per natura (I.5, 1254b), la donna che delibera «senza autorità», *akuron* (I.13, 1260a12-14).
18. **Cadono:**
    - «con una cura che nessuno ebbe per quindici secoli»: nessun claim confronta la sua zoologia con quella dei secoli successivi;
    - la cronologia interna delle opere (Jaeger 1923): non è nel registro;
    - l'idea che Aristotele «dettasse» i testi: non è nel registro.

### Sulla seconda vita
19. **Bisanzio è confermata, con due codici:** il *Vindobonensis phil. gr. 100* (*J*, metà del IX secolo) e il *Parisinus gr. 1853* (*E*, X secolo), dopo la traslitterazione in minuscola. La sopravvivenza del testo greco non dipese dalle traduzioni arabe (C26).
20. **«Bisanzio per i testi, Baghdad e Toledo per il commento» è troppo netto.**
    - La via araba diede anche testi: a Toledo Gerardo da Cremona e Domenico Gundisalvo tradussero dall'arabo opere di Aristotele, fra cui la *Fisica*, il *De caelo* e gli *Analitici posteriori* (C31).
    - La via greca diede anche commento: Alessandro di Afrodisia e i neoplatonici (C25).

    La formula corretta: due vie parallele, ciascuna con testi e commenti, che convergono nel latino del XII-XIII secolo (C30-C32).
21. **La Casa della Sapienza va usata con cautela.** Gutas discute il suo ruolo di centro di traduzione (C27, `limitations`). Hunayn ibn Ishaq è nel claim; suo figlio no.
22. **Nuovo: 1231.** Fra il divieto del 1215 e l'obbligo del 1255 c'è la bolla *Parens scientiarum* di Gregorio IX (13 aprile 1231): i *libri naturales* restano sospesi finché non siano esaminati e «purgati» (C35).
23. **Il 1255 porta con sé Averroè.** Gli statuti rendono obbligatorie quasi tutte le opere note, e i commenti di Averroè diventano la principale letteratura secondaria universitaria (C36). L'epiteto «il Commentatore» era stato di Alessandro di Afrodisia nell'antichità (C25); nel latino delle università diventa di Averroè (C28).
24. **Tommaso e il 1277, confermati e misurati.**
    - Tommaso scrisse dodici commenti ad Aristotele fra il 1267 e il 1273 e lo adottò come «il Filosofo» (C37).
    - Il 7 marzo 1277 Étienne Tempier condannò 219 proposizioni; alcune toccavano tesi di Tommaso, mentre l'elenco colpiva anzitutto l'aristotelismo radicale (C38, `limitations`). Lo stesso mese, a Oxford, Robert Kilwardby condannò tesi tomiste. Dopo la canonizzazione del 1323 Parigi chiarì che le condanne non riguardavano Tommaso (C38).
    - Il «1325» del [CONFLICT] del dossier non è nel claim e non si usa. Non si usa nemmeno il titolo «arcivescovo di Oxford» (vedi «Parti di claim verificati da usare con cautela»).
25. **L'autorità non finisce con il XIII secolo** (C39, C40). L'ipotesi la faceva finire lì. Fra il 1500 e il 1650 si scrissero più commenti latini ad Aristotele che nell'intero millennio precedente (C39). Fra il Quattrocento e il primo Seicento uscirono fra 3.000 e 4.000 pubblicazioni aristoteliche, e a Lione le edizioni crebbero del 42% nella seconda metà del Cinquecento (C40). Sono i due claim che correggono il punto d'arrivo di H1.
26. **Il «freno della scienza» resta senza verdetto.** L'ipotesi voleva separare il freno («l'uso del testo come autorità») dal metodo, e il dossier lo afferma (H5). Nessun claim del registro sostiene però una relazione causale fra l'autorità del testo e un ritardo della scienza, in nessuna delle due direzioni. Il testo dà i fatti (C18, C20-C23, C36, C39) e non conclude.

### Sul disegno
27. **Architettura confermata, con una forma.** Il protagonista cambia a metà capitolo: dall'uomo che produce i testi (384-322 a.C.) all'oggetto che altri ordinano, copiano, traducono, vietano, prescrivono e stampano. Il tempo va in avanti dopo un'apertura fuori dal tempo, con un tratto parallelo per le due vie (vedi «Architettura validata»).
28. **Apertura:**
    - l'opzione A dell'ipotesi è modificata: l'oggetto descritto per ciò che è, senza attacco sull'assenza;
    - l'opzione B (la scena della laguna) cade: il registro non ha né la scena né il legame fra il polpo e la laguna;
    - l'opzione C (Parigi 1255) è esclusa: sarebbe un atto datato in apertura, e partire dall'istituzione per risalire all'uomo è la forma del capitolo 1.
29. **Chiusura.** L'ipotesi chiudeva sul contrasto fra la frase del dubbio e «il Filosofo». Sarebbe un accostamento ironico, e un ritorno all'indietro di sedici secoli nell'ultimo paragrafo: i passaggi leggeri chiedono altro. La chiusura preferita sta su una conseguenza con una data, la confutazione del 1638 (C22).
30. **Beat:** da sette a nove.
    - La vita si divide in tre beat: la formazione, l'osservatore e il teorico, il Liceo.
    - Il testamento, la cantina e Roma si uniscono in un beat.
    - Le vie del corpus diventano due beat: fino ad Averroè, poi il ritorno in latino.
    - Parigi e Tommaso stanno insieme.
    - Nasce un beat sulla stampa e su Galileo.
31. **NUF:**
    - i fattuali passano da due a quattro e portano i claim id;
    - il NUF su Platone si restringe a ciò che il registro documenta;
    - nasce un NUF sulle due vie.

## Esito delle ipotesi

Le etichette H1-H5 sono quelle che il Researcher ha dato alle ipotesi della struttura nel registro (`supports_hypotheses`, `challenges_hypotheses`) e nel dossier («Ipotesi della struttura»).

### H1 — Appunti di un osservatore, autorità costruita da altri
**FINDING: sostenuta, con tre correzioni.**
- I testi conservati sono di scuola e i libri pubblicati sono perduti (C12, C13).
- L'osservazione è documentata su un caso verificabile e sul metodo dichiarato (C18, C20).
- La forma e l'autorità passano per Andronico (C15), i commentatori greci (C25), le traduzioni (C27-C32) e Parigi (C33-C36).

Le correzioni:
- **la cura dell'osservatore non si misura contro i quindici secoli successivi:** quella parte dell'ipotesi cade;
- **il periodo di costruzione si allunga:** l'autorità universitaria dura fino al XVII secolo (C39, C40), e la numerazione è del 1831 (C13);
- **l'alleanza con la teologia non fu né immediata né pacifica:** la precedono tre atti di divieto (C33-C35) e la segue la condanna del 1277 (C38).

### H2 — La forma del corpus e Andronico di Rodi
**FINDING: sostenuta con cautela.** Ordine, sequenza e titolo della *Metafisica* si attribuiscono ad Andronico come ricostruzione prevalente, confidenza media (C15). Il racconto di Scepsi è tradizione (C14), e gli studiosi moderni non concordano sul suo peso (C16). Il punto in cui il corpus prende forma è dunque il I secolo a.C. a Roma, secondo una ricostruzione; il testo non lo dà per certo.

**La prova contraria dell'ipotesi:** che Aristotele avesse ordinato lui stesso i trattati in un sistema destinato a un uso canonico. Non è emersa: i trattati sono testi interni alla scuola (C12).

### H3 — Il contributo della scuola
**FINDING: sostenuta, in un grado che non si misura.**
- I trattati comprendono rielaborazioni e compilazioni della scuola (C17).
- Le 158 costituzioni sono una raccolta del Liceo; la *Costituzione degli Ateniesi* è attribuita da alcuni studiosi alla stesura di un allievo, sotto la supervisione di Aristotele (C07).
- Una parte delle osservazioni zoologiche viene dai pescatori (C18).

La prova contraria dell'ipotesi era che le opere fossero «in larga parte» rielaborazioni di allievi. Il registro non permette di dire «in larga parte»: dice che gli strati ci sono e che non si isolano con certezza (C17). Il silenzio del testamento sui libri (C10) è un fatto documentato, ma non dice nulla sul contributo della scuola al contenuto: il testo non lo usa come prova di questo.

### H4 — La linea e la continuità bizantina
**FINDING: sostenuta.** La sopravvivenza del testo greco non dipese dagli arabi (C26). Giacomo da Venezia e Moerbeke tradussero dal greco (C30, C32), in parallelo alla via siriaco-araba (C27, C28, C31). La linea, dimensione per dimensione, è nella sezione seguente.

### H5 — I punti contesi: il freno, Alessandro, l'Aristotele cristiano
**FINDING: sostenuta e sfumata, con un punto senza verdetto.**
- **Il freno della scienza:**
  - la fisica di IV.8 era sbagliata nei punti che Galileo confutò (C21, C22);
  - secondo Rovelli aveva una validità approssimata nei fluidi (C23);
  - conviveva con una biologia osservativa e con una regola di metodo esplicita (C18, C20).

  Che l'irrigidimento sia dipeso dall'uso istituzionale del testo è un'interpretazione del dossier, non un claim: il testo non la afferma (vedi n. 26).
- **Alessandro:** due o tre anni, fonti tarde e idealizzanti, mezzo paragrafo (C05).
- **L'Aristotele cristiano:** l'integrazione di Tommaso (C37) fu preceduta da divieti (C33-C35) e seguita da condanne che toccarono alcune sue tesi (C38). Non era ovvia, ed è documentato.

### Ipotesi sulle sei dimensioni (dalla struttura SCAFFOLDED)
- **Origine** («lezioni, ricerche e raccolte del Liceo; quanto è suo, quanto della scuola e di Platone»): confermata e precisata. Il contenuto è suo (C03, C18, C20, C21, C24), con gli strati della scuola (C17) e una raccolta collettiva (C07). Di Platone il registro documenta la formazione (C02) e la rottura (C03), non il debito.
- **Realizzazione** («il corpus come oggetto sembra opera di Andronico»): confermata come ricostruzione (C15, C16), e allungata. Ci sono i copisti bizantini (C26), la pulizia del *Liber de causis* (C32) e Bekker (C13).
- **Diffusione** («commentatori greci, tradizione bizantina, traduzioni siriache e arabe, poi latine»): confermata (C25-C32), e allungata fino alla stampa (C39, C40).
- **Controllo** («perso con la fuga e la morte; la biblioteca a Teofrasto, poi scompare per secoli»): confermata la perdita (C08). Il testamento non dispone dei libri (C10). Il passaggio a Teofrasto e la scomparsa sono la tradizione di Strabone (C14). «Per secoli» non è nel registro e cade. Nuovo: dal XIII secolo il controllo è di istituzioni con nome e data (C33-C38).
- **Conseguenze** («programma universitario, sintesi con la teologia, poi bersaglio della rivoluzione scientifica»): confermate (C22, C36, C37). Quanto dipendano dal metodo e quanto dall'uso del testo, il registro non lo decide.
- **Memoria** («il Filosofo» e il «freno della scienza»): la prima è confermata (C37). Della seconda il registro non documenta né chi l'abbia costruita né quando. Al suo posto: il «Commentatore» passato da Alessandro ad Averroè (C25, C28), e le riletture moderne del biologo e del fisico (C18, C19, C23).
- **L'ipotesi sulla linea complessiva** («a metà strada, più vicina alla persona che per Confucio»): confermata per l'origine, non per le altre dimensioni (vedi la sezione seguente).

### Punti contesi della struttura
1. **Il corpus come «libri» di Aristotele:** confermato (C12, C13, C15, C17). Il lettore capisce che legge un'edizione di testi di scuola. La formula dell'ipotesi, «un'edizione, non un libro d'autore», è un'antitesi: il testo può usarla una volta, non come prima frase.
2. **La cantina di Scepsi:** tradizione (C14), con il disaccordo di Barnes e Primavesi nella forma di C16. «Considerata in parte romanzata da Barnes e Primavesi» cade (n. 3).
3. **Il freno della scienza:** senza verdetto (n. 26; H5).
4. **Alessandro:** confermato come ricostruzione contesa (C05).
5. **L'Aristotele cristiano:** confermato e precisato (C33-C38).

### Grado di certezza e aperture dell'ipotesi
- **Documentato, nell'ipotesi:**
  - «circa un terzo» delle opere: cade (n. 4);
  - il testamento autentico: confermato come posizione `maggioritaria` (C10);
  - le date: confermate, con Lesbo e Pella come ricostruzioni (C04, C05);
  - «le osservazioni zoologiche fatte a Lesbo» come documentate: la descrizione dell'ectocotile e la sua conferma sono documentate (C18); che siano state fatte a Lesbo è ricostruzione (C19).
- **Tradizione, nell'ipotesi:** gli aneddoti (C09) e Scepsi (C14). Confermati.
- **Ricostruzione, nell'ipotesi:**
  - Alessandro: confermato (C05);
  - la cronologia interna delle opere (Jaeger): non è nel registro e cade;
  - gli strati di scuola: confermati (C17).
- **Aperture:** vedi n. 28.

## La linea, dimensione per dimensione (FINDING)

Qualitativa, senza punteggi. Sono categorie di analisi, non sezioni della prosa: la posizione emerge dall'ordine dei fatti, non da un paragrafo che la dichiara.

| Dimensione | Dove cade la linea | Claim |
|---|---|---|
| **Origine** | **Vicina alla persona per il contenuto, condivisa per i materiali.** Sono suoi la critica alle Idee su tre punti, la descrizione dell'ectocotile, la regola sulle api, la legge della caduta con il rifiuto del vuoto e le tesi del libro I della *Politica*: errori compresi. Sono condivisi i vent'anni dell'Accademia, i pescatori di cui riferisce le osservazioni, Teofrasto a Lesbo, le raccolte del Liceo (forse fino alla stesura della *Costituzione degli Ateniesi*) e gli strati della scuola dentro i trattati. Il debito positivo verso Platone non è documentato: si vede solo dove Aristotele se ne stacca. | C02, C03, C04, C07, C17, C18, C20, C21, C24 |
| **Realizzazione** | **Lontana.** I libri pubblicati da Aristotele sono perduti, e restano testi interni alla scuola. Ordine, sequenza e titolo della *Metafisica* sono di Andronico secondo la ricostruzione prevalente, con un peso discusso. Le più antiche copie greche conservate, salvo rari frammenti, sono bizantine, del IX e del X secolo. Nel XIII secolo il corpus latino conteneva un libro non suo, riconosciuto grazie a una traduzione dal greco. La numerazione standard è di Bekker (1831). | C12, C13, C15, C16, C26, C32 |
| **Diffusione** | **Lontana, con un nome a ogni passaggio.** Due vie parallele. Quella greca: Alessandro di Afrodisia e i neoplatonici, i copisti bizantini, poi Giacomo da Venezia e Moerbeke. Quella siriaco-araba: Baghdad e Hunayn ibn Ishaq, al-Farabi, Avicenna e Averroè, poi Toledo con Gerardo da Cremona e Gundisalvo, e Michele Scoto ed Ermanno Alemanno per Averroè. Prima del XII secolo il latino aveva quasi solo la logica di Boezio. Poi la stampa. | C25-C31, C32, C39, C40 |
| **Controllo** | **Perso nel 323-322 a.C., poi di istituzioni.** La fuga e la morte; un testamento che dispone di persone e non nomina i libri; il passaggio della biblioteca a Teofrasto e a Neleo solo nella tradizione di Strabone, discussa. Dal XIII secolo il controllo è di istituzioni con nome e data: il sinodo del 1210, il legato Roberto di Courçon (1215), Gregorio IX (1231), la Facoltà delle Arti (1255), il vescovo Tempier (1277). | C08, C10, C14, C16, C33-C36, C38 |
| **Conseguenze** | **Lontane, e attribuibili.** L'obbligo è della Facoltà; la sintesi con la teologia è di Tommaso, e fu contestata; la durata fino al XVII secolo passa per commentatori, università cattoliche e protestanti e stampatori. La fisica di IV.8, che è sua, nel 1638 diventa il bersaglio di Galileo. Se e quanto l'autorità del testo abbia frenato la scienza, il registro non lo misura. | C21, C22, C36-C40 |
| **Memoria** | **Fatta da altri.** «Il Filosofo» è il nome che gli dà la scolastica di Tommaso. «Il Commentatore» passa da Alessandro di Afrodisia ad Averroè. Nell'età moderna ci sono la confutazione di Galileo e, accanto, le riletture del biologo (Cuvier e Steenstrup, Leroi, Thompson) e del fisico (Rovelli). Nessun claim sulla storia dell'immagine del «freno della scienza». | C18, C19, C22, C23, C25, C28, C37 |

**Che cosa ne risulta.** La linea si allontana dalla persona un passo alla volta, nell'ordine in cui il capitolo racconta:
- vicina per ciò che i trattati dicono;
- condivisa per come i materiali furono raccolti;
- lontana per l'oggetto, le vie, il controllo e l'autorità.

Rispetto al capitolo 1 è più vicina all'origine: lì alla persona legava soltanto l'attribuzione, qui i testi vengono dalle sue lezioni, anche se nella redazione della scuola. È altrettanto lontana per il controllo e le conseguenze. La differenza la vede il lettore che legge entrambi; questo capitolo non la nomina. Il testo non dichiara la linea in un paragrafo: la mostra con chi fa che cosa, a ogni tappa.

## Grado di certezza e regola d'attribuzione

- **Documentato:** C01-C03, C06-C08, C10-C13, C18, C20-C22, C24-C40.
  - **Primarie nel registro:**
    - Diogene Laerzio (C01, C02, C07, C08, C10, C11, C13);
    - Cicerone (C12);
    - le opere di Aristotele nei loro luoghi (C03, C18, C20, C21, C24);
    - Kenyon (C07);
    - Cuvier e Steenstrup (C18);
    - Bekker (C13);
    - i due codici bizantini (C26);
    - il *Chartularium Universitatis Parisiensis* per il 1210, il 1215, il 1231 e il 1255 (C33-C36);
    - Galileo (C22).
  - **Fonti tarde:** Diogene Laerzio scrive circa cinque secoli e mezzo dopo i fatti (C11). Le date della vita sono «documentate» perché le fonti antiche concordano e la critica le accoglie, non perché siano coeve. Il testo lo rende visibile una volta, dove serve.
- **Ricostruzione:**
  - Asso e Lesbo (C04);
  - Pella e la durata del precettorato (C05);
  - Andronico e il titolo *Metafisica* (C15);
  - il disaccordo moderno su Scepsi (C16);
  - gli strati della scuola (C17);
  - le osservazioni fatte a Lesbo, dedotte dai toponimi (C19);
  - la lettura di Rovelli (C23).
- **Tradizione:**
  - gli aneddoti tardi: la frase alla fuga, la balbuzie, gli abiti (C09);
  - il racconto di Scepsi (C14).

**Regola d'attribuzione per il Writer.** Dove un claim viene da una sola fonte o regge un'interpretazione, il testo nomina chi lo dice:
- Strabone e Plutarco per Scepsi (C14), dicendo che Plutarco con ogni probabilità dipende da Strabone o da una fonte comune;
- Barnes e Primavesi per il disaccordo (C16);
- Plutarco, secoli dopo, per Alessandro (C05);
- Diogene Laerzio per il testamento, il catalogo e le 158 costituzioni (C07, C10, C13);
- Leroi e Thompson per i toponimi di Lesbo (C19);
- Rovelli per la fisica nei fluidi (C23);
- Gutas per Baghdad (C27);
- Hasse per il peso di Averroè nelle università (C28, C36);
- Lines, sui dati di Lohr, per i commenti del 1500-1650 (C39);
- Silvestre per Lione (C40);
- facoltativo, Pasnau per il 1277 (C38).

Il grado di certezza si rende visibile dove cambia ciò che il lettore capisce: la distanza delle fonti biografiche, Scepsi, Andronico, la stesura della *Costituzione degli Ateniesi*, Rovelli. Non a ogni frase.

## Architettura validata

**Confermata: biografia di un corpus** (BOOK_ARCHITECTURE.md). Il registro la sostiene meglio dell'ipotesi, perché ogni passaggio dell'oggetto ha un attore con nome e, dal IX secolo, quasi sempre un documento:
- **l'uomo entra come origine dei testi, ma per intero.** La persona nel suo contesto (PRD § 4.1) ha materiale sufficiente:
  - il figlio di un medico amico del re di Macedonia, formato per vent'anni nell'Accademia (C01, C02);
  - un meteco senza diritto di proprietà ad Atene (C06);
  - un accusato di empietà che se ne va (C08).

  È più di un antefatto, ma non diventa una biografia completa: la vita privata entra solo dove dispone di qualcosa, cioè nel testamento (C10);
- **a metà capitolo il protagonista diventa l'oggetto.** Dal 322 a.C. il soggetto delle frasi non è più Aristotele ma chi ha in mano i testi. Ad Aristotele il testo torna solo quando qualcuno, nella seconda vita, misura ciò che è suo: Tommaso con il *Liber de causis* (C32); Galileo con IV.8 (C22);
- **la seconda vita è fatta di atti datati.** Dal IX secolo quasi ogni tappa ha un manoscritto, una traduzione, uno statuto o una condanna (C26-C38).

**Struttura temporale: in avanti, dopo un'apertura fuori dal tempo.**
- **L'apertura** descrive l'oggetto come lo trova il lettore, al presente: non è un evento datato.
- **Dal 384 a.C. il capitolo va in avanti fino al 1638.** Dentro la vita ci sono tre brevi sguardi in avanti, ciascuno legato a un testo o a un oggetto, non a una persona:
  - l'ectocotile riconosciuto fra il 1829 e il 1856 (C18);
  - la lettura di Rovelli (C23);
  - il papiro acquisito nel 1890 e pubblicato nel 1891 (C07).

  Il testo li dà come conferme o letture successive, in una o due frasi ciascuno; non ne aggiunge altri.
- **Un tratto parallelo locale:** la via greca e la via siriaco-araba, dal 200 circa al 1198, che convergono nel latino del XII-XIII secolo.
- **L'ultimo paragrafo continua nella direzione del capitolo** e non torna indietro.

**Perché è diversa dai pilota:**
- il capitolo 1 va all'indietro dall'istituzione all'uomo;
- il 6 va in avanti dentro una vita, con una sezione all'indietro sui precedenti;
- il 13 è parallelo per tutta la lunghezza.

Qui il tempo va in avanti, ma il soggetto cambia natura a metà strada, dalla persona all'oggetto. Il tratto parallelo è locale come i «due registri» del 6, ma di natura diversa: là un uomo e la sua officina, qui due vie di trasmissione documentate negli stessi secoli. Il Writer non lo chiama «due registri», «due fili» o «due strade»: il titolo «Due strade» dell'ipotesi cade per l'eco con «Due registri».

**Scala:**
- l'indirizzo di una riga (l'apertura);
- una vita di sessantadue anni, con due anni a Lesbo;
- quasi venti secoli di oggetto, dalla morte (322 a.C.) al 1638;
- il 1831 dell'apertura;
- l'Ottocento dei zoologi.

Lo spazio maggiore va alla vita e al XIII secolo, dove il registro ha più documenti. Il capitolo 1 copre una scala simile, circa ventiquattro secoli. L'eco è voluta: entrambi i capitoli parlano di un testo che sopravvive al suo uomo. Lì però si risale lungo un'istituzione e la vita si riduce a pochi dati; qui si scende lungo l'oggetto, e la vita ha il suo spazio.

### Apertura

**Preferita: l'indirizzo di una frase (tipo: l'oggetto).** Chi cerca oggi una frase di Aristotele la trova con un indirizzo: un titolo, un libro, un capitolo, e poi un numero di pagina, una colonna e un numero di riga. Per esempio *De generatione animalium* III.10, 760b27-33 (C20), o *Fisica* IV.8, 217b20 (C21).
- **La numerazione.** Pagina, colonna e riga sono dell'edizione dell'Accademia prussiana curata da Immanuel Bekker nel 1831 (C13). La forma «pagina, colonna a o b, riga» è nel [SHADOW] del dossier, legata a C13.
- **Il testo.** Ciò che sta a quell'indirizzo è un testo di scuola: appunti di lezione, bozze rielaborate, compilazioni (C12), con rielaborazioni della scuola (C17).
- **Ciò che manca.** I libri che Aristotele pubblicò, i dialoghi, sono perduti salvo frammenti (C12). Si dice dopo la descrizione dell'oggetto, non come attacco.
- **La posta in gioco, nel primo blocco:** quanto di ciò che sta a quell'indirizzo è suo, e chi ha fatto il resto (l'ordine, i titoli, i numeri, l'autorità).
- **Perché contiene il problema.** In un indirizzo il lettore ha già quasi tutto il capitolo: le parole di un uomo, la redazione di una scuola, l'ordine di un editore antico (ricostruzione), le copie di Bisanzio, i numeri di un filologo dell'Ottocento.
- **Perché è un tipo nuovo:**
  - il capitolo 1 apre su un atto di Stato datato, il 6 su un obbligo di pagamento, il 13 su una scena costruita su un'assenza;
  - l'oggetto non è stato usato;
  - non è un evento, quindi niente data piena nel primo paragrafo;
  - il 1831 entra dopo che l'oggetto è stato descritto, non in testa alla prima frase.
- **Vincoli sulla prima frase:**
  - non «Aristotele nacque»;
  - non un'antitesi («un'edizione, non un libro»);
  - non una frase su ciò che Aristotele non fece;
  - non una frase sul processo di ricerca.
- **Esempio d'indirizzo.** Il Writer sceglie quello che vuole fra quelli del registro. Se usa la frase sulle api, la cita per intero una volta sola: o qui o nel beat 3, non in entrambi.

**Alternativa ammessa: Cicerone lettore dei libri perduti** (C12). Nel I secolo a.C. Cicerone poteva ancora leggere i dialoghi che Aristotele aveva pubblicato e ne lodava lo stile come un «fiume d'oro». Di quei libri restano frammenti; restano invece i testi interni alla scuola. È documentato, apre su un lettore e non su una data, e porta subito la posta. Se si sceglie questa, Cicerone non torna nel beat 5.

**Non ammesse:**
- **la scena della laguna** (opzione B dell'ipotesi): nessun claim la sostiene (C18, C19, `limitations`);
- **Parigi 1255** (opzione C): un atto datato in apertura, e la forma retrospettiva del capitolo 1;
- **«Il libro che non scrisse» come attacco:** sarebbe la terza apertura sull'assenza;
- **la cantina di Scepsi:** è tradizione, e aprire su di essa inviterebbe a inventarne la scena;
- **il papiro della *Costituzione degli Ateniesi* (1890-1891):** un ritrovamento moderno datato, seguito da un salto alla nascita. È la sagoma «un punto, poi indietro fino alla nascita» dei capitoli 6 e 13; e il testo è forse di un allievo (C07). È materiale per il beat 4.

### Chiusura

**Preferita: la confutazione del 1638 (una conseguenza, con una data)** (C22, C21).
- Nei *Discorsi e dimostrazioni matematiche intorno a due nuove scienze* (1638) Galileo confuta la legge di *Fisica* IV.8, polemizzando con gli aristotelici del suo tempo (C22, `limitations`).
- Con l'esperimento mentale dei due corpi e lo studio del moto accelerato mostra due cose: che corpi dello stesso materiale cadono quasi insieme, e che il moto nel vuoto non sarebbe istantaneo.
- **Perché paga la domanda dell'apertura.** Il capitolo ha mostrato che l'ordine, le copie, le vie e l'autorità del corpus sono di altri. Quando qualcuno attacca il corpus nel punto decisivo, colpisce una dottrina che è di Aristotele nel senso forte del capitolo: il contenuto di IV.8, che il lettore ha letto nel beat 3. L'attacco è però contro chi la insegnava come autorità. Il lettore tiene insieme le due cose senza che il testo gliele indichi.
- **Perché rispetta i passaggi leggeri:**
  - non è memoria postuma ma una conseguenza;
  - non torna indietro nel tempo;
  - non è in cerchio sull'apertura;
  - non è un elenco di altri;
  - non misura quanto si sa.
- **Condizioni:**
  - l'ultima frase sta sul contenuto della confutazione o sul libro che la contiene: non un verdetto («finalmente», «crollò», «il freno»), non una battuta;
  - l'ultima frase non usa le parole del titolo («catalogo», «mondo»);
  - nessun accostamento costruito per l'ironia con i numeri dei commenti del 1500-1650 nelle ultime due frasi;
  - Rovelli non viene dopo Galileo: sta nel beat 3, o in una nota al paragrafo di Galileo;
  - niente sviluppo oltre ciò che C22 dice: il resto è del capitolo 8.

**Alternativa ammessa, solo se l'apertura è quella di Cicerone: l'edizione di Bekker (1831)** (C13). Il paragrafo su Galileo viene prima. L'ultima frase sta sull'edizione che fissa la numerazione con cui Aristotele si cita, cioè sull'ultimo che ha fatto l'oggetto. Con l'apertura preferita (l'indirizzo Bekker) questa chiusura sarebbe in cerchio, la forma del solo capitolo 1, e non è ammessa.

**Non ammesse:**
- **la frase sulle api accostata a «il Filosofo» o all'obbligo del 1255:** è un accostamento ironico e un ritorno di sedici secoli nell'ultimo paragrafo;
- **i commenti del 1500-1650 come ultima frase, dopo Galileo:** è un accostamento ironico («confutato, eppure commentato come mai»);
- **Rovelli come ultima parola:** è la memoria moderna, e un verdetto di riabilitazione;
- **l'ectocotile e Steenstrup come ultima parola:** è memoria del biologo, in un accostamento con l'errore di Cuvier.

Nessuna sintesi, nessuna frase memorabile per effetto, nessun riassunto della linea, nessuna domanda retorica.

## Beat list validata

Ordine e proporzioni sono quelli che il materiale sostiene. Il Writer può fondere beat contigui (3 e 4; 6 e 7), spostare un dettaglio o scegliere titoli propri per le sezioni; non aggiunge scene. I tag indicano la dimensione analitica prevalente, non sezioni della prosa; le funzioni di paragrafo sono strumenti di progetto, non regole. Sequenza: oggetto / vita / vita / vita / vita e seconda vita / seconda vita ×4.

### Beat 1 — L'indirizzo
**Tag:** [ALL] [SECONDA VITA] — realizzazione
**Target:** circa 550 parole
**Funzione:** Hook ed Establish: l'oggetto e la posta in gioco.
**Materiale (solo dal registro):**
- La numerazione di Bekker, 1831, Accademia prussiana (C13); un indirizzo d'esempio (C20 o C21 o C03).
- Che testi sono: appunti di lezione, bozze rielaborate, compilazioni interne (C12), con rielaborazioni della scuola (C17).
- I dialoghi pubblicati perduti salvo frammenti (C12).
- Facoltativo qui, altrimenti nel beat 5: il catalogo di Diogene Laerzio (146 titoli, 445.270 righe) contro i circa 31 trattati conservati (C13).
- Facoltativo qui, altrimenti nel beat 5: il titolo *Metafisica* come «le cose dopo la fisica», attribuito ad Andronico secondo la ricostruzione prevalente (C15).

**Limiti da rispettare:**
- nessuna data piena nel paragrafo, nessuna data in testa alla prima frase;
- nessuna frazione della perdita;
- il registro non dice chi abbia diviso i trattati in libri e capitoli: il testo non lo attribuisce;
- Andronico e il titolo solo come ricostruzione;
- la posta si pone come domanda del capitolo, senza annunciare «seconda vita» o «linea».

### Beat 2 — Da Stagira a Lesbo (384-343 a.C.)
**Tag:** [ALL] [VITA] — origine; la persona nel suo contesto
**Target:** circa 650 parole
**Funzione:** Establish: chi era, da dove veniva, che cosa imparò e da chi si staccò.
**Materiale:**
- **Stagira.** Nascita nel 384 a.C.; il padre Nicomaco, medico e amico del re Aminta III di Macedonia (C01).
- **L'Accademia.** Dal 367 circa, a diciassette anni circa, fino alla morte di Platone nel 347 (C02).
- **La rottura con le Idee, nei suoi testi.** Tre punti (C03):
  - il bene si dice in molti modi, contro l'unica Forma del Bene (*Etica Nicomachea* 1096a28);
  - le Idee separate non spiegano il mutamento né la causa efficiente (*Fisica* II.2);
  - nei viventi la forma non si separa dalla materia.

  Una frase difendibile per ciascuno, o una sola per tutti e tre.
- **Asso e Lesbo.** Circa tre anni ad Asso presso Ermia, circa due a Lesbo (344-343 circa) con Teofrasto; il matrimonio con Pizia; le ricerche di biologia marina. È ricostruzione (C04).
- **Le fonti della vita.** Strabone e Plutarco scrivono tre-quattro secoli dopo, Diogene Laerzio circa cinque secoli e mezzo dopo (C11). Si dice dove cambia ciò che il lettore capisce: qui, o al beat 5.

**Limiti da rispettare:**
- Pizia senza il luogo del matrimonio;
- Ermia senza «ex accademico»;
- Teofrasto senza luogo di nascita (né Lesbo né Ereso: non sono nel claim);
- nessun debito positivo verso Platone oltre i vent'anni di formazione;
- nessun ritratto fisico (gli aneddoti di C09 sono tradizione, e qui non servono);
- non aprire il beat con la formula «Aristotele nacque a Stagira nel 384» se il beat apre una sezione.

### Beat 3 — Il polpo, le api, il vuoto
**Tag:** [ALL] [VITA] — origine (contenuto); conseguenze
**Target:** circa 800 parole
**Funzione:** Complicate: l'osservatore e il teorico nella stessa opera, ciascuno con il suo testo. Far vedere come funzionava, prima di dire chi aveva ragione.
**Materiale:**
- **Lesbo nei testi.** Le opere zoologiche contengono molti toponimi di Lesbo, in particolare della laguna di Pirra, oggi golfo di Kalloni. Ne deriva la ricostruzione di un lavoro di osservazione sul posto (C19; Thompson 1910, Leroi 2014).
- **L'ectocotile.** In *Historia animalium* (IV.1, 524a; V.6, 541b) Aristotele descrive il braccio con cui il polpo maschio si riproduce. Riferisce in parte osservazioni di pescatori ed è cauto sul meccanismo (C18, `limitations`).
- **La conferma, sguardo in avanti in due frasi.** Nel 1829 Cuvier prese l'organo staccato nella femmina per un verme parassita (*Hectocotyle octopodis*). Fra il 1851 e il 1856 Vérany, Vogt, Müller e la monografia di Steenstrup (1856) ne riconobbero la funzione riproduttiva (C18).
- **La regola sulle api** (*De generatione animalium* III.10, 760b27-33): i fatti non sono ancora abbastanza accertati; se mai lo saranno, si dovrà dar credito all'osservazione più che alle teorie, e alle teorie solo se concordano con i fatti osservati (C20). Si cita nella resa italiana del dossier, dichiarandola come resa, oppure si parafrasa.
- **La fisica** (*Fisica* IV.8, 215a25-217b20; VIII.4). Moto naturale e moto violento; velocità di caduta proporzionale al peso e inversa alla densità del mezzo; nessun vuoto separato, perché vi si avrebbe velocità infinita o uguale per tutti i corpi. La frase finale del passo: «non esiste un vuoto separato» (217b20; dalla traduzione di Hardie e Gaye) (C21).
- **La lettura di un fisico** (C23, attribuita). Per Carlo Rovelli la legge descrive correttamente la caduta di un corpo immerso in un fluido a velocità costante. Ad Aristotele mancano la formulazione matematica, il principio di Archimede e la legge dell'accelerazione. Qui senza nominare Galileo, che arriva alla fine del capitolo.

**Limiti da rispettare:**
- nessuna scena: niente Aristotele sulla riva, niente seppie aperte, niente tempo atmosferico, niente flora e fauna della laguna;
- il passo dell'ectocotile non si colloca nella laguna;
- non si scrive che Steenstrup lesse Aristotele o che ne fu guidato;
- la regola sulle api è dichiarata a proposito della biologia. Il testo può accostarla alla fisica di IV.8, ma senza dire che Aristotele la tradì: dice ciò che i due testi dicono (C20, `limitations`);
- Rovelli non fa di Aristotele un precursore di Newton;
- niente «genio», niente «primo scienziato», niente «come nessuno per secoli».

### Beat 4 — Pella e il Liceo (343-323 a.C.)
**Tag:** [ALL] [VITA] — origine, realizzazione
**Target:** circa 600 parole
**Funzione:** Establish e Complicate: il lavoro diventa collettivo, e il testo che ne esce non è di uno solo.
**Materiale:**
- **Pella, mezzo paragrafo.** Nel 343 Filippo II lo chiama come precettore del tredicenne Alessandro. La durata si ricostruisce in due o tre anni; alcune tradizioni arrivano a otto. Le fonti sono tarde, Plutarco su tutte, e idealizzano il rapporto (C05).
- **Il ritorno ad Atene nel 335.** Da meteco, cioè da straniero residente, non poteva possedere immobili in città. La scuola nasce nel ginnasio pubblico di Apollo Licio, il Liceo, con i Peripatetici: ricerche collettive e una biblioteca, fino al 323 (C06).
- **Le raccolte.** 158 costituzioni di città greche, secondo Diogene Laerzio V.27 (C07). Ne resta una, la *Costituzione degli Ateniesi*: un papiro egiziano acquisito dal British Museum nel 1890 (BM Papyrus 131) e pubblicato da Frederic G. Kenyon nel gennaio 1891. Alcuni studiosi ne attribuiscono la stesura materiale a un allievo, sotto la supervisione di Aristotele (C07, `limitations`).
- **Gli strati della scuola** dentro i trattati (C17).
- **La *Politica*, libro I** (C24), con i luoghi:
  - lo schiavo «per natura», privo di una facoltà deliberativa propria (I.5, 1254b; I.13, 1260a);
  - la donna, che ha la facoltà deliberativa ma «senza autorità», *akuron* (I.13, 1260a12-14).

**Limiti da rispettare:**
- niente conquiste di Alessandro, niente animali mandati dall'Asia;
- niente etimologia di «Peripatetici» dal *peripatos* (è solo nel dossier);
- del papiro, niente verso né rotoli (solo nel [SHADOW]);
- la *Politica* si cita senza anacronismi e senza assoluzioni («era il suo tempo»), e il testo non le attribuisce usi successivi, che non sono nel registro;
- il legame fra le 158 costituzioni e la *Politica* non si afferma come causa.

### Beat 5 — Calcide, la cantina, Roma (323 a.C. - I secolo a.C.)
**Tag:** [ALL] [VITA] [SECONDA VITA] — controllo, realizzazione
**Target:** circa 850 parole
**Funzione:** Pivot: il controllo passa di mano, e il racconto passa dall'uomo all'oggetto.
**Materiale:**
- **La fuga.** Dopo la morte di Alessandro a Babilonia (323), nel clima antimacedone, Eurimedonte e Demofilo accusano Aristotele di empietà (*asebeia*). Aristotele lascia Atene per Calcide, in Eubea, dove muore di cause naturali nel 322 (C08).
- **Facoltativo:** la frase sugli Ateniesi che non devono peccare due volte contro la filosofia, solo come racconto tardo, dichiarato (C09).
- **Il testamento** (Diogene Laerzio V.11-16, ritenuto autentico dalla maggior parte degli studiosi) (C10):
  - dispone di Erpillide e dei figli Pizia e Nicomaco;
  - nomina Antipatro esecutore e Teofrasto tra i tutori;
  - libera alcuni schiavi;
  - non nomina né la biblioteca né i libri.
- **Scepsi, come tradizione** (Strabone XIII.1.54; Plutarco, *Silla* 26; C14):
  - la biblioteca passa a Teofrasto, poi a Neleo di Scepsi;
  - gli eredi la nascondono in una cantina per sottrarla ai re di Pergamo, e i rotoli si guastano per l'umidità e le tarme;
  - il bibliofilo Apellicone di Teo li compra;
  - nell'86 a.C. Silla prende Atene e porta la biblioteca a Roma, dove vi accedono il grammatico Tirannione e Andronico di Rodi.

  Strabone scrive circa tre secoli dopo, Plutarco circa quattro, e probabilmente dipende da Strabone o da una fonte comune (C14, C11).
- **Il disaccordo moderno** (C16): Barnes critica il mito dell'edizione romana unica e salvifica; Primavesi rivaluta, su base filologica, il ritrovamento e l'ordinamento di Andronico.
- **Andronico** (C15, ricostruzione). Nel I secolo a.C. ordina i trattati e dà loro titoli e sequenza stabili. Colloca la «filosofia prima», che Aristotele chiamava anche «sapienza», dopo i libri di fisica, con l'etichetta *ta meta ta physika*: da qui *Metafisica*. Il suo catalogo non ci è arrivato.
- **Cicerone, se non è in apertura** (C12). Nello stesso secolo i dialoghi circolano ancora, e Cicerone ne loda lo stile come un «fiume d'oro» (*Academica Priora* 38.119).

**Limiti da rispettare:**
- la cantina non si mette in scena: è un racconto di Strabone, e si racconta come racconto;
- «scomparvero per secoli» non è nel registro;
- «nello stesso secolo», non «negli stessi anni», per Cicerone e Andronico;
- il silenzio del testamento sui libri si dice nella forma diretta, non con la dislocazione «i libri, il testamento non li nomina»;
- il testamento non prova che i libri andassero a Teofrasto, e non prova il contrario;
- Barnes e Primavesi nella forma di C16, senza aggiungere argomenti.

### Beat 6 — Da Afrodisia a Cordova (200 circa - 1198)
**Tag:** [ALL] [SECONDA VITA] — diffusione, memoria
**Target:** circa 850 parole
**Funzione:** Complicate: due vie negli stessi secoli, ciascuna con testi e commenti.
**Materiale:**
- **I commentatori greci.** Alessandro di Afrodisia, verso il 200, detto «il Commentatore» nell'antichità, e i commentatori neoplatonici fanno dei trattati l'oggetto di un'esegesi sistematica (C25). Gran parte dei loro commenti è sopravvissuta solo in parte o in traduzione araba (C25, `limitations`).
- **Bisanzio.** Il testo greco viene copiato senza interruzione. Dalla traslitterazione in minuscola del IX-X secolo restano il *Vindobonensis phil. gr. 100* (*J*, metà del IX secolo, Vienna) e il *Parisinus gr. 1853* (*E*, X secolo, Parigi). La sopravvivenza del testo greco non dipese dalle traduzioni arabe. Delle copie più antiche in maiuscola restano solo rari frammenti (C26).
- **Baghdad.** Fra l'VIII e il X secolo, nel movimento di traduzione abbaside, sotto al-Ma'mun (813-833), il medico cristiano nestoriano Hunayn ibn Ishaq (809-873) e altri traducono Aristotele dal greco in siriaco e in arabo (C27, Gutas).
- **I commentatori arabi e persiani.** Al-Farabi (870-950 circa), Avicenna (980-1037) e Averroè (Ibn Rushd, 1126-1198, Cordova) commentano e rielaborano Aristotele (C28).
- **Intanto in latino.** Prima del XII secolo l'Occidente latino ha quasi soltanto la *logica vetus*, cioè *Categorie* e *De interpretatione*, tradotta e commentata da Boezio (480-524 circa). Boezio voleva tradurre tutto Aristotele e Platone, e ne completò solo una parte (C29).

**Limiti da rispettare:**
- la Casa della Sapienza (*Bayt al-Hikma*) si nomina, se si nomina, senza farne il centro della traduzione: il suo ruolo è discusso (C27, `limitations`);
- il figlio di Hunayn non è nel claim;
- l'Islam come religione e Stato è del capitolo 4;
- né «gli arabi salvarono Aristotele» né il contrario («gli arabi non servirono»): il testo dice che cosa fece ciascuna via;
- nessun titolo di sezione con «Due»;
- fra Andronico (I secolo a.C.) e Alessandro di Afrodisia (200 circa) il registro non ha nulla: il testo non riempie il salto.

### Beat 7 — In latino, da due lingue (XII-XIII secolo)
**Tag:** [ALL] [SECONDA VITA] — diffusione, realizzazione
**Target:** circa 550 parole
**Funzione:** Resolve, parziale: le due vie si incontrano nel latino, con nomi e lingue.
**Materiale:**
- **Dal greco.** Giacomo da Venezia (attivo fra il 1125 e il 1154 circa) traduce in latino *Fisica*, *De anima*, *Analitici posteriori* e i primi libri della *Metafisica*. Della sua vita si sa pochissimo (C30).
- **Dall'arabo, a Toledo.** Nella seconda metà del XII secolo Gerardo da Cremona (morto nel 1187) e Domenico Gundisalvo traducono opere di Aristotele trasmesse in arabo (fra cui *Fisica*, *De caelo*, *Analitici posteriori*) e trattati di al-Farabi e di Avicenna (C31).
- **Averroè in latino.** Nel XIII secolo Michele Scoto ed Ermanno Alemanno traducono i commenti di Averroè (C31). Circolano circa trent'anni dopo la sua morte, e ne fanno «il Commentatore» delle università (C28): l'epiteto che era stato di Alessandro di Afrodisia (C25).
- **Moerbeke.** Guglielmo di Moerbeke (1215-1286 circa) traduce o rivede dal greco quasi l'intero corpus, servendosi anche di manoscritti bizantini e delle traduzioni di Giacomo; per la prima volta traduce la *Politica* (C32). Il *Liber de causis* può stare qui o nel beat 8.

**Limiti da rispettare:**
- niente Sicilia: non è nel claim;
- Moerbeke «tradusse o rivide», non «tradusse tutto»;
- l'accostamento dei due «Commentatori» si dà come fatto, una volta, senza sottolinearlo.

### Beat 8 — Vietato, poi obbligatorio (1210-1323)
**Tag:** [ALL] [SECONDA VITA] — controllo, conseguenze, memoria
**Target:** circa 950 parole
**Funzione:** Complicate e Resolve: in quarantacinque anni gli stessi libri passano dal divieto all'obbligo, poi la sintesi e la sua contestazione.
**Materiale:**
- **1210.** Un sinodo provinciale riunito a Parigi sotto l'arcivescovo di Sens vieta la lettura pubblica o privata dei *libri naturales* di Aristotele e dei loro commenti, sotto pena di scomunica. Il divieto vale per Parigi, non per altre sedi come Tolosa (C33).
- **1215 (agosto).** Gli statuti del legato papale Roberto di Courçon prescrivono la logica vecchia e nuova nei corsi ordinari e l'*Etica* nei giorni festivi. Vietano espressamente: «I libri di Aristotele sulla Metafisica o sulla Filosofia naturale, o i compendi di queste opere, non siano letti» (C34; resa italiana dalla traduzione inglese della University of Pennsylvania, da dichiarare).
- **1231 (13 aprile).** Gregorio IX, con la bolla *Parens scientiarum*, mantiene la sospensione finché i libri non siano esaminati e «purgati da ogni sospetto di errore». La commissione non portò a termine una revisione formale (C35).
- **1255 (19 marzo).** Gli statuti della Facoltà delle Arti di Parigi rendono obbligatoria la lettura di quasi tutte le opere note di Aristotele, fra cui *Fisica*, *Metafisica*, *De anima* ed *Etica*; i commenti di Averroè diventano la principale letteratura secondaria (C36, con Hasse).
- **Tommaso** (1225-1274). Dodici commenti alle opere di Aristotele fra il 1267 e il 1273; Aristotele adottato come «il Filosofo»; l'armonia fra ragione filosofica e fede, contro l'intelletto unico di Averroè (C37). Facoltativa, la frase dal commento al *De trinitate* di Boezio (2.3c), citata da Pasnau: ciò che nelle parole dei filosofi si trova contrario alla fede non è filosofia ma un abuso della filosofia, per un difetto della ragione ([SHADOW] legato a C37, resa italiana dichiarata).
- **Il *Liber de causis***, se non è nel beat 7. Nel 1268 Moerbeke traduce gli *Elementi di teologia* di Proclo, e Tommaso riconosce che il *Liber de causis* non era di Aristotele (C32).
- **1277 e dopo** (C38):
  - il 7 marzo il vescovo di Parigi Étienne Tempier condanna 219 proposizioni; alcune toccano tesi di Tommaso, mentre l'elenco colpisce anzitutto l'aristotelismo radicale;
  - lo stesso mese, a Oxford, Robert Kilwardby condanna tesi tomiste;
  - dopo la canonizzazione di Tommaso (1323) Parigi chiarisce che le condanne non riguardano il suo insegnamento.

**Limiti da rispettare:**
- il quadro dei quattro atti è il cuore documentario del capitolo: date esatte e soggetti con nome. Il testo non drammatizza: sono atti, non scene;
- vedi «Parti di claim verificati da usare con cautela» su C38: niente «arcivescovo di Oxford»; nessuna tesi specifica assegnata all'una o all'altra lista; niente «1325»;
- «il Filosofo» sì; il testo non cita un passo della *Summa* come fonte dell'epiteto (C37, `limitations`);
- niente «Aristotele cristiano» come slogan;
- niente parallelo esplicito con i programmi d'esame cinesi del capitolo 1;
- la frase breve che attribuisce la decisione («La decisione fu della Facoltà») non si usa: i soggetti stanno nei verbi.

### Beat 9 — Le stamperie e il bersaglio (1495-1638)
**Tag:** [ALL] [SECONDA VITA] — conseguenze, diffusione
**Target:** circa 600 parole
**Funzione:** Land: l'autorità dura oltre il Medioevo, e la sua ultima conseguenza è una confutazione.
**Materiale:**
- **L'edizione greca completa di Aldo Manuzio** (1495-1498) (C39). Manuzio è già presentato nel capitolo 6. Il registro non dice che fosse la prima: il testo non lo scrive.
- **Facoltativa, in nota:** l'edizione di Erasmo e Grynaeus, datata al 1531 secondo Silvestre (C39, `limitations`).
- **I commenti.** Fra il 1500 e il 1650 si scrissero più commenti latini ad Aristotele che nell'intero millennio precedente, nelle università cattoliche e protestanti (C39; Lines, sui dati di Lohr).
- **Le pubblicazioni.** Fra il Quattrocento e il primo Seicento uscirono in Europa fra 3.000 e 4.000 pubblicazioni aristoteliche. A Lione si passò da 88 edizioni (1496-1549) a 125 (1550-1600), più 42%, dai commentari con Averroè ai tascabili umanistici e ai gesuiti di Coimbra, i Conimbricensi (1594-1600) (C40, Silvestre). Le cifre di Lione in nota, se il testo le appesantisce.
- **Galileo** (C22, con C21): vedi «Chiusura».

**Limiti da rispettare:**
- le condizioni della chiusura (sopra);
- nessuna «smentita di un luogo comune» sul declino dell'aristotelismo: i numeri bastano;
- nessuna spiegazione di che cosa la stampa abbia fatto al libro (capitolo 6);
- niente sviluppo della meccanica di Galileo (capitolo 8);
- se Rovelli non è nel beat 3, sta in nota a questo paragrafo e non nell'ultima frase.

## Sequenze da rendere leggibili

Solo dove il registro le sostiene. I passaggi non documentati restano visibili come tali. Nella prosa non diventano l'immagine della catena con gli anelli (capitoli 1 e 13): sono sequenze di persone, atti e date.
- **Il testo:**
  1. lezioni e ricerche del Liceo (C06, C07, C12, C17);
  2. la morte e un testamento che non nomina i libri (C08, C10);
  3. *[Scepsi: tradizione di Strabone e Plutarco, C14; discussa, C16]*;
  4. Andronico a Roma (C15, ricostruzione);
  5. *[I-II secolo: assente dal registro]*;
  6. i commentatori greci (C25);
  7. le copie bizantine in minuscola, IX-X secolo (C26);
  8. il latino del XII-XIII secolo, dal greco (C30, C32) e dall'arabo (C31);
  9. Parigi (C33-C36);
  10. Tommaso, il *Liber de causis*, il 1277 (C32, C37, C38);
  11. la stampa e i commenti (C39, C40);
  12. Galileo (C22);
  13. la numerazione di Bekker, nell'apertura (C13).
- **La via siriaco-araba:**
  1. Baghdad e Hunayn ibn Ishaq (C27);
  2. al-Farabi e Avicenna (C28);
  3. Averroè a Cordova (C28);
  4. Toledo (C31);
  5. Michele Scoto ed Ermanno Alemanno (C31);
  6. «il Commentatore» delle università (C28, C36).

  Il passaggio siriaco prima di Baghdad, oltre a Hunayn, non è nel registro.
- **Il latino prima del XII secolo:** solo la *logica vetus* di Boezio (C29).
- **L'osservazione:** *Historia animalium* (C18), poi Cuvier nel 1829, poi Vérany, Vogt, Müller e Steenstrup fra il 1851 e il 1856 (C18).
- **La fisica:** *Fisica* IV.8 (C21), poi l'obbligo del 1255 (C36), poi i commenti del 1500-1650 (C39), poi Galileo nel 1638 (C22). La lettura di Rovelli (C23) sta fuori dalla sequenza, come interpretazione.

## Reviewer readiness notes

- **Tension points validati:**
  1. I libri pubblicati sono perduti; i testi di scuola sono sopravvissuti, e sono quelli che leggiamo (C12).
  2. Il testamento dispone di persone e schiavi, e non nomina i libri; la loro sorte la racconta solo una tradizione di tre secoli dopo (C10, C14).
  3. L'ectocotile descritto da Aristotele, preso per un parassita da Cuvier nel 1829 (C18); nello stesso corpus, il vuoto negato in IV.8 (C21).
  4. Gli stessi libri vietati nel 1210 e nel 1215, sospesi nel 1231, obbligatori nel 1255 (C33-C36).
  5. Tommaso fa di Aristotele «il Filosofo», e nel 1277 tesi di Tommaso sono condannate (C37, C38).
  6. Tommaso riconosce nel corpus un libro che non è di Aristotele, grazie a una traduzione dal greco (C32).
  7. Fra il 1500 e il 1650 più commenti che nei mille anni precedenti (C39); nel 1638 la confutazione di IV.8 (C22). Il testo li dà in quest'ordine e non li accosta per l'ironia nell'ultima frase.
- **Guardie di proporzionalità:**
  - né «Aristotele genio della scienza» né «Aristotele freno della scienza»: il testo dà i testi, le conferme, le confutazioni e le letture con i loro autori, e non conclude;
  - i traduttori arabi non si esaltano né si riducono: hanno nomi, date e lingue (C27, C28, C31);
  - la schiavitù «per natura» e la donna *akuron* si citano con i luoghi, senza anacronismi e senza assoluzioni (C24), e non diventano un giudizio sull'intera opera;
  - Galileo non chiude come verdetto su «Aristotele»: confuta IV.8 (C22). Rovelli non riabilita «Aristotele»: legge una legge (C23);
  - Alessandro Magno occupa mezzo paragrafo (C05).

## NUF — Narrative Utility Functions

utility(factual) [BLOCCANTE]: La vita è data con date, luoghi, nomi e fonti, e con la distanza delle fonti dove conta: Stagira nel 384 a.C., il padre Nicomaco medico e amico di Aminta III (C01); l'Accademia dal 367 circa al 347 (C02); Asso e Lesbo con Teofrasto, come ricostruzione (C04); Pella dal 343, con la durata contesa del precettorato (C05); il ritorno del 335, la condizione di meteco e il Liceo nel ginnasio di Apollo Licio (C06); l'accusa di Eurimedonte e Demofilo, Calcide, la morte nel 322 (C08); gli aneddoti solo come tradizione (C09); il testamento in Diogene Laerzio V.11-16, con ciò che dispone e ciò che non nomina (C10); Strabone, Plutarco e Diogene Laerzio con i secoli che li separano dai fatti (C11) → score += 1

utility(factual) [BLOCCANTE]: Il corpus come oggetto è dato con cifre, nomi e grado di certezza: i dialoghi pubblicati perduti e il «fiume d'oro» di Cicerone, senza il paragone con l'argento (C12); i 146 titoli e le 445.270 righe del catalogo di Diogene Laerzio, i circa 31 trattati conservati e la numerazione di Bekker del 1831, senza una frazione della perdita (C13); le 158 costituzioni e il papiro della *Costituzione degli Ateniesi*, acquisito nel 1890 e pubblicato da Kenyon nel 1891 (C07); Scepsi come racconto di Strabone e Plutarco, con Silla nell'86 a.C. (C14); Andronico di Rodi e il titolo *Metafisica* come ricostruzione (C15); il disaccordo fra Barnes e Primavesi (C16); gli strati della scuola (C17) → score += 1

utility(factual) [BLOCCANTE]: Il contenuto attribuibile ad Aristotele è dato con i luoghi del testo: i tre punti della critica alle Idee (C03); l'ectocotile in *Historia animalium* IV.1 e V.6, con i pescatori, l'errore di Cuvier del 1829 e il riconoscimento del 1851-1856 (C18); i toponimi di Lesbo e della laguna di Pirra come ricostruzione di Thompson e Leroi, senza scena (C19); la regola sulle api di *De generatione animalium* III.10 (C20); la caduta dei gravi e il vuoto in *Fisica* IV.8 (C21), con la lettura di Rovelli attribuita (C23); lo schiavo per natura e la donna «senza autorità» nel libro I della *Politica* (C24) → score += 1

utility(factual) [BLOCCANTE]: La trasmissione e le istituzioni sono date con nomi, date e lingue: Alessandro di Afrodisia e i commentatori (C25); i codici bizantini *J* ed *E* (C26); Baghdad, al-Ma'mun e Hunayn ibn Ishaq (C27); al-Farabi, Avicenna e Averroè, tradotto in latino circa trent'anni dopo la morte (C28); Boezio e la *logica vetus* (C29); Giacomo da Venezia (C30); Gerardo da Cremona, Gundisalvo, Michele Scoto ed Ermanno Alemanno (C31); Moerbeke, la *Politica*, Proclo nel 1268 e il *Liber de causis* (C32); i divieti del 1210, del 1215 e del 1231 (C33-C35); gli statuti del 19 marzo 1255 (C36); Tommaso e i suoi dodici commenti (C37); le condanne del 7 marzo 1277 e il chiarimento dopo il 1323, senza titoli né attribuzioni che il claim non regge (C38); Manuzio, i commenti del 1500-1650 e le 3.000-4.000 pubblicazioni (C39, C40); i *Discorsi* di Galileo del 1638 (C22) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire, per ciò che chiamiamo Aristotele, che cosa viene dalle sue lezioni e ricerche; che cosa dalla formazione nell'Accademia (di cui conosce la durata e i punti di rottura); che cosa dalla scuola e dai pescatori; che cosa da editori, copisti, commentatori e traduttori con il loro nome; che cosa da sinodi, legati, papi, facoltà e vescovi. Riconosce anche ciò che non si separa, come gli strati della scuola dentro i trattati. Il capitolo non gli dice quanto spetti ad Aristotele → score += 1

utility(understanding) [BLOCCANTE]: Il lettore sa che cosa della vita e del corpus è documentato, che cosa è tradizione e che cosa è ricostruzione: le date, Lesbo e Pella, gli aneddoti, Scepsi, Andronico e il titolo della *Metafisica*, la stesura della *Costituzione degli Ateniesi*, la lettura di Rovelli. Sa distinguere il testo che legge, un'edizione di testi di scuola numerata nel XIX secolo, dai libri che Aristotele pubblicò → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può tenere separati il valore delle osservazioni e il peso degli errori di Aristotele, l'autorità che il suo testo ricevette da istituzioni e commentatori, e la confutazione del 1638, e giudicare da sé quanto l'una sia dipesa dalle altre. Il capitolo non gli dice se Aristotele fu un genio della scienza o un suo freno, e non ricava il merito dall'influenza → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può seguire le due vie per cui il corpus arrivò nel latino del XII-XIII secolo, la greca e la siriaco-araba, e dire che cosa diede ciascuna, con i nomi: copie, commenti e traduzioni dal greco da una parte; traduzioni dall'arabo e il commento di Averroè dall'altra. Nessuna delle due gli è presentata come la salvezza dell'altra → score += 1

utility(narrative) [QUALITATIVO]: Il corpus ha una sua avventura (le lezioni, un testamento muto sui libri, una cantina raccontata da altri, un ordine dato a Roma, due vie, un divieto e un obbligo, le stamperie, una confutazione) e il lettore la segue come la vita di un oggetto, in cui il soggetto delle frasi passa dall'uomo a chi ha in mano i testi. La precisione dell'osservatore dà sorpresa e rispetto senza farne un genio solitario; l'errore del fisico non diventa una condanna. Nessuna scena senza base, nessuna morale in chiusura, nessuna delle cadenze dei capitoli pilota (assenza in apertura, catena, chiusa nella memoria).

## Punti contesi e materiale da non usare

### Conflitti utilizzabili solo nella forma indicata
- **Scepsi e Andronico** (C14, C15, C16). Il racconto antico è tradizione, con le sue due fonti e la loro dipendenza. Andronico è ricostruzione prevalente, confidenza media. Barnes e Primavesi stanno nella forma di C16. Il testo non sceglie fra loro e non liquida il racconto.
- **La fisica** (C21, C22, C23). Il testo di IV.8, la confutazione di Galileo e la lettura di Rovelli, ciascuno con il suo autore. Nessuna sintesi del tipo «aveva ragione a metà».
- **Il precettorato** (C05): due o tre anni contro tradizioni fino a otto; nessuna cifra unica come certa.
- **Tommaso e il 1277** (C37, C38): una sintesi non pacifica, nella misura di C38. L'elenco del 1277 colpiva anzitutto l'aristotelismo radicale, Tommaso solo in alcuni articoli.
- **La sopravvivenza del greco e il ruolo arabo** (C26-C32): le due vie, ciascuna con ciò che diede.
- **Il declino rinascimentale** (C39, C40): i numeri, senza mettere in scena la smentita di una vecchia tesi storiografica.

### Parti di claim verificati da usare con cautela
- **C04:** «dove sposò Pizia» è ambiguo sul luogo: il testo non colloca il matrimonio. Le date di Asso e di Lesbo restano «circa».
- **C05:** le fonti antiche idealizzano il rapporto; Plutarco scrive circa quattro secoli dopo.
- **C06:** «Peripatetici» sì, l'etimologia no.
- **C07:**
  - «acquisito nel 1890», non «scoperto nel 1890»;
  - la stesura forse di un allievo;
  - del papiro, niente verso né numero dei rotoli.
- **C09:** solo come tradizione dichiarata, o si omette.
- **C10:** il testo testamentario è una copia del III secolo d.C. con possibili alterazioni minori. L'assenza dei libri riguarda il testo di Diogene Laerzio V.11-16.
- **C12:** solo «fiume d'oro» (o il latino di Cicerone); il paragone con l'argento di Platone non si usa.
- **C13:**
  - due unità diverse (titoli di un catalogo antico, trattati di un corpus moderno);
  - il conteggio varia fra 141 e 146 titoli, con altre cifre in Esichio e in Tolomeo al-Gharib (in nota, se serve);
  - nessuna frazione.
- **C15:** confidenza media; «secondo la ricostruzione più accolta»; il catalogo di Andronico è perduto.
- **C17:** gli strati si nominano, non si contano né si localizzano.
- **C18:**
  - parte dell'osservazione è dei pescatori, e Aristotele è cauto sul meccanismo;
  - il passo non è legato alla laguna;
  - nessun nesso fra Aristotele e Steenstrup.
- **C19:** nessuna scena, nessun clima, nessun gesto.
- **C20:**
  - la resa italiana è quella del dossier, non di un'edizione pubblicata: si dichiara come resa o si parafrasa;
  - il metodo riguarda la biologia;
  - se la si cita, la parola «bisognerà» resta: sta dentro la citazione e non è un cartello.
- **C22:** la polemica è contro gli aristotelici del tempo di Galileo; solo i due punti di IV.8.
- **C23:** l'interpretazione di un fisico teorico, contesa; Aristotele non diventa un precursore di Newton.
- **C27:** la Casa della Sapienza non come centro di traduzione; niente figlio di Hunayn.
- **C28:** «circa trent'anni dopo la morte».
- **C31:** niente Sicilia.
- **C32:** «tradusse o rivide»; Moerbeke rivide anche le traduzioni di Giacomo.
- **C37:** l'epiteto «il Filosofo» si usa; la fonte del registro (Pasnau) non lo usa, e il testo non cita un passo della *Summa*. La frase di Tommaso sul «abuso della filosofia» viene dal [SHADOW] legato a C37: si usa in resa dichiarata.
- **C38:**
  - il claim chiama Robert Kilwardby «arcivescovo di Oxford», ma Oxford non era sede arcivescovile: il testo scrive «a Oxford, Robert Kilwardby» senza il titolo;
  - il claim assegna alla lista di Tempier tesi come l'unità della forma sostanziale: il testo dice solo che alcune delle 219 proposizioni toccavano tesi di Tommaso, e che a Oxford furono condannate tesi tomiste, senza assegnare una tesi specifica all'una o all'altra lista;
  - il «1325» del dossier non si usa: «dopo la canonizzazione del 1323».

  Vedi «Domande aperte», n. 1.
- **C39:** l'edizione di Erasmo e Grynaeus si omette o si data al 1531 (Silvestre), non al 1516 (Lines).
- **C40:** i dati di dettaglio sono di Lione; le 3.000-4.000 pubblicazioni sono una stima europea.

### Nell'ipotesi, ma non nel registro
- «circa un terzo» delle opere conservato;
- la scena della laguna: Aristotele ospite di Teofrasto che apre una seppia o osserva i pesci;
- «con una cura che nessuno ebbe per quindici secoli»;
- flora, fauna e clima della laguna di Kalloni;
- il contenuto della logica del sillogismo, la classificazione degli animali, l'etica della virtù come abito;
- la cronologia interna delle opere (Jaeger 1923);
- Aristotele che «dettò» i trattati;
- «la biblioteca scompare per secoli»;
- Barnes e Primavesi insieme contro il racconto di Scepsi;
- «Bisanzio per i testi, Baghdad e Toledo per il commento» come divisione netta;
- «il freno fu l'uso del testo come autorità, non il metodo» come conclusione;
- la frase «su questo non abbiamo ancora visto abbastanza» (al suo posto, C20);
- il papiro «scoperto nel 1890»;
- il nome «Heinrich» per Müller (il claim dà solo il cognome).

### Nel dossier, ma non nel registro
Non si usano finché il Researcher non li aggiunge ai claim, se l'autore lo vuole:
- Teofrasto «originario di Lesbo»;
- Ermia «ex accademico»;
- Alessandro «già reggente a 15 anni»;
- Eurimedonte «sacerdote»;
- il *peripatos* come «passeggio coperto»;
- il paragone di Cicerone fra l'argento di Platone e l'oro di Aristotele;
- il papiro scritto sul verso, su quattro rotoli;
- la riabilitazione parigina «nel 1325»;
- il figlio di Hunayn ibn Ishaq;
- i pescatori «a Lesbo» (il claim dice solo «i pescatori»);
- «trasformarono i trattati in un sistema commentato», nella formula del dossier (il claim dice «oggetto di un'esegesi sistematica»);
- «l'irrigidimento autoritario dipese dall'uso istituzionale dei testi» (interpretazione del dossier in H5).

### Nel racconto corrente, ma né nel dossier né nel registro
- «Aristotele frenò la scienza per duemila anni»;
- «gli arabi salvarono Aristotele»;
- «Aristotele governò le università per due millenni» (vedi la core question);
- «il maestro di color che sanno» (Dante) e l'*ipse dixit* degli aristotelici;
- gli animali mandati da Alessandro dall'Asia;
- Aristotele come «primo scienziato» o «inventore della scienza» (il sottotitolo di Leroi non è un claim).

## Guardie per Writer ed Editor

- **Nessuna scena.** Il registro non ne sostiene nessuna: Lesbo è un luogo nei testi, Scepsi un racconto, Parigi una serie di atti. Nessun dialogo, pensiero, gesto o ambiente.
- **Si citano solo le parole che il registro o il [SHADOW] legato a un claim contiene:**
  - Cicerone (C12);
  - *De generatione animalium* III.10 (C20);
  - *Fisica* IV.8, 217b20 (C21);
  - *Politica* I.13, *akuron* (C24);
  - gli statuti del 1215 (C34);
  - Tommaso sul «abuso della filosofia» (C37);
  - la frase alla fuga, come tradizione (C09).

  Il resto si parafrasa. Le rese italiane di traduzioni inglesi si dichiarano tali.
- **Nessuna intenzione o stato d'animo** attribuito ad Aristotele, Teofrasto, Andronico, Tommaso, Tempier o Galileo, salvo ciò che i testi dicono di sé.
- **PRD § 7.**
  - L'autorità del corpus (influenza) non prova il merito delle sue tesi.
  - Gli errori della fisica non annullano il merito delle osservazioni.
  - Il testo non attribuisce ad Aristotele responsabilità per usi successivi della *Politica*, che il registro non documenta.
- **Agenti con nome a ogni passaggio:**
  - la scuola: Platone e l'Accademia; Teofrasto, il Liceo, i pescatori;
  - l'oggetto: Neleo, Apellicone, Silla, Tirannione, Andronico, Cicerone, i copisti bizantini, Bekker;
  - le vie: Alessandro di Afrodisia, i neoplatonici, Hunayn ibn Ishaq, al-Ma'mun, al-Farabi, Avicenna, Averroè, Boezio, Giacomo da Venezia, Gerardo da Cremona, Gundisalvo, Michele Scoto, Ermanno Alemanno, Moerbeke;
  - le istituzioni: il sinodo di Sens a Parigi, Roberto di Courçon, Gregorio IX, la Facoltà delle Arti, Tommaso, Tempier, Kilwardby;
  - l'età moderna: Manuzio, i Conimbricensi, Galileo;
  - gli studiosi: Cuvier, Vérany, Vogt, Müller, Steenstrup, Thompson, Leroi, Rovelli, Barnes, Primavesi, Gutas, Hasse, Lines, Silvestre.
- **Le forme dei pilota da non riprendere** (vedi «Pre-flight checks»):
  - catena e anelli, «mani», assenza in apertura;
  - «Dell'uomo restano», «conta chi», «bisogna» come cartello, «La decisione era di»;
  - «lo stesso» nell'ultima frase;
  - la lacuna dislocata, qui in forma diretta;
  - il «dunque» con antitesi, al massimo una volta.
- **Lessico del metodo.** «Seconda vita», «linea» e le etichette di certezza non si annunciano in apertura e non si riassumono in chiusura. Nessuna frase sul processo di ricerca.
- **Forma** (`STYLE_BIBLE.md` § Forma). Sezioni titolate, note a piè di pagina per le varianti dei cataloghi, le sigle dei codici, le cifre di Lione, le date delle edizioni, i nomi secondari. Una breve cronologia in fondo è facoltativa e utile, per un capitolo che copre quasi venti secoli.
- **Titoli di sezione.** Niente «Il nome» (capitolo 6), «L'uomo» (capitolo 1), «Gli anelli» (capitolo 13), niente titoli con «Due».
- **Nessun ammiccamento al presente**, anche se il capitolo apre su come si cita Aristotele oggi.
- **Gli id dei claim non compaiono nella prosa.**

## Domande aperte (non bloccanti)

1. **Correzione di C38 (al Researcher).** Due punti da correggere nel registro:
   - la sede di Robert Kilwardby (il claim dice «arcivescovo di Oxford»; a Oxford non c'era un arcivescovo);
   - quale lista conteneva l'unità della forma sostanziale.

   Finché non è fatto, il testo usa la forma prudente indicata sopra. Il Writer può partire.
2. **Il contenuto che manca (all'autore).** Il registro non contiene claim sulla logica del sillogismo, sulla classificazione degli animali né sull'etica. Così il capitolo mostra dell'Aristotele «autore» la critica a Platone, la zoologia, la fisica e la *Politica*. Il «catalogo» del titolo è sostenuto dalle raccolte del Liceo (C07), dalle opere zoologiche (C18, C19) e dal catalogo di Diogene Laerzio (C13), non da un sistema di classificazione. Se l'autore vuole un paragrafo sulla logica o sulla classificazione, il Researcher aggiunge i claim prima del Writer; altrimenti il testo nomina le opere senza esporle. Il titolo resta di lavoro (PRD § 4).
3. **Piccole aggiunte facoltative (al Researcher):** Teofrasto di Ereso a Lesbo; l'etimologia del *peripatos*; il verso del papiro e i suoi rotoli. Nessuna è necessaria al disegno.
4. **La lunghezza.** I tre pilota sono usciti fra 3.500 e 6.500 parole di testo. Qui il materiale documentato è largo: circa 6.400 parole sono un tetto ragionevole, non un obiettivo da raggiungere con riempitivi.

## Target finale

- **Estensione:** circa 6.400 parole di testo, note escluse, indicative. Per beat: 550, 650, 800, 600, 850, 850, 550, 950, 600.
- **Apertura:** l'indirizzo di una frase nell'edizione di Bekker, cioè l'oggetto come lo trova il lettore (C13, C12, C17); niente data piena nel primo paragrafo, niente data in testa alla prima frase, niente attacco sull'assenza. Alternativa: Cicerone lettore dei libri perduti (C12).
- **Punti centrali:**
  - il testamento che non nomina i libri e la cantina raccontata da altri (C10, C14);
  - l'osservatore e il teorico nello stesso corpus (C18, C20, C21);
  - le due vie (C25-C32);
  - i quattro atti di Parigi, dal divieto all'obbligo (C33-C36);
  - il *Liber de causis* (C32).
- **Chiusura:** la confutazione di *Fisica* IV.8 nei *Discorsi* di Galileo del 1638 (C22, C21), una conseguenza con una data, alle condizioni indicate. Alternativa, solo con l'apertura su Cicerone: l'edizione di Bekker del 1831 (C13). Non sulla memoria, non su un accostamento ironico, non su una parola del titolo, non sul grado di certezza, non su un elenco di altri, non su una domanda retorica.

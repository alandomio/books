# Note di rilettura avversaria — Capitolo 13 (`ratchet_review`, iterazione 2)

**Ruolo:** THE ADVERSARIAL REVIEWER (cricchetto per il lettore, sola verifica — `chapter_13.md` non modificato)
**Input verificati:** `.ralph/chapter_13/ratchet_units.json` (iterazione 2), `evidence_chapter_13.yaml` (bloccato), `dossier_chapter_13.md` (bloccato), `.ralph/chapter_13/locked_findings.json` (bloccato), `reader_check_13.md`, `STYLE_BIBLE.md`, `PRD.md` § 7.

## Fonti originali aperte e verificate per le frasi modificate nella sostanza
- **Fritz Haber**, *"The synthesis of ammonia from its elements"*, Nobel Lecture (2 giugno 1920, PDF integrale): `pp. 335–339` (pressione, catalizzatore di osmio, resa parziale per passaggio ~5%, ciclo chiuso di circolazione del gas, Le Chatelier).
- **Benjamin Johnson**, *Making Ammonia: Fritz Haber, Walther Nernst, and the Nature of Scientific Discovery* (Springer, 2022, Open Access, PDF integrale): Cap. 7 (`pp. 60–61`), Cap. 8 (`p. 68`, Zyklon A e Zyklon B), Cap. 9 (`pp. 77–81, 89`, processi industriali alternativi, tentativi diretti e quote mondiali 1913), Cap. 11.1.6 (`pp. 137–138`, capacità ingegneristiche e valvole a spillo di Le Rossignol), Cap. 12 (`pp. 151–156`, prova del 2 luglio 1909, contratti BASF, KWI Dahlem).
- **Bretislav Friedrich & Jeremiah James**, *"From Berlin-Dahlem to the Fronts of World War I"* (Springer, 2017, Open Access, PDF integrale): `pp. 25, 27–31` (direzione del KWI di Dahlem, esplosione del 17 dicembre 1914 con morte di Otto Sackur).
- **Bretislav Friedrich & Dieter Hoffmann**, *"Clara Immerwahr: A Life in the Shadow of Fritz Haber"* (Springer, 2017, Open Access, PDF integrale): `pp. 48–49, 54–63` (dottorato con Abegg, residenza dei coniugi Haber a Dahlem, `Table 1` p. 56, lettere di Edith Hahn del 5 maggio e Lise Meitner del 6 e 9 maggio 1915, lettere anteriori di Clara ad Abegg e a Tamaru, quadro multicausale a p. 63).
- **Verifiche web di riscontro:** brevetto tedesco `DE 438818` (Walter Heerdt / Degesch, depositato 20 giugno 1922, concesso 27 dicembre 1926).

---

## Esito sintetico per unità

- **U1 (`R-05`, `P02`, `P10`):** `R-05` **chiuso**; **0 `new_blocking`**.
- **U2 (`R-03`, `P03`):** `R-03` **chiuso**; **0 `new_blocking`**.
- **U3 (`R-04`, `P08`):** `R-04` **chiuso**; **0 `new_blocking`**.
- **U4 (`R-06`, `P19`, `P21`, `P23`):** `R-06` **chiuso**; **0 `new_blocking`**.
- **U5 (`R-07`, `P32`, `P33`):** `R-07` **chiuso**; **0 `new_blocking`**.
- **U6 (`R-01`, `R-02`, `P46`, `P51`, `P52`, `P53`, `P55`, `P57`):** `R-01` **chiuso**, `R-02` **chiuso**; **0 `new_blocking`**.

---

## Valutazione unità per unità

### U1 — Rilievo `R-05` (`P02`, `P10`)
- **Rilievo del lettore (`R-05`): `closed`.**
  `P02` resta invariato (rispettando la sezione «Da non toccare» del lettore). In `P10`, la lista secca «pressione, catalizzatore, circolazione» viene sciolta in una spiegazione lineare: perché l'alta pressione favorisce la formazione di ammoniaca, perché serve il catalizzatore di osmio per la velocità di reazione, perché a ogni passaggio si converte solo una piccola parte del gas e come il riciclo del gas residuo dopo la separazione dell'ammoniaca liquida renda ragione delle circa cinque ore di gocciolamento continuo del 2 luglio (richiamando espressamente la «circolazione del gas» della lettera del 3 luglio). Sono preservati il contributo di Robert Le Rossignol e la distanza fra la prova continua in laboratorio e l'impianto industriale.
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Il blocco bloccante dell'iterazione 1 su `P10` (`dossier_misreading`, `C10`) è stato rimosso: la frase generale che attribuiva al solo Le Rossignol tutte le parti destinate a reggere le 175 atmosfere del 1909 è stata sostituita da *«Il lavoro di Karlsruhe doveva molto anche alle capacità di costruttore di Le Rossignol: le valvole a spillo per dosare i gas le aveva costruite lui, da zero»*. La formulazione rientra esattamente in **Johnson (2022, Cap. 11.1.6, p. 137)** (*«depended significantly on Le Rossignol's engineering abilities. For example, he built the needle valves from scratch that were needed for the accurate dosing of gases»*) e in `C10`, coprendo il lavoro di Karlsruhe senza attribuire in esclusiva l'intero apparato del 1909 a Le Rossignol.
  - La spiegazione chimico-fisica di pressione, catalizzatore, conversione parziale per passaggio e circolazione a pressione costante trova riscontro diretto in **Haber (Nobel Lecture, 2 giugno 1920, pp. 335, 337–338)** e **Johnson (2022, Cap. 12, pp. 151–152)**; il richiamo alla «circolazione del gas» corrisponde esattamente al testo della nota bloccata `[^2]` (Smil 1999, p. 415).

---

### U2 — Rilievo `R-03` (`P03`)
- **Rilievo del lettore (`R-03`): `closed`.**
  Il capoverso elimina dal corpo il riferimento alla pubblicazione inglese di Vaclav Smil (già presente in `[^2]`), evita di ripetere le cinque ore e la presenza di Mittasch (già in `P02`) e concentra il testo sul punto decisivo della lettera: continuità della produzione e ripetibilità dell'esperimento (*«Non un colpo riuscito una volta, dunque, ma una produzione che non si interrompeva e una prova che si poteva rifare»*). Preserva la voce della lettera di lavoro e la distinzione fra ciò che il passo documenta e ciò che altri resoconti riferiscono sulle rese (affidando il confronto dettagliato a `[^3]`).
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Il blocco bloccante dell'iterazione 1 (`manuscript_error`, `C31`, `C10`) è stato corretto: l'aggiunta falsa «, non dalla lettera» è stata rimossa. La nuova chiusa (*«Quanta ammoniaca, nel passo che se ne conosce, non lo dice: le cifre di resa che circolano per quel giorno vengono da altrove.[^3]»*) ristabilisce esattamente il perimetro epistemico del testo corrente (*«se ne conosce il passo… Quanta ammoniaca, in quel passo, non lo dice. Le cifre di resa che circolano per quel giorno vengono da altrove.[^3]»*), di `C31` e del rilievo bloccato `B-07`, senza affermare nulla sul testo omesso dall'ellissi della lettera.
  - Le due citazioni testuali («prodotto ammoniaca liquida di continuo»; «era facile concludere che l'esperimento poteva essere ripetuto») e il nesso causale («così che», reso da *«so it was easy to conclude»*) corrispondono fedelmente a `[^2]` e a Smil (*Nature* 400, 1999, p. 415). I richiami `[^2]` e `[^3]` restano coerenti.

---

### U3 — Rilievo `R-04` (`P08`)
- **Rilievo del lettore (`R-04`): `closed`.**
  A differenza dell'iterazione 1 (quando `R-04` restava aperto), il testo proposto risolve ora entrambe le parti del rilievo:
  1. porta in apertura il dato decisivo sul limite di scala (*«Nel 1909 l'azoto dell'aria si fissava già in fabbrica, ma poco e a caro prezzo; la sintesi diretta dell'ammoniaca, la strada che poi fu quella di Haber, in fabbrica non c'era ancora arrivata»*) e usa l'opposizione fra tentativi di sintesi diretta e processi già in fabbrica per ordinare l'intero capoverso;
  2. alleggerisce realmente il corpo togliendo le due coppie di inventori (`Frank e Caro`, `Birkeland ed Eyde`, già nominate nella nota bloccata `[^7]`), i due nomi di procedimento (`calciocianammide`, `arco elettrico`) e le due percentuali separate (`3%` e `2%`, sintetizzate in *«circa il 5%»*), riducendo la lunghezza del capoverso da 142 a 128 parole (contro le 158 dell'iterazione 1) e conservando la frase su Le Chatelier necessaria a non lasciare orfana la nota bloccata `[^6]` (*«Questi particolari li ricostruisce Johnson…»*, `B-09`).
  Sono preservati l'esistenza delle alternative industriali e il costo dell'energia come ostacolo alla loro crescita.
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Il blocco bloccante dell'iterazione 1 (`«Le strade tentate erano due.»`, `manuscript_error`, `C06`, `C08`) è stato eliminato.
  - *«Ci aveva provato, fra gli altri, Henry Le Chatelier»* trova riscontro diretto in **Johnson (2022, Cap. 9, pp. 80–81)** (oltre a Le Chatelier nel 1901, tentarono la sintesi diretta Berthelot 1876, Ramsay & Young 1884, Ostwald 1900).
  - *«In fabbrica, intanto, funzionavano due processi diversi, che nel 1913 davano insieme circa il 5% del consumo mondiale di azoto.[^7]»* corrisponde fedelmente a **Johnson (2022, Cap. 9, pp. 77–79, 89)** (24.000 t / 3% dalla calciocianammide + 15.000 t / 2% dall'arco elettrico = 39.000 t su 750.000 t, pari al 5,2%, reso correttamente con l'approssimazione esplicita *«circa il 5%»* secondo la `STYLE_BIBLE`). I richiami `[^6]` e `[^7]` restano pienamente coerenti e nessun riferimento nel resto del capitolo risulta interrotto.

---

### U4 — Rilievo `R-06` (`P19`, `P21`, `P23`)
- **Rilievo del lettore (`R-06`): `closed`.**
  - `P19` snellisce la genealogia (rimuove il 31 dicembre e la crescita presso parenti, riducendo da 61 a 49 parole) mantenendo l'origine familiare ebraica, il mestiere del padre, la morte della madre Paula tre settimane dopo il parto, le seconde nozze con Hedwig Hamburger (che mantiene perfettamente agganciata la nota bloccata `[^12]`) e le tre sorellastre.
  - `P21` elimina il riepilogo ridondante degli anni di Karlsruhe (da 46 a 18 parole, mentre il libro del 1905 resta attestato in `[^8]`), preservando i diciassette anni (1894–1911) e l'ordinariato del 1906 (`[^14]`).
  - `P20` e `P22` (bloccati) preservano la conversione senza movente e il dottorato di Clara Immerwahr con Richard Abegg.
  - `P23` rafforza il passaggio alla direzione del KWI di Berlino-Dahlem (da 42 a 66 parole), indicando la durata fino al 1933 e introducendo subito gli elementi che tornano nelle sezioni immediatamente successive: la morte di Otto Sackur nell'esplosione del dicembre 1914 al KWI (che altrimenti compariva senza presentazione in `P33`) e la presenza della casa di famiglia a Dahlem (che prepara `P31`).
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Il blocco bloccante dell'iterazione 1 (`dossier_misreading`, `C04`: *«con l'appoggio, fra gli altri, di Walther Nernst»*) è stato completamente rimosso.
  - Tutti i dati di `P19`, `P21` e `P23` sono verificati: `C01` per la nascita e la famiglia; `C02` e `B-05` per i diciassette anni a Karlsruhe (1894–1911) e l'ordinariato del 1906; `C04` e `C28` per la direzione fondativa del KWI di Berlino-Dahlem dal 1911 al 1933; **Friedrich & James (2017, p. 31)** e `dossier_chapter_13.md` (riga 55) per l'esplosione del 17 dicembre 1914 nel laboratorio del KWI che uccise il chimico Otto Sackur; **Friedrich & Hoffmann (2017, p. 54 e p. 58 nota 13)** e `C23` per la casa della famiglia Haber a Dahlem. I richiami `[^12]` e `[^14]` restano coerenti.

---

### U5 — Rilievo `R-07` (`P32`, `P33`)
- **Rilievo del lettore (`R-07`): `closed`.**
  Il corpo viene liberato dalle date minute degli studi (`1957–1973`, `2016 e 2017`) e della corrispondenza (`1909`, `gennaio 1915`, `maggio 1915`), tutte conservate nelle note bloccate `[^20]` e `[^21]`. In `P33`, i tre piani documentari sono scanditi con chiarezza in frasi distinte: le lettere anteriori di Clara, le lettere di Edith Hahn e Lise Meitner nella settimana successiva e le carte mancanti (nessuna lettera d'addio, né diari o lettere dei familiari di quei giorni). Il richiamo a Richard Abegg *«con cui si era addottorata»* ricollega il passo alla figura di Clara chimica, e il testo preserva sia il possibile peso della guerra sia la cautela contro ogni spiegazione monocausale, restando dentro ciò che il registro bloccato `C23` contiene.
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Il blocco bloccante dell'iterazione 1 (`manuscript_error`, `C23`: *«e ne ricavano»*, che faceva dipendere l'intero elenco di fattori dalle sole lettere coeve) è stato risolto in modo netto: la nuova formulazione separa ciò che Friedrich e Hoffmann concludono sulle fonti coeve (*«Bretislav Friedrich e Dieter Hoffmann, che hanno riletto queste carte,[^21] concludono che le fonti coeve non permettono di ridurre il suicidio a un solo movente»*) dal quadro multicausale complessivo che propongono (*«Il quadro che propongono è un concorso di ragioni: una vita insoddisfacente, le infedeltà di Haber, i lutti per Abegg, con cui si era addottorata, e per Sackur, e anche la guerra, con le perversioni della guerra chimica»*), rispecchiando alla lettera **Friedrich & Hoffmann (2017, p. 63)** (*«based on the available historical record»*), `C23` e il rilievo bloccato `B-02`.
  - Verificate anche le precisazioni temporali: *«affiorò tardi, più di quarant'anni dopo, in testimonianze e libri,[^20]»* in `P32` rispetta `C23`, `B-02` e **Friedrich & Hoffmann (2017, Table 1, p. 56)** (Hans Krassa 1957, a 42 anni dal 1915, riprendendo il verbo «affiorò»); *«negli anni e nei mesi che precedono la morte»* (lettere ad Abegg del 1909 e a Tamaru del 15 gennaio 1915) e *«nella settimana successiva»* (Edith Hahn 5 maggio, Lise Meitner 6 e 9 maggio 1915, entro sette giorni dalla notte 1°–2 maggio) trovano riscontro esatto in **Friedrich & Hoffmann (2017, pp. 58–59)** e in `[^21]`.

---

### U6 — Rilievi `R-01` e `R-02` (`P46`, `P51`, `P52`, `P53`, `P55`, `P57`)
- **Rilievo del lettore (`R-01`): `closed`.**
  - `P51` elimina la parola «seguito» e chiarisce subito in apertura che fra cloro di Ypres e Zyklon B non c'è discendenza diretta, che sono sostanze diverse, che lo Zyklon B nacque per la disinfestazione e che il legame è istituzionale (lotta ai parassiti, società promossa da Haber, istituto di Dahlem).
  - `P52` glossa la Degesch (*«la Società tedesca per la lotta ai parassiti»*), isola in una frase autonoma il ritiro di Haber del 1920 (*«Nel 1920 si ritirò dalla sua gestione»*), lo richiama al momento del brevetto del 1922 (*«quando Haber si era già ritirato dalla gestione della società»*) e mantiene ben visibile l'attribuzione dello sviluppo commerciale a Walter Heerdt.
  - `P53` apre con una frase secca e separata sulla responsabilità omicida (*«L'uso per uccidere fu una decisione delle SS.»*).
  Sono preservati il ruolo di Haber nella nascita della Degesch, la continuità delle ricerche a Dahlem e la distinzione fra le decisioni dei diversi attori (`PRD.md` § 7).
- **Rilievo del lettore (`R-02`): `closed`.**
  - `P46` porta le dimissioni del 30 aprile 1933, l'esilio a Cambridge e la morte a Basilea del 29 gennaio 1934 (spostate verbatim da `P55`, svuotato) prima di entrambe le eredità, così che il lettore colloca la fine della vita e dell'azione di Haber prima di incontrare il 1999, il 1941 e il 1946.
  - `P57` segnala apertamente il passo indietro cronologico (*«e per vederlo bisogna tornare al 29 gennaio 1935, un anno dopo la morte. Quel giorno Planck lo commemorò alla Harnack-Haus»*), preservando la chiusura sulla commemorazione e su Otto Hahn (rispettando «Da non toccare») e la coerenza dei riferimenti in `P56` (bloccato) e `P57`.
- **Verifica fattuale e delle fonti: 0 `BLOCKING`.**
  - Entrambi i blocchi bloccanti dell'iterazione 1 su `P52` (`manuscript_error`, `C26`) sono stati interamente risolti:
    1. è ripristinata alla lettera la formulazione attestata da `C26` e dal rilievo bloccato `B-04`: *«Bruno Tesch, che dal 1915 al marzo 1920 aveva lavorato nell'istituto come assistente personale di Haber, passò poi alla Degesch»* (con l'anno d'inizio 1915 e senza l'articolo determinativo esclusivo);
    2. è rimossa la frase impropria *«Lo Zyklon B è un'altra cosa, e lo sviluppò un altro»* ed è ripristinata la successione esatta *«Il prodotto successivo, lo Zyklon B, acido cianidrico liquido stabilizzato su un supporto poroso, lo sviluppò per la disinfestazione commerciale Walter Heerdt: il brevetto, assegnato alla Degesch, fu depositato nel 1922, quando Haber si era già ritirato dalla gestione della società, e concesso nel 1926.[^31]»*, conforme a **Johnson (2022, Cap. 8, p. 68: *«its successor, Zyklon B»*)**, al brevetto `DE 438818` (depositato il 20 giugno 1922, dopo il ritiro di Haber del 1920, concesso il 27 dicembre 1926) e a `C26`.
  - In `P51` è stata anche corretta l'imprecisione non bloccante segnalata nell'iterazione 1: al posto di «nate per usi diversi» si legge ora *«sono sostanze diverse, e lo Zyklon B nacque per la disinfestazione»*, esatto sul piano chimico e storico.
  - `P46`, `P53`, `P55` e `P57` mantengono intatti tutti i fatti, le date e le attribuzioni di `C09`, `C27`, `C28` e `C29`, con `[^31]` e `[^32]` pienamente coerenti.

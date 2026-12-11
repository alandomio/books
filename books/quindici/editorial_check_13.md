# Controllo regressioni del passaggio editoriale — Capitolo 13: «Haber. Il pane e il gas»

**Esito:** `BLOCKING`
**Rilievi chiusi (`locked_findings.json`):** `11` mantenuti (`kept`), `0` tagliati (`cut`), `0` regrediti (`regressed`)
**Nuove regressioni (`BLOCKING`):** `9` (`8` `dossier_misreading`, `1` `manuscript_error`)
**Note (`ADVISORY`):** `5` (`3` `manuscript_error`, `1` `dossier_misreading`, `1` `inaccessible_source`)
**Claim invalidati:** `C09`

---

## Log di verifica indipendente delle fonti originali

Per ogni affermazione modificata e per ogni nota a piè di pagina introdotta nel passaggio editoriale sono state aperte e controllate direttamente le fonti originali accessibili citate nel registro delle prove (`evidence_chapter_13.yaml`):

### Fonti originali aperte e verificate direttamente
- **Vaclav Smil**, *"Detonator of the population explosion"*, *Nature* 400 (29 luglio 1999), p. 415 — PDF integrale (`C10`, `C12`, `C14`, `C15`, `C31`).
- **Benjamin Johnson**, *Making Ammonia: Fritz Haber, Walther Nernst, and the Nature of Scientific Discovery* (Cham: Springer, 2022, Open Access, DOI `10.1007/978-3-030-85532-1`) — PDF integrale di 274 pagine con ricerche full-text e controllo diretto di frontespizio, Cap. 2 (`p. 20`), Cap. 4 (`pp. 43–46`), Cap. 6 (`pp. 55–57`), Cap. 7 (`pp. 59–64`), Cap. 8 (`pp. 65–70`), Cap. 9 (`pp. 77–89`), Cap. 10 (`pp. 91–93, 106`), Cap. 11.1.4–11.1.6 (`pp. 124–144`), Cap. 12 (`pp. 150–156`) (`C02`, `C05`–`C13`, `C20`, `C26`, `C31`, `C32`).
- **Fritz Haber**, *"The synthesis of ammonia from its elements"*, Nobel Lecture (2 giugno 1920, `nobelprize.org`) — PDF integrale (`pp. 330–333, 336–339`) (`C06`, `C07`, `C08`, `C10`, `C31`).
- **Carl Bosch**, *"The development of the chemical high pressure method during the establishment of the new ammonia industry"*, Nobel Lecture (21 maggio 1932, `nobelprize.org`) — PDF integrale (`pp. 197–212`) (`C11`).
- **Bretislav Friedrich & Jeremiah James**, *"From Berlin-Dahlem to the Fronts of World War I: The Role of Fritz Haber and His Kaiser Wilhelm Institute in German Chemical Warfare"*, in *One Hundred Years of Chemical Warfare* (Cham: Springer, 2017, Open Access, DOI `10.1007/978-3-319-51664-6_3`) — PDF integrale (`pp. 25–44`) (`C13`, `C17`–`C20`, `C22`, `C32`).
- **Bretislav Friedrich & Dieter Hoffmann**, *"Clara Immerwahr: A Life in the Shadow of Fritz Haber"*, in *One Hundred Years of Chemical Warfare* (Cham: Springer, 2017, Open Access, DOI `10.1007/978-3-319-51664-6_4`, riproduzione di *ZAAC* 2016) — PDF integrale (`pp. 45–67`, inclusi `Fig. 2` p. 50, `p. 54` e nota 9, `Table 1` p. 56, `pp. 58–60, 64–66`) (`C02`, `C22`, `C23`).
- **Ulteriori verifiche dirette su modifiche editoriali:** testo del discorso di Sir William Crookes (Bristol, 1898, *The Wheat Problem*, su guano e salnitro cileno, `C05`); definizione di azoto reattivo ($N_r$) in Mark A. Sutton & Hans van Grinsven (*The European Nitrogen Assessment: Summary for Policy Makers*, 2011, `C16`); profili biografici accademici di Benjamin Johnson (MPIWG) e Bretislav Friedrich (FHI) (`P08`, `P26`).

### Fonti citate in passaggi o note modificate ma non accessibili in testo integrale (non contate come verificate)
- Manoscritto tedesco integrale della lettera di Haber alla BASF del 3 luglio 1909 nell'archivio BASF di Ludwigshafen (`C10`, `C31`; verificato solo il passo tradotto e tagliato pubblicato in Smil 1999).
- Werner Abelshauser et al., *Die BASF: Eine Unternehmensgeschichte* (2002) (`C13`).
- Testi originali tedeschi integrali di Fritz Haber (*Die chemische Industrie und der Krieg*, 1920; *Fünf Vorträge aus den Jahren 1920–1923*, 1924) (`C20`, `C22`).
- Jan Willem Erisman et al., *Nature Geoscience* 1 (2008), pp. 636–639 (`C15`, paywall).
- Monografie di Dietrich Stoltzenberg (1994/2004), Margit Szöllösi-Janze (1998), Peter Hayes (2004) e fascicoli primari di Yad Vashem / Archivio MPG (`C01`, `C26`, `C29`, `C30`).

---

## Verifica dei rilievi chiusi (`locked_findings.json`)

Tutti gli undici rilievi bloccanti chiusi sul testo approvato restano preservati nel nuovo testo (nel corpo o nelle note).

- **Locked `B-01` (`C23` — cronologia del 1°–2 maggio 1915 e assenza di lettere d'addio attestate):** **`kept`**. Mantenuto alla lettera in `P29` («`## 1° e 2 maggio 1915`»), `P31` («Nella notte fra il 1° e il 2 maggio si sparò nel giardino di casa, a Dahlem, con la pistola di servizio del marito. La trovò il figlio, Hermann. La sera stessa del 2 maggio Haber partì per il fronte orientale.») e `P33` («Notano che non sono sopravvissute lettere d'addio, né diari o corrispondenze dei familiari di quei giorni»).
- **Locked `B-02` (`C23` — lettere coeve di Edith Hahn e Lise Meitner, genesi 1957–1973 vs 1993 della tesi pacifista, conclusione multicausale):** **`kept`**. Mantenuto in `P32` («Il legame fra il suicidio e la guerra chimica affiorò fra il 1957 e il 1973 in testimonianze e libri,[^20] e nel 1993 la biografia che le dedicò Gerit von Leitner, e poi il teatro, ne fecero una lettura compiuta»), `P77` (`[^20]`, con Krassa 1957, Franck 1958, Goran 1967, Mendelssohn 1973), `P33` («le lettere di Edith Hahn e di Lise Meitner del maggio 1915, e quelle che Clara aveva scritto prima, nel 1909 e nel gennaio 1915.[^21] ... La guerra non la escludono. La mettono, con le perversioni della guerra chimica, accanto a una vita insoddisfacente, alle infedeltà di Haber e ai lutti per Abegg e per Sackur.») e `P78` (`[^21]`).
- **Locked `B-03` (`C17` — nessuna falsa corroborazione di Johnson sul comitato del settembre 1914; decisione letale di Falkenhayn e oggetto del suo scetticismo):** **`kept`**. Mantenuto in `P25`, `P72` (`[^15]`, che cita i soli Friedrich e James senza Johnson), `P26` («Dopo quel fallimento fu Falkenhayn a decidere di passare agli agenti letali, a sostanze che, con le sue parole, mettessero fuori combattimento in modo permanente. A quel fine Haber, entrato nel frattempo nel comitato di Falkenhayn, propose il cloro. Avrebbe preferito spararlo con l'artiglieria; per risparmiare munizioni propose di liberarlo aprendo bombole lungo la linea del fronte. Di quell'attacco a nube Falkenhayn, secondo gli storici Bretislav Friedrich e Jeremiah James, era scettico. La proposta trovò sostegno fra i generali nelle Fiandre.[^16]») e `P73` (`[^16]`, Emil Fischer, von Deimling, Ilse).
- **Locked `B-04` (`C26` — cronologia TASCH/Degesch, ruolo di Haber fino al 1920, Bruno Tesch al KWI 1915–1920, brevetto DE 438818 di Walter Heerdt, nessuna falsa attribuzione a USHMM né a Gerhard Peters):** **`kept`**. Mantenuto in `P52` («Durante la guerra Haber presiedette il TASCH, il comitato tecnico per la lotta ai parassiti, attivo dal 1917 al 1919; nel marzo 1919 promosse la nascita della Degesch, e nel 1920 si ritirò dalla sua gestione. Nel dopoguerra il Kaiser-Wilhelm-Institut di Dahlem proseguì le ricerche sui cianuri, e ne venne un fumigante, lo Zyklon A. Bruno Tesch, che dal 1915 al marzo 1920 aveva lavorato nell'istituto come assistente personale di Haber, passò poi alla Degesch. Il prodotto successivo, lo Zyklon B, acido cianidrico liquido stabilizzato su un supporto poroso, lo sviluppò per la disinfestazione commerciale Walter Heerdt: il brevetto, assegnato alla Degesch, fu depositato nel 1922 e concesso nel 1926.[^31]») e `P88` (`[^31]`).
- **Locked `B-05` (`C02` — ordinariato nel 1906 senza falso conflitto «intorno al 1905» attribuito a Johnson):** **`kept`**. Mantenuto in `P21` («Nel 1894 arrivò alla Technische Hochschule di Karlsruhe, e vi rimase fino al 1911; nel 1906 vi divenne professore ordinario.[^14]») e `P71` (`[^14]`: «Haber fu abilitato nel 1896 e divenne *extraordinarius* nel 1898. Per l'ordinariato del 1906: Fondazione Nobel, *Fritz Haber – Biographical*, 1966; Bretislav Friedrich e Dieter Hoffmann... 2017, p. 50.»).
- **Locked `B-06` (`C22` — adozione personale e istituzionale della massima via Archimede, senza falso rinvio a Hoffmann 2014 nella nota 3):** **`kept`**. Mantenuto in `P41` («Friedrich e James scrivono che Haber la seguì in prima persona e la applicò a tutto il suo istituto, che mobilitò per la guerra. Rinviano a un testo di Haber del 1920 in cui la massima si appoggia all'esempio di Archimede: Haber lo indicava come modello dello scienziato in pace e in guerra, e con quell'esempio giustificava il dovere dello scienziato di servire la patria quando c'è la guerra.[^25]») e `P82` (`[^25]`: «Friedrich e James, p. 30 e nota 3, che rinvia a un testo di Haber del 1920 in *Die chemische Industrie*; Friedrich e Hoffmann, 2017, p. 54 e nota 9, richiamano la massima allo stesso modo.»).
- **Locked `B-07` (`C31` — equivalenza ~80 g/h e ~125 mL/h, parametri generali 1920 a 200 atm non riferiti al 2 luglio, silenzio ristretto al passo di Smil):** **`kept`**. Mantenuto in `P03` («Quanta ammoniaca, in quel passo, non lo dice.»), `P59` (`[^2]`: «Smil ne ha pubblicato un passo, con un taglio, su *Nature* 400, 1999, p. 415» con ellissi `[…]`), `P60` (`[^3]`: «Nella lezione per il Nobel del 2 giugno 1920 (p. 337) Haber parlò di circa il 5% di ammoniaca e di «alcuni grammi» l'ora per ogni centimetro cubo di camera riscaldata, ma come risultati generali ottenuti a 200 atmosfere, non come resa della prova del 2 luglio. Alcune sintesi più recenti scrivono circa 80 grammi l'ora, altre circa 125 millilitri: per l'ammoniaca liquida sono la stessa quantità, data in peso o in volume. Smil riferisce le cinque ore di produzione continua, Johnson (pp. 151-152) le gocce di liquido per diverse ore; nessuno dei due dà per quel giorno una cifra oraria.») e `P40` (che non attribuisce alla lezione Nobel una resa del 1909).
- **Locked `B-08` (`C16` — distinzione fra costi complessivi UE-27 €70–320 mld che superano i benefici agricoli e confronto agricolo €20–150 mld vs €10–100 mld senza «superano»):** **`kept`**. Mantenuto in `P49` («Per l'Unione europea a 27 stimano i danni ambientali e sanitari di tutte le perdite di azoto reattivo, in ogni settore, fra 70 e 320 miliardi di euro l'anno, e scrivono che superano i benefici economici diretti dell'azoto in agricoltura, fra 10 e 100 miliardi.[^30]») e `P87` (`[^30]`: «Per la sola agricoltura stimano i danni fra 20 e 150 miliardi di euro l'anno e li mettono a confronto con i benefici diretti dei fertilizzanti per gli agricoltori, fra 10 e 100 miliardi, con margini d'incertezza ampi e in buona parte sovrapposti.»).
- **Locked `B-09` (`C06` — separazione tra ricostruzione tecnica di Johnson e ricordo di Haber nella lezione Nobel 1920 su Le Chatelier):** **`kept`**. Mantenuto in `P08` e `P63` (`[^6]`: «Questi particolari li ricostruisce Johnson, *Making Ammonia*, cap. 9, p. 80. Haber, nella lezione per il Nobel del 1920 (p. 339), ne disse meno: che già nel 1901 Le Chatelier aveva considerato gli effetti della temperatura e della pressione, che dopo l'insuccesso dei primi tentativi aveva lasciato perdere, e che aveva affidato le sue considerazioni a un oscuro brevetto francese, preso sotto un nome straniero.»).
- **Locked `B-10` (`C30` — Hermann Haber in Francia negli anni Trenta e fuga negli USA nel 1941, non 1935):** **`kept`**. Mantenuto alla lettera in `P56` («Hermann Haber, il figlio, visse in Francia negli anni Trenta. Dopo l'occupazione tedesca fuggì, passando per Marsiglia e per i Caraibi, e nel 1941 arrivò negli Stati Uniti.»).
- **Locked `B-11` (`C13` — distinzione tra *Salpeterversprechen* 1914–1915 per Oppau e successivo accordo 1916 per Leuna):** **`kept`**. Mantenuto in `P36` («Fra la fine del 1914 e l'inizio del 1915 lo Stato strinse con Bosch un accordo noto come *Salpeterversprechen*, la promessa del salnitro: prestiti statali iniziali per 35 milioni di marchi e garanzie d'acquisto, perché l'impianto di Oppau fosse convertito e ingrandito per produrre nitrati. Oppau non bastava, ed era esposto ai bombardamenti aerei francesi. Con un nuovo accordo, nel 1916, lo Stato finanziò un secondo impianto, a Leuna, presso Merseburg, che cominciò a produrre l'anno dopo.[^22]») e `P79` (`[^22]`: «Il cantiere di Leuna si aprì nel maggio 1916, la produzione cominciò nell'aprile 1917.»).

---

## Regressioni (`BLOCKING`)

### B-01 · C09 · dossier_misreading · BLOCKING
- **Paragrafi:** `P17`, `P61`, `P68`
- **Citazione esatta (`P17`):**
  > «In fabbrica il processo lo avevano portato Bosch e Mittasch; a Haber, fino al 1923, andavano da uno a un pfennig e mezzo per ogni chilo che ne usciva.»
  *(In `P61` [`[^4]`] e `P68` [`[^11]`]: «Johnson, *Making Ammonia*, cap. 12, p. 150».)*
- **Problema:**
  Il passaggio editoriale introduce due regressioni documentali rispetto al testo approvato e alla fonte originale citata in `C09` (**Benjamin Johnson, *Making Ammonia*, Springer, 2022, Cap. 12, pp. 150, 152–153**, verificata direttamente):
  1. **Errore fattuale e ironia che altera un fatto (`P17`, invalida `C09`):** Il testo approvato diceva soltanto che nel 1913 i contratti diventarono un compenso di 1–1,5 pfennig/kg e che nel 1923 furono liquidati, senza affermare che la tariffa di 1–1,5 pfennig/kg fosse rimasta in vigore fino al 1923. La chiusa ironica aggiunta in `P17` («a Haber, fino al 1923, andavano da uno a un pfennig e mezzo per ogni chilo che ne usciva») è **direttamente smentita da Johnson (2022, pp. 152–153)**: nel **1919** la quota fu **abbassata a 0,8 pfennig al chilo**, con pagamento differito (Haber temeva la confisca dei beni per accuse di crimini di guerra), e al momento dell'iperinflazione del 1923 quella quota al chilo non valeva ormai quasi nulla (*«now worth essentially nothing»*, p. 153), portando alla liquidazione una tantum e al posto nel consiglio della BASF. Anche `dossier_chapter_13.md` (riga 69) menzionava «royalties poi rinegoziate nel 1913, 1919 e 1923», mentre `C09` ometteva la riduzione del 1919.
  2. **Pagina errata introdotta nelle note (`P61` `[^4]`, `P68` `[^11]`):** Entrambe le note rinviano a `cap. 12, p. 150` (ereditando il locator impreciso di `C09`) per l'accordo del 40% con Le Rossignol, le cifre della rinegoziazione di fine 1908 (23.000 marchi/anno, 8.000 marchi, 10%), la conversione del 1913 e la liquidazione del 1923. A **p. 150** Johnson registra soltanto la firma dei due contratti del 6 marzo 1908; tutte le cifre contrattuali, la quota del 40% di Le Rossignol, la riduzione del 1919 e l'accordo del 1923 si trovano alle **pp. 152–153**.
- **Correzione minima:**
  Correggere `C09` contro Johnson (2022, Cap. 12, pp. 150, 152–153), inserendo la riduzione del 1919 a `0,8 pfennig/kg` (e l'erosione inflattiva fino al 1923) e aggiornando il locator a `Cap. 12, pp. 150, 152-153`. In `P17`, eliminare la falsa affermazione che fino al 1923 spettassero a Haber 1–1,5 pfennig per chilo (per esempio precisando che dal 1913 gli andavano 1–1,5 pfennig al chilo, ridotti a 0,8 nel 1919 prima che l'inflazione li azzerasse, oppure riferendosi al compenso al chilo senza fissare la tariffa del 1913 fino al 1923). In `P61` (`[^4]`) correggere il rinvio in `cap. 12, pp. 150, 152`, e in `P68` (`[^11]`) correggere in `cap. 12, pp. 150, 152-153` (dando conto della riduzione del 1919 a 0,8 pfennig/kg).

---

### B-02 · C10 · dossier_misreading · BLOCKING
- **Paragrafi:** `P58`
- **Citazione esatta (`P58`):**
  > «La partenza di Bosch dopo il cedimento del bullone e la presenza di Kranz le riferiscono Vaclav Smil, «Detonator of the population explosion», *Nature* 400, 29 luglio 1999, p. 415, e Benjamin Johnson, *Making Ammonia: Fritz Haber, Walther Nernst, and the Nature of Scientific Discovery*, Springer, 2022, capp. 11.1.6 e 12.»
- **Problema:**
  Nel testo approvato, la frase «Lo raccontano Vaclav Smil e Benjamin Johnson» chiudeva il periodo sulla partenza di Bosch dopo il cedimento del bullone e **precedeva** la frase su Alwin Mittasch e Julius Kranz, evitando di attribuire Kranz a Smil. Trasferendo la citazione nella nuova nota `[^1]` (`P58`), il testo compie due false attribuzioni (ereditate da `limitations` e `locator` imprecisi di `C10`):
  1. **Falsa attribuzione a Vaclav Smil (1999, p. 415):** Il controllo diretto del testo integrale di Smil (*Nature* 400, 29 luglio 1999, p. 415) dimostra che **Smil non nomina mai Julius Kranz** (scrive solo che giunsero «two BASF chemists», «both Bosch and Mittasch», che un bullone cedette e che Bosch ripartì per Ludwigshafen).
  2. **Rinvio errato a Johnson Cap. 11.1.6:** Il controllo diretto di Johnson (*Making Ammonia*, 2022) dimostra che il cedimento del bullone, la partenza di Bosch e la presenza di Julius Kranz compaiono esclusivamente nel **Cap. 12, p. 151**, e non nel Cap. 11.1.6 (che tratta le misure di equilibrio dell'aprile 1908).
- **Correzione minima:**
  Precisare in `C10` (`locator` di Johnson: `Cap. 12, pp. 151-152`; `limitations`: distinguere ciò che è attestato da Smil 1999 e ciò che è attestato da Johnson 2022). Riscrivere `P58` (`[^1]`) attribuendo la partenza di Bosch dopo il cedimento del bullone a Smil (1999, p. 415) e Johnson (2022, cap. 12, p. 151), e la presenza di Julius Kranz al solo Johnson (2022, cap. 12, p. 151).

---

### B-03 · C08 · dossier_misreading · BLOCKING
- **Paragrafi:** `P64`
- **Citazione esatta (`P64`):**
  > «Quello di Birkeland ed Eyde lavorava fra 2000 e 3000 °C, era in funzione dal 1904 e non andava oltre 16 grammi di azoto per ogni kilowattora; nel 1913 fissò 15.000 tonnellate di azoto. Johnson, *Making Ammonia*, capp. 4 e 9, pp. 77-80.»
- **Problema:**
  Nel testo approvato il limite di «16 grammi di azoto per ogni kilowattora» non era attribuito a Johnson. Nella nuova nota `[^7]` (`P64`), il passaggio editoriale lascia cadere la seconda fonte di `C08` (**Fritz Haber, Nobel Lecture, 2 giugno 1920, pp. 330–331**) e indica il solo Johnson (`capp. 4 e 9, pp. 77-80`) per tutti i dati della nota. La verifica full-text di entrambe le fonti originali smentisce la nota su due punti:
  1. **Falsa attribuzione del dato `16 g N/kWh` a Johnson:** Nell'intero volume di Benjamin Johnson (2022, 274 pp.) **non compaiono mai** `16 g`, `kilowatt` né `kWh`. Il limite di 16 grammi di azoto per kilowattora proviene esclusivamente dalla **lezione Nobel di Fritz Haber (2 giugno 1920, p. 331)** (*«with a consumption of one kilowatt-hour no more than 16 grams of nitrogen are converted into nitric acid»*).
  2. **Intervallo di pagine incompleto per le cifre del 1913 (`pp. 77-80` invece di `p. 89`):** Le produzioni del 1913 (24.000 t / 3% per Frank–Caro e 15.000 t / 2% per Birkeland–Eyde) non compaiono alle pp. 77–80 di Johnson, ma a **p. 89** (fine del Cap. 9, da L. F. Haber 1971), lacuna ereditata dal `locator` di `C08`.
- **Correzione minima:**
  Aggiornare il `locator` di Johnson in `C08` aggiungendo `p. 89` (`Cap. 4 e Cap. 9, pp. 77-80, 89`). Correggere `P64` (`[^7]`) attribuendo il limite di `16 grammi di azoto per ogni kilowattora` alla lezione Nobel di Haber del 2 giugno 1920 (`p. 331`) e gli altri dati (incluse le cifre del 1913) a Johnson, *Making Ammonia*, cap. 9, pp. 77–80 e 89.

---

### B-04 · C09, C10 · manuscript_error · BLOCKING
- **Paragrafi:** `P05`
- **Citazione esatta (`P05`):**
  > «Quale parte dell'apparato si debba alle sue mani e quale a quelle di Haber resta da stabilire; la sua quota, invece, è scritta in un accordo.»
- **Problema:**
  Il testo approvato qualificava esplicitamente il silenzio come una scelta di perimetro del testo («è una distinzione che **qui** resta aperta»). Eliminando «qui» e trasformando «resta aperta» in **«resta da stabilire»** — in diretto contrasto con «la sua quota, invece, è scritta in un accordo» — `P05` muta la qualificazione epistemica dell'enunciato, presentando la ripartizione tecnica tra Robert Le Rossignol e Fritz Haber come un punto storicamente non stabilito o ignoto. Ciò contraddice tanto `dossier_chapter_13.md` (riga 46: «Le Rossignol ha progettato e costruito le componenti critiche ad alta pressione incluse le valvole a spillo») quanto **Johnson (2022, Cap. 11.1.6, p. 137)**, che documenta il peso determinante delle capacità ingegneristiche di Le Rossignol — inclusa la costruzione da zero delle valvole a spillo per il dosaggio ad alta pressione — citando Krassa (1966), Travis (1993a) e la testimonianza di Le Rossignol (Jaenicke 1959).
- **Correzione minima:**
  Eliminare l'affermazione infondata «resta da stabilire»: o sopprimere la prima proposizione (mantenendo che Le Rossignol aveva fatto con Haber le misure dell'anno prima e la prova di quel giorno, e che la sua quota del 40% era scritta in un accordo), oppure riflettere senza trasformare un taglio editoriale in un'incognita storica ciò che il dossier attesta sul lavoro tecnico di Le Rossignol.

---

### B-05 · C11 · dossier_misreading · BLOCKING
- **Paragrafi:** `P66`
- **Citazione esatta (`P66`):**
  > «Carl Bosch, lezione Nobel del 21 maggio 1932, pp. 199-201; sul lavoro di Mittasch anche Johnson, *Making Ammonia*, cap. 7. Le prove di Mittasch furono condotte su 20-24 forni.»
- **Problema:**
  Il testo approvato non indicava numeri di pagina. La nuova nota `[^9]` (`P66`, agganciata a `P14` sull'infragilimento dell'acciaio, il reattore a doppia parete con *Bosch holes* e la produzione di idrogeno dal gas d'acqua) stampa per il lettore il rinvio **`pp. 199-201`** della lezione Nobel di Carl Bosch (ereditato dal `locator` di `C11`). La verifica diretta del PDF della lezione Nobel di Bosch (21 maggio 1932) mostra che alle **pp. 199–201** non compaiono né la produzione di idrogeno dal gas d'acqua (**p. 198**) né la soluzione del reattore a doppia parete con camicia interna sottile e mantello esterno forato (**pp. 208–209**, con figure alle pp. 203 e 205); le pp. 199–201 riguardano soltanto i 24 forni sperimentali, lo scoppio dei tubi Mannesmann dopo 80 ore e le Figg. 1–2. (Inoltre la denominazione *Bosch holes* proviene da Johnson 2022, Cap. 7, p. 60, non dal testo di Bosch.)
- **Correzione minima:**
  Aggiornare in `C11` il `locator` della lezione Nobel di Bosch in `pp. 198-200, 208-209` (o `pp. 198-209`) e di Johnson in `Cap. 7, pp. 60-63`. Correggere `P66` (`[^9]`) con l'intervallo reale (`pp. 198-209`, oppure `pp. 198-200 e 208-209`) e rinviare a Johnson, cap. 7 (`pp. 60-63`), sia per i *Bosch holes* sia per il lavoro di Mittasch.

---

### B-06 · C18 · dossier_misreading · BLOCKING
- **Paragrafi:** `P75`
- **Citazione esatta (`P75`):**
  > «Fra gli scienziati di quei reparti c'erano anche James Franck, Gustav Hertz e Hans Geiger. Friedrich e James, pp. 27-30.»
- **Problema:**
  Il testo approvato non indicava numeri di pagina. La nuova nota `[^18]` (`P75`) rinvia esplicitamente a **`Friedrich e James, pp. 27-30`** (ereditando il `locator` generico di `C18`) per la presenza di James Franck, Gustav Hertz e Hans Geiger (e di Otto Hahn in `P27`) nei reparti del gas. Il controllo diretto di **Friedrich & James (2017)** dimostra che **nessuno di quei quattro scienziati compare mai alle pp. 27–30**: essi compaiono alle **pp. 31–32** (Fig. 4 a p. 31 e testo a p. 32).
- **Correzione minima:**
  Aggiornare il `locator` di Friedrich & James in `C18` da `pp. 27-30` a `pp. 27-32` (precisando `pp. 31-32` per gli scienziati dei reparti del gas) e correggere `P75` (`[^18]`) in `Friedrich e James, pp. 31-32`.

---

### B-07 · C13 · dossier_misreading · BLOCKING
- **Paragrafi:** `P79`
- **Citazione esatta (`P79`):**
  > «Werner Abelshauser e altri, *Die BASF: Eine Unternehmensgeschichte*, C.H. Beck, 2002; Johnson, *Making Ammonia*, capp. 7, 8 e 12; Friedrich e James, pp. 28-29.»
- **Problema:**
  Il testo approvato non indicava capitoli né pagine. La nuova nota `[^22]` (`P79`, agganciata a `P36` che copre il blocco del salnitro cileno nel 1914, Oppau/Leuna e la produzione del 1917–1918 di `105.000 tonnellate di azoto l'anno, circa il 40% di tutto l'azoto tedesco`) stampa rinvii errati ereditati dai `locator` di `C13`:
  1. In **Johnson (2022)**, il dato di `105.000 tonnellate di azoto l'anno` (`~40%` del totale tedesco nel 1917–1918) non compare nei capp. 7, 8 o 12, ma nel **Cap. 9, p. 89**.
  2. In **Friedrich & James (2017)**, il blocco navale britannico del salnitro cileno non è trattato a p. 28 (interamente dedicata all'attacco di Ypres del 22 aprile 1915), ma alle **pp. 29–30**.
- **Correzione minima:**
  Aggiornare i `locator` di `C13` includendo Johnson `Cap. 9 (p. 89)` e correggendo Friedrich & James in `pp. 29-30`; aggiornare `P79` (`[^22]`) di conseguenza (`Johnson, *Making Ammonia*, capp. 7, 8, 9 [p. 89] e 12; Friedrich e James, pp. 29-30`).

---

### B-08 · C19 · dossier_misreading · BLOCKING
- **Paragrafi:** `P80`
- **Citazione esatta (`P80`):**
  > «Di fosgene la Germania ne produsse 18.100 tonnellate. I numeri dell'istituto e della produzione sono di Friedrich e James, pp. 31-38.»
- **Problema:**
  Il testo approvato non indicava numeri di pagina. La nuova nota `[^23]` (`P80`, agganciata a `P37` sui 10 dipartimenti e 1.500–2.000 addetti del KWI, sul fosgene, sull'iprite del 13 luglio 1917 e sul dissenso con Ludendorff) rinvia a **`Friedrich e James, pp. 31-38`**, tralasciando persino `e Tabella 2` che era presente nel `locator` di `C19` (`pp. 31-38, §§ 4-6 e Tabella 2`). La verifica diretta di **Friedrich & James (2017)** dimostra che mentre i numeri dell'istituto compaiono alle pp. 33 e 35, **la produzione tedesca di 18.100 tonnellate di fosgene non compare da nessuna parte alle pp. 31–38**, ma unicamente nella **Tabella 2 a p. 41** (e il primo uso dell'iprite il 13 luglio 1917 con l'opposizione di Haber a Ludendorff compare a **p. 40**).
- **Correzione minima:**
  Aggiornare il `locator` di `C19` in `pp. 33-42 (§§ 4-6, p. 40 e Tabella 2 a p. 41)` e correggere `P80` (`[^23]`) in `Friedrich e James, pp. 33-35, 40 e Tabella 2 a p. 41` (o `pp. 31-41, Tabella 2 a p. 41`).

---

### B-09 · C20 · dossier_misreading · BLOCKING
- **Paragrafi:** `P83`
- **Citazione esatta (`P83`):**
  > «Fritz Haber, *Fünf Vorträge aus den Jahren 1920-1923*, Springer, 1924; Friedrich e James, pp. 34-37; Johnson, *Making Ammonia*, cap. 8, pp. 67-68.»
- **Problema:**
  Il testo approvato non indicava numeri di pagina. La nuova nota `[^26]` (`P83`, agganciata a `P42` sulla testimonianza di Haber davanti alla commissione d'inchiesta del Reichstag nel 1920–1923, sull'assenza di pentimento, sullo scarico della responsabilità giuridica su Falkenhayn e sulla difesa del gas come arma più umana) rinvia a **`Friedrich e James, pp. 34-37`** (ereditando un `locator` errato di `C20`). La verifica diretta di **Friedrich & James (2017)** dimostra che **alle pp. 34–37 non c'è nulla su nessuno di questi argomenti** (quelle pagine trattano le agenzie chimiche alleate e i dipartimenti A–E del KWI): la testimonianza al Reichstag del 1920–1923, la mancanza di pentimento e l'attribuzione della responsabilità giuridica a Falkenhayn si trovano a **p. 40**, e la discussione sull'arma «più umana» a **p. 41**.
- **Correzione minima:**
  Correggere il `locator` di Friedrich & James in `C20` da `pp. 34-37` a `pp. 40-41` e aggiornare `P83` (`[^26]`) in `Friedrich e James, pp. 40-41`.

---

## Note ADVISORY

### A-01 · C08, C17 · manuscript_error · ADVISORY
- **Paragrafi:** `P08`, `P26`
- **Citazioni:** «scrive lo storico Benjamin Johnson» (`P08`); «secondo gli storici Bretislav Friedrich e Jeremiah James» (`P26`).
- **Osservazione:** Il passaggio editoriale ha aggiunto qualifiche disciplinari assenti dal testo approvato e dal registro. Benjamin Johnson è un fisico passato alla storia della scienza (MPIWG); Jeremiah James è uno storico della scienza, mentre Bretislav Friedrich è primariamente un fisico molecolare e chimico-fisico del Fritz-Haber-Institut, attivo anche come studioso ed editore di storia della scienza. Definire entrambi «gli storici» in `P26` è leggermente impreciso per Friedrich; formule come «gli studiosi» o l'omissione dell'etichetta (come nel testo approvato) sono più esatte.

### A-02 · C10 · manuscript_error · ADVISORY
- **Paragrafi:** `P04`
- **Citazione:** «Il 2 luglio 1909 mancava l'uomo che avrebbe dato il secondo nome al processo.»
- **Osservazione:** Formulazione leggermente compressa rispetto a `P02` («Era venuto anche lui, ma un bullone dell'apparato aveva ceduto, la prova era slittata di ore, e Bosch era ripartito prima che riuscisse»): il 2 luglio 1909 Bosch venne effettivamente a Karlsruhe e mancò al momento della riuscita nel pomeriggio. Specificare «Al momento della riuscita mancava…» eviterebbe la lieve frizione con `P02`.

### A-03 · C17 · dossier_misreading · ADVISORY
- **Paragrafi:** `P72`
- **Citazione:** «L'avvio della guerra chimica lo ricostruiscono Bretislav Friedrich e Jeremiah James, «From Berlin-Dahlem to the Fronts of World War I», in *One Hundred Years of Chemical Warfare*, Springer, 2017, pp. 25-27, in particolare p. 26. Nell'agosto 1914 i francesi avevano usato granate con sostanze irritanti; irritanti avevano usato i tedeschi a Neuve-Chapelle e sul fronte orientale, presso Łódź.»
- **Osservazione:** Le pp. 25–26 documentano Bauer, Falkenhayn, Neuve-Chapelle e Łódź, mentre l'uso francese dell'agosto 1914 (granate da fucile con bromoacetato di etile) è documentato a **p. 40** dello stesso saggio (e accennato a p. 34). Aggiungere `e p. 40` renderebbe il rinvio completo.

### A-04 · C16 · manuscript_error · ADVISORY
- **Paragrafi:** `P49`
- **Citazione:** «azoto reattivo, l'azoto legato in composti: quello che nutre i campi e che, quando si disperde, danneggia l'ambiente e la salute.»
- **Osservazione:** La glossa introdotta per il lettore è leggermente più ristretta della definizione di Sutton e van Grinsven (2011), poiché l'azoto reattivo ($N_r$) comprende anche ossidi di azoto ($NO_x$) prodotti dalla combustione fossile che danneggiano aria e salute senza passare dai campi. Il periodo successivo («di tutte le perdite di azoto reattivo, in ogni settore» e «non è opera di un solo processo») corregge comunque il perimetro senza trarre in inganno.

### A-05 · C10, C13, C15, C20, C22, C26, C30, C31 · inaccessible_source · ADVISORY
- **Paragrafi:** `P03`, `P59`, `P79`, `P83`, `P86`, `P88`
- **Citazione (`P03`):** «È una lettera di lavoro, scritta a chi aveva interesse a saperlo, e se ne conosce il passo che Vaclav Smil ha pubblicato in inglese.[^2]»
- **Osservazione:** Si dichiara che non sono state accessibili in testo integrale durante questa verifica — e non vengono contate come verificate direttamente — le seguenti fonti citate nelle nuove note: il manoscritto integrale tedesco della lettera del 3 luglio 1909 nell'archivio BASF (`C10`, `C31`; verificato solo il brano escerptato in Smil 1999; in `P03`, «se ne conosce il passo» è lievemente più ambiguo del precedente «qui si conosce solo quel passo», benché `[^2]` chiarisca che la lettera è conservata nell'archivio BASF e che Smil ne ha pubblicato un passo con un taglio); Werner Abelshauser et al. (2002, `C13`); i testi integrali tedeschi di Haber del 1920 e 1924 (`C20`, `C22`); il PDF a pagamento di Erisman et al. (2008, `C15`); le monografie di Stoltzenberg, Szöllösi-Janze e Hayes (`C26`, `C30`).

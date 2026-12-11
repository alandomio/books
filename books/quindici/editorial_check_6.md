# Controllo delle regressioni (passaggio editoriale) — Capitolo 6: «Gutenberg. Il debitore di Magonza»

**Verdetto:** `PASS`
**Rilievi:** `0` BLOCKING, `0` ADVISORY
**Claim invalidati:** nessuno (`[]`)

---

## Ambito del confronto

Il confronto puntuale riga per riga fra `.ralph/chapter_6/approved_text.md` e `chapter_6.md` (175 righe, 88 paragrafi numerati `P01`–`P88` in `.ralph/chapter_6/paragraphs.md`, note `[^1]`–`[^29]` comprese) mostra che **un solo capoverso è cambiato**: la frase finale di `P59` (riga 117). Tutti gli altri paragrafi (`P01`–`P58` e `P60`–`P88`) sono identici parola per parola al testo approvato e, come da mandato, non vengono rimessi in discussione.

- **Testo approvato (`approved_text.md`, riga 117):**
  > «La memoria successiva lo ha fatto inventore della stampa in assoluto, più di quanto permettano i precedenti asiatici e i documenti, che dicono qualcosa di più piccolo: strumenti che diceva suoi e che stavano in pegno a Fust, un'opera comune fatta con denaro prestato, una Bibbia senza firma che gli storici attribuiscono alla sua officina.»
- **Nuovo testo (`chapter_6.md`, riga 117 / `P59`):**
  > «La memoria successiva lo ha fatto inventore della stampa in assoluto, più di quanto permettano i precedenti asiatici e i documenti. In quelli di Magonza, per sua stessa dichiarazione, i suoi strumenti stavano in pegno a un creditore.»

La riscrittura taglia due voci riepilogative già esplicitate più volte nel capitolo (`P07`, `P14`, `P30`, `P36`, `P45`, `P57`: l'opera comune finanziata con denaro prestato e l'attribuzione ricostruttiva della Bibbia priva di firma), senza rendere fuorviante ciò che resta. Sulla frase residua migliora anzi l'attribuzione rispetto al testo approvato: anteponendo *«per sua stessa dichiarazione»* a *«i suoi strumenti stavano in pegno a un creditore»*, attribuisce l'intera clausola del pegno alla risposta di Gutenberg negli atti di Magonza, in piena aderenza al registro delle prove (`C05`) e alla fonte primaria verificata (`SUB Göttingen, 2° Cod. Ms. hist. lit. 123 Cim., Z. 37–41`), dove il pegno degli strumenti compare solo nella difesa di Gutenberg e non nella pretesa di Fust né nella sentenza. Nessun conflitto neppure con il § 7 di `PRD.md`: la chiusa delimita l'etichetta di «inventore della stampa in assoluto» mediante i precedenti asiatici e il dato documentario magontino, senza dedurre da un vincolo finanziario una negazione del merito tecnico.

---

## Verifica dei rilievi bloccati (`locked_findings.json`)

- **`R-01` (`C06` — `reader`): `kept`**
  - Invariato parola per parola in `P33`–`P34`: *«Sul primo articolo della pretesa di Fust l'atto trascrive la sentenza, e l'effetto pratico è questo: Gutenberg deve rendere conto del denaro ricevuto, a partire dai primi 800 fiorini, e restituire quello che non risulti speso per l'opera comune. [...] È una sentenza parziale, e condizionata.»* (`P33`); *«I circa 2.020 fiorini, infine, sono il credito che rivendica in tutto: la sua richiesta, non una somma fissata dalla sentenza.»* (`P34`).

- **`R-02` (`C27` — `reader`): `kept`**
  - Invariato parola per parola in `P54` e `P85` (`[^26]`): *«Per passare dal confronto a una causa deve separare l'effetto della stampa da tutto ciò che distingueva una città con il torchio, e lo fa con un'ipotesi discutibile, legata alla distanza da Magonza; ne ricava che le prime erano di circa 52 punti percentuali più propense ad adottare la Riforma entro il 1530, e presenta la cifra come un effetto causale della presenza del torchio. Dittmar e Seabold pongono un'altra domanda: non se in città ci fosse un torchio, ma quanti stampatori vi si facessero concorrenza, e alla concorrenza collegano la diffusione dei contenuti protestanti.[^26] Nessuno di questi autori sostiene che la stampa, da sola, abbia fatto la Riforma.»* (`P54`).

- **`R-03` (`C03` — `reader`): `kept`**
  - Invariato parola per parola in `P03`–`P06` (e `P60`–`P61`): *«Due soci di Strasburgo, Andreas Dritzehn e Andreas Heilmann, si erano impegnati a pagare a Johannes Gutenberg 410 fiorini perché insegnasse loro tutti i suoi segreti e le sue invenzioni.[^1]»* (`P03`); *«Che cosa si facesse con la pressa e con le forme, i verbali non lo dicono: non descrivono le forme e non nominano caratteri di metallo.»* (`P05`).

- **`R-04` (`C01`, `C02`, `C04` — `reader`): `kept`**
  - Invariato parola per parola in `P08`–`P10` e `P12`–`P13` (e `P62`–`P65`): *«In questa lettera Gutenberg parla in prima persona, e parla per rinunciare a un credito.»* (`P09`); *«Nel 1441, in un prestito del Capitolo di San Tommaso, Gutenberg risponde del debito di un altro, lo scudiero Johannes Karle: è soltanto garante. Nel 1442 il debito con il Capitolo è suo, e i libri contabili registrano i suoi pagamenti dal 1444-45 al 1457-58.[^4]»* (`P10`); *«Due anni dopo cambia la scala. Non sono più 150 fiorini presi tramite un parente: nell'agosto 1450 Johann Fust si impegna ad anticipare a Gutenberg 800 fiorini d'oro, con un interesse pattuito del 6% l'anno, e nel 1452 ne versa altri 800.»* (`P13`).

- **`R-05` (`C05` — `reader`): `kept`**
  - Invariato parola per parola in `P14` e `P33`: *«L'opera è la parola dell'atto per l'impresa comune, e l'atto non nomina la Bibbia: che l'opera fosse quella lo ricostruiscono gli storici.»* (`P14`).

- **`R-06` (`C13` — `reader`): `kept`**
  - Invariato parola per parola in `P18`: *«Si comincia da un punzone d'acciaio, che porta in rilievo la forma di una lettera; gli spazi interni, come il vuoto al centro di una o, li forma un contropunzone. [...] È a questo punto che i caratteri si moltiplicano: dalla stessa matrice, una colata dopo l'altra, escono molti caratteri uguali.»* (`P18`).

- **`R-07` (`C14` — `reader`): `kept`**
  - Invariato parola per parola in `P19` (e `P67`): *«Quattro matrici, però, non vogliono dire ventuno a fatte una per una: ogni matrice poteva dare molte lettere. Dal numero delle matrici al modo di farle si passa solo con un giudizio, e i due studiosi lo danno: la costruzione delle matrici con punzoni e contropunzoni era già «piuttosto evoluta». Lo ricavano da una sola pagina e da due lettere, la a e la i, misurate su un microfilm e non sulla carta.»* (`P19`).

- **`R-08` (`C20`, `C25` — `reader`): `kept`**
  - Invariato parola per parola in `P25`: *«La tecnica arrivò dall'Asia? Il passaggio non è documentato: né De Vinne, nel 1876, né la scheda con cui nel 2001 la Repubblica di Corea propose il Jikji all'UNESCO mostrano che la forma a mano, il punzone o la lega siano venuti dall'Asia alla Renania. [...] Il confronto vale per queste due scritture e per la fatica di fondere i caratteri. Non decide da solo quale materiale si usasse: per diffondere il Jikji, nel 1378, si era tornati al legno.»* (`P25`).

- **`R-09` (`C17` — `reader`): `kept`**
  - Invariato parola per parola in `P30` (e `P74`): *«Dalla stessa città vengono frammenti di un Donatus, una grammatica latina, cioè un libro di scuola, e due edizioni di lettere d'indulgenza datate 1454-1455, i fogli che certificavano un'indulgenza concessa. Su queste il dubbio riguarda chi le abbia stampate: sono composte con caratteri diversi, e i bibliografi discutono se vengano da una sola officina o da due stamperie distinte.[^15]»* (`P30`).

- **`R-10` (`C11` — `reader`): `kept`**
  - Invariato parola per parola in `P43`–`P44`: *«Viene sepolto nella chiesa dei francescani di Magonza, la stessa comunità nel cui refettorio si era rogato l'atto del 1455: lo ricorda la lapide che vi pose poco dopo il parente Adam Gelthus.»* (`P43`); *«Del suo lavoro resta, alla fine di quello stesso mese, una carta scritta da un altro. Il 26 febbraio 1468 Conrad Humery rilascia una ricevuta all'arcivescovo Adolfo per «forme, caratteri e strumenti» di stampa lasciati da Gutenberg e di proprietà di Humery.»* (`P44`).

- **`R-11` (`C21` — `reader`): `kept`**
  - Invariato parola per parola in `P47` (e `P78`–`P79`): *«La stampa, intanto, era già uscita da Magonza, e prima del sacco: a Strasburgo si stampava verso il 1459-1460.[^19] [...] Heinrich Keffer, uno dei due lavoranti mandati nel refettorio a sentire e a vedere, lavorerà come tipografo a Norimberga verso il 1469-1473, secondo De Vinne. Un'altra strada porta più lontano: da Magonza venivano anche Sweynheym e Pannartz, che stampano a Subiaco nel 1465 e a Roma nel 1467.[^20]»* (`P47`).

- **`R-12` (`C24`, `C26`, `C27` — `reader`): `kept`**
  - Invariato parola per parola in `P51`–`P53` (e `P84`): *«Secondo Dittmar, quelle che adottarono la stampa, che prima del 1500 non crescevano più delle altre, fra il 1500 e il 1600 crebbero di popolazione almeno il 60% più in fretta di città simili senza torchi.[^25]»* (`P51`); *«Con i prezzi cambia anche l'oggetto. Nell'aprile 1501, a Venezia, Aldo Manuzio, che stampava dal 1494, pubblica un Virgilio in ottavo: un formato piccolo, da portare con sé, che chiama libelli portatiles, in un carattere corsivo inciso da Francesco Griffo.»* (`P52`); *«E cambia la circolazione dei testi. Fra il 1517 e il 1520 i primi trenta scritti di Martin Lutero vendono più di 300.000 copie, secondo il conto che Jared Rubin riprende da Spitz.»* (`P53`).

- **`R-13` (`C29` — `reader`): `kept`**
  - `P57` e `P58` (e le note `P87`–`P88`) restano invariati parola per parola: conservano la distanza fra libri anonimi e comparsa precoce del nome (*«Nei libri il nome manca; nella memoria dei contemporanei compare presto, e già con un titolo.»*, `P57`), la selezione delle testimonianze e gli interessi riconoscibili in Zell e Schöffer/Trithemius (*«Poi il merito comincia a dividersi, e conta chi parla. [...] De Vinne vi legge una versione interessata.»*, `P58`).
  - `P59` mantiene il confronto fra memoria postuma, precedenti asiatici e documenti e conserva il ricongiungimento finale sul pegno, ora più rigorosamente attribuito a Gutenberg stesso: *«La memoria successiva lo ha fatto inventore della stampa in assoluto, più di quanto permettano i precedenti asiatici e i documenti. In quelli di Magonza, per sua stessa dichiarazione, i suoi strumenti stavano in pegno a un creditore.»* (`P59`). Il taglio delle altre due voci dell'elenco riepilogativo non costituisce regressione e non rende fuorviante quanto rimane.

---

## Log di verifica indipendente delle fonti originali (sull'affermazione modificata in `P59`)

- **`C05` (SUB Göttingen, *Das Helmaspergersche Notariatsinstrument*, 6 novembre 1455; Theodore Low De Vinne 1876):**
  - Verificata direttamente su `gutenbergdigital.de` (`2° Cod. Ms. hist. lit. 123 Cim.`, trascrizione in medio alto tedesco `Z. 22–51`, sezioni `not_t_f.htm`–`not_t_k.htm`): nella pretesa di Fust (`Z. 23–28`) non compare alcuna menzione del pegno; la clausola del pegno compare invece espressamente nella risposta di Gutenberg (`Z. 37–41`): *«Dar uff Johan Guttenberg geantwert hat, daß ym Johann Fust acht hundert gulden verlacht solt hain, mit solchem gelde er sin geczuge zurichten vnd machen solte ... vnd solche geczuge des egenanten Johann pffant sin solten ... so solte er ym sin achthundert gulden widdergeben vnd solten sine geczuge ledig sin.»*
  - Verificato direttamente Theodore Low De Vinne, *The Invention of Printing* (1876), cap. 21 (Wikisource), che traduce la stessa dichiarazione di Gutenberg (*«with which money he was to arrange and make his tools, and that these tools should remain as security for Fust»* / *«the tools should be free from mortgage»*).
  - La nuova formulazione di `P59` (*«In quelli di Magonza, per sua stessa dichiarazione, i suoi strumenti stavano in pegno a un creditore.»*) è pienamente confermata dalle fonti verificate.
- **`C29` (Theodore Low De Vinne 1876):**
  - Verificato direttamente De Vinne, *The Invention of Printing* (1876), cap. 22 (Wikisource) sulle prime attestazioni di Lignamine (1474), Palmer (1474), lapide di Gelthus, Trithemius e *Cronaca di Colonia* (1499), nonché la sezione su Junius (*Batavia*, 1568/1588), Coster e van der Linde. Nessuna alterazione né regressione in `P57`–`P59`.
- **Fonti inaccessibili sull'affermazione modificata:** nessuna (`[]`).

---

## Regressioni BLOCKING

Nessuna.

---

## Note ADVISORY

Nessuna.

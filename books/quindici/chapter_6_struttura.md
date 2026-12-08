# Capitolo 6 — Struttura: "Gutenberg. Il debitore di Magonza"

**Core question (da PRD.md § 4):** Che cosa inventò davvero un orafo indebitato di Magonza, e perché la stampa cambiò l'Europa e non altri luoghi dove si stampava da secoli?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** inchiesta economica e tecnologica: il capitolo segue i soldi e gli oggetti (prestiti, cause, costi, caratteri, pagine stampate) per capire che cosa fu inventato a Magonza e perché divenne un'industria altrove.
**Target indicativo:** circa 5500 parole

## Pre-flight checks (Architect)

- **Continuity check:** non applicabile all'impianto: `chapter_index.md` non esiste ancora.
- **Glossary check:** non applicabile all'impianto: `NARRATIVE_GLOSSARY.md` non esiste ancora.
- **Repertorio di metodo (PRD.md § 6):** qui pesano soprattutto **la linea** e **la seconda vita**. Gutenberg è il primo capitolo in cui la persona è documentata quasi solo da atti giudiziari e contabili, mai da sé stessa: non firmò nessun libro. Il **grado di certezza** è insolito: la vita è nota da processi e prestiti (documentato), l'invenzione è ricostruita dagli oggetti (ricostruzione).
- **Sovrapposizioni con altri capitoli:** la stampa dell'Asia orientale (Sutra del Diamante, Bi Sheng, *Jikji*) entra solo come precedente, in un beat, senza diventare un capitolo nel capitolo. Confucio (cap. 1) ha già raccontato la cultura del libro cinese: qui non si ripete. La Riforma entra come seconda vita della stampa, non come storia di Lutero; il capitolo 3 (Gesù) non racconta la Riforma, quindi qui c'è spazio, ma senza teologia. Newton (cap. 8) racconterà la scienza a stampa: qui basta la Repubblica delle lettere come effetto, senza anticipare il *Principia*.
- **Capitolo pilota (PRD.md):** con Confucio e Haber, è uno dei tre capitoli su cui si collauda il metodo. Le scelte di questa struttura vanno lette come prova, non come modello da copiare negli altri capitoli.

## Ipotesi di lavoro [HYPOTHESIS]

Ipotesi: Gutenberg non inventò la stampa ma un sistema industriale per fondere lettere identiche in serie; fu l'Europa del mercato e dell'alfabeto, più che lui, a trasformarlo in un'esplosione di libri che lo lasciò indietro, sconfitto in tribunale e senza il suo nome su un solo frontespizio.

**Domanda di ricerca:** Che cosa, nel sistema tecnico di Magonza, è nuovo e attribuibile a Gutenberg rispetto ai precedenti asiatici ed europei e ai soci Fust e Schöffer, e quali condizioni economiche ne determinarono la diffusione?

**Che cosa la smentirebbe o la correggerebbe:**
- Studi sui caratteri superstiti che mostrino un sistema di fusione meno regolare o meno unitario di quanto si pensi (dibattito Agüera y Arcas e Needham), tale da spostare l'invenzione dopo il 1455 o verso altre mani nell'officina.
- Prove documentarie di una trasmissione dall'Asia della lega, del punzone o della forma regolabile, che farebbero del sistema di Magonza un adattamento più che un'invenzione.
- Documenti che attribuiscano a Fust e Schöffer una parte tecnica decisiva già prima della causa del 1455, o che riconoscano a Gutenberg un nome e un ruolo pubblico fra i contemporanei.

## Grado di certezza

Di Gutenberg non abbiamo un ritratto dal vero, una lettera, un libro firmato. Abbiamo una trentina di documenti d'archivio: processi, prestiti, rendite, un vitalizio. Quasi tutto ciò che sappiamo dell'invenzione viene dagli oggetti stampati, letti al microscopio.

- **Documentato:** il processo di Strasburgo del 1439 intentato dagli eredi di Andreas Dritzehn (verbali con testimoni che parlano di un'"arte" segreta, di una pressa e di "forme"); i prestiti di Johann Fust (800 fiorini nel 1450, altri 800 nel 1452); l'atto notarile di Ulrich Helmasperger del 6 novembre 1455 con il giuramento di Fust; la lettera di Enea Silvio Piccolomini al cardinale Carvajal (marzo 1455) che dice di aver visto a Francoforte, alla dieta imperiale (Reichstag) dell'ottobre 1454, fascicoli di una Bibbia leggibili senza occhiali; il vitalizio dell'arcivescovo Adolfo di Nassau (gennaio 1465); la morte nel febbraio 1468.
- **Tradizione:** la data di nascita (intorno al 1400, fissata a posteriori; il 1900 di Magonza celebrò il cinquecentenario per convenzione); i ritratti con la barba lunga (tutti postumi, dal XVI secolo); l'idea che sia stata la Bibbia il suo progetto fin dall'inizio.
- **Ricostruzione:** il funzionamento della forma a mano (*Handgießinstrument*) e della lega di piombo, stagno e antimonio, ricostruiti dall'analisi dei caratteri superstiti e delle loro varianti; l'attribuzione a Gutenberg (e non a Fust e Schöffer) di indulgenze, del Donato e della Bibbia di 36 righe; il numero di copie della Bibbia di 42 righe (stime correnti intorno a 160-180, di cui una parte su pergamena: da verificare).

## Aperture possibili

Le aperture sono opzioni, non un obbligo. Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

1. **La lacuna.** Un inventore di cui non resta nulla di scritto da lui: nessun ritratto dal vero, nessuna lettera, nessun libro con il suo nome; solo una trentina di atti, quasi tutti di debiti e cause. L'inchiesta comincia dall'archivio, non dall'uomo. **Grado di certezza:** documentato (lo stato delle fonti è esso stesso un fatto). Adatta all'architettura economica: il primo indizio è un conto.
2. **Il documento.** Magonza, refettorio del convento dei francescani, 6 novembre 1455. Il notaio Ulrich Helmasperger registra il giuramento di Johann Fust, che chiede indietro capitale e interessi. Gutenberg non si presenta: manda due uomini. Fra i testimoni di Fust c'è Peter Schöffer, il giovane calligrafo che diventerà suo genero e che stamperà con lui. **Grado di certezza:** documentato (lo strumento notarile Helmasperger, conservato a Gottinga). Che cosa Gutenberg perse con la causa (attrezzature, caratteri della Bibbia) è invece ricostruzione. Contiene il problema del capitolo: nel momento in cui la Bibbia di 42 righe è appena uscita, l'uomo che l'ha resa possibile esce di scena e il socio finanziatore con il suo tecnico porta avanti l'impresa.
3. **Il primo lettore.** Francoforte, dieta imperiale (Reichstag) dell'ottobre 1454, vista con gli occhi di Piccolomini, il futuro Pio II: un prelato colto che sfoglia fascicoli stampati e scrive a un cardinale che le lettere sono "mundissime ac correctissime", nitidissime e correttissime. Documentato; ha il vantaggio di mostrare la prima reazione di un lettore.

## Persona e seconda vita

- **Della persona:**
  - Johannes Gensfleisch zur Laden zum Gutenberg, nato a Magonza intorno al 1400 da famiglia patrizia; esilio della famiglia per conflitti con le corporazioni.
  - Strasburgo, anni 1434-1444: lavori di orafo e lucidatura di pietre, specchietti per il pellegrinaggio di Aquisgrana (1439-1440), società segreta con Dritzehn, Riffe e Heilmann; processo del 1439.
  - Ritorno a Magonza (documentato dal 1448); prestiti di Fust dal 1449-1450; officina all'Hof zum Humbrecht.
  - L'invenzione come sistema: punzone d'acciaio, matrice di rame, forma a mano regolabile per lettere di larghezza diversa, lega a basso punto di fusione, inchiostro a base oleosa, adattamento del torchio.
  - Bibbia di 42 righe, terminata intorno al 1454-1455; indulgenze per la guerra contro i turchi (1454-1455).
  - Causa persa con Fust (1455); attività minore negli anni successivi; sacco di Magonza (1462); vitalizio del 1465; morte il 3 febbraio 1468.
- **Della seconda vita (imprese, città, chiese, Stati):**
  - Fust e Schöffer: il Salterio di Magonza (14 agosto 1457), primo libro con data e nome degli stampatori nel colophon.
  - La dispersione dei tipografi dopo il 1462: Subiaco (Sweynheym e Pannartz, 1465) e poi Roma (dal 1467), Venezia (Giovanni da Spira, 1469; Jenson; Aldo Manuzio dal 1494), Parigi (1470), Caxton in Inghilterra (1476).
  - Gli incunaboli: circa 28.000-30.000 edizioni prima del 1501 (Incunabula Short Title Catalogue) e milioni di copie (stime da verificare: Buringh e van Zanden, 2009).
  - La Riforma: Lutero e i *Flugschriften* dal 1517; la stampa come mercato della controversia (Pettegree, *Brand Luther*, 2015).
  - L'Europa del libro: edizioni critiche, cartografia, tabelle, la scienza che si corregge per edizioni successive (Eisenstein, 1979), il libro come merce (Febvre e Martin, 1958).
- **Ipotesi sulla linea [HYPOTHESIS]:** l'ipotesi è che la linea cada vicino alla persona per la tecnica e lontano per gli effetti. Il sistema di fusione dei caratteri sembra suo con una precisione rara per l'epoca: la tecnica di Magonza è riconoscibile negli oggetti e non ha un concorrente documentato in Europa, e nella revisione della scelta dei personaggi è stato giudicato fra i meno sostituibili. Ma tutto ciò che il libro attribuisce di solito "alla stampa" (Riforma, scienza, alfabetizzazione) lo fecero, a quanto pare, mercanti, editori, riformatori e lettori in città dove Gutenberg non mise mai piede, nei decenni dopo la sua sconfitta. Sarebbe una linea spezzata: corta per l'invenzione, lunghissima per le conseguenze. Il confronto da preparare per la conclusione: Watt (cap. 9) potrebbe avere una linea simile, ma lì il nome restò attaccato al brevetto; qui il nome sparì e fu recuperato solo dagli storici. Il dossier deve dire se questa ipotesi regge agli studi sui caratteri e ai documenti sull'officina.
  Dimensioni da verificare nel dossier (categorie d'analisi per il dossier, non sezioni della prosa):
  - **Origine:** ci aspettiamo un sistema nato dalla metallurgia di un orafo e dal mercato strasburghese degli oggetti in serie, più che da un progetto librario.
  - **Realizzazione:** ci aspettiamo un'officina con più mani (Fust come capitale, Schöffer come calligrafo e forse tecnico) già prima del 1455; da misurare quanto pesasse Gutenberg nella produzione della Bibbia.
  - **Diffusione:** ci aspettiamo che la tecnica si sia sparsa con i lavoranti dopo il 1462 e lungo le rotte del commercio, non per iniziativa di Gutenberg.
  - **Controllo:** ci aspettiamo che Gutenberg abbia perso presto il controllo dell'impresa (causa del 1455) e non abbia mai controllato i suoi usi.
  - **Conseguenze:** ci aspettiamo effetti enormi (mercato del libro, Riforma, scienza a stampa) mediati da editori, riformatori e lettori; da verificare quanto il dibattito Eisenstein-Johns ridimensioni la "rivoluzione".
  - **Memoria:** ci aspettiamo un nome sparito dai colophon e recuperato più tardi (cronaca di Colonia del 1499, dispute con Haarlem, celebrazioni ottocentesche).

## Punti contesi

1. **"Gutenberg inventò la stampa."** Falso nella forma corrente. Il più antico libro a stampa datato è il Sutra del Diamante di Dunhuang (868); Bi Sheng usò caratteri mobili di argilla intorno al 1040 (descritti da Shen Kuo); il *Jikji* coreano fu stampato con caratteri metallici nel 1377. La xilografia dell'Asia orientale nacque in larga parte per testi buddhisti (T. H. Barrett; la misura è discussa). **Uso nel capitolo:** i precedenti entrano dove servono all'inchiesta tecnica, per precisare che cosa resta di Gutenberg; non come smentita fine a sé stessa.
2. **Trasmissione dall'Asia.** Una parte della letteratura ipotizza che notizie della stampa asiatica arrivassero in Europa; non c'è prova di trasmissione della lega, del punzone e della forma regolabile di Magonza. **Il capitolo deve** separare "precedenti" da "fonti" e lasciare aperta la questione senza suggerire un'influenza non documentata.
3. **Gutenberg come "perfezionatore".** Nella revisione della scelta dei personaggi una voce lo ha accostato a chi rende economica e fa adottare una tecnica esistente; un'altra ha ribattuto che il sistema di Magonza è nuovo nelle parti essenziali. **Se il dossier lo consente,** il capitolo mostra entrambe le letture e prende posizione con gli oggetti: che cosa serve per stampare con un alfabeto di poche decine di segni e che cosa per migliaia di caratteri cinesi.
4. **Perché in Europa e non in Cina o in Corea.** Ipotesi correnti: l'alfabeto (pochi segni, fusione conveniente), un mercato frammentato e concorrenziale di città e committenti, la carta già diffusa, la domanda di testi religiosi e scolastici. La Corea aveva caratteri metallici ma uno Stato committente che stampava per sé. **Il capitolo deve** presentarle come ricostruzioni con i loro autori, non come legge.
5. **Il merito della Bibbia di 42 righe.** Attribuzione a Gutenberg ragionevole ma ricostruita: nel 1455 Fust e Schöffer erano già dentro l'officina. **Il capitolo deve** dirlo quando racconta la Bibbia.
6. **La "rivoluzione" di Eisenstein.** La tesi della stampa come agente di cambiamento (1979) è stata criticata (Adrian Johns, *The Nature of the Book*, 1998: la stampa non garantiva affatto testi stabili). **Uso nel capitolo:** il dibattito appartiene alla seconda vita, perché anche l'idea della rivoluzione è una costruzione successiva; il peso da dargli lo decide il dossier.

## NUF — Narrative Utility Functions

```
utility(factual) [BLOCCANTE]: Le date e gli importi dei documenti d'archivio su cui si regge la vita di Gutenberg (processo di Strasburgo 1439, prestiti di Fust del 1450 e 1452, atto Helmasperger del 6 novembre 1455, vitalizio del 1465) sono presenti e con fonte → score += 1

utility(factual) [BLOCCANTE]: La scala della seconda vita è data con fonte: numero di edizioni prima del 1501 (ISTC), stime di copie (Buringh e van Zanden) e il peso delle stampe di Lutero nel mercato tedesco degli anni 1520 (Pettegree) → score += 1

utility(factual) [BLOCCANTE]: I precedenti della stampa in Asia orientale e in Europa (Sutra del Diamante 868, Bi Sheng circa 1040, Jikji 1377, xilografia europea) sono presenti con fonte, insieme a ciò che il dossier dice sullo stato della questione della trasmissione → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere il contributo tecnico di Gutenberg da ciò che esisteva prima di lui, da ciò che fecero i soci Fust e Schöffer e da ciò che fecero tipografi, editori e riformatori dopo di lui → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere che cosa sappiamo di Gutenberg da documenti d'archivio, che cosa da tradizione e che cosa da ricostruzione sugli oggetti stampati, e perché l'invenzione è nota quasi solo dagli oggetti → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: Il racconto fa sentire lo scarto fra l'ambizione dell'opera e la condizione dell'uomo (debiti, causa, assenza del nome), senza drammatizzare oltre i documenti.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)

Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

### Beat 1 — "Trenta documenti, nessuna firma"
**Core question:** Che cosa resta di Gutenberg negli archivi, e che cosa ci dicono i conti del 1450-1455?
**Tag:** [ALL] [VITA]
**Target:** 700-800 parole
**Funzione:** Aprire l'inchiesta sulle fonti e sul denaro: la domanda del capitolo nasce da un debito.
**Key facts da cercare (Researcher):**
- Testo dello strumento notarile Helmasperger: luogo, ora, testimoni, somme, formula del giuramento di Fust.
- Chi rappresentava Gutenberg e perché non era presente (se le fonti lo dicono).
- Dove è conservato l'atto (Gottinga, biblioteca universitaria) e la sua storia.
- Importi e date dei due prestiti di Fust; che cosa garantivano.

### Beat 2 — "Specchi per i pellegrini"
**Core question:** Chi era Gutenberg prima della stampa, e che tipo di impresa ci mostrano i verbali di Strasburgo del 1439?
**Tag:** [ALL] [VITA]
**Target:** 650-750 parole
**Funzione:** Ricostruire il profilo dell'imprenditore: un orafo che cerca soci e capitali per produrre oggetti in serie.
**Key facts da cercare (Researcher):**
- Famiglia, esilio, condizione patrizia; date certe della presenza a Strasburgo.
- Il processo Dritzehn: testimonianze sull'"arte", sulla pressa e sulle "forme" fatte sparire.
- Gli specchietti per il pellegrinaggio di Aquisgrana: numeri, prezzi, rinvio del pellegrinaggio.

### Beat 3 — "Una lettera, mille volte uguale"
**Core question:** Che cosa inventò esattamente, che cosa esisteva già in Asia e in Europa, e perché la fusione in serie conveniva con un alfabeto?
**Tag:** [GENERAL] [VITA]
**Target:** 1.000-1.100 parole
**Funzione:** Spiegare il meccanismo e il suo vantaggio economico; separare precedenti e fonti.
**Key facts da cercare (Researcher):**
- Punzone, matrice, forma a mano regolabile, lega piombo-stagno-antimonio, inchiostro oleoso: come sono stati ricostruiti (studi sui caratteri superstiti; dibattito Agüera y Arcas e Needham sulla regolarità dei tipi, da verificare).
- Precedenti: Sutra del Diamante (868), Bi Sheng (circa 1040, Shen Kuo), Jikji (1377); xilografia europea e carte da gioco.
- Lo stato della questione sulla trasmissione dall'Asia.

### Beat 4 — "Leggibile senza occhiali"
**Core question:** Quanto costò fare la Bibbia di 42 righe, chi la comprò, e che cosa teneva in vita l'officina nel frattempo?
**Tag:** [ALL] [VITA]
**Target:** 850-950 parole
**Funzione:** Fare i conti del prodotto: tiratura, materiali, lavoro, entrate minori, primo mercato.
**Key facts da cercare (Researcher):**
- La lettera di Piccolomini a Carvajal (marzo 1455): testo e traduzione.
- Tiratura stimata, carta e pergamena, copie superstiti oggi, tempi di lavoro, numero di torchi e lavoranti (stime).
- Indulgenze del 1454-1455 stampate a Magonza.
- Prezzo di una Bibbia di 42 righe rispetto a un manoscritto (se esiste una fonte).

### Beat 5 — "Il Salterio senza il suo nome"
**Core question:** Che cosa fecero Fust e Schöffer dopo la causa, e che cosa fu di Gutenberg fino alla morte?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 700-800 parole
**Funzione:** Seguire l'impresa che passa di mano mentre l'uomo resta ai margini; le due storie corrono in parallelo.
**Key facts da cercare (Researcher):**
- Salterio di Magonza, 14 agosto 1457: colophon, stampa a colori.
- Sacco di Magonza (1462) e dispersione dei tipografi; vitalizio di Adolfo di Nassau (1465): grano, vino, abito di corte.
- Morte (febbraio 1468) e sepoltura nella chiesa dei francescani, oggi scomparsa.

### Beat 6 — "Venezia, Wittenberg, i lettori"
**Core question:** Come una tecnica di Magonza diventa in cinquant'anni l'industria europea del libro, e perché proprio in Europa?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 900-1.000 parole
**Funzione:** Misurare la diffusione e confrontare le spiegazioni economiche (alfabeto, mercato frammentato, carta, domanda) con le loro fonti.
**Key facts da cercare (Researcher):**
- Diffusione: Subiaco 1465, Venezia 1469, Parigi 1470, Caxton 1476; numero di città con torchi entro il 1480 e il 1500.
- Incunaboli: ISTC; stime di copie (Buringh e van Zanden 2009).
- Lutero: tirature delle 95 tesi e dei primi opuscoli, quota del mercato tedesco negli anni 1520 (Pettegree).
- Aldo Manuzio: il formato in ottavo, il corsivo, il libro tascabile.
- Il confronto con la Corea dei caratteri metallici e dello Stato committente.

### Beat 7 — "Il nome ritrovato"
**Core question:** Come Gutenberg diventa "l'inventore" solo secoli dopo, e chi costruì l'idea della rivoluzione della stampa?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 500-600 parole
**Funzione:** Ricostruire la memoria come un'altra indagine sulle fonti; lasciare aperto ciò che il dossier non chiude.
**Key facts da cercare (Researcher):**
- Quando e da chi l'attribuzione a Gutenberg fu fissata (cronaca di Colonia del 1499, dispute con Haarlem e Laurens Coster).
- Le celebrazioni: statua di Thorvaldsen a Magonza (1837), museo Gutenberg (1900).
- Eisenstein (1979) e Johns (1998): il dibattito sulla "rivoluzione della stampa".

## REVIEWER READINESS NOTES

- **Tension points:**
  1. L'uomo che ha appena finito l'opera più ambiziosa della prima stampa perde l'impresa per un prestito (beat 1 e 5).
  2. Il lettore crede che la stampa sia europea; scopre che è asiatica di sei secoli, e poi scopre che cosa resta comunque di Magonza (beat 3).
  3. La Riforma: un effetto enorme che Gutenberg, cattolico al servizio di un arcivescovo, non poteva volere (beat 6).
- **Catene da rendere esplicite (se il dossier le conferma):**
  - alfabeto di pochi segni → fusione in serie conveniente → costo per copia in calo → mercato urbano dei libri.
  - debito con Fust → causa del 1455 → impresa nelle mani di Fust e Schöffer → nome di Gutenberg assente dai colophon.
  - sacco di Magonza 1462 → dispersione dei tipografi → torchi in Italia e Francia entro un decennio.
- **Guardie di proporzionalità:** Fust non va dipinto come un usuraio: il prestito era un investimento rischioso e regolare. La stampa asiatica non va ridotta a curiosità: va presentata come tradizione matura, con una sua logica e i suoi committenti. La tesi "la stampa causò la Riforma" va temperata: Lutero usò un mercato che esisteva già da sessant'anni. La linea emerge dove il materiale lo consente, non in un paragrafo finale obbligato.

## RESEARCHER BRIEF

- **Web search terms:** "Helmasperger notarial instrument 1455", "Helmaspergersches Notariatsinstrument", "Gutenberg Strasbourg trial 1439 Dritzehn", "Piccolomini Carvajal letter 1455 Gutenberg Bible", "Gutenberg hand mould type metal analysis", "Agüera y Arcas Gutenberg type", "ISTC incunabula number of editions", "Buringh van Zanden 2009 manuscripts printed books", "Pettegree Brand Luther print share", "Bi Sheng Shen Kuo Mengxi bitan movable type", "Jikji 1377 Heungdeoksa", "Diamond Sutra 868 British Library".
- **Documenti da privilegiare:** i regesti dei documenti su Gutenberg (Gutenberg-Museum di Magonza; Universitätsbibliothek Göttingen per l'atto Helmasperger e la Bibbia digitalizzata); Albert Kapr, *Johann Gutenberg: The Man and His Invention* (1996); John Man, *The Gutenberg Revolution* (2002); Elizabeth Eisenstein, *The Printing Press as an Agent of Change* (1979); Lucien Febvre e Henri-Jean Martin, *L'apparition du livre* (1958); Andrew Pettegree, *The Book in the Renaissance* (2010); Adrian Johns, *The Nature of the Book* (1998); per l'Asia, Tsien Tsuen-hsuin (*Science and Civilisation in China*, vol. 5 parte 1) e T. H. Barrett.
- **Fatti specifici da cercare:** importi e date dei due prestiti di Fust; tiratura e copie superstiti della Bibbia di 42 righe; numero di città tipografiche nel 1480 e nel 1500; prezzo di una Bibbia di 42 righe rispetto a un manoscritto (se esiste una fonte); quota di Lutero sulle stampe in tedesco 1518-1525.
- Oltre al dossier, scrivere `evidence_chapter_6.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET

- **Word count:** circa 5500 parole (indicativo)
- **Apertura:** un'opzione è aprire sulla lacuna: un inventore senza ritratto, senza lettere e senza firma, noto da una trentina di atti quasi tutti di debiti; l'atto Helmasperger del 1455 resta l'alternativa documentaria più forte.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. La fine può lasciare aperta la domanda su quanto della "rivoluzione della stampa" sia un fatto e quanto una costruzione degli storici.

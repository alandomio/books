# Capitolo 7 — Struttura: "Colombo. L'errore che unì due mondi"

**Core question (da PRD.md § 4):** Come un calcolo sbagliato e una corona disposta a rischiare mettono in contatto due emisferi, e chi pagò il prezzo di quel contatto?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** cronologia delle conseguenze: il capitolo avanza per date, dal calcolo sbagliato ai secoli della memoria, e a ogni tappa chiede quanta parte della conseguenza appartenga ancora a Colombo e quanta ad altri.
**Target indicativo:** circa 6500 parole

## Pre-flight checks (Architect)

- **Continuity check:** non applicabile all'impianto: `chapter_index.md` non esiste ancora.
- **Glossary check:** non applicabile all'impianto: `NARRATIVE_GLOSSARY.md` non esiste ancora.
- **Repertorio di metodo (PRD.md § 6):** qui pesa soprattutto **la linea**, perché Colombo è il caso in cui l'effetto è enorme e la persona sembra sostituibile nel giro di pochi anni (Cabral, 1500). Il **grado di certezza** conta per il diario di bordo, che conosciamo solo nel riassunto di Bartolomé de las Casas.
- **Sovrapposizioni con altri capitoli:** Gutenberg (cap. 6) ha già raccontato la stampa: qui entra solo la lettera di Colombo del 1493, stampata e diffusa in tutta Europa, come esempio. Gengis Khan (cap. 5) ha già raccontato le epidemie della peste nera: qui le epidemie americane si raccontano con le loro cifre senza rifare il confronto. La conquista di Messico e Perù (Cortés, Pizarro) è seconda vita, non va raccontata per esteso.

## Ipotesi di lavoro [HYPOTHESIS]

Ipotesi: Colombo partì perché aveva sbagliato le misure del mondo e perché una corona appena uscita dalla guerra di Granada era disposta a rischiare poco per guadagnare molto; il contatto fra i due emisferi sarebbe arrivato comunque entro pochi anni, ma la forma che prese nei Caraibi, fra oro, tributo e lavoro forzato, porta il suo nome e in parte la sua firma.

**Domanda di ricerca:** Quali conseguenze del 1492 dipendono da decisioni documentate di Colombo e dei suoi fratelli, e quali sarebbero arrivate con altri navigatori, altre corone e altri agenti (conquistatori, mercanti, microbi)?

**Che cosa la smentirebbe o la correggerebbe:**
- Fonti che mostrino che il sistema del tributo dell'oro e della schiavitù dei taíno fu imposto dalla corona o da altri coloni più che proposto e praticato dai Colombo, o che l'inchiesta Bobadilla fu soprattutto una manovra politica con accuse poco attendibili.
- Una ricostruzione delle rotte e delle intenzioni portoghesi e inglesi che renda meno probabile un contatto entro il 1500-1510 senza il viaggio del 1492, rafforzando la non sostituibilità di Colombo.
- Stime demografiche e cronologie che spostino il crollo dei taíno prima o dopo gli anni del governo dei Colombo, cambiando il peso della loro responsabilità.

## Grado di certezza

Colombo è uno dei personaggi meglio documentati del libro per gli anni dal 1492, e uno dei peggio documentati prima. Le carte sono molte, ma quasi tutte passate per mani interessate: il figlio, i frati, gli avvocati degli eredi.

- **Documentato:** le *Capitulaciones* di Santa Fe (17 aprile 1492) e i privilegi; la partenza da Palos (3 agosto 1492); l'arrivo a Guanahaní (12 ottobre 1492); la lettera a Luis de Santángel (1493) e le sue edizioni a stampa; i quattro viaggi; l'inchiesta di Francisco de Bobadilla e l'arresto (1500), con l'atto ritrovato da Isabel Aguirre nell'archivio di Simancas e pubblicato con Consuelo Varela nel 2006; la morte a Valladolid (20 maggio 1506). L'origine genovese è attestata da atti notarili genovesi e savonesi (documento Assereto, 1479).
- **Tradizione:** gran parte della giovinezza; la storia del pilota sconosciuto che gli avrebbe rivelato la rotta; le scene di ammutinamento drammatizzate; la versione della vita scritta dal figlio Hernando (pubblicata a Venezia nel 1571 in traduzione italiana), che difende il padre e i suoi diritti.
- **Ricostruzione:** il testo del diario del primo viaggio (perduto; lo conosciamo dall'estratto di Las Casas); l'isola esatta dello sbarco; la popolazione taína di Hispaniola nel 1492; il calcolo esatto con cui Colombo ridusse la distanza fra Canarie e Asia.

## Aperture possibili

Le aperture sono opzioni, non un obbligo. Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

1. **Il documento annotato.** Le letture di Colombo conservate alla Biblioteca Colombina di Siviglia (d'Ailly, *Imago Mundi*; Marco Polo; Pio II), con le postille che restringono il mondo e allungano l'Asia. Il primo anello della cronologia è un errore scritto a margine. **Grado di certezza:** i volumi annotati sono documento; l'attribuzione delle singole postille e la loro data vanno verificate (alcune potrebbero essere del fratello Bartolomeo: da verificare).
2. **La scena datata.** Santo Domingo, agosto-ottobre 1500. Francisco de Bobadilla, inviato dei sovrani con pieni poteri, sbarca, vede impiccati spagnoli ribelli, prende la casa e le carte dell'Ammiraglio, apre un'inchiesta con decine di testimoni e rimanda in Spagna Colombo e i suoi fratelli in catene. Colombo rifiuta di farsi togliere i ceppi durante la traversata. **Grado di certezza:** documentato (inchiesta di Bobadilla pubblicata da Varela, 2006; lettere di Colombo). Il dettaglio delle catene tenute per scelta viene dal figlio Hernando e da Las Casas: tradizione vicina, da dichiarare. Contiene il problema del capitolo: l'uomo che ha "scoperto", la corona che si riprende ciò che gli aveva concesso, la colonia dove la violenza è già un sistema; il primo tribunale su Colombo è dei suoi contemporanei. In un'architettura cronologica funziona come anticipazione, da usare solo se l'Architect fase 2 lo ritiene utile.
3. **La fonte problematica.** La notte fra l'11 e il 12 ottobre 1492, la luce che Colombo dice di aver visto alle dieci di sera e la ricompensa che si attribuì al posto del marinaio di vedetta (Rodrigo de Triana). Documentata solo nel diario come lo riassume Las Casas: utile proprio per mostrare il problema della fonte.

## Persona e seconda vita

- **Della persona:**
  - Nato a Genova nel 1451; lana e commercio; navigazioni in Mediterraneo e Atlantico; Lisbona dagli anni 1470; matrimonio con Felipa Moniz e soggiorno a Porto Santo.
  - Il progetto delle Indie per ponente: letture (Pierre d'Ailly, *Imago Mundi*; Marco Polo; Toscanelli), il calcolo di un mondo più piccolo e di un'Asia più lunga.
  - Rifiuto del Portogallo (1484-1485), anni alla corte castigliana, commissione di Talavera; *Capitulaciones* di Santa Fe (17 aprile 1492).
  - Primo viaggio (1492-1493); secondo viaggio con 17 navi (1493); governo di Hispaniola, tributo dell'oro, schiavitù dei taíno inviati in Spagna; terzo viaggio e arresto (1498-1500); quarto viaggio (1502-1504); morte (1506).
- **Della seconda vita (corona, conquistatori, Stati, Chiesa, storiografia):**
  - Bolla *Inter caetera* (1493) e trattato di Tordesillas (1494): la divisione del mondo è opera di papa e sovrani.
  - Altre rotte: Caboto (1497), da Gama (1497-1499), Cabral in Brasile (22 aprile 1500), Vespucci e il nome "America" (Waldseemüller, 1507).
  - Encomienda, Leggi di Burgos (1512), Montesinos (1511) e Las Casas; Cortés (1519-1521), Pizarro (1532-1533).
  - Lo scambio colombiano (Crosby, *The Columbian Exchange*, 1972; Nunn e Qian, 2010): mais, patata, pomodoro, cavallo, frumento, vaiolo, morbillo; argento di Potosí; tratta atlantica.
  - I *pleitos colombinos* degli eredi contro la corona (dal 1508); il culto ottocentesco (1892, quarto centenario; Columbus Day); le statue abbattute dal 2020.
- **Ipotesi sulla linea [HYPOTHESIS]:** l'ipotesi è che la linea cada a metà strada, e il dossier deve dire se e perché proprio lì. Il contatto in sé sembra il risultato meno personale del libro: con Dias (1488), Caboto (1497), da Gama (1497-1499) e Cabral (1500) l'Atlantico si stava aprendo, e nella revisione della scelta dei personaggi Colombo è stato giudicato fra i più sostituibili; senza di lui sarebbe cambiato forse soprattutto l'ordine fra Portogallo e Castiglia. Ma la sequenza concreta, Caraibi prima di Brasile, Castiglia prima di Portogallo, oro e tributo prima della piantagione, sembra sua e dei suoi fratelli per gli otto anni del governo di Hispaniola. Gli effetti di lungo periodo (scambio colombiano, tratta atlantica, imperi) apparterrebbero a corone, conquistatori, mercanti, microbi. Sarebbe una linea vicina alla persona per otto anni, poi lontana; la cronologia del capitolo serve a vedere in quale momento si allontana.
  Dimensioni da verificare nel dossier (categorie d'analisi per il dossier, non sezioni della prosa):
  - **Origine:** ci aspettiamo un progetto personale fondato su un errore di misura, debitore di letture e di una cultura nautica portoghese condivisa.
  - **Realizzazione:** ci aspettiamo un'impresa resa possibile da altri (corona, Santángel, armatori di Palos, i Pinzón); da misurare quanto fosse sua la conduzione del primo viaggio.
  - **Diffusione:** ci aspettiamo che la notizia del 1493 si sia diffusa con la stampa e che le rotte successive siano state aperte da altri, in parte indipendentemente.
  - **Controllo:** ci aspettiamo un controllo diretto forte sugli anni di Hispaniola (1493-1500), poi perso con l'arresto e mai recuperato.
  - **Conseguenze:** ci aspettiamo conseguenze immediate (tributo, schiavitù, crollo demografico prima del vaiolo) più vicine a lui e conseguenze di lungo periodo (scambio colombiano, argento, tratta) lontane.
  - **Memoria:** ci aspettiamo una memoria costruita a strati (il figlio, gli eredi in tribunale, Irving, il 1892, le statue dal 2020), spesso più netta dei fatti.

## Punti contesi

1. **"Colombo dimostrò che la Terra era rotonda."** Falso: la sfericità era nota ai dotti almeno da Aristotele, ed Eratostene ne aveva misurato la circonferenza. La disputa del 1486-1491 riguardava la dimensione del globo e la distanza dell'Asia, e i critici di Colombo avevano ragione. **Uso nel capitolo:** se serve, entra come parte della memoria, con l'origine ottocentesca del mito (Washington Irving, 1828), non come smentita isolata.
2. **Il calcolo sbagliato.** Colombo usò il grado di al-Farghani in miglia romane più corte e allungò l'Asia di Marino di Tiro: stimò circa 2.400 miglia nautiche dalle Canarie al Giappone contro una distanza reale molto maggiore (ordine di grandezza da verificare). **Il capitolo deve** dare le cifre del dossier; se il dossier lo conferma, l'errore appare come condizione del viaggio, non come incidente.
3. **Controfattuale Cabral.** Cabral toccò il Brasile il 22 aprile 1500 seguendo la *volta do mar* verso l'India, indipendentemente da Colombo; con le altre navigazioni il contatto era probabilmente inevitabile entro il 1500-1510. Replica: lo scambio colombiano è fra i tre o quattro effetti più grandi del libro chiunque l'avesse avviato, e la concatenazione specifica resta sua. **Il capitolo deve** mettere le due posizioni l'una accanto all'altra.
4. **Quanti erano i taíno e come morirono.** Le stime per Hispaniola nel 1492 vanno da poche centinaia di migliaia a diversi milioni (Cook e Borah alti; Massimo Livi Bacci, "Return to Hispaniola", 2003, bassi); il vaiolo arriva nel 1518-1519, quindi il crollo precedente si deve a guerra, lavoro forzato, fame e disgregazione (Livi Bacci). **Il capitolo deve** dare la forbice e non attribuire tutto alle epidemie.
5. **Responsabilità personale.** Colombo propose e praticò la schiavitù dei taíno e il tributo dell'oro; la corona ne limitò in parte l'uso. La reputazione di crudeltà del governo dei Colombo è documentata anche dagli spagnoli (inchiesta Bobadilla), non solo dai critici moderni. **Il capitolo deve** citare le fonti coeve, non i giudizi del 2020.
6. **Origine.** Le ipotesi non genovesi (catalana, galiziana, portoghese, ebraica) circolano anche in documentari recenti; gli atti notarili genovesi restano la prova. **Il capitolo deve** liquidarle in due frasi, con la fonte.

## NUF — Narrative Utility Functions

```
utility(factual) [BLOCCANTE]: Le date e i documenti della cronologia di base sono presenti con fonte: Capitulaciones (17 aprile 1492), Guanahaní (12 ottobre 1492), lettera del 1493 e sue edizioni, inchiesta Bobadilla e arresto (1500), morte (20 maggio 1506) → score += 1

utility(factual) [BLOCCANTE]: La forbice delle stime sulla popolazione taína di Hispaniola e la cronologia delle cause del crollo rispetto all'arrivo del vaiolo (1518-1519) sono date con fonte (Livi Bacci, Cook e Borah) → score += 1

utility(factual) [BLOCCANTE]: Le altre navigazioni atlantiche del periodo (Dias 1488, Caboto 1497, da Gama 1497-1499, Cabral 22 aprile 1500) sono presenti con date e fonte → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere ciò che dipende da decisioni di Colombo e dei suoi fratelli da ciò che dipende da chi venne prima (cultura nautica portoghese, cosmografi), da chi lo rese possibile (corona, finanziatori, equipaggi) e da chi venne dopo (navigatori, conquistatori, mercanti, microbi) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere che cosa sappiamo di Colombo da documenti, che cosa da tradizione (il figlio, Las Casas) e che cosa da ricostruzione (il diario perduto, le stime demografiche), e perché le fonti sono quasi tutte passate per mani interessate → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: La cronologia lascia percepire il disagio fra l'uomo che si sente defraudato dai suoi sovrani e la catastrofe demografica che il suo governo contribuì ad avviare, senza assolverlo né trasformarlo in un'etichetta.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)

Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

### Beat 1 — "Un mondo più piccolo" (fino al 1492)
**Core question:** Da dove veniva l'idea delle Indie per ponente, perché era sbagliata, e perché una corona la comprò?
**Tag:** [GENERAL] [VITA]
**Target:** 950-1.050 parole
**Funzione:** Fissare il primo anello: un errore di misura e un contratto che crea diritti e conseguenze per decenni.
**Key facts da cercare (Researcher):**
- Origine genovese (atti notarili), anni portoghesi, Porto Santo.
- Le letture annotate (d'Ailly, Polo, Pio II) conservate alla Biblioteca Colombina di Siviglia; la lettera di Toscanelli.
- Le cifre del calcolo: grado di al-Farghani, miglio romano, distanza stimata e reale.
- Testo delle *Capitulaciones*: titoli, decima, giurisdizione; costo della spedizione e chi lo coprì (Santángel, armatori di Palos, i Pinzón).
- Il contesto: caduta di Granada (2 gennaio 1492), editto di espulsione degli ebrei (31 marzo 1492).

### Beat 2 — "12 ottobre 1492, e la notizia"
**Core question:** Che cosa vide Colombo a Guanahaní, e come la notizia del contatto arrivò in Europa?
**Tag:** [ALL] [VITA]
**Target:** 650-750 parole
**Funzione:** Raccontare il contatto attraverso le fonti che lo filtrano (estratto di Las Casas, lettera a stampa); prima conseguenza: la notizia.
**Key facts da cercare (Researcher):**
- 12 ottobre 1492; descrizione dei taíno nel diario (estratto di Las Casas) e nella lettera del 1493.
- Edizioni a stampa della lettera del 1493: numero, città, lingue.
- La luce della notte dell'11 ottobre e la ricompensa (fonte e attendibilità).

### Beat 3 — "1493-1494: dividere il mondo"
**Core question:** Che cosa fecero il papa e i sovrani della notizia, e con quale progetto partì il secondo viaggio?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 600-700 parole
**Funzione:** Mostrare la prima conseguenza che non è più di Colombo: la spartizione giuridica del mondo.
**Key facts da cercare (Researcher):**
- *Inter caetera* (1493) e Tordesillas (1494): contenuto essenziale.
- Secondo viaggio (17 navi): uomini, animali, piante portati; La Navidad e la sua fine; La Isabela.

### Beat 4 — "1494-1500: oro e tributo"
**Core question:** Che cosa fecero i Colombo nel governo di Hispaniola, e perché i sovrani li rimandarono in Spagna in catene?
**Tag:** [ALL] [VITA]
**Target:** 1.050-1.150 parole
**Funzione:** Il tratto in cui la linea è più vicina alla persona: decisioni documentate, conseguenze immediate, primo giudizio dei contemporanei.
**Key facts da cercare (Researcher):**
- Tributo dell'oro (quantità per persona, età, cadenza); schiavi inviati a Siviglia nel 1495 (numero).
- La reazione di Isabella alla vendita degli schiavi (fonte e data).
- Inchiesta Bobadilla: data d'arrivo, numero di testimoni, accuse principali (pubblicazione Varela 2006).
- Le lettere di Colombo dalla prigionia (alla nutrice del principe Juan); il destino dei fratelli Bartolomeo e Diego.

### Beat 5 — "1500: Cabral"
**Core question:** Chi altro stava aprendo l'Atlantico, e che cosa sarebbe cambiato se Colombo non fosse partito?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 550-650 parole
**Funzione:** Mettere alla prova la sostituibilità con le date degli altri; il controfattuale si espone, non si risolve.
**Key facts da cercare (Researcher):**
- Dias 1488, Caboto 1497, da Gama 1497-1499, Cabral 22 aprile 1500; la *volta do mar*.
- Vespucci e Waldseemüller (1507): il nome del continente.

### Beat 6 — "1502-1536: leggi, conquiste, avvocati"
**Core question:** Mentre Colombo muore reclamando i suoi diritti, chi prende in mano le conseguenze?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 900-1.000 parole
**Funzione:** Alternare l'ultima parte della vita (quarto viaggio, morte) e le istituzioni che nascono senza di lui.
**Key facts da cercare (Researcher):**
- Quarto viaggio (1502-1504); morte a Valladolid (20 maggio 1506).
- Encomienda, Montesinos (1511), Leggi di Burgos (1512), Las Casas.
- Vaiolo (1518-1519); Cortés (1519-1521), Pizarro (1532-1533), solo come cronologia.
- *Pleitos colombinos* (1508-1536) e che cosa ottennero gli eredi.

### Beat 7 — "Il lungo periodo: quello che viaggiò"
**Core question:** Che cosa attraversò l'Atlantico nei due sensi dopo il 1492, e quanto di questo è ancora "di Colombo"?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 950-1.050 parole
**Funzione:** Allargare la scala: le conseguenze più grandi sono anche le più lontane dalla persona.
**Key facts da cercare (Researcher):**
- Lo scambio colombiano: piante, animali, malattie (Crosby 1972; Nunn e Qian 2010).
- Stime di popolazione per Hispaniola (Livi Bacci 2003; Cook e Borah) e per le Americhe.
- Argento americano e prezzi europei; inizio della tratta atlantica verso i Caraibi.

### Beat 8 — "1828, 1892, 2020"
**Core question:** Come Colombo è stato ricordato e giudicato nei secoli, e chi ha costruito le sue immagini?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 550-650 parole
**Funzione:** Chiudere la cronologia sulla memoria, senza commento d'attualità.
**Key facts da cercare (Researcher):**
- Washington Irving (1828) e il mito della Terra piatta; il 1892; il Columbus Day (1937).
- Storia delle ossa (Siviglia, Santo Domingo, analisi del DNA del 2006).
- Le controversie dal 1992 in poi e la rimozione di statue (dati verificabili, senza commenti d'attualità).

## REVIEWER READINESS NOTES

- **Tension points:**
  1. L'errore che rende possibile il viaggio: aveva ragione chi non lo voleva finanziare (beat 1).
  2. Il primo processo a Colombo lo fanno i suoi sovrani, nel 1500 (beat 4).
  3. La sostituibilità: Cabral arriva in Brasile da solo otto anni dopo (beat 5).
- **Catene da rendere esplicite (se il dossier le conferma):**
  - errore di misura → progetto credibile solo per chi accetta l'errore → corona che rischia poco dopo Granada → viaggio.
  - promessa d'oro alla corona → tributo per persona ai taíno → fuga, ribellione, fame → crollo demografico prima del vaiolo.
  - contatto → scambio colombiano → patata e mais in Eurasia e Africa, vaiolo nelle Americhe, argento in Europa e Cina.
- **Guardie di proporzionalità:** né agiografia (lo scopritore) né processo anacronistico (il genocida come etichetta). Il capitolo misura con le fonti coeve: le accuse dell'inchiesta Bobadilla, le denunce di Montesinos e Las Casas, la politica della corona. Le epidemie non vanno usate per assolvere (arrivano dopo), la violenza non va usata per spiegare tutto (le epidemie restano la causa maggiore nel lungo periodo). Le stime di popolazione sempre come forbice. La linea emerge lungo la cronologia, dove il materiale lo consente, non in un paragrafo finale obbligato.

## RESEARCHER BRIEF

- **Web search terms:** "Capitulaciones de Santa Fe texto 1492", "Consuelo Varela pesquisa Bobadilla 2006 La caída de Cristóbal Colón", "Columbus calculation al-Farghani Roman mile", "Columbus diario Las Casas abstract reliability", "Livi Bacci Return to Hispaniola 2003", "Cook Borah Hispaniola population estimate", "Crosby Columbian Exchange 1972", "Nunn Qian Columbian Exchange 2010", "Cabral Brasil 22 abril 1500 volta do mar", "Washington Irving flat earth myth Columbus", "pleitos colombinos", "Cristoforo Colombo documento Assereto 1479".
- **Documenti da privilegiare:** Consuelo Varela (edizioni dei testi colombiani e dell'inchiesta Bobadilla); Felipe Fernández-Armesto, *Columbus* (1991); William D. Phillips e Carla Rahn Phillips, *The Worlds of Christopher Columbus* (1992); Massimo Livi Bacci, *Conquista* (2005) e l'articolo del 2003 su Hispaniola; Alfred Crosby (1972); Bartolomé de las Casas, *Historia de las Indias*; Hernando Colón, *Historie* (1571); Archivo General de Indias e Archivo de Simancas.
- **Fatti specifici da cercare:** costo totale del primo viaggio e quote dei finanziatori; equipaggi e navi del primo e del secondo viaggio; quota di tributo d'oro per persona e per trimestre; numero di schiavi taíno inviati nel 1495; data e luogo della morte e storia delle ossa (Siviglia, Santo Domingo, analisi del DNA del 2006).
- Oltre al dossier, scrivere `evidence_chapter_7.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET

- **Word count:** circa 6500 parole (indicativo)
- **Apertura:** un'opzione è aprire sulle postille di Colombo ai libri della Biblioteca Colombina, dove il mondo si restringe a margine della pagina; la scena di Bobadilla nel 1500 resta disponibile come anticipazione.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. La fine può lasciare aperto quanto i giudizi dei posteri ripetano, o correggano, quello dei contemporanei.

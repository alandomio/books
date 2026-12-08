# Capitolo 8 — Struttura: "Newton. Il sistema del mondo"

**Core question (da PRD.md § 4):** Che cosa c'è di Newton nella "rivoluzione scientifica" che porta il suo nome, e che cosa di Galileo, Keplero, Huygens, Hooke e Leibniz?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** storia intellettuale intrecciata: le idee di Newton si raccontano dentro una rete di domande, lettere e dispute con Galileo, Keplero, Huygens, Hooke, Halley, Leibniz e i newtoniani francesi, così che il lettore veda a ogni passo chi pose la domanda e chi diede la risposta.
**Target indicativo:** circa 7000 parole

## Pre-flight checks (Architect)

- **Continuity check:** non applicabile all'impianto: `chapter_index.md` non esiste ancora.
- **Glossary check:** non applicabile all'impianto: `NARRATIVE_GLOSSARY.md` non esiste ancora.
- **Repertorio di metodo (PRD.md § 6):** qui pesano **la seconda vita** e **il grado di certezza**. Newton è documentato da una massa enorme di manoscritti, ma i racconti più famosi (la mela, l'*annus mirabilis*) vengono da lui stesso, da vecchio, e dai suoi ammiratori. La seconda vita è il "newtonianesimo", costruito in Francia da chi non lo conobbe.
- **Sovrapposizioni con altri capitoli:** Aristotele (cap. 2) ha raccontato la fisica che Newton sostituisce: qui basta un richiamo, senza rifare la storia dell'aristotelismo. Watt (cap. 9) viene subito dopo: il capitolo non deve sostenere che la meccanica newtoniana abbia progettato la macchina a vapore (non lo fece), lasciando a Watt il rapporto fra scienza e tecnica. Gutenberg (cap. 6) ha raccontato la stampa: qui le edizioni del *Principia* entrano come seconda vita, non come storia del libro.
- **Nota:** la revisione della scelta dei personaggi non ha discusso punti contesi su Newton (lo ha considerato l'unico capitolo di "scienza pura", con la domanda: come il moto diventa calcolabile). I punti contesi qui sotto vengono dalla storiografia corrente e vanno verificati dal Researcher.

## Ipotesi di lavoro [HYPOTHESIS]

Ipotesi: Newton trasformò in un unico sistema matematico le leggi di Galileo, le orbite di Keplero e le intuizioni di Hooke e Huygens, e lo fece in larga parte da solo, in segreto e con rancore; ma l'immagine del mondo-orologio che porta il suo nome la costruirono dopo di lui un banchiere della scienza come Halley, una traduttrice come Émilie du Châtelet, un polemista come Voltaire e un matematico come Laplace, e Newton, alchimista e teologo, forse non l'avrebbe sottoscritta.

**Domanda di ricerca:** Quali elementi del *Principia* sono contributi originali di Newton e quali vengono da domande, risultati e proposte di altri, e in che misura il newtonianesimo del Settecento corrisponde o contraddice le idee di Newton stesso?

**Che cosa la smentirebbe o la correggerebbe:**
- Lettere o manoscritti che mostrino un debito di Newton verso Hooke, Huygens o altri più ampio della sola proposta dell'inverso del quadrato, o al contrario una dimostrazione già compiuta prima del 1684 che riduca il ruolo della domanda di Halley.
- Studi che mostrino che le idee teologiche e alchemiche di Newton pesarono poco sul suo lavoro fisico, o che i newtoniani francesi ne conoscevano e accettavano l'impianto teologico, attenuando lo scarto fra autore e seconda vita.
- Una ricostruzione della disputa sul calcolo che sposti la priorità o l'indipendenza di Leibniz rispetto alla lettura storiografica corrente.

## Grado di certezza

Newton ha lasciato milioni di parole manoscritte, gran parte delle quali su alchimia e teologia, rimaste private per due secoli. La sua vita intellettuale è documentata giorno per giorno; i miti che la accompagnano li ha costruiti in buona parte lui stesso.

- **Documentato:** nascita a Woolsthorpe il giorno di Natale 1642 (calendario giuliano); Trinity College (1661); cattedra lucasiana (1669); telescopio a riflessione e ingresso nella Royal Society (1671-1672); la visita di Halley (agosto 1684) e il *De motu* (novembre 1684); il *Principia* (luglio 1687), stampato a spese di Halley; la Zecca (dal 1696); la presidenza della Royal Society (dal 1703); l'*Opticks* (1704); la morte (marzo 1727). Le dispute con Hooke e Leibniz sono documentate da lettere e dal *Commercium epistolicum* (1712).
- **Tradizione:** la mela, nota dal racconto che William Stukeley mise per iscritto nelle sue memorie (1752) di una conversazione del 1726, e da altri racconti di familiari; l'*annus mirabilis* del 1665-1666 come esplosione unica, fissato dai promemoria scritti da Newton cinquant'anni dopo, nel pieno della disputa con Leibniz.
- **Ricostruzione:** il percorso esatto dalla gravità terrestre alla legge dell'inverso del quadrato fra il 1666 e il 1684; il peso delle idee alchemiche nella sua concezione delle forze a distanza (tesi di Betty Jo Teeter Dobbs, discussa).

## Aperture possibili

Le aperture sono opzioni, non un obbligo. Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

1. **La tradizione d'autore.** Kensington, 15 aprile 1726: Newton ottantatreenne racconta a Stukeley, sotto i meli del giardino dopo cena, l'origine dell'idea della gravità. Aprire sul racconto più famoso per mostrare subito chi lo ha messo in giro e quando: un vecchio che costruisce la propria storia. **Grado di certezza:** tradizione (Stukeley, scritto nel 1752); da dichiarare nella prima pagina. Rischio: partire dal mito; vantaggio: l'architettura intrecciata comincia dal modo in cui Newton stesso intrecciò la sua storia.
2. **La domanda degli altri.** Cambridge, agosto 1684. Edmond Halley, astronomo di 27 anni, va a trovare Newton per una domanda su cui a Londra lui, Wren e Hooke non riescono a venire a capo: quale curva descrive un pianeta attratto dal Sole con una forza che diminuisce con il quadrato della distanza? Newton risponde subito: un'ellisse, l'ho calcolato. Cerca il foglio, non lo trova, promette di rifare il calcolo. **Grado di certezza:** la visita e la promessa sono documentate (il *De motu* arriva a novembre); il dialogo viene dal racconto che Abraham de Moivre fece a John Conduitt molti anni dopo: tradizione vicina, da dichiarare. Contiene il problema del capitolo: la domanda nasce da altri, la risposta è di Newton ma chiusa in un cassetto; senza la visita di Halley il *Principia* forse non sarebbe esistito, o non allora.
3. **Il documento cancellato.** Il manoscritto del Libro III del 1686, da cui Newton tolse i riferimenti a Hooke prima della stampa: un'apertura sul testo e sulle sue correzioni, se il dossier permette di descriverle con precisione.

## Persona e seconda vita

- **Della persona:**
  - Infanzia senza padre, madre risposata, scuola a Grantham; Trinity College dal 1661 come *subsizar*.
  - 1664-1666: calcolo delle flussioni, teoria dei colori con i prismi, prime idee sulla gravità (in parte a Woolsthorpe durante la peste).
  - 1669 cattedra lucasiana; 1672 la teoria dei colori e lo scontro con Hooke; ritiro dalle polemiche.
  - Decenni di alchimia e di teologia: antitrinitarismo segreto, cronologia biblica, profezie.
  - 1684-1687: dal *De motu* al *Principia*; leggi del moto, gravitazione universale, maree, comete, precessione.
  - 1689 deputato per l'Università di Cambridge; 1693 crisi nervosa; 1696 Zecca (Warden, poi Master dal 1699/1700), la rifusione della moneta e la caccia ai falsari (William Chaloner, impiccato nel 1699).
  - 1703 presidente della Royal Society; 1704 *Opticks*; 1705 cavaliere; 1712 regia del *Commercium epistolicum* contro Leibniz; morte nel marzo 1727 e sepoltura a Westminster.
- **Della seconda vita (scuole, accademie, Stati):**
  - I debiti: Galileo (caduta dei gravi), Keplero (leggi delle orbite, 1609 e 1619), Descartes (inerzia, poi combattuto), Huygens (forza centrifuga, 1673), Hooke (l'inverso del quadrato e la composizione del moto orbitale, lettere del 1679-1680), Wren e Halley.
  - Leibniz e il calcolo: pubblicazione nel 1684, notazione che vinse in Europa; la disputa costò all'Inghilterra un secolo di isolamento matematico (tesi corrente, da verificare).
  - Il newtonianesimo francese: Voltaire (*Lettres philosophiques*, 1734; *Éléments*, 1738), Maupertuis e la spedizione in Lapponia (1736-1737) sullo schiacciamento della Terra, Émilie du Châtelet e la traduzione del *Principia* (pubblicata nel 1759), Clairaut e il ritorno della cometa di Halley (1759).
  - La meccanica di Eulero, Lagrange e Laplace (*Mécanique céleste*, 1799-1825): il mondo-orologio che non ha bisogno di Dio, l'opposto della teologia di Newton.
  - Le carte segrete: l'asta Sotheby's del 1936, Keynes ("non il primo dell'età della ragione, ma l'ultimo dei maghi"), i manoscritti teologici a Gerusalemme (collezione Yahuda).
- **Ipotesi sulla linea [HYPOTHESIS]:** l'ipotesi è che la linea cada vicino alla persona per la sintesi e lontano per la visione del mondo. La gravitazione universale e le tre leggi in un sistema dimostrato sembrano sue, con debiti precisi che lui stesso cancellò dal manoscritto del 1686, prima della prima edizione (i riferimenti a Hooke). Il calcolo no: Leibniz ci arrivò in modo indipendente, secondo la lettura corrente che il dossier deve confermare. E il "newtonianesimo", la fiducia illuministica in un universo meccanico, sarebbe opera di francesi del Settecento che lessero il *Principia* contro le intenzioni teologiche del suo autore. Rispetto a Gutenberg (linea forse corta per la tecnica) qui la linea sarebbe corta per l'idea, e la seconda vita la tradirebbe. La storia intrecciata serve a verificare questa ipotesi punto per punto, non a illustrarla.
  Dimensioni da verificare nel dossier (categorie d'analisi per il dossier, non sezioni della prosa):
  - **Origine:** ci aspettiamo domande nate in una comunità (Keplero, Hooke, Wren, Halley) e strumenti matematici in parte propri, in parte condivisi con Leibniz.
  - **Realizzazione:** ci aspettiamo una dimostrazione sostanzialmente sua, ma resa pubblica da Halley (domanda, cura, spese di stampa).
  - **Diffusione:** ci aspettiamo una diffusione lenta e mediata (il latino difficile, la divulgazione francese, le spedizioni di misura), non opera sua.
  - **Controllo:** ci aspettiamo un controllo forte sulla propria immagine e sulle dispute (Royal Society, *Commercium epistolicum*, promemoria tardi) e nessun controllo sulla lettura illuminista.
  - **Conseguenze:** ci aspettiamo una meccanica che diventa programma di ricerca con Eulero, Lagrange e Laplace; nessun legame diretto con la tecnica del vapore.
  - **Memoria:** ci aspettiamo una memoria costruita in parte da Newton stesso (la mela, l'*annus mirabilis*) e poi rovesciata dalle carte vendute nel 1936.

## Punti contesi

1. **La mela.** Racconto di Newton stesso, da vecchio, riportato da Stukeley (scritto 1752) e da Conduitt; Voltaire lo seppe dalla nipote Catherine Barton. **Il capitolo deve** presentarlo come tradizione d'autore; se il dossier lo conferma, probabile nella sostanza (un'osservazione che avvia una domanda), inventato nella forma della mela sulla testa.
2. **L'*annus mirabilis*.** I promemoria di Newton sul 1665-1666 furono scritti intorno al 1714-1718, quando gli servivano per la priorità contro Leibniz. Gli storici (Westfall, Whiteside) mostrano che la teoria della gravità del 1666 era incompleta. **Uso nel capitolo:** se il dossier lo conferma, è un esempio di come la persona costruisce la propria seconda vita.
3. **Hooke e l'inverso del quadrato.** Hooke propose nel 1679-1680 l'idea dell'attrazione con l'inverso del quadrato e la scomposizione del moto orbitale; non aveva la dimostrazione. Newton tolse i riferimenti a Hooke dal Libro III. **Il capitolo deve** dare a Hooke ciò che è suo, senza farne la vittima che dimostrò tutto.
4. **Leibniz e il calcolo.** Scoperta indipendente (Newton prima, Leibniz prima a pubblicare); il rapporto della Royal Society del 1712 fu scritto in larga parte da Newton, che ne recensì anche il riassunto in forma anonima (1715). **Il capitolo deve** raccontarlo con le date e chiamarlo per ciò che è.
5. **"Newton padre della rivoluzione industriale."** Tesi debole: la macchina di Newcomen e il condensatore di Watt non derivano dalla meccanica newtoniana; il legame passa per la cultura della misura e della scienza pubblica (Joel Mokyr, l'"Illuminismo industriale"). **Il capitolo deve** lasciare il tema a Watt e fermarsi alla cultura.
6. **Alchimia e teologia.** Tesi di Dobbs: l'alchimia lo aiutò a concepire forze attive a distanza; critiche alla tesi. **Il capitolo deve** usare i manoscritti come documento e la tesi come ricostruzione.

## NUF — Narrative Utility Functions

```
utility(factual) [BLOCCANTE]: Le tappe documentate dal 1684 al 1687 sono presenti con fonte: visita di Halley (agosto 1684), De motu (novembre 1684), lettere con Hooke del 1679-1680, Principia (luglio 1687) stampato a spese di Halley → score += 1

utility(factual) [BLOCCANTE]: La disputa con Leibniz è data con date e fonte: Nova methodus (1684), Commercium epistolicum (1712), Account anonimo (1715), e ciò che il dossier stabilisce su chi scrisse il rapporto → score += 1

utility(factual) [BLOCCANTE]: Le date e le fonti della seconda vita francese sono presenti: Lettres philosophiques (1734), spedizione in Lapponia (1736-1737), traduzione di du Châtelet (pubblicata nel 1759), ritorno della cometa (1759), Mécanique céleste → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere il contributo di Newton da quello di chi lo precedette (Galileo, Keplero, Descartes, Huygens), di chi gli pose le domande o le propose (Hooke, Wren, Halley), di chi arrivò allo stesso risultato (Leibniz) e di chi trasformò il suo lavoro in una visione del mondo (i newtoniani del Settecento) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere che cosa sappiamo di Newton da manoscritti e lettere, che cosa da racconti tardi suoi o dei suoi ammiratori (la mela, l'annus mirabilis) e che cosa da ricostruzione (il percorso dal 1666 al 1684, il ruolo dell'alchimia) → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: La matematica si racconta per immagini e senza formule; l'intreccio delle voci deve lasciare la sensazione di una conversazione lunga un secolo, non di un genio isolato né di un processo a Newton.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)

Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

### Beat 1 — "Un racconto del 1726"
**Core question:** Da dove viene la storia della mela e dell'*annus mirabilis*, e che cosa fece davvero Newton negli anni della peste?
**Tag:** [GENERAL] [SECONDA VITA]
**Target:** 900-1.000 parole
**Funzione:** Partire dalla memoria che Newton costruì di sé e confrontarla con i quaderni: vita e seconda vita nello stesso beat.
**Key facts da cercare (Researcher):**
- La mela: Stukeley (1752), Conduitt, Voltaire; l'albero di Woolsthorpe.
- Infanzia, madre, scuola di Grantham; *subsizar* a Trinity.
- I quaderni del 1664-1666 (prismi, flussioni); il racconto tardo dell'*annus mirabilis* e la sua data.

### Beat 2 — "Il silenzio e la rabbia"
**Core question:** Perché Newton pubblica così poco, e che cosa fa nei vent'anni prima del *Principia*?
**Tag:** [ALL] [VITA]
**Target:** 950-1.050 parole
**Funzione:** Mostrare il lavoro privato (colori, alchimia, teologia) e il primo scontro pubblico con Hooke; preparare le voci che torneranno.
**Key facts da cercare (Researcher):**
- 1672: la teoria dei colori e la critica di Hooke; il ritiro dalle polemiche.
- Alchimia: laboratorio a Trinity, quantità di manoscritti, letture (Keynes, Dobbs).
- Teologia antitrinitaria e la cattedra lucasiana senza ordinazione (dispensa reale, 1675).

### Beat 3 — "La domanda di Halley"
**Core question:** Chi pose la domanda sull'orbita, chi propose la risposta e chi la dimostrò, fra il 1679 e il 1684?
**Tag:** [ALL] [VITA]
**Target:** 950-1.050 parole
**Funzione:** Intrecciare le voci di Keplero, Hooke, Wren e Halley attorno al problema; la risposta di Newton arriva dentro una rete.
**Key facts da cercare (Researcher):**
- Le lettere fra Hooke e Newton del 1679-1680.
- La scommessa fra Hooke, Wren e Halley nei primi mesi del 1684 (premio offerto da Wren).
- Il racconto di de Moivre a Conduitt: testo e data di scrittura.
- Il *De motu corporum in gyrum* (novembre 1684): che cosa contiene.

### Beat 4 — "Tre libri, un mondo"
**Core question:** Che cosa dimostra il *Principia* che Galileo e Keplero non avevano dimostrato, e chi lo fa arrivare in stampa?
**Tag:** [ALL] [VITA]
**Target:** 1.050-1.150 parole
**Funzione:** Spiegare la sintesi (lo stesso principio per la mela, la Luna, le maree e le comete) e i debiti che il testo stampato non dichiara.
**Key facts da cercare (Researcher):**
- Struttura del *Principia*, leggi del moto, gravitazione universale, maree, comete.
- Le spese di Halley; la Royal Society senza fondi dopo la *Historia piscium* (1686); tiratura della prima edizione (stime) e prezzo.
- La disputa con Hooke del 1686 e i riferimenti cancellati.

### Beat 5 — "Due calcoli e una Zecca"
**Core question:** Come Newton usa il potere acquisito dopo il *Principia*, e che cosa resta della disputa con Leibniz se si guardano le date?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.050-1.150 parole
**Funzione:** Alternare il percorso di Leibniz e quello di Newton fino al 1715; l'uomo pubblico che costruisce la propria priorità.
**Key facts da cercare (Researcher):**
- Le date di Leibniz: *Nova methodus* (1684), la notazione.
- Zecca: rifusione della moneta (1696-1698), Chaloner (1699), il gold standard di fatto (1717).
- Presidenza della Royal Society; il *Commercium epistolicum* (1712) e l'*Account* anonimo (1715).
- La tesi dell'isolamento matematico inglese dopo la disputa (da verificare).

### Beat 6 — "I newtoniani di Parigi"
**Core question:** Chi trasformò il *Principia* nella visione del mondo dell'Illuminismo, e quanto quella visione somiglia a Newton?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.050-1.150 parole
**Funzione:** Dare voce agli eredi (Voltaire, du Châtelet, Maupertuis, Clairaut, Laplace) e misurare la distanza dall'autore.
**Key facts da cercare (Researcher):**
- Voltaire a Londra al funerale (1727), *Lettres philosophiques* (1734), *Éléments* (1738).
- Maupertuis in Lapponia (1736-1737); Clairaut e la cometa (1759).
- Émilie du Châtelet: traduzione e commento, morte nel 1749, pubblicazione nel 1759.
- Laplace e la *Mécanique céleste*; l'aneddoto con Napoleone sull'"ipotesi" di Dio (tradizione, da dichiarare).

### Beat 7 — "L'ultimo dei maghi"
**Core question:** Che cosa rivelano le carte vendute nel 1936, e come cambiano l'immagine di Newton?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 700-800 parole
**Funzione:** Riaprire la questione con i documenti emersi tardi; lasciare spazio a ciò che resta discusso (la tesi di Dobbs).
**Key facts da cercare (Researcher):**
- Asta Sotheby's 1936 (Portsmouth Papers), Keynes e Yahuda; il saggio di Keynes "Newton, the Man".
- Le profezie e la data del 2060 nei manoscritti di Gerusalemme.
- Il Newton Project (Rob Iliffe) e l'edizione online dei manoscritti.

## REVIEWER READINESS NOTES

- **Tension points:**
  1. La risposta c'è già, ma nel cassetto: senza Halley il *Principia* non nasce allora (beat 3 e 4).
  2. Il giudice di una disputa di priorità è una delle parti, e scrive la sentenza in forma anonima (beat 5).
  3. Il simbolo della ragione illuminista era un alchimista antitrinitario (beat 2 e 7).
- **Catene da rendere esplicite (se il dossier le conferma):**
  - Keplero descrive le orbite → Hooke propone la causa → Halley pone la domanda → Newton dimostra il sistema.
  - promemoria tardi di Newton → mito dell'*annus mirabilis* → priorità contro Leibniz.
  - *Principia* in latino, difficile → divulgazione francese (Voltaire, du Châtelet) → newtonianesimo come programma illuminista.
- **Guardie di proporzionalità:** la matematica va spiegata con immagini, senza formule nel testo (lettore non specialista). Non fare di Newton un mostro per le dispute né di Hooke e Leibniz delle vittime perfette. Alchimia e teologia vanno raccontate come parte seria del suo lavoro, non come stranezza. La linea emerge dove il materiale lo consente, non in un paragrafo finale obbligato.

## RESEARCHER BRIEF

- **Web search terms:** "Halley visit Newton August 1684 de Moivre Conduitt", "De motu corporum in gyrum 1684", "Principia 1687 Halley paid printing Historia Piscium", "Stukeley Memoirs of Sir Isaac Newton's Life apple 1752", "Newton annus mirabilis memorandum 1714 Westfall", "Hooke Newton correspondence 1679 inverse square", "Commercium epistolicum 1712 Newton Account 1715", "Emilie du Chatelet Principia translation 1759", "Maupertuis Lapland expedition 1736", "Keynes Newton the man last of the magicians", "Yahuda manuscripts Newton 2060", "Newton Project Iliffe".
- **Documenti da privilegiare:** Richard S. Westfall, *Never at Rest* (1980); Rob Iliffe, *Priest of Nature* (2017); I. Bernard Cohen e Anne Whitman, traduzione e guida del *Principia* (1999); Betty Jo Teeter Dobbs, *The Janus Faces of Genius* (1991); A. Rupert Hall, *Philosophers at War* (1980) sulla disputa con Leibniz; Patricia Fara, *Newton: The Making of Genius* (2002) sulla costruzione del mito; il Newton Project online; Cambridge University Library (Portsmouth Papers).
- **Fatti specifici da cercare:** tiratura e prezzo della prima edizione del *Principia*; numero di parole dei manoscritti alchemici e teologici; stipendio e guadagni alla Zecca; numero di falsari perseguiti; data del funerale e chi portò la bara.
- Oltre al dossier, scrivere `evidence_chapter_8.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET

- **Word count:** circa 7000 parole (indicativo)
- **Apertura:** un'opzione è aprire sulla tradizione d'autore, il racconto della mela fatto da Newton a Stukeley nel 1726, dichiarato come tale e messo subito accanto ai quaderni; la domanda di Halley del 1684 resta l'alternativa documentata.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. La fine può lasciare aperta la distanza fra il Newton dei manoscritti e il Newton degli illuministi.

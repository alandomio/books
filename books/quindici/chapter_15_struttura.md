# Capitolo 15 — Struttura: "Turing. L'emblema di un'opera collettiva"

**Core question (da PRD.md § 4):** Che cosa si deve all'articolo di Turing del 1936 e a Bletchley Park, e che cosa a Church, Post, von Neumann, ai crittografi polacchi e a Welchman?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** biografia collettiva: il soggetto è una rete di persone (logici, crittografi polacchi e britannici, ingegneri, progettisti di calcolatori) in cui Turing è un nodo centrale ma non l'unico; il racconto passa da un gruppo all'altro e mostra che cosa ciascuno ha portato, e la vita privata di Turing è un filo dentro la rete, non la cornice.
**Target indicativo:** circa 6500 parole

## Pre-flight checks (Architect)

- **Continuity check:** non applicabile all'impianto: `chapter_index.md` non esiste ancora. Alla revisione: Watt (capitolo 9) è l'altro "emblema di un'opera collettiva"; la formula va usata con le stesse parole e il finale non deve ricalcare quello di Watt.
- **Glossary check:** non applicabile all'impianto: `NARRATIVE_GLOSSARY.md` non esiste ancora.
- **Repertorio di metodo (PRD.md § 6):** l'ipotesi è che qui porti il peso la **seconda vita**, in un senso doppio: la centralità di Turing nella storia dell'informatica sarebbe stata costruita in parte dopo la sua morte (anni Cinquanta-Sessanta, Turing Award dal 1966), e la sua immagine pubblica di oggi (eroe perseguitato, film, banconota) è un'altra seconda vita ancora. La **linea** potrebbe passare vicina alla persona per la teoria (la macchina di Turing, 1936) e lontana per i calcolatori reali e per Enigma: il dossier lo verifica. Il **grado di certezza** è alto, ma con il segreto militare (Bletchley rivelata solo dal 1974) e la morte del 1954 come zone delicate.
- **Sovrapposizioni con altri capitoli:** il Web non appartiene a Turing e non è un capitolo del libro: Berners-Lee entra solo in una breve nota (al massimo due pagine) che tiene separate computabilità e rete (proposta al CERN 1989, primo sito 1991, pubblico dominio 30 aprile 1993 per scelta del CERN; alternative Gopher, WAIS, Hyper-G). La seconda guerra mondiale come storia politica è del capitolo 14 (Hitler): qui la guerra entra solo dal lato della crittoanalisi. Newton (capitolo 8) ha già raccontato la matematica come linguaggio della natura: qui la matematica parla dei propri limiti. Leibniz e il sogno del calcolo logico, se citati, solo in una frase (il capitolo 8 lo nomina come rivale di Newton).

## Ipotesi di lavoro [HYPOTHESIS]

Ipotesi: l'articolo del 1936 è di Turing e ha dato al Novecento il concetto di macchina universale, ma il calcolatore reale, la rottura di Enigma e la stessa centralità di Turing nella storia dell'informatica sarebbero opera di molti, e Turing ne sarebbe l'emblema, non l'autore unico.

**Domanda di ricerca:** Per la computabilità, la crittoanalisi di guerra e i primi calcolatori, che cosa fu specificamente di Turing e che cosa di Church, Post, Newman, dei crittografi polacchi, di Welchman, Flowers, Tutte e dei progettisti del 1945-1948, e quando e da chi fu costruita la sua centralità?

**Che cosa la smentirebbe o la correggerebbe:**
- Se testimonianze e documenti (Frankel, Bigelow, le carte di von Neumann) mostrassero un uso diretto e decisivo dell'articolo del 1936 nella progettazione dei primi calcolatori, la linea per i calcolatori si avvicinerebbe alla persona (lettura di Copeland e Fan); se mostrassero il contrario, si rafforzerebbe la lettura di Haigh e Priestley.
- Se i documenti declassificati di Bletchley attribuissero a Turing una parte diversa da quella supposta nella bomba e nell'Enigma navale, rispetto a Welchman, Knox, Alexander e ai polacchi, la linea per Enigma si sposterebbe.
- Se la storia della disciplina mostrasse che Turing era già riconosciuto come fondatore negli anni Quaranta, l'idea di un "fondatore costruito dopo la morte" andrebbe corretta.

## Grado di certezza

Turing è ben documentato: articoli, rapporti tecnici, lettere, testimonianze di colleghi, atti del processo del 1952, verbale dell'inchiesta del 1954. Due limiti: il lavoro di guerra fu coperto da segreto fino agli anni Settanta e molti documenti furono declassificati solo fra 1990 e 2010; la morte è oggetto di letture contrastanti.

- **Documentato:** nascita a Londra (23 giugno 1912); King's College, Cambridge (1931); "On Computable Numbers, with an Application to the Entscheidungsproblem", ricevuto dalla London Mathematical Society il 28 maggio 1936 e pubblicato fra novembre 1936 e gennaio 1937; dottorato a Princeton con Church (1938); Bletchley Park (dal 4 settembre 1939); progetto della bomba (1939-1940); rapporto sull'ACE al National Physical Laboratory (1945-1946); Manchester (1948); "Computing Machinery and Intelligence" (*Mind*, 1950); condanna per "gross indecency" (31 marzo 1952) e terapia ormonale; morte (7 giugno 1954), inchiesta con verdetto di suicidio per avvelenamento da cianuro.
- **Tradizione:** la mela morsicata accanto al letto (fu trovata, ma non fu mai analizzata); la storia che il logo di Apple sia un omaggio a Turing (smentita dal designer Rob Janoff, da verificare); l'idea della macchina nata sdraiato nei prati di Grantchester (racconto di Turing a Robin Gandy, da verificare).
- **Ricostruzione:** il peso del contributo di Turing alla vittoria alleata e la stima di Harry Hinsley (la guerra accorciata di due anni o più), contestata; la lettura della morte come incidente (tesi di Jack Copeland, 2012) contro il verdetto di suicidio.

## Aperture possibili

Sono opzioni, non un obbligo: l'Architect fase 2 sceglie in base al dossier. Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

1. **La scena corale, senza il protagonista: foresta di Pyry, vicino a Varsavia, 25-26 luglio 1939** (alcune fonti danno 26-27). I crittografi polacchi Marian Rejewski, Jerzy Różycki e Henryk Zygalski mostrano a britannici e francesi i loro metodi e promettono le repliche di Enigma, consegnate in agosto. Turing non c'è. **Grado di certezza:** l'incontro e i suoi esiti sono documentati; data esatta, presenti e metodi mostrati vanno confermati dal Researcher. **Perché contiene il problema:** il capitolo di Turing comincia con un debito che lui non ha contratto di persona, e che il segreto terrà nascosto per trent'anni.
2. **Il documento: tre lavori in un anno.** L'articolo di Alonzo Church dell'aprile 1936 sull'*American Journal of Mathematics* (indecidibilità in teoria dei numeri) e la nota "A Note on the Entscheidungsproblem" sul *Journal of Symbolic Logic* (vol. 1, n. 1, 1936); "On Computable Numbers" di Turing, ricevuto il 28 maggio 1936; il lavoro di Emil Post (ottobre 1936). Si apre sulle date di ricezione e pubblicazione, messe in fila. **Perché contiene il problema:** l'idea più famosa di Turing nasce già dentro un'opera collettiva.
3. **La scena documentata: Cambridge, primavera 1936.** Max Newman, di cui Turing aveva seguito le lezioni nel 1935 senza esserne formalmente allievo, riceve dal giovane di ventitré anni il manoscritto di "On Computable Numbers": una macchina immaginaria che legge e scrive simboli su un nastro, e la dimostrazione che nessuna procedura meccanica può decidere tutte le questioni della matematica. Nello stesso periodo arriva a Cambridge il lavoro di Church, che risolve lo stesso problema con un altro metodo. Turing è stato battuto sul tempo. Newman insiste perché l'articolo esca lo stesso, con un'appendice che dimostra l'equivalenza dei due approcci. **Grado di certezza:** la successione degli articoli e il ruolo di Newman sono documentati (Hodges, lettere); la reazione di Turing va presa dalle sue lettere alla madre, citate come tali, e non va ricostruita oltre.

## Persona e seconda vita

- **Della persona:**
  - La macchina di Turing e la macchina universale; la dimostrazione dell'indecidibilità (1936).
  - Il lavoro con Church a Princeton e la tesi sui sistemi di logica ordinali (1938).
  - A Bletchley: il progetto logico della bomba britannica (1939-1940), il metodo statistico "Banburismus", la rottura dell'Enigma navale (Hut 8, 1940-1941), il lavoro sul cifrario Lorenz ("Turingery", 1942).
  - Il progetto dell'ACE (1945-1946), uno dei primi progetti completi di calcolatore a programma memorizzato.
  - Il "gioco dell'imitazione" e la domanda sull'intelligenza delle macchine (1950).
  - La morfogenesi (1952), ultimo campo di ricerca.
- **Della seconda vita (colleghi, rivali, istituzioni, successori):**
  - **Logica:** Alonzo Church (lambda calcolo, 1936), Emil Post (1936), Kurt Gödel (1931) come premessa; Max Newman come maestro e poi a Manchester.
  - **Crittoanalisi:** Marian Rejewski e il Biuro Szyfrów (rottura di Enigma dal 1932, bomba crittologica 1938); Gordon Welchman (diagonal board, 1940); Dilly Knox; Hugh Alexander; Tommy Flowers e Colossus (1943-1944, per Lorenz, non per Enigma); Bill Tutte (rottura logica di Lorenz, 1942).
  - **Calcolatori:** John von Neumann e il *First Draft of a Report on the EDVAC* (1945); Eckert e Mauchly (ENIAC, 1945); Konrad Zuse (Z3, 1941); Manchester Baby (Williams e Kilburn, 21 giugno 1948); Claude Shannon (1937, 1948).
  - **La costruzione del mito disciplinare:** la rilettura dell'articolo del 1936 come fondazione dell'informatica negli anni Cinquanta-Sessanta (Carr, Gorn, Perlis, Oettinger); il premio Turing dell'ACM (dal 1966).
  - **La costruzione del mito pubblico:** la biografia di Andrew Hodges (1983); il segreto di Bletchley rotto da Winterbotham (1974); le scuse del governo britannico (10 settembre 2009, Gordon Brown); la grazia reale (24 dicembre 2013); la "legge Turing" (2017); il film *The Imitation Game* (2014), con le sue invenzioni; la banconota da 50 sterline (2021).
- **Ipotesi sulla linea [HYPOTHESIS]:** per la teoria la linea passerebbe vicinissima alla persona: la macchina universale del 1936 è di Turing, anche se Church arrivò prima al risultato e Post quasi allo stesso tempo, perché la sua formulazione sembra quella che il mondo ha adottato. Per i calcolatori reali la linea si allontanerebbe: se l'articolo abbia guidato i progettisti è una questione aperta fra gli storici, e la macchina fisica è di von Neumann, Eckert, Mauchly, Williams, Kilburn, Zuse e Flowers. Per Enigma la linea sarebbe a metà: Turing sembra decisivo per l'Enigma navale, ma il metodo partì dai polacchi e la macchina che lo rese pratico ebbe in Welchman un coautore. Turing sarebbe, con Watt, l'emblema di un'opera collettiva; la differenza da verificare è che il simbolo di Turing sarebbe stato costruito quasi tutto dopo la sua morte, da una disciplina che cercava un fondatore e da un paese che cercava di riparare un torto.

  Dimensioni da verificare nel dossier (categorie di analisi per il dossier e per `evidence_chapter_15.yaml`, non sezioni della prosa):
  - **Origine:** il problema di Hilbert e il risultato di Gödel come premessa; Church e Post sullo stesso problema nello stesso anno; per la crittoanalisi, il lavoro polacco dal 1932.
  - **Realizzazione:** ci aspettiamo che le macchine reali (bombe, Colossus, EDVAC, ENIAC, Manchester Baby) siano state costruite da altri, e che l'ACE di Turing sia arrivato tardi (Pilot ACE, 1950).
  - **Diffusione:** l'articolo del 1936 letto da pochi logici; il lavoro di guerra sotto segreto fino al 1974; da verificare per quali canali l'idea di macchina universale arrivò ai progettisti.
  - **Controllo:** ci aspettiamo un controllo scarso, per il segreto militare e per le istituzioni (NPL, Manchester), e nessun controllo sull'immagine postuma.
  - **Conseguenze:** teoria della computabilità, peso nella guerra dell'Atlantico (conteso), informatica, la domanda sull'intelligenza delle macchine: nessi di forza diversa.
  - **Memoria:** premio Turing (1966), Hodges (1983), scuse (2009), grazia (2013), film (2014), banconota (2021): una memoria costruita a strati.

## Punti contesi

1. **"Turing inventò il computer."** Thomas Haigh ("Actually, Turing Did Not Invent the Computer", *Communications of the ACM*, 2014); Haigh, Mark Priestley e Crispin Rope ("Reconsidering the Stored-Program Concept", *IEEE Annals*, 2014): il termine "stored-program" non compare nel *First Draft* del 1945; Haigh e Priestley (CACM 2020) sulle lezioni *High Speed Computing* (1945): von Neumann trovava la macchina universale "semplice e pulita" ma inutile per progettare; Edgar Daylight: la centralità di Turing costruita fra anni Cinquanta e Sessanta. Contro: B. Jack Copeland e Zhao Fan (*Philosophies*, 2023), con le testimonianze di Stanley Frankel e Julian Bigelow sull'interesse di von Neumann per l'articolo del 1936; Martin Davis, *Engines of Logic* (2000-2001). Il capitolo presenta le due scuole e non chiude la questione.
2. **Church prima di Turing.** Il risultato sull'Entscheidungsproblem è di Church (1936) prima che di Turing; Post (1936) arriva a una macchina quasi identica. Il capitolo lo dice quando racconta l'articolo del 1936.
3. **Enigma.** Il metodo parte dai polacchi (Rejewski, dal dicembre 1932; bomba crittologica, 1938; incontro di Pyry, luglio 1939, repliche consegnate in agosto). Il capitolo non attribuisce a Turing la "rottura di Enigma" in generale.
4. **"Due anni di guerra in meno."** Stima di Harry Hinsley (1993), contestata e non verificabile come controfattuale. Il capitolo la dà come stima di un protagonista-storico, con le obiezioni.
5. **Colossus.** Spesso attribuito a Turing: fu progettato e costruito da Tommy Flowers per il cifrario Lorenz, su basi di Tutte e Newman. Il capitolo corregge.
6. **La morte.** Verdetto dell'inchiesta (1954): suicidio; Copeland (2012) propone un'inalazione accidentale di cianuro da esperimenti domestici; la mela non fu analizzata. Il capitolo dà i fatti, le due letture e la loro forza, senza scegliere per effetto narrativo.
7. ***The Imitation Game*.** Il film del 2014 inventa o deforma episodi (la macchina "Christopher", il rapporto con i colleghi, la spia Cairncross). Il capitolo lo nomina come parte della seconda vita, non come fonte.
8. **Turing e il Web.** Il Web non è suo: Berners-Lee (1989-1993), alternative coeve Gopher, WAIS, Hyper-G. Nota breve.

## NUF — Narrative Utility Functions

```
utility(factual) [BLOCCANTE]: Le date dei lavori del 1936 (Church, aprile 1936 e nota sul Journal of Symbolic Logic; Turing, ricevuto il 28 maggio 1936; Post, ottobre 1936) e della catena crittoanalitica (Rejewski dal dicembre 1932, bomba crittologica 1938, Pyry luglio 1939, Bletchley dal 4 settembre 1939, prima bomba britannica operativa, diagonal board di Welchman 1940, Colossus 1943-1944) sono presenti con fonte → score += 1

utility(factual) [BLOCCANTE]: Le date del processo, della morte e della memoria (31 marzo 1952; 7 giugno 1954 e inchiesta; premio Turing 1966; Winterbotham 1974; Hodges 1983; scuse 2009; grazia 2013; banconota 2021) e i lavori storiografici in contesa (Haigh 2014, Haigh-Priestley-Rope 2014, Haigh-Priestley 2020, Copeland-Fan 2023, Davis) sono dati con fonte → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere che cosa Turing ricevette da predecessori (Hilbert, Gödel), che cosa condivise con contemporanei e colleghi (Church, Post, Newman, i polacchi, Welchman, Flowers, Tutte) e che cosa costruirono dopo progettisti, disciplina e Stato, senza che il capitolo fissi in partenza dove cade la linea → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire che cosa è documentato, che cosa è tradizione (la mela, i prati di Grantchester, il logo Apple) e che cosa è ricostruzione (la guerra accorciata, la morte come incidente), e che cosa il segreto militare ha reso inconoscibile per decenni → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può spiegare con parole proprie che cos'è una macchina di Turing e perché "universale" è la parola importante → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: La sproporzione fra il segreto in cui Turing lavorò e morì e la statua pubblica costruita dopo resta percepibile, senza che il capitolo la trasformi in santino né in martirologio.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)

Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

### Beat 1 — "La foresta di Pyry"
**Core question:** Da dove veniva il metodo che Bletchley perfezionò, e chi lo consegnò?
**Tag:** [GENERAL] [SECONDA VITA]
**Target:** 900 parole circa
**Funzione:** Scena corale → Debito (il protagonista è assente)
**Key facts da cercare (Researcher):**
- Rejewski (dicembre 1932), le permutazioni, il ciclometro, la *bomba kryptologiczna* (1938); i fogli di Zygalski.
- Incontro di Pyry (25-26 luglio 1939, alcune fonti 26-27): presenti, metodi mostrati, repliche promesse e consegnate in agosto.

### Beat 2 — "Tre lavori nel 1936"
**Core question:** Che cosa contiene il manoscritto di Turing, che cosa avevano già fatto Church e Post, e perché esce lo stesso?
**Tag:** [ALL] [VITA]
**Target:** 1.200 parole circa
**Funzione:** Concorrenza → Spiegazione (che cos'è una macchina universale)
**Key facts da cercare (Researcher):**
- Date di ricezione e pubblicazione di "On Computable Numbers"; date dell'articolo di Church; ruolo di Newman; appendice sull'equivalenza; lettere di Turing alla madre sul tema.
- Post (1936) e la sua formulazione; il problema di Hilbert (1928) e Gödel (1931) come premessa.
- La descrizione della macchina nell'articolo (simboli, stati, nastro); l'esempio più semplice che si possa raccontare.
- Princeton (1936-1938), Church, von Neumann che offre a Turing un posto di assistente (1938).

### Beat 3 — "Hut 8 e i suoi vicini"
**Core question:** Che cosa fece Turing a Bletchley, con chi, e che cosa fecero gli altri accanto a lui?
**Tag:** [ALL] [VITA]
**Target:** 1.200 parole circa
**Funzione:** Lavoro di gruppo → Attribuzione delle parti
**Key facts da cercare (Researcher):**
- Arrivo a Bletchley (4 settembre 1939); la bomba britannica (prima operativa, marzo 1940; "Victory"); Banburismus; l'Enigma navale e i "pinch" (U-110, maggio 1941).
- Welchman e il diagonal board (1940); Flowers, Tutte e Colossus (1943-1944) per Lorenz; Hinsley e la stima dei due anni con le obiezioni.
- La lettera a Churchill del 21 ottobre 1941 e la risposta "Action this day".
- Dettagli di vita a Bletchley documentati (la bicicletta, la tazza incatenata: da verificare come aneddoti).

### Beat 4 — "Molti padri per una macchina"
**Core question:** L'articolo del 1936 ha guidato la costruzione dei primi calcolatori, e chi li costruì?
**Tag:** [EXPERT] [SECONDA VITA]
**Target:** 1.100 parole circa
**Funzione:** Controversia storiografica → Stato della questione
**Key facts da cercare (Researcher):**
- *First Draft* (30 giugno 1945); ENIAC; Zuse Z3 (1941); rapporto ACE (1945-1946) e Pilot ACE (1950); Manchester Baby (21 giugno 1948).
- Haigh (2014), Haigh-Priestley-Rope (2014), Haigh-Priestley (2020), Daylight contro Copeland-Fan (2023), Davis (2000); testimonianze di Frankel e Bigelow.
- Il gioco dell'imitazione (1950) come seconda idea pubblica di Turing.

### Beat 5 — "Il processo e la mela"
**Core question:** Che cosa accadde fra il 1952 e il 1954, e che cosa ne sappiamo davvero?
**Tag:** [ALL] [VITA]
**Target:** 900 parole circa
**Funzione:** Fatti e leggi dell'epoca → Letture concorrenti
**Key facts da cercare (Researcher):**
- Denuncia del furto, arresto, processo (31 marzo 1952), pena e terapia ormonale; perdita del nulla osta di sicurezza.
- Morfogenesi (1952).
- Inchiesta del 10 giugno 1954, verdetto; tesi di Copeland (2012); la mela non analizzata.

### Beat 6 — "Il fondatore costruito"
**Core question:** Chi ha fatto di Turing il padre dell'informatica e l'icona di oggi, e quando?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.200 parole circa
**Funzione:** Stratificazione della memoria
**Key facts da cercare (Researcher):**
- Premio Turing (prima edizione 1966, Alan Perlis); Winterbotham (1974); Hodges (1983); scuse (2009), grazia (2013), legge (2017), banconota (2021); *The Imitation Game* (2014).
- Nota breve sul Web: proposta CERN (marzo 1989), primo sito (1991), pubblico dominio (30 aprile 1993), Mosaic (1993); Gopher, WAIS, Hyper-G.
- Una frase di Turing sul futuro delle macchine, dal saggio del 1950, utilizzabile per riportare il discorso sulla persona e non sul mito.

## REVIEWER READINESS NOTES

- **Tension points:** (1) battuto sul tempo da Church nel momento dell'idea più famosa; (2) il debito verso i polacchi, tenuto nascosto per trent'anni dal segreto; (3) il processo del 1952 e la banconota da 50 sterline del 2021: lo stesso Stato che condanna e che celebra.
- **Catene da rendere esplicite:** Hilbert → Gödel → Church/Turing/Post → macchina universale → (contesa) progettisti del 1945; Rejewski → Pyry → bomba britannica → Hut 8 → Enigma navale → battaglia dell'Atlantico; morte → disciplina che cerca un fondatore → premio Turing → riscoperta pubblica.
- **Guardie di proporzionalità:** la persecuzione del 1952 si racconta con i fatti e le leggi dell'epoca, senza fare di Turing un martire per costruzione narrativa; il ridimensionamento storiografico non diventa una demolizione (se il dossier lo conferma, la macchina universale resta sua); la guerra non si misura con il controfattuale di Hinsley come se fosse un dato. Merito intellettuale e influenza storica restano misure distinte.

## RESEARCHER BRIEF

- **Web search terms:** "On Computable Numbers received 28 May 1936 Proceedings London Mathematical Society", "Church An Unsolvable Problem 1936 publication date", "Post Finite Combinatory Processes 1936", "Haigh Actually Turing did not invent the computer 2014", "Reconsidering the stored-program concept 2014", "Copeland Fan 2023 Philosophies Turing von Neumann", "Rejewski Enigma 1932 permutations", "Pyry meeting July 1939 Enigma", "Welchman diagonal board", "Hinsley two years shortened war", "Turing inquest 1954 Copeland accident", "Turing pardon 24 December 2013"; italiano: "Turing macchina universale spiegazione", "crittografi polacchi Enigma"; polacco: "Rejewski Różycki Zygalski Pyry 1939"; tedesco: "Enigma Marine Schlüssel M".
- **Document types to prioritize:** Andrew Hodges, *Alan Turing: The Enigma* (1983, ed. 2012); B. Jack Copeland (a cura di), *The Essential Turing* (2004) e *Turing: Pioneer of the Information Age* (2012); Gordon Welchman, *The Hut Six Story* (1982); Marian Rejewski, memorie e articoli; Thomas Haigh e Mark Priestley; Martin Davis, *Engines of Logic*; archivio di King's College (Turing Papers, Turing Digital Archive); documenti declassificati GCHQ.
- **Facts to hunt for:** date esatte degli articoli di Church, Turing e Post; numero di bombe costruite entro il 1945; data di prima operatività della bomba; data del verdetto dell'inchiesta; date delle scuse e della grazia; anno e vincitore del primo premio Turing.
- Oltre al dossier, scrivere `evidence_chapter_15.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET

- **Word count:** circa 6500 parole (indicativo)
- **Apertura:** come opzione, la foresta di Pyry nel luglio 1939, dove tre crittografi polacchi consegnano il loro metodo e Turing non c'è; in alternativa le date dei tre lavori del 1936 messe in fila.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. Può lasciare aperta la questione storiografica sui primi calcolatori, che gli storici non hanno chiuso.

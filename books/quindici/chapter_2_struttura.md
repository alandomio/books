# Capitolo 2 — Struttura: "Aristotele. Il catalogo del mondo"

**Core question (da PRD.md § 4):** Quanto dell'Aristotele che ha governato le università per due millenni è Aristotele, e quanto è dei suoi editori, commentatori e traduttori?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** biografia di un corpus: il protagonista è l'insieme dei testi, seguito dalla nascita nelle lezioni e nelle ricerche del Liceo fino a Parigi e a Tommaso; l'uomo entra come origine del corpus, non come soggetto di una biografia completa.
**Target indicativo:** circa 6500 parole

## Pre-flight checks (Architect)
- **Continuity check:** non applicabile all'impianto (`chapter_index.md` non esiste ancora). Alla revisione: confrontare con la linea stabilita nel capitolo 1, se il dossier di Confucio la conferma, senza riprenderne la formula per abitudine.
- **Glossary check:** non applicabile all'impianto (`NARRATIVE_GLOSSARY.md` non esiste ancora). Candidati: *Liceo*, *corpus aristotelico*, *scolastica*, *commentatore*.
- **Repertorio di metodo (PRD.md § 6):** porta il peso la **seconda vita**, che qui ha una forma precisa: la storia materiale di un testo (chi lo ordinò, chi lo tradusse, chi lo commentò, chi lo rese obbligatorio). Il **grado di certezza** sulla vita è medio: fonti tarde ma numerose, e le opere stesse.
- **Sovrapposizioni con altri capitoli:** Alessandro Magno è fuori dalla rosa; compare solo come allievo, in mezzo paragrafo al massimo, senza raccontarne le conquiste. Il passaggio da Aristotele a Newton (la fisica aristotelica smontata) spetta al capitolo 8: qui si accenna solo che la sua fisica sarà il bersaglio della rivoluzione scientifica. La trasmissione araba tocca il mondo islamico, ma l'Islam come religione e Stato è del capitolo 4.

## Ipotesi di lavoro [HYPOTHESIS]
Ipotesi: Aristotele scrisse appunti per le sue lezioni e osservò il mondo vivente con una cura che nessuno ebbe per quindici secoli; l'"Aristotele" che divenne autorità (un sistema chiuso, un programma universitario, un alleato della teologia) sarebbe stato costruito da editori, traduttori e commentatori greci, siriaci, arabi e latini fra il I secolo a.C. e il XIII secolo.

**Domanda di ricerca:** quali parti del corpus che leggiamo risalgono ad Aristotele per contenuto, forma e ordine, e quali scelte di editori, commentatori, traduttori e istituzioni trasformarono quei testi in un'autorità?

**Che cosa la smentirebbe o la correggerebbe:**
- Prove che Aristotele stesso avesse ordinato i trattati in un sistema e li destinasse a un uso canonico: la "forma" sarebbe più sua di quanto qui si suppone.
- Prove che le opere conservate siano in larga parte rielaborazioni di allievi (Teofrasto, il Liceo) più che testi suoi: anche il "contenuto" andrebbe condiviso con la scuola.
- Prove che il ruolo di Andronico di Rodi sia stato minore o diverso da quello che gli si attribuisce (critica alla tradizione di Strabone e Plutarco): cambia il punto in cui il corpus prende forma.

## Grado di certezza
La vita di Aristotele è meglio documentata di quella di Confucio ma resta in larga parte fondata su fonti tarde; la sua opera, invece, esiste, ma non nella forma in cui la scrisse.
- **Documentato:** le opere conservate (circa un terzo di ciò che gli antichi gli attribuivano, da verificare); il testamento riportato da Diogene Laerzio (III secolo d.C., circa cinque secoli dopo, ma considerato autentico dalla maggior parte degli studiosi); le date principali (Stagira 384 a.C., Accademia di Platone 367-347, Liceo dal 335, morte a Calcide 322), ricostruite su più fonti concordi. Le osservazioni zoologiche fatte a Lesbo, verificabili oggi sugli animali descritti (D'Arcy Thompson; Leroi, *The Lagoon*, 2014).
- **Tradizione:** gli aneddoti biografici di Diogene Laerzio e delle *Vitae* tarde (la balbuzie, gli abiti ricercati, la frase "perché gli Ateniesi non pecchino due volte contro la filosofia" alla fuga del 323); la leggenda dei manoscritti nascosti in una cantina di Scepsi (Strabone e Plutarco, circa tre secoli dopo).
- **Ricostruzione:** il ruolo preciso di precettore di Alessandro (343-340 a.C.) e la sua durata; la cronologia interna delle opere (Jaeger 1923 e la critica successiva); il grado in cui le opere conservate sono rielaborazioni di allievi.

## Aperture possibili
Opzioni, non obblighi. Tipo suggerito per questo capitolo: **l'oggetto**, cioè il corpus stesso come lo tiene in mano il lettore di oggi.
- **Opzione A, il libro che non scrisse:** il corpus come oggetto: trattati che sono in gran parte appunti di lezione (*acroamatici*), ordinati e intitolati da Andronico di Rodi nel I secolo a.C. (la "Metafisica" come "ciò che viene dopo la fisica"), mentre i dialoghi pubblicati, lodati da Cicerone per lo stile, sono perduti. **Grado di certezza:** documentato per l'esistenza del corpus e la perdita dei dialoghi; ricostruzione per il ruolo esatto di Andronico.
- **Opzione B, la laguna:** la laguna di Kalloni, a Lesbo, verso il 345-344 a.C.: Aristotele, ospite di Teofrasto, apre una seppia o osserva i pesci della laguna e ne descrive l'anatomia con una precisione che la zoologia confermerà solo nell'Ottocento (il "braccio" ectocotile del polpo, *Historia animalium*, che Cuvier nel 1829 scambiò per un parassita e che fu riconosciuto come braccio riproduttivo fra il 1851 e il 1856, da Verany e Vogt, Heinrich Müller e Steenstrup). **Grado di certezza:** il soggiorno a Lesbo è ricostruzione solida (toponimi lesbici nelle opere zoologiche); la scena puntuale è ricostruita e va dichiarata, senza gesti né tempo atmosferico inventati.
- **Opzione C, il programma:** Parigi, 1255: la Facoltà delle Arti rende obbligatorie quasi tutte le opere di Aristotele. **Grado di certezza:** documentato. È il punto d'arrivo del corpus: utile se l'Architect fase 2 sceglie di partire dalla fine.
- **Perché il problema sta fra B e C:** l'Aristotele della laguna osserva, dubita, scrive "su questo non abbiamo ancora visto abbastanza" (frase da verificare sul testo); l'Aristotele dell'università medievale è un'autorità che non si discute. La distanza fra i due è il capitolo, se il dossier la conferma.
- Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

## Persona e seconda vita
- **Della persona:**
  - Stagira 384 a.C.; il padre Nicomaco medico alla corte macedone.
  - Vent'anni nell'Accademia di Platone ad Atene (367-347 a.C.).
  - Asso e Lesbo (347-343 a.C.): la ricerca biologica.
  - Precettore di Alessandro in Macedonia (dal 343 a.C., durata ricostruita).
  - Il Liceo ad Atene (335-323 a.C.): ricerca organizzata, raccolta delle costituzioni di 158 città (ne resta la *Costituzione degli Ateniesi*, papiro scoperto nel 1890), lezioni.
  - Fuga a Calcide (323 a.C.) e morte (322 a.C.).
  - Il contenuto: la logica del sillogismo, la classificazione degli animali, l'idea che la conoscenza parta dall'osservazione, l'etica della virtù come abito, la politica comparata.
- **Della seconda vita (scuole, Stati, chiese, collaboratori, successori):**
  - Teofrasto, successore al Liceo; la sorte della biblioteca (racconto di Strabone).
  - Andronico di Rodi (I secolo a.C.): ordina il *corpus* che leggiamo, con titoli e sequenze (la "Metafisica" come "ciò che viene dopo la fisica").
  - I commentatori greci (Alessandro di Afrodisia, II-III secolo d.C.; i neoplatonici).
  - Le traduzioni siriache e arabe: la Casa della Sapienza a Baghdad (IX secolo), Hunayn ibn Ishaq; al-Farabi, Avicenna (980-1037), Averroè (1126-1198), "il Commentatore".
  - Il Medioevo latino: Boezio (logica, VI secolo); traduzioni del XII-XIII secolo (Giacomo da Venezia, Gerardo da Cremona, Guglielmo di Moerbeke); divieti parigini (1210, 1215); il programma del 1255; Tommaso d'Aquino (1225-1274) e la sintesi con la teologia cristiana; condanne del 1277.
  - Il bersaglio della rivoluzione scientifica (rinvio al capitolo 8).
- **Ipotesi sulla linea [HYPOTHESIS]:** potrebbe cadere a metà strada, più vicina alla persona che per Confucio se il dossier del capitolo 1 conferma la sua linea. A differenza di Confucio, Aristotele scrisse (o dettò) i testi che furono letti per due millenni, e il loro contenuto sembra suo in un senso forte. Ma la forma (un corpus ordinato e chiuso), la funzione (testo obbligatorio, autorità da commentare, alleato della teologia) e il commento che ne fece un'autorità (passato per Baghdad, per Averroè a Cordova e per i traduttori di Toledo) sembrano appartenere ad altri. La sopravvivenza dei testi greci, invece, non dipese dagli arabi: la tradizione manoscritta greca non si interruppe mai a Bisanzio, e Giacomo da Venezia e Guglielmo di Moerbeke tradussero in latino dal greco. La linea emerge dove il materiale lo permette, anche a più riprese lungo la storia del corpus.
  Dimensioni da verificare nel dossier (categorie di analisi per il dossier, non sezioni della prosa):
  - **Origine:** lezioni, ricerche e raccolte del Liceo; da misurare quanto sia lavoro suo e quanto della scuola (Teofrasto, allievi), e che cosa venga da Platone e dall'Accademia.
  - **Realizzazione:** il corpus come oggetto (ordine, titoli, sequenze) sembra opera di Andronico, non sua.
  - **Diffusione:** commentatori greci, tradizione manoscritta bizantina, traduzioni siriache e arabe, poi latine dall'arabo e dal greco.
  - **Controllo:** perso con la fuga e la morte (323-322 a.C.); la biblioteca passa a Teofrasto e poi, secondo la tradizione, scompare per secoli.
  - **Conseguenze:** programma universitario (1255), sintesi con la teologia, poi bersaglio della rivoluzione scientifica; da verificare quanto dipendano dal metodo e quanto dall'uso del testo come autorità.
  - **Memoria:** "il Filosofo" della scolastica e, più tardi, il "freno della scienza": due immagini da mettere alla prova sulle fonti.

## Punti contesi
Ogni punto si usa solo nella forma che il dossier conferma.
1. **Il corpus come "libri" di Aristotele.** Le opere conservate sono in gran parte appunti di lezione (*acroamatici*); quelle pubblicate per il pubblico (i dialoghi, lodati da Cicerone per lo stile) sono perdute. Ordinamento e titoli: Andronico di Rodi (I secolo a.C.). *Il capitolo* dice chiaramente che il lettore di oggi legge un'edizione, non un libro d'autore.
2. **La leggenda della cantina di Scepsi.** Strabone e Plutarco: i manoscritti nascosti e riscoperti, portati a Roma da Silla (86 a.C.). Considerata in parte romanzata (Barnes; Primavesi, da verificare). *Il capitolo* la racconta come tradizione e la usa per mostrare quanto fu fragile la sopravvivenza.
3. **"Aristotele frenò la scienza per duemila anni."** Attribuzione corrente. Ipotesi da verificare: il freno, dove ci fu, fu l'uso del testo come autorità, non il metodo di Aristotele, che era empirico; ma la sua fisica (moto, elementi, cosmo) era sbagliata, e va detto senza assolverlo. Se il dossier lo conferma, *il capitolo* separa i due piani; non serve costruirlo come smentita di un luogo comune.
4. **Il ruolo presso Alessandro.** Durata e influenza ricostruite; Plutarco (circa quattro secoli dopo) è la fonte principale. *Il capitolo* dedica a questo al massimo mezzo paragrafo, dichiarando la ricostruzione.
5. **"Aristotele cristiano".** La sintesi di Tommaso fu contestata nel suo tempo (condanne del 1277 a Parigi, che toccarono tesi tomiste). *Il capitolo* mostra che la sintesi non era ovvia.

## NUF — Narrative Utility Functions
```
utility(factual) [BLOCCANTE]: La catena di trasmissione del corpus (Andronico, I secolo a.C.; i commentatori greci; la tradizione manoscritta bizantina; Baghdad, IX secolo; Avicenna e Averroè; traduzioni latine del XII-XIII secolo dall'arabo a Toledo e dal greco; divieti parigini del 1210 e 1215, programma del 1255; Tommaso d'Aquino e le condanne del 1277) è citata con date e fonti → score += 1

utility(factual) [BLOCCANTE]: Le date della vita (384, 367-347, 347-343, 335, 323, 322 a.C.) e le fonti biografiche con la loro distanza (Diogene Laerzio, III secolo d.C.; il testamento; Plutarco e Strabone) sono citate con fonte, insieme a un'osservazione zoologica verificabile (l'ectocotile del polpo e il suo riconoscimento fra il 1851 e il 1856) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere il contributo di Aristotele da ciò che ereditò da Platone e dall'Accademia, dal lavoro della scuola (Teofrasto, il Liceo) e dalle scelte di editori, commentatori e traduttori che diedero al corpus forma e autorità → score += 1

utility(understanding) [BLOCCANTE]: Il lettore sa che cosa della vita di Aristotele è documentato, tradizione o ricostruzione, e sa distinguere il testo che leggiamo (un'edizione) dal testo che Aristotele scrisse o dettò → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può tenere separati il valore del metodo e delle osservazioni di Aristotele e l'autorità che il suo testo acquisì nelle università, e giudicare da sé quanto l'una dipenda dall'altro → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: il corpus ha una sua avventura (appunti, cantina, biblioteca, traduzione, programma) e il lettore la segue come la vita di un oggetto; la precisione dell'osservatore può dare sorpresa e rispetto senza farne un genio solitario.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)
Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

Qui il filo è la vita del corpus: l'uomo occupa la parte in cui i testi nascono, poi il racconto segue i testi.

### Beat 1 — "Il libro che non scrisse"
**Core question:** Che cosa tiene in mano chi oggi apre "Aristotele"?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 800 parole
**Funzione:** presentare l'oggetto: appunti di lezione, titoli dati da altri, dialoghi perduti; porre la domanda di chi abbia fatto questo libro.
**Key facts da cercare (Researcher):**
- Andronico di Rodi: datazione, che cosa fece al corpus, i titoli.
- Dialoghi pubblicati vs appunti di lezione: che cosa si è perso (giudizio di Cicerone sullo stile).
- Numero di opere attribuite negli antichi cataloghi vs conservate (da verificare).

### Beat 2 — "Appunti per un corso"
**Core question:** Dove e come nacquero i testi, e che cosa presero e lasciarono di Platone?
**Tag:** [ALL] [VITA]
**Target:** 1.000 parole
**Funzione:** l'origine del corpus: l'Accademia, la rottura con la teoria delle idee, il Liceo come luogo di ricerca organizzata; Alessandro in mezzo paragrafo.
**Key facts da cercare (Researcher):**
- Stagira, il padre medico, l'arrivo all'Accademia (367 a.C.).
- La rottura con la teoria platonica delle idee: in che cosa consiste, in una frase difendibile.
- Il Liceo dal 335 a.C.: luogo, organizzazione, biblioteca; la raccolta delle 158 costituzioni.
- Il papiro della *Costituzione degli Ateniesi* (British Museum, pubblicato 1891).
- Il periodo presso Alessandro (dal 343 a.C.): mezzo paragrafo, con le fonti (Plutarco).
- Le fonti della vita: Diogene Laerzio, le *Vitae* tarde, il testamento; distanza in anni.

### Beat 3 — "La laguna"
**Core question:** Che cosa faceva un filosofo con un polpo in mano, e che cosa ne resta nel corpus?
**Tag:** [ALL] [VITA]
**Target:** 1.000 parole
**Funzione:** il metodo osservativo mostrato su un caso verificabile; la scena è ricostruzione e il testo lo dice.
**Key facts da cercare (Researcher):**
- Il soggiorno a Lesbo (345-343 a.C. circa) e i toponimi lesbici nelle opere zoologiche (Leroi 2014; D'Arcy Thompson).
- L'ectocotile del polpo in *Historia animalium* e la sua riscoperta nell'Ottocento (Cuvier che nel 1829 lo prese per un parassita; Verany e Vogt, Müller, Steenstrup 1851-1856): date e fonti.
- Flora, fauna e clima della laguna di Kalloni (solo come dati documentati, non come atmosfera inventata).
- Una frase di Aristotele in cui dichiara i limiti della propria osservazione (da *De partibus animalium* I.5 o *Historia animalium*).

### Beat 4 — "Il testamento e la cantina"
**Core question:** Che cosa lasciò Aristotele quando morì, in che stato, e come i testi sopravvissero fino ad Andronico?
**Tag:** [ALL] [VITA] [SECONDA VITA]
**Target:** 1.000 parole
**Funzione:** il passaggio di controllo: la fuga, la morte, Teofrasto, la leggenda di Scepsi raccontata come tradizione, Silla e Roma (86 a.C.).
**Key facts da cercare (Researcher):**
- La morte di Alessandro (323 a.C.), il clima antimacedone ad Atene, l'accusa di empietà e la fuga.
- Il testamento (Diogene Laerzio V.11-16): che cosa dispone.
- La leggenda di Scepsi (Strabone XIII.1.54; Plutarco, *Silla*) e la sua critica moderna.

### Beat 5 — "Due strade"
**Core question:** Come il corpus attraversò mille anni, per Bisanzio da una parte e per Baghdad dall'altra?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.000 parole
**Funzione:** commentatori greci e tradizione bizantina accanto alle traduzioni siriache e arabe; i nomi dei traduttori e dei commentatori, senza esaltarli né ridurli.
**Key facts da cercare (Researcher):**
- I commentatori greci (Alessandro di Afrodisia).
- Traduzioni siriache e arabe: Hunayn ibn Ishaq, la Casa della Sapienza; al-Farabi, Avicenna, Averroè con date.
- La continuità della tradizione manoscritta greca a Bisanzio.

### Beat 6 — "Il programma di Parigi"
**Core question:** Come un corpus tradotto diventò, in mezzo secolo, prima un pericolo e poi un obbligo?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 900 parole
**Funzione:** le traduzioni latine e il percorso istituzionale: divieti, poi programma.
**Key facts da cercare (Researcher):**
- Traduzioni latine del XII-XIII secolo: dall'arabo a Toledo (Gerardo da Cremona), dal greco (Giacomo da Venezia, Guglielmo di Moerbeke).
- Parigi: divieti del 1210 e 1215, programma del 1255.

### Beat 7 — "Il Filosofo"
**Core question:** Che cosa diventò Aristotele quando smise di essere una persona e diventò "il Filosofo"?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 800 parole
**Funzione:** la sintesi di Tommaso e la sua contestazione (1277); un accenno alla rivoluzione scientifica come rinvio al capitolo 8; il contrasto con la frase di dubbio, se il dossier la conferma, può chiudere senza commento.
**Key facts da cercare (Researcher):**
- Tommaso d'Aquino e la sintesi; le condanne parigine del 1277 (Stefano Tempier).
- L'uso di "il Filosofo" nella scolastica.

## REVIEWER READINESS NOTES
- **Tension points:** (1) l'osservatore che dubita contro l'autorità che non si discute; (2) la sopravvivenza appesa a un filo (la cantina di Scepsi, se il racconto di Strabone è vero) e poi la doppia strada, Bisanzio per i testi, Baghdad e Toledo per il commento; (3) la fisica sbagliata accanto alla biologia esatta.
- **Catene da rendere esplicite:** appunti di lezione → ordinamento di Andronico → commentatori greci → traduzioni siriache e arabe → commenti di Averroè → traduzioni latine → programma universitario → sintesi tomista → autorità che la rivoluzione scientifica dovrà abbattere.
- **Guardie di proporzionalità:** né "Aristotele genio della scienza" né "Aristotele freno della scienza": il capitolo misura. La schiavitù "per natura" e l'inferiorità della donna nella *Politica* vanno nominate con la citazione, senza anacronismi e senza assoluzioni. Il ruolo dei traduttori arabi non va né esaltato né ridotto: è documentato e si racconta con i nomi.

## RESEARCHER BRIEF
- **Web search terms:** "Aristotle Lesbos Pyrrha lagoon Leroi The Lagoon", "hectocotylus Aristotle Historia animalium Steenstrup", "Andronicus of Rhodes edition Aristotle corpus", "Strabo Scepsis Aristotle manuscripts Sulla", "Diogenes Laertius Aristotle will authenticity", "Hunayn ibn Ishaq Aristotle translations", "Averroes Commentator Latin translations", "Paris 1210 1215 ban Aristotle libri naturales", "Paris 1255 arts faculty statutes Aristotle", "condemnations of 1277 Tempier", "Constitution of the Athenians papyrus British Museum".
- **Documenti da prioritizzare:** Barnes (a cura di), *The Complete Works of Aristotle* (1984) e *The Cambridge Companion to Aristotle* (1995); Natali, *Aristotle: His Life and School* (2013); Leroi, *The Lagoon* (2014); Gutas, *Greek Thought, Arabic Culture* (1998); Stanford Encyclopedia of Philosophy (voci Aristotle, Arabic and Islamic philosophy, Aquinas).
- **Fatti, date, numeri:** 384, 367, 347, 343, 335, 323, 322 a.C.; numero di opere attribuite negli antichi cataloghi vs conservate (da verificare); data di Andronico; date di traduttori e commentatori; 1210, 1215, 1255, 1277.
- Oltre al dossier, scrivere `evidence_chapter_2.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET
- **Word count:** circa 6500 parole (indicativo)
- **Apertura:** come opzione, il corpus come oggetto: un libro ordinato e intitolato da un editore più di due secoli dopo la morte dell'autore, fatto di appunti di lezione, mentre le opere che Aristotele pubblicò sono perdute.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. Può restare aperto quanto del metodo sia sopravvissuto dentro l'autorità, se il dossier non permette di dirlo.

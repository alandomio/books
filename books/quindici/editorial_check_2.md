# Controllo delle regressioni editoriali — Capitolo 2 (Aristotele. Il catalogo del mondo)

**Esito:** PASS (0 rilievi BLOCKING, 1 rilievo ADVISORY P1, 0 claim invalidati)

Confronto integrale tra `.ralph/chapter_2/approved_text.md` (testo approvato prima del passaggio editoriale) e `chapter_2.md` (`paragraphs.md`, P01–P68), verificando contro `evidence_chapter_2.yaml`, `dossier_chapter_2.md` e le fonti primarie/accademiche pertinenti ogni enunciato modificato nel passaggio editoriale.

---

## 1. Stato dei rilievi bloccati (`locked_findings.json`)

`.ralph/chapter_2/locked_findings.json` non contiene alcun rilievo bloccato aperto/chiuso sul testo approvato (`"findings": []`). I dodici claim precedentemente emendati nel registro delle prove (`C03`, `C04`, `C08`, `C14`, `C15`, `C17`, `C18`, `C21`, `C27`, `C31`, `C38`, `C39`) restano tutti coerenti nel nuovo testo senza alcuna regressione.

---

## 2. Verifica delle modifiche del passaggio editoriale e fonti riaperte

Nel confronto parola per parola fra `approved_text.md` e `chapter_2.md` risultano 17 interventi locali (ritmo, tagli di nomi secondari, chiarimenti e spostamento della nota `[^2]`). Per ogni enunciato modificato sono state riaperte le fonti citate nel registro:

- **P07 e P64 (`[^1]`, C18):** Il passaggio esplicita nel testo che «Nell'accoppiamento il maschio lo usa, certo: per tenersi stretto alla femmina. A generare non serve» e snellisce `[^1]`. Riscontrato direttamente su Aristotele, *De generatione animalium* I.15 (720b32–36, testo greco e trad. Peck) e *Historia animalium* V.6 (541b) / V.12 (544a): in *GA* I.15 Aristotele stesso riconosce l'inserimento del braccio durante l'accoppiamento «per tenersi legati» (*συμπλοκῆς χάριν*), negandone la funzione generativa. Nessuna regressione.
- **P10, P27 e P65 (`[^2]`, C09, C10, C11, C44, C45, C47):** Il richiamo `[^2]` passa da P10 (aneddoto del puledro) a P27 (il testamento), e la nota mantiene l'attribuzione a Diogene Laerzio (oltre cinque secoli dopo) distinguendo la sostanziale autenticità del testamento dagli aneddoti («degli aneddoti si può sorridere e dubitare»). Nel testo restano tutti i marcatori di tradizione («dicono» in P10 e P25; «Si racconta» in P14 e P26). Nessuna qualificazione persa.
- **P15 (C05):** «un tredicenne di nome Alessandro» → «suo figlio Alessandro, tredici anni, non ancora Magno». Corretto (343 a.C.).
- **P20 (C24):** Aggiunta la glossa «cioè di decidere da sé che cosa fare» per la «facoltà di deliberare». Riscontrato su Aristotele, *Politica* I.13 (1260a12–14, *τὸ βουλευτικόν*, trad. Jowett): parafrasi chiara e fedele per il lettore non specialista.
- **P25 (C08, C47):** Aggiunto «a.C.» a «323»; «un inno di quelli che si cantano agli dèi» → «un inno, e gli inni, secondo l'accusa, si cantano agli dèi». Riscontrato su Diogene Laerzio V.4–8 e Ateneo, *Deipnosophistae* XV.696a–b: la formulazione è anzi più precisa della precedente, perché qualificare il componimento per Ermia come peana/inno divino era proprio la tesi dell'accusa (mentre il testo è formalmente rivolto alla Virtù).
- **P29–P30 (C50):** Unificata la clausola temporale («Quel giorno siano liberi Ticone, e Filone, e Olimpio, e il bambino di Olimpio») e separato P30 a capo. Riscontrato sul testo greco di Diogene Laerzio V.14–15 riportato in C50: più fedele all'originale greco (*ὅταν ἡ παῖς ἐκδοθῇ* regge tutti e quattro).
- **P34 e P36 (C04, C14, C53):** Tagliati i nomi «Scepsi» e «Apellicone» («un uomo ricco, che amava i libri più della filosofia»), aggiunto «l'amico di Lesbo» per Teofrasto e «almeno quelli» per i libri calati in cantina. Riscontrato su Strabone XIII.1.54 (trad. Jones Loeb): i tagli non alterano alcun fatto essenziale e «almeno quelli» accresce la cautela rispetto a C16 e `[^3]`.
- **P37 (C15):** «all'inizio con ogni probabilità diceva a che punto dello scaffale andare a cercare» → «all'inizio diceva forse soltanto che cosa veniva dopo, sullo scaffale o nel programma». Riscontrato su Cohen & Reeve, *Aristotle's Metaphysics* (SEP 2021): più accurato, perché la filologia discute proprio se *ta meta ta physika* indicasse l'ordine editoriale/di scaffale o quello didattico del programma.
- **P40, P44, P47, P52, P53 (C54, C55, C57, C39, C22):** Tagli di alleggerimento («in Asia centrale», omesso «dalla prima parola all'ultima», omesso il nome «Amalrico di Bène», omesso «Volevano finire il corso prima degli altri», omesso «i commenti, e», omesso «a Leida»). Nessun taglio rende fuorviante ciò che resta.
- **P45 (C30, C31, C33, C43, C55):** Aggiunto «, dal sasso che cade al pulcino nell'uovo» nel paragrafo sul decreto parigino del 1210. **Rilievo ADVISORY (P1): vedi A-01 sotto.**
- **P57 (C23):** Aggiunte le precisazioni «presa alla buona», «passato il primo tratto» e «Le dieci volte sono un altro discorso». Riscontrato direttamente sul testo originale di Carlo Rovelli, *Aristotle's Physics: a Physicist's Look* (`arXiv:1312.4057` / *JAPA* 2015, § 3): in regime stazionario dopo il transitorio iniziale vale $v = c(W/\rho)^{1/2}$, quindi in un fluido il corpo più pesante affonda più in fretta ma senza proporzionalità lineare (manca la radice quadrata). Miglioramento fattuale rispetto al testo approvato.
- **P59 (C18):** «trovato in un polpo» → «trovato su un polpo». Riscontrato direttamente sul testo integrale di Georges Cuvier, *Mémoire sur un ver parasite d'un nouveau genre (Hectocotylus octopodis)*, *Annales des sciences naturelles* 18 (1829), pp. 149–150 (Internet Archive): Cuvier stesso scrive «Il a trouvé ces vers sur l'espèce de Poulpe nommée Poulpe granuleux» e qualifica l'organismo come «parasite demi-extérieur» («de l'animal sur lequel il vit», con un esemplare fissato all'esterno di un braccio e quattro nell'imbuto). Inoltre armonizza con «addosso a dei polpi» due frasi prima (già presente nel testo approvato). Nessuna regressione.

---

## 3. Rilievi BLOCKING (regressioni P0)

Nessuna regressione P0 rilevata.

---

## 4. Rilievi ADVISORY (P1–P3)

### A-01 · C30, C31, C33, C43, C55 · manuscript_error · ADVISORY

- **Paragrafo:** `P45`
- **Citazione:** «Era tornato da poco, in latino, tradotto un po' dal greco e un po' dall'arabo, e parlava di un mondo che andava avanti con ragioni sue, dal sasso che cade al pulcino nell'uovo.»
- **Tipo:** `FACT`
- **Gravità:** `P1` (significativo, non bloccante)
- **Prova e grado di certezza:** Alta. Nel 1210, quando il sinodo provinciale di Parigi vietò i *libri naturales* di Aristotele (`C33`, `C55`), erano già tradotti in latino *Fisica* (il sasso che cade), *De caelo*, *De generatione et corruptione*, *Meteorologica*, *De anima*, *Parva naturalia* e parte della *Metafisica* (Giacomo da Venezia, Gerardo da Cremona e traduttori del XII secolo; `C30`, `C31`). Il trattato zoologico *De animalibus* — che riuniva *Historia animalium*, *De partibus animalium* e *De generatione animalium* e conteneva l'osservazione del pulcino nell'uovo (`HA` VI.3, `C43`) — non era invece ancora stato tradotto in latino: la prima versione latina, eseguita dall'arabo a Toledo da Michele Scoto, è datata concordemente a circa il 1215–1220 (Bernard G. Dod, «Aristoteles Latinus», *The Cambridge History of Later Medieval Philosophy*, 1982, pp. 45–79; Aafke M. I. van Oppenraay, *Aristotle, De animalibus: Michael Scot's Arabic-Latin Translation*, Brill) e arrivò a Parigi solo successivamente (anni 1220–1230, entrando poi nello statuto del 1255).
- **Conseguenza sul lettore:** Il lettore comune coglie correttamente l'idea di fondo (la filosofia naturale di Aristotele spiegava il mondo con leggi proprie, e questo allarmò il sinodo del 1210), ragione per cui il rilievo non è un falso sostanziale P0; tuttavia un lettore attento alla cronologia — o uno studioso di storia medievale — nota l'anacronismo di 5–10 anni sull'esempio specifico del pulcino nell'uovo, collocato dentro l'Aristotele già tradotto in latino nel 1210.
- **Intervento minimo e costo:** Sostituire «al pulcino nell'uovo» con un esempio tratto dai *libri naturales* già in latino a Parigi nel 1210 e richiamati nel capitolo (P16 e P48), ad esempio: «dal sasso che cade al moto del cielo» oppure «dal sasso che cade ai sogni» (o «al sonno»). Costo: si perde il richiamo immediato all'uovo di P12, ma si conserva intatto il ritmo binario della frase e si richiama comunque un tema già presente nel testo («il cielo, i sogni» in P16; «Il sonno e la veglia» in P48) senza alcun anacronismo.
- **Esito:** APERTO

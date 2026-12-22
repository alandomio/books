# Controllo editoriale (regressioni) — capitolo 1, «Confucio. Il trasmettitore»

**Verdetto:** BLOCKING
**Rilievi:** 7 bloccanti, 6 consultivi
**Claim invalidati:** nessuno (tutti i rilievi sono errori introdotti nel manoscritto durante il passaggio editoriale; nessun claim del registro è stato smentito dalle fonti originali controllate)

Questo controllo non giudica la prosa. Verifica che il passaggio editoriale non abbia introdotto regressioni fattuali, spostamenti di qualificazione, attribuzione o certezza, errori di citazione o incoerenze rispetto al testo approvato (`approved_text.md`), al registro delle prove (`evidence_chapter_1.yaml`), al dossier (`dossier_chapter_1.md`) e alle fonti originali accessibili per le affermazioni cambiate.

**Fonti originali controllate in questa esecuzione:**
- zh.wikisource.org: editto del 2 settembre 1905 (`停罷科舉詔`), *Mingshi* 70, *Yuanshi* 81, *Shiji* 47, 67 e 74 (`史記 (維基文庫點校本)`), *Liji* «Tangong shang», *Qingshigao* 24 e 108;
- Stanford Encyclopedia of Philosophy: voce «Zhu Xi» (archivio Winter 2015 e revisione sostanziale del 25 gennaio 2025) e supplemento «Mohism: Texts and Authorship» di Chris Fraser;
- Robert Eno, «4.9 The Fortunes of Confucianism during the Early Han» (PDF Indiana University, 2010, scaricato integralmente).
- Non raggiungibile direttamente per timeout in questa esecuzione: la scheda del National Palace Museum di Taipei sul *jiachen enke* (`https://theme.npm.edu.tw/selection/Article.aspx?lang=2&sNo=04009322`), non contata come verificata direttamente (il dato della sede dello Henan nel 1904 è comunque già registrato nel dossier `[SHADOW]` e confermato da fonti secondarie).

---

## Rilievi chiusi (`locked_findings.json`)

- **B-01 (`C37`) — `kept`.** La sequenza dell'editto del 1905 e l'accoglimento delle altre proposte dei governatori restano intatti in `P03`: «L'editto comincia nominando la richiesta: Yuan Shikai e altri chiedono di fermare subito gli esami per estendere le scuole, e propongono come provvedere. Poi parla la corte, con la sua voce. […] Per le altre proposte del memoriale, compresi gli sbocchi per chi aveva già i gradi, si faccia «come richiesto».»
- **B-02 (`C29`) — `kept`.** L'attestazione plurima del discepolato di Li Si e Han Fei presso Xunzi resta integra, spostata in nota `[^23]` (`P104`) a sostegno di `P40`: «Per Li Si lo dicono lo *Shiji* e altri testi, dal *Xunzi* stesso, che al cap. 15 lo mostra mentre interroga il maestro, alla prefazione di Liu Xiang al *Xunzi*; per Han Fei, lo *Shiji* e la stessa prefazione.»
- **B-03 (`C10`) — `kept`.** La formulazione accettata sulle otto correnti e sulla posizione di Eno su Zizhang e Qidiao resta alla lettera in `P67`: «Alcune possono risalire davvero a un discepolo: per Eno, Zizhang sembra aver fondato un lignaggio rivale dopo la morte del maestro. Altre possono aver preso il nome di un discepolo per richiamarsi al maestro: è una delle due ipotesi di Eno per la corrente di Qidiao.»
- **B-04 (`C36`) — `kept`.** La qualifica corretta di Zhenjin come principe ereditario onorato postumo come imperatore Yuzong resta alla lettera in nota `[^8]` (`P89`, richiamata da `P15`): «Il Segretariato ricordava che gli esami li avevano già ordinati Qubilai, più volte, e il principe ereditario Zhenjin, onorato poi come imperatore con il nome di Yuzong; poi Chengzong e Wuzong.»
- **B-05 (`C55`) — `kept`.** La distinzione del *Mingshi* 70 fra impianto iniziale e regolamento definitivo resta in `P11` e in nota `[^6]` (`P87`): «Quando gli esami furono istituiti, la seconda sessione era una dissertazione e la terza un saggio politico; dieci giorni dopo, chi aveva superato le prove ne affrontava altre cinque, pratiche: equitazione, tiro con l'arco, calligrafia, aritmetica e diritto. Il regolamento definitivo portò la seconda sessione a una dissertazione, cinque sentenze giudiziarie e la stesura di un editto o di un memoriale, e la terza a cinque saggi politici sui Classici, sulla storia e sulle questioni del momento.» Anche la menzione di Chen Hao per il *Liji* resta in nota `[^7]` (`P88`): «e per il *Liji* restò soltanto il commento di Chen Hao» (sul nuovo slittamento cronologico «Dopo Yongle» introdotto in `P88` si veda il rilievo `B-03` sotto).

---

## Regressioni bloccanti

### B-01 · C37, C49 · manuscript_error · BLOCKING

- **Citazione esatta:** «Era stata una sessione straordinaria, nel 1904: l'esame metropolitano nella capitale a fine aprile, poi l'esame di palazzo, che assegnava il grado di *jinshi*.»
- **Paragrafi:** `P05`
- **Problema:** Fondendo due frasi distinte del testo approvato, il passaggio editoriale ha spostato «nella capitale» (che nel testo approvato e in C49 qualificava lo schema generale Ming-Qing) dentro la descrizione specifica della sessione straordinaria del 1904 (*jiachen enke*). Come registra espressamente il dossier (`dossier_chapter_1.md`, `[SHADOW]`, C37/C49), nel 1904 l'esame metropolitano non si tenne nella capitale Pechino (la cui sala d'esame era stata distrutta nel 1900), ma nella sala d'esame dello Henan (a Kaifeng); solo l'esame di palazzo seguì nella capitale. L'affermazione aggiunta su `P05` è quindi fattualmente falsa.
- **Correzione minima:** Togliere «nella capitale» dalla frase sul 1904 (o indicare «nello Henan» secondo il dossier): «Era stata una sessione straordinaria, nel 1904: l'esame metropolitano a fine aprile, poi l'esame di palazzo, che assegnava il grado di *jinshi*.»

### B-02 · C48, C51, C52, C53 · manuscript_error · BLOCKING

- **Citazione esatta:** «Per vedere che cosa fece ciascuno, e che cosa resta dell'uomo da cui tutto prende il nome, bisogna risalire all'indietro, un passaggio alla volta.»
- **Paragrafi:** `P07`
- **Problema:** Il nuovo paragrafo `P07`, posto subito dopo gli esami del 1905, i Classici e l'elenco delle mani intermedie (scelta dei testi, commenti, materia d'esame, pietre nei templi, biografia, detti), afferma come dato di fatto che dall'uomo «tutto prende il nome». Ciò contraddice espressamente C48 (`evidence_chapter_1.yaml` e `dossier_chapter_1.md`): né gli esami di Stato (*keju*), né i Classici, né la tradizione dei *ru* portavano il nome di Confucio in Cina, Corea o Vietnam, e il registro avverte di non scrivere che il suo nome era associato a tutte queste istituzioni (l'associazione istituzionale del nome è documentata solo in momenti precisi in C51-C53).
- **Correzione minima:** Sostituire «da cui tutto prende il nome» con una formula che non estenda il nome di Confucio all'intero sistema: «Per vedere che cosa fece ciascuno, e che cosa resta dell'uomo al cui nome tanta parte di questa tradizione è stata legata, bisogna risalire all'indietro, un passaggio alla volta.»

### B-03 · C55 · manuscript_error · BLOCKING

- **Citazione esatta:** «Dopo Yongle si lasciò anche Zhang Qia per il *Chunqiu*, e per il *Liji* restò soltanto il commento di Chen Hao.»
- **Paragrafi:** `P88`
- **Problema:** Il testo approvato e il registro (C55) rendevano il `其後` del *Mingshi* 70 (`永樂間，頒《四書五經大全》，廢註疏不用。其後，《春秋》亦不用張洽傳，禮記止用陳澔《集說》`, verificato direttamente su zh.wikisource) con «più tardi» / «in seguito», cioè dopo la promulgazione dei *Daquan* avvenuta durante l'era Yongle. La nota `[^7]` (`P88`) cambia «più tardi» in «Dopo Yongle», introducendo una precisazione cronologica («dopo il regno di Yongle», quindi dopo il 1424) che la fonte primaria non afferma e che slitta il senso di `其後`.
- **Correzione minima:** Ripristinare «Più tardi» (o «In seguito») al posto di «Dopo Yongle»: «Più tardi si lasciò anche Zhang Qia per il *Chunqiu*, e per il *Liji* restò soltanto il commento di Chen Hao.»

### B-04 · C08, C54 · manuscript_error · BLOCKING

- **Citazione esatta:** «Le cariche più alte compaiono invece in testi della scuola: la reggenza nel *Xunzi*, forse Zhongdu nel *Liji*.»
- **Paragrafi:** `P48`
- **Problema:** Subito dopo la citazione del *Lüshi chunqiu* («arrivò soltanto a *sikou* di Lu»), `P48` qualifica come «Le cariche più alte» tanto la reggenza quanto «forse Zhongdu nel *Liji*». Ma nello *Shiji* 47 (`由中都宰為司空，由司空為大司寇`, verificato su zh.wikisource) — e nello stesso paragrafo precedente `P47` («una carriera che sale dal governo della città di Zhongdu alla carica di *sikong*, poi a quella di *da sikou*») — il governo della città di Zhongdu è il gradino iniziale, *inferiore* a *sikong* e a *sikou*, non una carica più alta del *sikou*. Il testo approvato (`Dove la carriera cresce, nei testi letti, cresce nei testi della scuola: la reggenza nel *Xunzi*, forse Zhongdu nel *Liji*`) e C54 parlavano dell'ingrandimento/aggiunta di tappe della carriera nei testi di scuola, non di Zhongdu come carica superiore al *sikou*.
- **Correzione minima:** Sostituire «Le cariche più alte» con una formula che non inverta la gerarchia delle cariche: «Le altre cariche della carriera compaiono invece in testi della scuola: la reggenza nel *Xunzi*, forse Zhongdu nel *Liji*.»

### B-05 · C09 · manuscript_error · BLOCKING

- **Citazione esatta:** «Nomi e parole, scrive poi, li ha presi tutti da un testo che indica con cinque caratteri, `論語弟子問`, e li ha messi in ordine.»
- **Paragrafi:** `P51`
- **Problema:** L'aggiunta di «un testo» al singolare rispetto al testo approvato («li ha presi tutti da `論語弟子問` e li ha messi in ordine») pregiudica la sintassi dei cinque caratteri non punteggiati dello *Shiji* 67 (`悉取《論語》弟子問`, verificato su zh.wikisource) come un'unica opera, contraddicendo apertamente la seconda lettura tenuta aperta in C09 e nella nota `[^27]` (`P108`: «Una seconda divide il *Lunyu* da un testo detto *Dizi wen*», cioè due testi distinti).
- **Correzione minima:** Togliere «un testo»: «Nomi e parole, scrive poi, li ha presi tutti da ciò che indica con cinque caratteri, `論語弟子問`, e li ha messi in ordine.»

### B-06 · C21 · manuscript_error · BLOCKING

- **Citazione esatta:** «I loro libri contro i *ru*, anonimi, ostili e a tratti calunniosi, documentano che esisteva un bersaglio polemico riconoscibile chiamato con quel nome; una polemica, però, può caricare o rendere uniforme il proprio bersaglio, e non prova da sola che i *ru* fossero una comunità unitaria.[^36]»
- **Paragrafi:** `P69`
- **Problema:** Il passaggio editoriale ha eliminato la qualificazione temporale «quando furono scritti» che nel testo approvato («I libri del *Mozi* contro i *ru* documentano che, quando furono scritti, esisteva un bersaglio polemico riconoscibile chiamato con quel nome») attuava l'indicazione esplicita di C21 («Documenta un bersaglio polemico riconoscibile, chiamato ru, al tempo in cui i libri anti-ru furono composti»; «la loro data non è fissata», verificato su Chris Fraser, SEP, «Mohism: Texts and Authorship»). Posta subito dopo le date di Mozi («470 e il 390 a.C.»), la frase priva di «quando furono scritti» lascia scivolare l'attestazione sull'epoca di Mozi stesso anziché sul momento, non fissato, della composizione dei libri anti-*ru*.
- **Correzione minima:** Ripristinare «quando furono scritti»: «I loro libri contro i *ru*, anonimi, ostili e a tratti calunniosi, documentano che, quando furono scritti, esisteva un bersaglio polemico riconoscibile chiamato con quel nome; una polemica, però, può caricare o rendere uniforme il proprio bersaglio, e non prova da sola che i *ru* fossero una comunità unitaria.[^36]»

### B-07 · C21 · manuscript_error · BLOCKING

- **Citazione esatta:** «I capitoli del *Mozi* sono il 39 (*Fei ru*), il 25 (*Jie zang*) e il 32 (*Fei yue*). Possono raccogliere confutazioni standard da dibattito.»
- **Paragrafi:** `P117`
- **Problema:** La nota `[^36]` (`P117`), agganciata alla frase sui «libri contro i *ru*» di `P69`, elenca insieme il capitolo 39 (*Fei ru*), il 25 (*Jie zang*) e il 32 (*Fei yue*) e riferisce a tutti l'osservazione «Possono raccogliere confutazioni standard da dibattito». Come risulta sia da C21 sia dalla fonte originale verificata direttamente (Chris Fraser, *Stanford Encyclopedia of Philosophy*, «Mohism: Texts and Authorship»), i capitoli 25 (sui funerali) e 32 (sulla musica) fanno parte delle dieci triadi dottrinali del *Mozi*, mentre i libri espressamente dedicati alla critica dei *ru* sono due libri a parte («plus two further books containing criticisms of the Ru (Confucians), some of them perhaps stock rebuttals used in debates (and all of them hostile, descending at times to petty slander)»), di cui oggi sopravvive solo il capitolo 39 (*Fei ru*). La nota confonde i due gruppi ed estende indebitamente a 25 e 32 il giudizio sulle confutazioni standard da dibattito.
- **Correzione minima:** Distinguere i capitoli nella nota: «[^36]: Nel *Mozi*, contro i *ru* è il capitolo 39 (*Fei ru*), l'unico conservato di due libri che possono raccogliere confutazioni standard da dibattito; i capitoli 25 (*Jie zang*) e 32 (*Fei yue*) trattano rispettivamente funerali e musica.»

---

## Note consultive (ADVISORY)

### A-01 · C37 · manuscript_error · ADVISORY

- **Citazione esatta:** «La traduzione delle due formule è letterale.» (`P83`, nota `[^2]`)
- **Problema:** Nel testo approvato la qualifica «tradotta alla lettera» si riferiva soltanto a «quanto espongono non è privo di vedute» (`所陳不為無見`). L'altra formula in `P03`, «se gli esami non si fermano, la gente resta a guardare», rende `科舉不停，民間相率觀望` in modo fedele ma lievemente idiomatico (omette `相率` e aggiunge il «se»).
- **Suggerimento:** Precisare «La traduzione della seconda formula è letterale» (o «La traduzione di «quanto espongono non è privo di vedute» è letterale»).

### A-02 · C36 · manuscript_error · ADVISORY

- **Citazione esatta:** «Secondo la voce «Zhu Xi» della *Stanford Encyclopedia of Philosophy* (2015), l'adozione fu organizzata da studiosi formati nel suo metodo» (`P91`, nota `[^10]`)
- **Problema:** La formulazione citata (`arranged by scholars trained in his approach`) compare sia nell'archivio Winter 2015 sia nella revisione sostanziale del 25 gennaio 2025 (entrambi controllati direttamente), quindi l'attribuzione non è falsa; tuttavia C36 registra espressamente la revisione del 2025, e la nota `[^26]` (`P107`) usa il formato `(2020, revisione 2024)`.
- **Suggerimento:** Uniformare a `(2015, revisione 2025)`.

### A-03 · C51 · manuscript_error · ADVISORY

- **Citazione esatta:** «Le ragioni di quel legame, in Cina, sono scritte.» (`P29`)
- **Problema:** Rispetto al testo approvato («In Cina le ragioni, almeno in due momenti, sono scritte»), cade la limitazione «almeno in due momenti». Sebbene il periodo seguente restringa il discorso alla contesa Tang del *Xin Tangshu* 15, la fonte dà ragioni esplicite solo in due passaggi (628 e 657), tace il motivo della reiterazione del 670 e non tramanda ragioni per i precedenti del 59 e del 246 d.C.
- **Suggerimento:** Ripristinare «almeno in due momenti»: «Le ragioni di quel legame, in Cina, almeno in due momenti sono scritte.»

### A-04 · C33 · manuscript_error · ADVISORY

- **Citazione esatta:** «Robert Eno, «The Fortunes of Confucianism during the Early Han», testo del corso History G380, Indiana University, 2010, pp. 8 e 16-18.» (`P102`, nota `[^21]`)
- **Problema:** Dalla verifica diretta del PDF di Eno citato in C33, tutto ciò che `P37` attribuisce a Eno (proposte di Dong Zhongshu dopo il 135, movente di Wu, Accademia, responsabilità di Dong e «grande distorsione») si trova alle pp. 16-17 (pp. 17-18 nella numerazione stampata citata in C33). La p. 8 del PDF tratta i Cinque Classici (e la p. 7 il periodo pre-Wu «did not progress rapidly»), temi assenti in `P37`.
- **Suggerimento:** Citare `pp. 16-18` (togliendo `8`).

### A-05 · C10 · manuscript_error · ADVISORY

- **Citazione esatta:** «Singoli maestri ricevettero impieghi e onori da singoli sovrani: Zixia maestro del marchese Wen, Mencio ministro a Qi, Xunzi maestro anziano e poi magistrato, i *ru* onorati e ascoltati secondo Han Fei.» (`P68`)
- **Problema:** Sostituendo «Xunzi tre volte *jijiu* e poi magistrato» del testo approvato con «Xunzi maestro anziano e poi magistrato» (avendo spostato *jijiu* in nota `[^34]`), `P68` elenca tra gli impieghi e gli onori conferiti da sovrani la formula `最為老師` («era il maestro più anziano» nello *Shiji* 74, verificato su zh.wikisource, dove indica anzitutto la sua posizione di decano rimasto a Qi dopo la morte di Tian Pian e degli altri), anziché la carica/onore effettivo (`三為祭酒`, tre volte *jijiu*).
- **Suggerimento:** Ripristinare «Xunzi tre volte *jijiu* e poi magistrato» in `P68` (spiegando eventualmente *jijiu* in nota `[^34]`).

### A-06 · C13 · manuscript_error · ADVISORY

- **Citazione esatta:** «La più importante è quella di Liu Xiu, re di Zhongshan, a Dingzhou nello Hebei, chiusa nel 55 a.C.» (`P57`)
- **Problema:** Il testo approvato diceva «La prima è quella di Liu Xiu…». Chiamare Dingzhou «La più importante» introduce un giudizio comparativo non presente in C13-C15, mentre le altre due tombe (Haihun e Lelang, `P58`) non hanno ancora pubblicazione integrale.
- **Suggerimento:** Usare «La prima» o «La più completa fra quelle pubblicate».

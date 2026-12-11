# Feedback — Capitolo 1, «Confucio. Il trasmettitore»

**Verdetto Editor:** FAIL

## Cancelli fattuali violati (con citazione)

Il capitolo in `chapter_1.md` è identico, parola per parola nei passaggi contestati, al testo giudicato `BLOCKING` da `adversarial_review_1.md` (8 rilievi bloccanti, 0 claim invalidati). Nessuno degli otto è stato risolto. Per contratto (`INSTRUCTION.md` § Editor, punto 7; prompt dell'Editor punto 6) ogni rilievo `BLOCKING` non risolto è di per sé un cancello violato.

1. **Errore fattuale / fonte travisata — Xu Jing e la scala d'esame del Goryeo.**
   > «Xu Jing […] scrisse nel 1124 che gli studenti sostenevano ogni anno gli esami preliminari «nel tempio del re Wenxuan» […] circa trecentocinquanta passavano al livello successivo, trenta o quaranta erano ammessi all'esame superiore, e l'ultima prova era presieduta dal re.»
   La fonte (*Xuanhe fengshi Gaoli tujing*, cap. 40) descrive due prove distinte, con cadenza e bacino diversi; la frase le fonde e attribuisce all'esame del tempio una selezione che il testo non gli dà (rilievo avversariale 1).

2. **Errore fattuale — il programma del 1313 ridotto ai Quattro Libri.**
   > «stabilì il programma: i Quattro Libri […] letti con il commento di Zhu Xi. […] quella base testuale rimase il programma fino alla fine.»
   *Yuanshi* 81 e *Mingshi* 70 mostrano che il programma comprendeva anche un Classico a scelta fra i Cinque, con prove di composizione; l'omissione è materiale per la tesi del capitolo sui costruttori del canone (rilievo avversariale 2).

3. **Attribuzione fuorviante — «imposta da un editto Yuan».**
   > «si dice che leggevano un'antologia di Zhu Xi con il commento di Zhu Xi, imposta da un editto Yuan.»
   Il programma dei candidati Ming e Qing fu fissato e mantenuto da quelle corti (*Mingshi* 70: Taizu e Liu Ji), non dall'editto Yuan di tre-cinque secoli prima: la frase sposta la responsabilità istituzionale sul soggetto sbagliato (rilievo avversariale 3).

4. **Errore fattuale — si contraddice internamente sulle «alte cariche».**
   > «Le alte cariche non trovano conferma in nessuna fonte anteriore agli Han.»
   Il *Mengzi* 6B6 e il *Zuozhuan* (Ding 1) attestano la carica di *sikou*, e il capitolo stesso lo scrive poco dopo («il *Mengzi* […] lo chiama *sikou* di Lu»): la frase nega una conferma che il registro (C04) riconosce e che il capitolo usa altrove (rilievo avversariale 4).

5. **Errore fattuale — la motivazione del *Xin Tangshu* viene negata.**
   > «Nessuno di questi documenti spiega perché una corte agì come agì, e le fonti raccolte per questo capitolo non permettono di attribuire a corti tanto lontane un'intenzione comune.»
   Lo stesso *Xin Tangshu* 15, due righe prima del decreto del 630 citato dal capitolo, riporta la motivazione di Fang Xuanling e Zhu Zishe del 628: il culto nelle scuole si celebra «a causa del Maestro». La prima parte della frase è falsa per questa fonte (rilievo avversariale 5).

6. **Attribuzione fuorviante — «una raccolta di cui le fonti non nominano i compilatori».**
   > «una raccolta di detti, il *Lunyu*, attribuisce le parole: una raccolta di cui le fonti non nominano i compilatori»
   Lo *Hanshu* 30 (*Yiwen zhi*) attribuisce la compilazione ai discepoli dopo la morte del maestro e nomina i trasmettitori Han. Il lettore ricava il contrario di ciò che la fonte Han dice (rilievo avversariale 6).

7. **Claim non sostenuto — date vietnamite del 1915 e del 1918.**
   > «gli esami regionali cessarono nel nord nel 1915, nel centro nel 1918, e l'ultima sessione si tenne nel 1919»
   Le due date poggiano solo su vi.wikipedia, fonte che il dossier stesso ammette «solo per orientarsi» (`INSTRUCTION.md` § Researcher, fonte 1): non sono sostenute da una fonte storiografica (rilievo avversariale 7).

8. **Conclusione non sostenuta — «più spesso».**
   > «È lo spostamento che più spesso si attribuisce a Confucio»
   Nessuna fonte del registro stabilisce una graduatoria di frequenza fra gli spostamenti lessicali attribuiti; il comparativo è un'aggiunta non documentata (rilievo avversariale 8), e la fonte originaria di C26 (Riegel) risulta oggi superata senza sostituzione verificata.

**Conteggio per il result.json:** `unresolved_adversarial_blocking = 8`; di questi, 4 sono anche errori fattuali materiali (1, 2, 4, 5), 2 sono anche attribuzioni fuorvianti (3, 6), 2 sono anche claim/conclusioni non sostenute (7, 8).

## NUF — valutazione

- **N1 (factual):** 0.5 — le date e i documenti dell'apertura (editto 1905, sessione 1904, esame di palazzo, editto 1313) sono corretti e senza firmatari inventati, ma la descrizione del programma del 1313 introdotto in questo stesso blocco è incompleta/errata (rilievo 2).
- **N2 (factual):** 0 — quattro dei sei gruppi di claim citati da questo NUF (C36, C51, C52, C41) sono toccati da rilievi bloccanti (2, 3, 1, 7).
- **N3 (factual):** 0 — rilievi 4, 6 e 8 riguardano claim coperti da questo NUF (C04/C06/C08, C11/C16/C17, C26).
- **N4 (understanding):** 0.5 — la confusione fra corte Yuan e corti Ming/Qing (rilievo 3) rende meno netta la distinzione fra chi controllò che cosa.
- **N5 (understanding):** 0.5 — i rilievi su Corea e Vietnam (1, 7) intaccano la dimensione "diffusione/controllo" per quelle aree.
- **N6 (understanding):** 0.5 — il comparativo non sostenuto (rilievo 8) e l'attribuzione sui compilatori (rilievo 6) offrono al lettore un grado di certezza scorretto in due punti.
- **N7 (narrative, qualitativo):** Il movimento a ritroso resta leggibile e senza scene inventate; nessuna simmetria trionfo/fallimento, nessuna morale. Il problema del capitolo non è narrativo ma fattuale: i rilievi sopra toccano la precisione dei documenti istituzionali, non la forma.

Punteggio ricalcolato dal runner: 10 × (0.5+0+0+0.5+0.5+0.5)/6 = 3.3/10 — ben sotto la soglia di 8.5, e comunque irrilevante perché i cancelli fattuali sono violati.

## Checklist editoriale (avvisi, non bloccanti)

1. **Forma adatta al materiale:** sì, la biografia retrospettiva funziona con queste prove.
8. **Incertezza proporzionata:** nel complesso sì, salvo i punti 1-8 sopra dove l'incertezza reale è nascosta da una formulazione più netta di quanto le fonti permettano.
9. **Conclusioni proporzionate alle prove:** no nei punti 2, 3, 4, 5, 6, 8 — vedi sopra.
14. **Tiene conto delle correzioni della ricerca:** sì in generale (il capitolo riflette le ipotesi abbandonate: nessuna cella d'esame, nessun giudizio di fallimento, niente 136 a.C. come soglia).

Nessun altro avviso rilevante sulle altre domande della checklist.

## Controllo di varietà narrativa

`NARRATIVE_LEDGER.md` non contiene capitoli approvati: nessuna ripetizione da verificare, come già la struttura validata segnalava.

## Istruzioni di riparazione (numerate)

1. Riscrivere il passaggio su Xu Jing (beat 2) separando l'esame annuale nel tempio del re Wenxuan dall'esame dei *jinshi* a cadenza biennale; togliere o ricollocare correttamente le cifre 350 e 30-40 secondo la lettura del testo (*Xuanhe fengshi Gaoli tujing*, cap. 40). Il Researcher dovrebbe aggiornare C52 con questa distinzione.
2. Correggere la descrizione del programma del 1313: i Quattro Libri con il commento di Zhu Xi sono la base, affiancata da un Classico a scelta fra i Cinque e da prove di composizione (editti, memoriali, *ce*); aggiornare C36 con *Yuanshi* 81 e *Mingshi* 70.
3. Riformulare la frase sull'«editto Yuan» che impone il programma dei secoli successivi: attribuire a Ming e Qing (Taizu, Liu Ji per i Ming) la responsabilità del programma dei loro candidati, distinguendola dalla scelta editoriale di Zhu Xi e dall'adozione Yuan del 1313.
4. Correggere la frase sulle «alte cariche»: limitare l'assenza di conferma pre-Han a Zhongdu, *sikong* e reggenza; il *sikou* è attestato (C04, *Mengzi* 6B6, *Zuozhuan* Ding 1) e il capitolo lo usa altrove — togliere la contraddizione interna.
5. Correggere o limitare l'affermazione sull'assenza di motivazione nei documenti istituzionali: il *Xin Tangshu* 15 dà la motivazione del 628 per il culto di Confucio nelle scuole. Restringere la frase alle sole istituzioni coreana e vietnamita, per le quali manca davvero una motivazione nelle fonti.
6. Correggere la frase sui «compilatori non nominati»: lo *Hanshu* 30 attribuisce la compilazione ai discepoli dopo la morte del maestro. Riformulare come «la tradizione Han attribuisce la compilazione ai discepoli, ma nessun manoscritto lo conferma» (C11).
7. Togliere le date 1915 e 1918 per la fine degli esami regionali in Vietnam, prive di fonte ammissibile; mantenere solo il 1919, oppure chiedere al Researcher una fonte storiografica per quelle date.
8. Togliere il comparativo «più spesso» nella frase sul lessico di *junzi*; verificare anche la fonte di C26, oggi non raggiungibile nella forma citata (voce SEP di Riegel superata) — il Researcher deve sostituirla con una fonte letta direttamente.
9. Dopo le correzioni 1-8, questo capitolo deve tornare all'Adversarial Reviewer prima di un nuovo passaggio dell'Editor, perché le correzioni toccano claim (C36, C52, C41, C26) che l'Adversarial Reviewer ha già esaminato.

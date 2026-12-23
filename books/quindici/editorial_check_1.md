# Controllo editoriale delle regressioni — Capitolo 1 (Confucio. Il trasmettitore)

- **Ruolo:** Adversarial Reviewer (controllo delle regressioni dopo inserimento)
- **Verdetto:** `PASS` — **0 rilievi bloccanti (P0)**, **1 nota consultiva (A-01, P2)**, **0 claim invalidati**
- **Confronto:** testo approvato prima dell'inserimento (`.ralph/chapter_1/approved_text.md`, adottato dall'autore in REG-13) rispetto al testo attuale (`chapter_1.md`, con l'inserimento di `## L'altro maestro`, approvato dall'autore in REG-61 ed eseguito dal programma senza riscrittura secondo REG-63).
- **Fonti riaperte direttamente (REG-60):** 25 fonti primarie e secondarie riaperte in questa sessione (testi cinesi su `zh.wikisource.org`, voci della *Stanford Encyclopedia of Philosophy* su `plato.stanford.edu`, PDF di Selbitschka 2018); **0 fonti hanno smentito il registro** (`evidence_chapter_1.yaml`). Nessuna modifica è stata apportata a `chapter_1.md`; l'unica nota consultiva è una proposta per l'autore (REG-63).

---

## 1. Verifica delle correzioni di `author_corrections_1.md`

- **P13** (approvata dall'autore, REG-13): **eseguita** — tolta «Deve essergli sembrata la prova che aveva ragione su tutto.»; il paragrafo termina su «Per una volta le buone maniere avevano fermato le lance.»
- **P44** (approvata dall'autore, REG-13): **eseguita** — aggiunta la frase sull'imperatore Wu («Ci vollero però più di sessant'anni, e un altro imperatore, Wu, perché i classici dei letterati avessero cattedre e allievi a spese dello Stato.»), lasciando invariato il resto del paragrafo.
- **P47** (approvata dall'autore, REG-13): **eseguita** — «metteva al bando il suo insegnamento come falsa dottrina. Un secolo più tardi l'avevano reso obbligatorio.»
- **P51** (approvata dall'autore, REG-13): **eseguita** — attenuato il nesso causale mantenendo la metafora della scala («Sei anni dopo cadde anche l'impero. Si era retto a lungo anche su una scala, e quando la tolsero molti non ebbero più motivo di guardare in su.»).
- **Note finali 1–9 (`P65–P73`)** (istruzione del coordinatore, REG-29): **eseguita** — presenti nove note brevi in fondo al capitolo con richiami numerati in ordine (`[^1]`–`[^9]`).
- **Secondo giro, nota 3 (`P67`)** (istruzione del coordinatore, REG-29): **eseguita** — «non la carne, ma i quindici anni, l'età in cui si cominciava a studiare.»
- **Secondo giro, nota 9 (`P73`)** (istruzione del coordinatore, REG-29): **eseguita** — titolo completo «Commemorating Confucius in 1966-67».
- **Null'altro cambiato?** **Confermato** (`diff -u` fra `approved_text.md` e `chapter_1.md`): nessuna parola del testo approvato è mutata; l'unica aggiunta è la sezione `## L'altro maestro` (`P52–P57`), inserita dopo `P51` secondo `author_insertions_1.yaml` (testo approvato dall'autore in REG-61, inserimento esatto del programma secondo REG-63).

---

## 2. Risposte ai «Punti da controllare» (`author_corrections_1.md`)

Tutti i 15 punti ricadono in paragrafi identici parola per parola ad `approved_text.md` (già vagliati); nessuno introduce una regressione né un P0 bloccante. I ritocchi non bloccanti proposti dalla redazione restano elencati in `CORREZIONI_APERTE.md` (REG-33).

1. **«A trent'anni cominciò a insegnare» (`P09`):** **non verificabile** come data certa d'inizio della scuola (ricostruzione cronologica tradizionale). *Lunyu* 2.4 (`三十而立`, «a trent'anni ero saldo», riaperto, C27) non parla di insegnamento; *Shiji* 47 (riaperto) pone `魯昭公之二十年，而孔子蓋年三十矣` dopo aver indicato genericamente che i discepoli aumentavano gradualmente (`弟子稍益進焉`). Approssimazione tradizionale ammessa; non è P0.
2. **Il maschio zoppo «che per i riti degli antenati non bastava» (`P05`, nota 2 `P66`):** **vero come tradizione** per le nove figlie e il figlio zoppo Meng Pi (*Kongzi jiayu* vol. 9, *Benxing jie*, riaperto: `雖有九女，是無子。其妾生孟皮，孟皮一字伯尼，有跛足`); **non verificabile testualmente** nel passo stesso il riferimento esplicito ai riti degli antenati, che è la spiegazione rituale corrente della norma sulla successione sacrificale. La nota 2 dichiara esplicitamente «È tradizione, non anagrafe»; non è P0.
3. **«lo dissero i gesuiti, duemila anni più tardi», e il motivo ironico della latinizzazione (`P05`):** **vero** per l'origine gesuitica della latinizzazione *Confucius* da *Kongfuzi* tra fine XVI e XVII secolo (*Confucius Sinarum Philosophus*, 1687; C20, circa 2.000–2.100 anni dopo); la chiusa («perché un sapiente senza nome latino, a Roma, non si sapeva dove metterlo») è **interpretazione/battuta ironica** ammessa da `STYLE_BIBLE.md`. Non è P0.
4. **«prese chiunque»; il fascio di carne secca (*Dialoghi* 7.7) (`P09`, nota 3 `P67`):** **vero come tradizione testuale**, con lettura sociale contesa. *Lunyu* 7.7 (`自行束脩以上，吾未嘗無誨焉`, riaperto, C23) e 15.39 (`有教無類`, C23) sostengono la formulazione tradizionale; la nota 3 segnala la glossa antica alternativa (*shuxiu* = quindici anni, età d'inizio degli studi). La storiografia recente discute se l'accesso riguardasse solo gli *shi* o anche i popolani (Pines 2017, C73); posizione aperta, non P0.
5. **Le risposte a Zilu e a Ran You (*Dialoghi* 11.22) (`P11`):** **vero** (come tradizione). *Lunyu* 11.22 (11.21 su Wikisource, riaperto, C24) riporta esattamente la doppia domanda (`聞斯行諸？`), le due risposte opposte e la spiegazione a Gongxi Hua (`求也退，故進之；由也兼人，故退之`). Nessun errore.
6. **Jiagu, le ottanta danzatrici, i cavalli: varianti e successione (`P12–P16`, nota 4 `P68`):** **vero** per la successione Jiagu (500 a.C., Ding 10, `孔丘相` nel *Zuozhuan* Ding 10, riaperto, C03) → dono di Qi (496 a.C., Ding 14: 80 fanciulle danzatrici `女子好者八十人` e 120 cavalli `文馬三十駟`, trenta quadrighe, *Shiji* 47, riaperto, C06, C08). La nota 4 espone correttamente la divergenza fra *Lunyu* 18.4, *Mengzi* 6B6 e la fusione dello *Shiji* 47 (tutti riaperti). Unica lieve inversione interna allo *Shiji* 47: in *Shiji* 47 la nomina a *da sikou* (`由司空為大司寇`) precede Jiagu, mentre `P14` colloca «Diventò ministro della giustizia» dopo Jiagu (già identico in `approved_text.md` e già in `CORREZIONI_APERTE.md`, proposta della redazione, REG-33). Non è P0.
7. **Kuang, Song, Nanzi, Chen e Cai, il guado (*Dialoghi* 18.6): ordine e contenuto (`P19–P27`, nota 5 `P69`):** **vero nel contenuto** (Kuang, l'albero abbattuto da Huan Tui a Song, Nanzi dietro la tenda e il giuramento a Wei, la fame e il canto fra Chen e Cai, l'incontro al guado corrispondono a *Shiji* 47 e *Lunyu* 18.6, entrambi riaperti); **ordine diverso** da *Shiji* 47 (che dispone Kuang → Wei/Nanzi → Song → Zheng → guado → Chen e Cai, mentre i *Dialoghi* non danno una sequenza cronologica). Il testo non rivendica una cronologia stretta dei viaggi, del resto non accertabile; non è P0.
8. **La morte di Zilu e il cordone del cappello; il lutto di Zigong, sei anni in tutto (`P31`, `P34`, nota 6 `P70`):** **vero** (come cronaca/tradizione). *Zuozhuan* Ai 15 (480 a.C., riaperto, C25) racconta il colpo che taglia il cordone (`斷纓`), la battuta (`君子死，冠不免`), la morte mentre lo riannoda (`結纓而死`) e la previsione di Confucio (`由也死矣`). Il lutto di sei anni di Zigong (tre anni comuni più tre da solo nella capanna sulla tomba) è in *Mengzi* 3A4 (`獨居三年`, riaperto, C10) e *Shiji* 47 (`凡六年`, riaperto). Nessun errore.
9. **Il rogo dei libri, i letterati seppelliti, «quattro anni dopo la sua morte» (`P37`, nota 7 `P71`):** **vero come racconto dello *Shiji*** (con «si racconta» e nota 7 su Robert Eno, C30) e **vero (arrotondato)** per la fine dei Qin: *Shiji* 6 (riaperto) registra oltre 460 `諸生` uccisi a Xianyang nel 212 a.C., la morte del Primo Imperatore nell'estate del 210 a.C. (`七月丙寅，始皇崩於沙丘平臺`) e la fine della dinastia con la resa di Ziying tra fine 207 e inizio 206 a.C. (circa 3,5–4 anni dopo). Nessun errore.
10. **Liu Bang, il cappello, Shusun Tong, il sacrificio a Lu (`P38–P43`, nota 8 `P72`):** **vero** come tradizione dello *Shiji* e dello *Hanshu* (dichiarata in nota 8). *Shiji* 97 (`輒解其冠，溲溺其中`), *Shiji* 99 (`拔劍擊柱`, `難與進取，可與守成`, `為綿蕞野外，習之月餘`, `吾乃今日知為皇帝之貴也`), *Shiji* 47 e *Hanshu* 1b (`過魯，以大牢祠孔子`, inverno 196–195 a.C., C56) — tutti riaperti direttamente. Nessun errore.
11. **La cella, i giorni di prova, «centinaia di migliaia di caratteri»; il confronto con l'Europa (`P46–P49`):**
    - **Vero** per cella, due assi mobili, perquisizioni, tre sessioni da tre giorni e «centinaia di migliaia di caratteri» (~400.000 caratteri nei Quattro Libri e Cinque Classici secondo Miyazaki, *China's Examination Hell*, ed Elman 2000; non presenti nel registro e non aperti integralmente in questa sessione).
    - **Falso / impreciso** il sincronismo «In Europa, negli stessi anni, i posti si ereditavano o si compravano» (`P49`), se riferito agli «stessi anni» di Chen «sotto gli ultimi imperatori» (XIX secolo): la Prussia esaminava i funzionari già dal 1770, e nell'Ottocento nacquero concorsi pubblici anche in Francia e Gran Bretagna (Northcote-Trevelyan, 1854–1870). Regge invece «per secoli» (fino al XVIII secolo). **Non è una regressione e non si riapre come P0** perché identico parola per parola in `approved_text.md` e già primo punto aperto in `CORREZIONI_APERTE.md` (proposta della redazione, REG-33: «In Europa, per secoli, …»).
12. **Zhu Xi: «sei secoli prima»; il bando e «un secolo più tardi» (`P47`):** **vero**. Zhu Xi (1130–1200, C36, SEP «Zhu Xi» riaperta) visse sei-sette secoli prima dell'Ottocento tardo-Qing; *Song shi* 429 (riaperto) attesta il bando come «falsa dottrina» (`偽學`, proscrizione dell'era Qingyuan, 1196–1202, in vigore alla morte nel 1200); *Yuanshi* 81 (riaperto, C36) data l'adozione negli esami Yuan al 1313 (113 anni dopo la morte: «un secolo più tardi»). Nessun errore.
13. **Hong Xiuquan: ordine di esami, malattia, visioni e opuscolo; «la guerra che ne seguì»; le vittime (`P50`):** **vero** nella sequenza e negli ordini di grandezza (fuori registro; verificato tramite ricerca bibliografica su storiografia Taiping / Spence, *God's Chinese Son*, non aperto integralmente): terzo fallimento e malattia con visioni nel 1837 (l'opuscolo di Liang Fa, ricevuto nel 1836, fu letto dopo il quarto fallimento nel 1843), autoidentificazione come fratello minore di Gesù e distruzione delle tavolette, ribellione Taiping 1850/1851–1864 (~14 anni) e almeno 20 milioni di vittime. Precisazione minore già in `CORREZIONI_APERTE.md` (proposta della redazione, REG-33): il particolare di Confucio frustato appartiene alle rielaborazioni successive di Hong. Non è P0.
14. **Qufu, novembre 1966: chi arrivò, quanti erano, le statue, la tomba vuota, i discendenti sepolti (`P58–P61`, nota 9 `P73`):** **vero** nel quadro storico (fuori registro; verificato tramite ricerca bibliografica su Zehao Zhou 2011 e Sang Ye & Geremie Barmé, «Commemorating Confucius in 1966-67», *China Heritage Quarterly* n. 20, 2009; testi integrali non accessibili direttamente per errore certificato SSL / accesso tesi): circa duecento guardie rosse della Beijing Normal University (scuola per insegnanti) giunsero a Qufu nel novembre 1966, spezzarono le steli, aprirono le statue trovandovi testi antichi nascosti, bruciarono la statua del tempio, scavarono il bosco funerario dei Kong (oltre 70 generazioni) e il tumulo di Confucio trovando solo terra gialla. Due ritocchi minori sono già in `CORREZIONI_APERTE.md` (proposta della redazione, REG-33): il tumulo grande fu aperto negli stessi giorni degli altri (non «lasciato come pezzo forte») e la statua attuale è rifatta. Non è P0.
15. **«il più grande ufficio di collocamento della storia» (`P04`):** **paradosso voluto (I)**, coerente con C38, C40 e C41 e richiamato da `STYLE_BIBLE.md` come tratto distintivo della voce del capitolo. Non verificabile come dato letterale, legittimo come immagine; non è P0.

---

## 3. Controllo del passaggio inserito `## L'altro maestro` (`P52–P57`)

Inserito parola per parola dal programma (REG-63) secondo il testo approvato dall'autore (REG-61, `author_insertions_1.yaml`). I claim corrispondenti (`C57–C82`) sono stati verificati riaprendo direttamente le fonti originali:

- **`P53`** (`C57`, `C59`): l'arco cronologico («Fino a qualche anno prima che Confucio si perdesse davanti alla porta orientale») regge sulle fonti — Deng Xi fu ucciso nel 501 a.C. (*Zuozhuan* Ding 9, riaperto), mentre lo *Shiji* 47 (riaperto) colloca l'arrivo di Confucio a Zheng subito dopo la morte del duca Ding (495 a.C.), circa 6–9 anni dopo. Tariffe (`大獄一衣，小獄襦袴`) e folla innumerevole di allievi (`不可勝數`) corrispondono alla lettera a *Lüshi chunqiu* 18.4 (`Li wei`, riaperto). Sulla portata del soggetto «La storia» in `P55` rispetto a `P53–P54`, vedi nota consultiva `A-01` (`P2`).
- **`P54`** (`C58`): l'aneddoto del ricco annegato nel fiume in piena e delle due risposte simmetriche (`安之。人必莫之賣矣` / `安之。此必無所更買矣`) è esplicitamente dichiarato come racconto tramandato («Si racconta che») e fedele a *Lüshi chunqiu* 18.4 e a Chris Fraser (SEP 2024, riaperti).
- **`P55`** (`C59`, `C60`, `C62`): datazione del *Lüshi chunqiu* a oltre due secoli dopo (`維秦八年`, 239 a.C., *Lüshi chunqiu* 12 `Xu yi`, riaperto: >260 anni dopo il 501 a.C.); conflitto fra le fonti su chi volle morto Deng Xi (Si Chuan nel *Zuozhuan* Ding 9 contro Zichan in *Lüshi chunqiu* 18.4, *Liezi* 6 e *Xunzi* 28, tutti riaperti, benché Zichan fosse morto nel 522 a.C. per *Zuozhuan* Zhao 20, riaperto); adozione del codice su bambù nella fonte più antica (`鄭駟歂殺鄧析．而用其竹刑`, *Zuozhuan* Ding 9, riaperto); congettura finale correttamente qualificata con «forse».
- **`P56`** (`C34`, `C80–C82`): controfattuale dichiarato («Mettiamo che», «Magari», «Forse», «Non è detto»), coerente con le riforme amministrative negli Stati combattenti (C34) e con le prove scritte per scribi documentate in *Hanshu* 30 (riaperto), nel listello 191 di Shuihudi (riaperto) e nei listelli di Zhangjiashan (Selbitschka 2018, PDF riaperto), senza confondere quella prova di mestiere ereditaria con un concorso aperto.
- **`P57`** (`C61`, `C65`, `C66`, `C71–C73`): «Può darsi che Deng Xi volesse davvero leggi migliori» rispecchia fedelmente l'ipotesi prudente di Chris Fraser (SEP 2024, riaperta: *«may in fact have been a well-intentioned legal reformer»*); «Confucio voleva che di cause non ce ne fossero» rispecchia *Lunyu* 12.13 (`必也使無訟乎`, riaperto) e 2.3 (riaperto); «Che un uomo debba vincere sé stesso, a quanto pare, stava già in un libro antico, e a dirlo era proprio Confucio» rispecchia *Zuozhuan* Zhao 12 (`仲尼曰．古也有志．克己復禮．仁也`, riaperto) confrontato con *Lunyu* 12.1 (riaperto), con la dovuta cautela («a quanto pare»); la domanda finale lascia aperto il controfattuale, coerente con il criterio approvato dall'autore (REG-17).

---

## 4. Stato dei rilievi bloccati (`locked_findings.json`)

`.ralph/chapter_1/locked_findings.json` non contiene rilievi bloccati (`findings: []`). Nessuno dei dieci claim storicamente invalidati nelle revisioni precedenti (`C08, C09, C10, C27, C29, C33, C36, C37, C53, C55`) è riemerso in forma erronea in `chapter_1.md`.

---

## 5. Rilievi bloccanti (BLOCKING — P0)

Nessuno.

---

## 6. Note consultive (ADVISORY — P1–P3)

### A-01 · C57, C58, C62 · manuscript_error · ADVISORY
- **ID:** `A-01`
- **Paragrafo:** `P55`
- **Citazione:** «La storia ci arriva da gente che non lo poteva soffrire e scriveva più di due secoli dopo.»
- **Tipo:** `TRADITION`
- **Gravità:** `P2`
- **Prova e grado di certezza:** *Lüshi chunqiu* 18.4 (`Li wei`, riaperto su `zh.wikisource.org`) e Chris Fraser, «Deng Xi's Exploits», *Stanford Encyclopedia of Philosophy* (rev. 2024, riaperta): sia le tariffe in vesti e l'insegnare a vincere le cause (`P53`) sia l'aneddoto dell'annegato (`P54`) provengono dallo stesso capitolo ostile compilato oltre 260 anni dopo il 501 a.C. (certezza: alta).
- **Conseguenza sul lettore:** «La storia» al singolare, subito dopo l'episodio del ricco annegato di `P54`, può far pensare che solo quell'aneddoto venga da fonti ostili e tarde, lasciando invece intendere che le tariffe in vesti e l'insegnare «a vincere le cause» di `P53` (dove «dicono» è collocato solo sul numero degli allievi) siano dati certi. `P57` («Può darsi che Deng Xi volesse davvero leggi migliori») attenua il rischio, ma l'attacco di `P55` rimane un po' stretto.
- **Intervento minimo e costo:** sostituire «La storia ci arriva» con «Tutto questo ci arriva» (oppure «Quel ritratto ci arriva»). Costo: nullo su immagine, ritmo e misura; non aggiunge cautele né note, ma chiarisce che il ritratto ostile copre l'intero `P53–P54`.
- **Esito:** *(aperto — proposta per l'autore)*

---

## 7. Fonti riaperte e fonti non accessibili integralmente (REG-60)

**Fonti riaperte direttamente in questa sessione (25, 0 smentite del registro):**
1. *Lüshi chunqiu* 18.4 (`Li wei`, `zh.wikisource.org`) — C57, C58, C59
2. *Lüshi chunqiu* 12 (`Xu yi`, `zh.wikisource.org`) — C62
3. *Zuozhuan* Ding 9 e Ding 10 (`zh.wikisource.org`) — C03, C59, C60
4. *Zuozhuan* Zhao 6, 12, 20, 29 (`zh.wikisource.org`) — C59, C63, C64, C66
5. *Zuozhuan* Ai 15 (`zh.wikisource.org`) — C25
6. *Liezi* 6 (`Li ming`, `zh.wikisource.org`) — C59
7. *Xunzi* 6 (`Fei shier zi`, `zh.wikisource.org`) — C61
8. *Xunzi* 28 (`Youzuo`, `zh.wikisource.org`) — C54, C59
9. *Lunyu* 2.3, 2.4 (`zh.wikisource.org`) — C27, C65
10. *Lunyu* 7.7 (`zh.wikisource.org`) — C23
11. *Lunyu* 11.22 (11.21 Wikisource, `zh.wikisource.org`) — C24
12. *Lunyu* 12.1, 12.13 (`zh.wikisource.org`) — C65, C66
13. *Lunyu* 18.4, 18.6 (`zh.wikisource.org`) — C06, nota 5
14. *Mengzi* 3A4 e 6B6 (`zh.wikisource.org`) — C06, C10
15. *Shiji* 47 (`zh.wikisource.org`) — C01, C03, C06, C08, C27, C56
16. *Shiji* 6 (`zh.wikisource.org`) — C30
17. *Shiji* 97 e 99 (`zh.wikisource.org`) — P38–P42, nota 8
18. *Kongzi jiayu* vol. 9 (*Benxing jie*, `zh.wikisource.org`) — P05, nota 2
19. *Hanshu* 1b e 30 (`zh.wikisource.org`) — C56, C80
20. *Shuihudi*, tomba 11, *Neishi za*, listello 191 (`zh.wikisource.org`) — C82
21. *Song shi* 429 (`zh.wikisource.org`) — P47 (bando *weixue* di Zhu Xi)
22. *Yuanshi* 81 (`zh.wikisource.org`) — C36
23. Editto imperiale Qing del 2 settembre 1905 (`停罷科舉詔`, `zh.wikisource.org`) — C37
24. *Stanford Encyclopedia of Philosophy*: Chris Fraser «Deng Xi's Exploits» e «School of Names» § 3 (2024), Mark Csikszentmihalyi «Confucius» (2024), «Zhu Xi» (2025) (`plato.stanford.edu`) — C08, C36, C57–C62
25. Armin Selbitschka, «"I Write Therefore I Am": Scribes, Literacy, and Identity in Early China», *HJAS* 78.2 (2018), PDF (`urbandharma.org/pdf8/I_Write.pdf`, pp. 10–17) — C81, C82

**Fonti non accessibili integralmente in questa sessione (tutte relative a passaggi invariati di `approved_text.md`):**
- Ichisada Miyazaki, *China's Examination Hell* (celle, nove giorni di prova, ~400.000 caratteri)
- Jonathan Spence, *God's Chinese Son* (1996, sequenza biografica di Hong Xiuquan)
- Zehao Zhou, *The Anti-Confucian Campaign during the Cultural Revolution, August 1966–January 1967*, tesi PhD Univ. of Maryland (2011)
- Sang Ye e Geremie R. Barmé, «Commemorating Confucius in 1966-67», *China Heritage Quarterly* 20 (2009) (errore di verifica certificato SSL sul server remoto)

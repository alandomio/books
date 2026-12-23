# Controllo editoriale delle regressioni — Capitolo 1 (Confucio. Il trasmettitore)

- **Ruolo:** Adversarial Reviewer (controllo delle regressioni)
- **Verdetto:** `PASS` — **0 rilievi bloccanti (P0)**, **1 nota consultiva (A-01, P2)**, **0 claim invalidati**
- **Base di confronto:** testo approvato prima dell'inserimento (`.ralph/chapter_1/approved_text.md`, adottato dall'autore in REG-13) rispetto al testo attuale (`chapter_1.md`, con inserimento di `## L'altro maestro` approvato dall'autore in REG-61 ed eseguito dal programma senza riscrittura in REG-63)
- **Fonti riaperte (REG-60):** 22 fonti primarie e secondarie riaperte direttamente (testi cinesi su `zh.wikisource.org`, voci della *Stanford Encyclopedia of Philosophy* su `plato.stanford.edu`, PDF di Selbitschka 2018); **0 fonti hanno smentito il registro** (`evidence_chapter_1.yaml`). Nessuna modifica è stata apportata a `chapter_1.md`; l'unica nota consultiva è una proposta per l'autore (REG-63).

---

## 1. Verifica delle correzioni di `author_corrections_1.md`

Le quattro correzioni ai paragrafi sono state approvate dall'autore (REG-13); le note finali e i due ritocchi del secondo giro sono istruzioni del coordinatore (REG-29).

- **P13** (approvata dall'autore, REG-13): **fatta** — tolta «Deve essergli sembrata la prova che aveva ragione su tutto.»; il paragrafo chiude su «Per una volta le buone maniere avevano fermato le lance.»
- **P44** (approvata dall'autore, REG-13): **fatta** — aggiunta la frase sull'imperatore Wu («Ci vollero però più di sessant'anni, e un altro imperatore, Wu, perché i classici dei letterati avessero cattedre e allievi a spese dello Stato.»), lasciando intatto il resto del paragrafo.
- **P47** (approvata dall'autore, REG-13): **fatta** — «metteva al bando il suo insegnamento come falsa dottrina. Un secolo più tardi l'avevano reso obbligatorio.»
- **P51** (approvata dall'autore, REG-13): **fatta** — attenuato il nesso causale mantenendo la metafora della scala («Sei anni dopo cadde anche l'impero. Si era retto a lungo anche su una scala, e quando la tolsero molti non ebbero più motivo di guardare in su.»).
- **Note finali, 1–9 [P65–P73]** (istruite dal coordinatore, REG-29): **presenti**, nove note brevi in fondo con richiami coerenti nel testo.
- **Secondo giro, nota 3 [P67]** (istruita dal coordinatore, REG-29): **fatta** — «non la carne, ma i quindici anni, l'età in cui si cominciava a studiare.»
- **Secondo giro, nota 9 [P73]** (istruita dal coordinatore, REG-29): **fatta** — titolo completo «Commemorating Confucius in 1966-67».
- **Null'altro è cambiato?** **Confermato rispetto ad `approved_text.md`**: nessuna parola del testo precedente è mutata; l'unica aggiunta è la sezione `## L'altro maestro` (`P52–P57`), inserita dopo `P51` secondo `author_insertions_1.yaml` (approvata dall'autore in REG-61, inserita dal programma per sostituzione esatta in REG-63).

---

## 2. Risposte ai «Punti da controllare» (`author_corrections_1.md`)

Tutti i 15 punti ricadono in paragrafi già presenti parola per parola in `approved_text.md`. Nessuno costituisce una regressione o un P0 bloccante; i ritocchi non bloccanti già pendenti restano in `CORREZIONI_APERTE.md` (proposta della redazione, REG-33).

1. **«A trent'anni cominciò a insegnare» (P09):** **non verificabile** come data certa d'inizio dell'insegnamento (ricostruzione biografica tradizionale). *Lunyu* 2.4 (`三十而立`, «a trent'anni ero saldo», C27) non parla di scuola; *Shiji* 47 (riaperto) registra «Confucio aveva circa trent'anni» (`孔子蓋年三十矣`) subito dopo aver detto genericamente che i discepoli crebbero a poco a poco (`弟子稍益進焉`). Semplificazione cronologica tradizionale ammessa dal contratto; non è un P0.
2. **Il maschio zoppo «che per i riti degli antenati non bastava» (P05, nota 2 [P66]):** **vero come tradizione** per le nove figlie e il figlio zoppo Meng Pi (*Kongzi jiayu* vol. 9, *Benxing jie*, riaperto: `雖有九女，是無子。其妾生孟皮……有跛足`); **non verificabile testualmente** nel passo del *Jiayu* il riferimento esplicito ai riti degli antenati, che appartiene però alla tradizionale spiegazione rituale dell'esclusione dell'erede con menomazione fisica dalla successione ai sacrifici. La nota 2 dichiara esplicitamente «È tradizione, non anagrafe»; non è un P0.
3. **«lo dissero i gesuiti, duemila anni più tardi», e il motivo ironico della latinizzazione (P05):** **vero** per l'origine gesuitica della latinizzazione *Confucius* da *Kongfuzi* tra fine XVI e XVII secolo (Michele Ruggieri, Matteo Ricci, Prospero Intorcetta, *Confucius Sinarum Philosophus*, 1687; C20, circa 2.000–2.100 anni dopo il V secolo a.C.); il motivo («perché un sapiente senza nome latino, a Roma, non si sapeva dove metterlo») è **interpretazione/battuta ironica**, ammessa da `STYLE_BIBLE.md`. Non è un P0.
4. **«prese chiunque»; il fascio di carne secca (*Dialoghi* 7.7) (P09, nota 3 [P67]):** **vero come tradizione testuale**, con **interpretazione contesa** sull'ampiezza sociale. *Lunyu* 7.7 (`自行束脩以上，吾未嘗無誨焉`, riaperto, C23) e 15.39 (`有教無類`) fondano la lettura tradizionale; nota 3 segnala l'interpretazione antica alternativa (*shuxiu* = quindici anni, età d'inizio degli studi). Studi recenti (Pines 2017, C73) discutono se l'apertura comprendesse anche contadini e artigiani o solo gli *shi*; resta posizione storiografica aperta, non P0.
5. **Le risposte a Zilu e a Ran You (*Dialoghi* 11.22) (P11):** **vero** (come tradizione). *Lunyu* 11.22 (11.21 nell'edizione Wikisource riaperta, C24) riporta esattamente la doppia domanda (`聞斯行諸？`), le risposte opposte e la spiegazione a Gongxi Hua (`求也退，故進之；由也兼人，故退之`). Nessun errore.
6. **Jiagu, le ottanta danzatrici, i cavalli: varianti e successione (P12–P16, nota 4 [P68]):** **vero nella successione Jiagu → danzatrici e nei numeri** secondo *Shiji* 47 (riaperto, C03, C06, C08): Jiagu è al 10° anno del duca Ding (500 a.C., dove il *Zuozhuan* Ding 10 lo dice assistente rituale `相`), le 80 danzatrici e i 120 cavalli (`女子好者八十人……文馬三十駟`, trenta tiri da quattro) al 14° anno (496 a.C.). Le varianti (*Lunyu* 18.4, *Mengzi* 6B6, fusione dello *Shiji* 47, tutti riaperti) sono esposte correttamente in nota 4. **Unica lieve inversione interna allo *Shiji* 47:** la nomina a ministro della giustizia (`大司寇`) precede Jiagu nello *Shiji* 47, mentre P14 dice «Diventò ministro della giustizia» dopo Jiagu (già in `approved_text.md` e già segnalato come ritocco facoltativo in `CORREZIONI_APERTE.md`, REG-33). Non è un P0.
7. **Kuang, Song, Nanzi, Chen e Cai, il guado (*Dialoghi* 18.6): ordine e contenuto (P19–P27, nota 5 [P69]):** **vero nel contenuto** (tutti gli episodi — Kuang, albero abbattuto da Huan Tui a Song, giade di Nanzi dietro la tenda e giuramento a Wei, fame e canto fra Chen e Cai, dialogo del guado — rispecchiano fedelmente *Shiji* 47 e *Lunyu* 18.6, entrambi riaperti); **ordine diverso** rispetto all'itinerario dello *Shiji* 47 (che dispone Kuang → Wei/Nanzi → Song → Zheng → guado → Chen e Cai, mentre i *Dialoghi* non danno alcun ordine cronologico). Poiché il testo non afferma una successione cronologica stretta e la cronologia storica dei viaggi non è accertabile, non è un P0.
8. **La morte di Zilu e il cordone del cappello; il lutto di Zigong, sei anni in tutto (P31, P34, nota 6 [P70]):** **vero**. *Zuozhuan* Ai 15 (riaperto, C25, 480 a.C.) racconta il colpo che recide il cordone, la frase `君子死，冠不免` e la morte riannodando il cappello (`結纓而死`), nonché la previsione di Confucio (`柴也其來，由也死矣`). I sei anni di lutto di Zigong (tre con gli altri più tre da solo nella capanna presso la tomba) sono in *Mengzi* 3A4 (`獨居三年`, C10) e *Shiji* 47 (`凡六年`, entrambi riaperti). Nessun errore.
9. **Il rogo dei libri, i letterati seppelliti, «quattro anni dopo la sua morte» (P37, nota 7 [P71]):** **vero come racconto dello *Shiji*** (con la cautela «si racconta» e nota 7 su Robert Eno, C30) e **vero (arrotondato)** per la caduta dei Qin. *Shiji* 6 (riaperto) registra oltre 460 `諸生` uccisi a Xianyang nel 212 a.C., la morte del Primo Imperatore nell'estate del 210 a.C. (`七月丙寅，始皇崩於沙丘平臺`) e la resa di Ziying / fine della dinastia tra fine 207 e inizio 206 a.C. (circa 3,5–4 anni dopo). Nessun errore.
10. **Liu Bang, il cappello, Shusun Tong, il sacrificio a Lu (P38–P43, nota 8 [P72]):** **vero** come tradizione dello *Shiji* e dello *Hanshu* (dichiarata in nota 8). *Shiji* 97 (riaperto) riporta l'episodio del cappello (`輒解其冠，溲溺其中`); *Shiji* 99 (riaperto, C56) le spade nelle colonne (`拔劍擊柱`), la frase di Shusun Tong (`難與進取，可與守成`), le prove nel campo con corde per oltre un mese (`為綿蕞野外，習之月餘`), la cerimonia di capodanno (decimo mese del calendario Qin) e la frase di Liu Bang (`吾乃今日知為皇帝之貴也`); *Shiji* 47 e *Hanshu* 1b (riaperti, C56) il sacrificio *tailao* (bue, pecora e maiale) a Lu nell'inverno 196–195 a.C. Nessun errore.
11. **La cella, i giorni di prova, «centinaia di migliaia di caratteri»; il confronto con l'Europa (P46–P49):**
    - **Vero** per cella, due assi mobili (sedia/tavolo di giorno, letto di notte), perquisizioni, tre sessioni da tre giorni (nove giorni complessivi) e «centinaia di migliaia di caratteri» (~400.000 caratteri nei Quattro Libri e Cinque Classici secondo Miyazaki, *China's Examination Hell*, ed Elman 2000; non ancora schedati nel registro delle prove, verificati nella letteratura sinologica).
    - **Impreciso** «In Europa, negli stessi anni, i posti si ereditavano o si compravano» (P49), se riferito agli «stessi anni» di Chen «sotto gli ultimi imperatori» (XIX secolo): la Prussia esaminava i funzionari già dal 1770, e nell'Ottocento concorsi pubblici nacquero anche in Francia e Gran Bretagna (Northcote-Trevelyan, 1854–1870). Vale invece «per secoli» fino al XVIII secolo. **Non è una regressione** perché identico parola per parola ad `approved_text.md` e già registrato come primo punto aperto in `CORREZIONI_APERTE.md` (proposta della redazione, REG-33: «In Europa, per secoli, …»).
12. **Zhu Xi: «sei secoli prima»; il bando e «un secolo più tardi» (P47):** **vero**. Zhu Xi (1130–1200, C36, SEP "Zhu Xi" riaperta) visse sei-sette secoli prima dell'Ottocento tardo-Qing; *Song shi* 429 (riaperto) documenta il bando della sua dottrina come «falsa dottrina» (`偽學`, proscrizione dell'era Qingyuan, 1196–1202, in vigore alla sua morte nel 1200); *Yuanshi* 81 (riaperto, C36) registra l'adozione negli esami Yuan nel 1313 (113 anni dopo la morte: «un secolo più tardi»). Nessun errore.
13. **Hong Xiuquan: ordine di esami, malattia, visioni e opuscolo; «la guerra che ne seguì»; le vittime (P50):** **vero** nella sequenza e negli ordini di grandezza (fuori registro; verificato tramite storiografia Taiping / Jonathan Spence, *God's Chinese Son*): terzo fallimento e malattia con visioni nel 1837 (dopo aver già ricevuto nel 1836 l'opuscolo di Liang Fa senza leggerlo), quarto fallimento nel 1843 seguito finalmente dalla lettura dell'opuscolo, dall'autoidentificazione come fratello minore di Gesù e dalla distruzione delle tavolette; ribellione Taiping 1850/1851–1864 (~14 anni) e almeno 20 milioni di vittime. Precisazione minore già in `CORREZIONI_APERTE.md` (REG-33): il particolare di Confucio frustato compare nelle elaborazioni successive di Hong. Non è un P0.
14. **Qufu, novembre 1966: chi arrivò, quanti erano, le statue, la tomba vuota, i discendenti sepolti (P58–P61, nota 9 [P73]):** **vero** nel quadro storico (fuori registro; verificato tramite riferimenti a Zehao Zhou 2011 e Sang Ye & Geremie Barmé, *China Heritage Quarterly* n. 20, 2009): oltre 200 guardie rosse della Beijing Normal University (che formava insegnanti) giunsero a Qufu nel novembre 1966, distrussero steli, aprirono statue trovandovi testi antichi nascosti, bruciarono la statua di Confucio, profanarono il cimitero Kong Lin (oltre 70 generazioni) e scavarono il tumulo di Confucio trovando solo terra gialla. Due ritocchi minori sono già in `CORREZIONI_APERTE.md` (REG-33): il tumulo fu aperto negli stessi giorni degli altri (non «lasciato come pezzo forte») e la statua oggi esposta è rifatta. Non è un P0.
15. **«il più grande ufficio di collocamento della storia» (P04):** **paradosso voluto (I)**, coerente con C38, C40, C41 e citato da `STYLE_BIBLE.md` come tratto di voce del capitolo. Nessun rilievo.

---

## 3. Controllo stretto del nuovo passaggio `## L'altro maestro` (`P52–P57`)

Inserito per sostituzione esatta dal programma (REG-63) con le parole approvate dall'autore (REG-61), `author_insertions_1.yaml`. Tutti i claim correlati (`C57–C82`) sono stati integrati in `evidence_chapter_1.yaml` e controllati sulle fonti originali:

- **P53** (`C57`, `C59`): l'arco cronologico («Fino a qualche anno prima che Confucio si perdesse davanti alla porta orientale») regge sulle fonti riaperte — Deng Xi fu giustiziato nel 501 a.C. (*Zuozhuan* Ding 9), Confucio giunge a Zheng nello *Shiji* 47 poco dopo la morte del duca Ding (495 a.C.), circa 6–9 anni dopo. Le tariffe (`大獄一衣，小獄襦袴`) e gli allievi innumerevoli (`不可勝數`) corrispondono parola per parola a *Lüshi chunqiu* 18.4 (`Li wei`, riaperto). Unica finezza sulla portata di «La storia» in P55: vedi nota consultiva `A-01` (P2).
- **P54** (`C58`): l'aneddoto del ricco annegato e delle due risposte simmetriche (`安之。人必莫之賣矣` / `安之。此必無所更買矣`) è esplicitamente dichiarato come tradizione («Si racconta che») e fedele a *Lüshi chunqiu* 18.4 e a Chris Fraser (SEP 2024, riaperti).
- **P55** (`C59`, `C60`, `C62`): datazione del *Lüshi chunqiu* oltre due secoli dopo (`維秦八年`, 239 a.C., *Lüshi chunqiu* 12 `Xu yi`, riaperto: >260 anni dopo il 501 a.C.); disaccordo delle fonti sull'esecutore (Si Chuan nel *Zuozhuan* Ding 9 vs Zichan in *Lüshi chunqiu* 18.4, *Liezi* 6 e *Xunzi* 28, tutti riaperti, benché Zichan fosse morto nel 522 a.C. per *Zuozhuan* Zhao 20); adozione del codice su bambù da parte dell'uccisore nella fonte più antica (`鄭駟歂殺鄧析，而用其竹刑`, *Zuozhuan* Ding 9, riaperto); ipotesi finale correttamente qualificata con «forse».
- **P56** (`C34`, `C80–C82`): controfattuale dichiarato («Mettiamo che», «Magari», «Forse», «Non è detto»), coerente con le riforme amministrative degli Stati combattenti (C34) e con le prove scritte per scribi documentate in *Hanshu* 30 e nei listelli di Zhangjiashan (Selbitschka 2018, PDF riaperto) e Shuihudi 191 (riaperto), senza spacciare per aperto un mestiere allora ereditario.
- **P57** (`C61`, `C65`, `C66`, `C71–C73`): «Può darsi che Deng Xi volesse davvero leggi migliori» rispecchia esattamente l'ipotesi di Fraser (SEP 2024, riaperto); «Confucio voleva che di cause non ce ne fossero» rispecchia *Lunyu* 12.13 (`必也使無訟乎`, riaperto) e 2.3 (riaperto); «Che un uomo debba vincere sé stesso, a quanto pare, stava già in un libro antico, e a dirlo era proprio Confucio» rispecchia *Zuozhuan* Zhao 12 (`仲尼曰：古也有志：克己復禮，仁也`, riaperto) a fronte di *Lunyu* 12.1 (riaperto), con la dovuta cautela («a quanto pare»); la domanda finale lascia aperto il controfattuale (in linea con REG-17).

---

## 4. Stato dei rilievi bloccati (`locked_findings.json`)

`.ralph/chapter_1/locked_findings.json` contiene **0 rilievi bloccati** (`findings: []`). I dieci claim storicamente invalidati nelle revisioni precedenti (`C08, C09, C10, C27, C29, C33, C36, C37, C53, C55`) risultano tutti già corretti e verificati nel registro, e nessuna loro formulazione erronea è presente in `chapter_1.md`.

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
- **Prova e grado di certezza:** *Lüshi chunqiu* 18.4 (`Li wei`, riaperto su `zh.wikisource.org`) e Chris Fraser, «Deng Xi's Exploits», *Stanford Encyclopedia of Philosophy* (rev. 2024, riaperta): sia il ritratto di Deng Xi che insegna a vincere le cause per vesti e giacche (P53) sia l'aneddoto del ricco annegato (P54) provengono dallo stesso capitolo ostile compilato oltre 260 anni dopo il 501 a.C. (certezza: alta).
- **Conseguenza sul lettore:** «La storia» al singolare, subito dopo l'aneddoto dell'annegato di P54, può indurre il lettore a credere che solo quell'episodio risalga a fonti tarde e ostili, prendendo invece le tariffe in vesti e l'insegnare «a vincere le cause» di P53 (dove «dicono» sta solo sull'ultima proposizione relativa al numero degli allievi) come fatti accertati. Il paragrafo P57 («Può darsi che Deng Xi volesse davvero leggi migliori») mitiga l'effetto, ma l'attacco di P55 resta leggermente stretto.
- **Intervento minimo e costo:** sostituire «La storia ci arriva» con «Tutto questo ci arriva» (oppure «Quel ritratto ci arriva»). Costo: nullo su immagine, ritmo e concisione; non aggiunge cautele né note, ma estende con chiarezza il peso della fonte ostile a tutto P53–P54.
- **Esito:** *(aperto — proposta per l'autore)*

---

## 7. Fonti riaperte e fonti non accessibili integralmente (REG-60)

**Fonti riaperte direttamente (22, 0 smentite del registro):**
1. *Lüshi chunqiu* 18.4 (`Li wei`, `zh.wikisource.org`) — C57, C58, C59
2. *Lüshi chunqiu* 12 (`Xu yi`, `zh.wikisource.org`) — C62
3. *Zuozhuan* Ding 9 (`zh.wikisource.org`) — C59, C60
4. *Zuozhuan* Zhao 12 e Zhao 20 (`zh.wikisource.org`) — C59, C66
5. *Zuozhuan* Ai 15 (`zh.wikisource.org`) — C25
6. *Liezi* 6 (`Li ming`, `zh.wikisource.org`) — C59
7. *Xunzi* 28 (`Youzuo`, `zh.wikisource.org`) — C54, C59
8. *Lunyu* 2.3, 2.4, 7.7, 11.22 (11.21 Wikisource), 12.1, 12.13, 18.4, 18.6 (`zh.wikisource.org`) — C06, C23, C24, C27, C65, C66
9. *Mengzi* 3A4 e 6B6 (`zh.wikisource.org`) — C06, C10
10. *Shiji* 47 (`zh.wikisource.org`) — C01, C03, C06, C08, C27, C56
11. *Shiji* 6 (`zh.wikisource.org`) — C30
12. *Shiji* 67 (`zh.wikisource.org`) — C09, C25
13. *Shiji* 97 e *Shiji* 99 (`zh.wikisource.org`) — cappello di Liu Bang, Shusun Tong (P38–P42)
14. *Kongzi jiayu* vol. 9 (*Benxing jie*, `zh.wikisource.org`) — nota 2 (P05, P66)
15. *Hanshu* 1b e *Hanshu* 30 (`zh.wikisource.org`) — C56, C80
16. *Shuihudi*, tomba 11, *Neishi za*, listello 191 (`zh.wikisource.org`) — C82
17. *Song shi* 429 (`zh.wikisource.org`) — proscrizione *weixue* di Zhu Xi (P47)
18. *Yuanshi* 81 (`zh.wikisource.org`) — C36
19. Editto imperiale Qing del 2 settembre 1905 (`停罷科舉詔`, `zh.wikisource.org`) — C37
20. Chris Fraser, «Deng Xi's Exploits», *Stanford Encyclopedia of Philosophy* (rev. 2024, `plato.stanford.edu`) — C57–C62
21. *Stanford Encyclopedia of Philosophy*, voci «Confucius» (2024) e «Zhu Xi» (2025) (`plato.stanford.edu`) — C08, C36
22. Armin Selbitschka, «"I Write Therefore I Am": Scribes, Literacy, and Identity in Early China», *HJAS* 78.2 (2018), PDF (`urbandharma.org/pdf8/I_Write.pdf`) — C81, C82

**Fonti non aperte nel testo integrale (tutte relative a passaggi invariati di `approved_text.md`, verificate solo tramite ricerca bibliografica/secondaria):**
- Ichisada Miyazaki, *China's Examination Hell* (dimensioni delle celle, tre sessioni da tre giorni, ~400.000 caratteri)
- Jonathan Spence, *God's Chinese Son* (1996, sequenza biografica di Hong Xiuquan)
- Zehao Zhou, tesi PhD Univ. of Maryland (2011) e Sang Ye & Geremie Barmé, «Commemorating Confucius in 1966-67», *China Heritage Quarterly* 20 (2009) (Qufu, novembre 1966)

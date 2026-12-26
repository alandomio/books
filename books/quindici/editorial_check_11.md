# Controllo delle regressioni — Capitolo 11: «Marx. Il critico e i suoi eredi»

- **Esito:** `PASS`
- **Regressioni bloccanti (P0):** 0
- **Note consultive:** 2 (A-01 P2, A-02 P3)
- **Claim del registro smentiti:** nessuno
- **Che cosa è cambiato:** tre paragrafi, P57, P69 e P71. Applicando al testo approvato le tre sostituzioni di `author_insertions_11.yaml` si ottiene `chapter_11.md` carattere per carattere. Il resto, nota compresa, è identico: era già stato controllato e non l'ho riaperto.
- **Chi ha deciso:** l'aggiunta di Lenin e Mao è dell'autore (REG-98), che non ha visto le parole. Le parole nuove sono della redazione, per delega (REG-100).

## 1. Rilievi chiusi in precedenza

`locked_findings.json` non ne contiene: niente da giudicare come mantenuto, tagliato o tornato indietro.

## 2. Le frasi cambiate

| Paragrafo | Testo nuovo | Prova | Esito |
|---|---|---|---|
| P57 | «il capo dei bolscevichi, Lenin, aveva mandato un biglietto a un compagno, Kamenev» (C146) | La nota a Kamenev (*Collected Works* 36, p. 454) è di Lenin ed è del luglio 1917. Che guidasse i bolscevichi è conoscenza comune: non ho aperto una fonte apposta | regge. Prima «il loro capo» poteva sembrare riferito ai proletari di Gramsci |
| P69 | «li organizzava Peng Pai, comunista anche lui, figlio di un grande proprietario» (C169) | Marks, pp. 67-68: comincia nel 1922, «son of a large local landlord», nel partito dal 1921. Il registro avverte che altri danno il 1924 | regge. Dice chi era, non da quando |
| P69 | «Nel rapporto Mao non nominò mai Marx» (C174) | Trascrizione del testo del 1927, cercata per intero: il nome sta solo nell'intestazione del sito e nella nota 493, che segna un'aggiunta delle *Opere scelte* | regge. P70 racconta proprio quell'aggiunta, e i due paragrafi vanno d'accordo |
| P69 | Il conto, tre e sette, ora in fondo al paragrafo (C171, C172) | Stesso testo: «市民及军事的功绩只占三分，农民在乡村革命的功绩要占七分». Nella versione cinese delle *Opere scelte* il passo manca | regge. È cambiato solo l'ordine delle frasi |
| P71 | «ma non della carestia» (C181) | Discorso di Lushan, in inglese, cercato per carestia, fame, morti, grano e cibo. Mao nomina la poca verdura, le forcine e il sapone che mancavano, la zuppa di patate dolci e le mense. Della carestia non parla | regge |
| P71 | «che era già cominciata» (C111, C182) | Smil, BMJ, 1999: «by the spring of 1959 there was famine in a third of China's provinces» | regge; per il registro vedi A-01 |
| P71 | «aggiunse che una parte toccava ad altri» (C181) | Stesso discorso: «other people should also take some of the responsibility» | regge; per la sintassi vedi A-02 |

**Che cosa è uscito.** «Dei morti, in quel discorso, non parlò» non c'è più. È un taglio, non una regressione: il silenzio sulla carestia resta, e i morti sono contati subito dopo, in P72.

**Responsabilità e tono.** Il testo non fa di quel silenzio una causa, e non dà a Marx la colpa dei morti (`PRD.md`, § 7). Che la carestia fosse cominciata lo dice il narratore, non Mao. Vicino ai morti non c'è ironia.

## 3. Regressioni bloccanti

Nessuna.

## 4. Note consultive

### A-01 · C111, C182 · inadequate_source · ADVISORY

- **Paragrafo e citazione:** P71, «della carestia, che era già cominciata»
- **Tipo e gravità:** FACT, P2, da aggiungere al registro
- **Prova:** il fatto è vero (Smil, sopra). Nel registro però C111 dà solo gli anni, 1959-61, e C182 lo dice nei limiti, senza una fonte. Certezza alta.
- **Che cosa crede il lettore:** il vero. La mancanza è solo nel registro.
- **Intervento minimo:** aggiungere al registro Vaclav Smil, «China's great famine: 40 years later», BMJ, 1999, https://pmc.ncbi.nlm.nih.gov/articles/PMC1127087/. Costo: una voce; il testo non cambia.
- **Esito:** (aperto)

### A-02 · C181 · manuscript_error · ADVISORY

- **Paragrafo e citazione:** P71, «e aggiunse che una parte toccava ad altri»
- **Tipo e gravità:** COPY, P3
- **Prova:** «una parte» si riferisce alla responsabilità, nominata all'inizio della frase. Ora in mezzo c'è anche l'inciso sulla carestia. Certezza alta sulla distanza, bassa sul fatto che qualcuno inciampi.
- **Che cosa crede il lettore:** per un momento può chiedersi: una parte di che cosa?
- **Intervento minimo:** «e aggiunse che una parte della colpa toccava ad altri». Costo: due parole. Si può anche lasciare com'è.
- **Esito:** (aperto)

## 5. Fonti

- **Aperte in questa sessione, nei passi che servivano:** la nota a Kamenev (inglese); il rapporto sullo Hunan nel testo del 1927 e nella versione delle *Opere scelte* (cinese, trascrizioni in rete); il discorso di Lushan (inglese); Marks, 1977; Smil, 1999.
- **Non aperte, e quindi non contate come verificate:** il testo cinese del discorso di Lushan; la stampa del 1927 del rapporto; il rapporto di Peng Pai, letto solo attraverso Marks; le fonti che danno per Peng Pai il 1924.
- **Bilancio:** nessuna fonte aperta smentisce un claim.

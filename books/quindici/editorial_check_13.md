# Controllo delle regressioni (passaggi reintegrati) — Capitolo 13

- **Esito:** `BLOCKING`
- **Rilievi bloccanti (P0):** 1 (B-01)
- **Note consultive (P1–P3):** 2 (A-01, A-02)
- **Claim del registro smentiti:** nessuno
- **Ambito:** il confronto parola per parola fra `.ralph/chapter_13/approved_text.md` e `chapter_13.md` mostra tre sole differenze, le tre frasi di `restored_13.yaml` (P05, P09, P66). Tutto il resto, note comprese, è identico al testo già controllato e non è stato riaperto. Le tre frasi sono state trattate come affermazioni nuove, con le fonti aperte in questa sessione. Vale il cancello più stretto dei capitoli delicati (REG-23, delegata dal coordinatore).

## 1. Rilievi bloccati

`locked_findings.json` ha `findings: []`: non c'è nessun rilievo da giudicare. Gli otto claim corretti in passato (C02, C09, C17, C22, C23, C26, C30, C31) toccano frasi rimaste identiche, tranne C31, che sta in P09: la sua frase («Andò avanti per cinque ore. Ne veniva un cucchiaino ogni due o tre minuti») è intatta accanto a quella reintegrata.

## 2. Le tre frasi reintegrate

| Paragrafo | Frase | Tipo | Esito |
|---|---|---|---|
| P05 | «Doveva fare caldo, e in un laboratorio di luglio…» | R | smentita dal registro meteorologico: B-01 |
| P09 | «Forse bastava il naso: l'ammoniaca sa di stalla chiusa…» | R dichiarata, più F sull'odore | regge: A-01 |
| P66 | «Costa molta energia, e una parte dell'azoto non si ferma nelle piante…» | F | regge: A-02 |

## 3. Rilievi bloccanti

### B-01 · C10 · manuscript_error · BLOCKING

- **Paragrafo e citazione:** P05, «Doveva fare caldo»
- **Tipo e gravità:** FACT, P0 (ricostruzione che contraddice ciò che si sa)
- **Problema:** il 2 luglio 1909 a Karlsruhe non faceva caldo. La frase deduce il tempo dal mese, e il mese inganna.
- **Prova:** serie giornaliera del Deutscher Wetterdienst, stazione 02522 Karlsruhe, file `tageswerte_KL_02522_18760101_20081031_hist.zip`, aperto e letto. Per il 2 luglio 1909: massima 14,0 °C, minima 11,0, media 12,1, cielo coperto (8 ottavi), umidità 93%. Il giorno prima la massima era stata di 14,5. La media delle massime di luglio, a Karlsruhe, fra il 1881 e il 1910 è 23,9: su 930 giorni di luglio di quei trent'anni solo 4 ebbero una massima di 14 gradi o meno.
- **Certezza:** alta sul tempo all'aperto. La massima del file va dalle 21:30 del giorno prima alle 21:30 del giorno stesso, quindi copre la prova. Nessuna fonte aperta dice che temperatura ci fosse dentro il laboratorio; ma la frase lega il caldo a luglio, non al forno.
- **Che cosa crede il lettore:** una giornata afosa, con gli ospiti ad aspettare nel caldo. Era una delle giornate di luglio più fredde di quei decenni. Il «doveva» avverte che è una deduzione, ma la deduzione porta dalla parte sbagliata. Il danno è circoscritto: non cambia persone, ordine degli eventi o responsabilità. Blocca perché la regola mette fra i P0 la ricostruzione che contraddice ciò che si sa, e perché il testo approvato non aveva questa frase.
- **Correzione minima:** «Faceva freddo, per essere luglio, e in un laboratorio non c'è molto da fare, per un ospite, se non guardare gli altri che lavorano.»
- **Costo:** si perde l'afa, resta l'attesa, che è il motivo per cui la frase è tornata; il dettaglio diventa attestato. Il dato va aggiunto al registro.
- **Esito:** aperto

## 4. Note consultive

### A-01 · C40 · ADVISORY

- **Paragrafo e citazione:** P09, «Forse bastava il naso»
- **Tipo e gravità:** FACT, P2 (solo da aggiungere al registro)
- **Prova:** Johnson, *Making Ammonia* (2022), cap. 12, p. 151, aperto: «Haber took a sample and demonstrated to the representatives from BASF: it was ammonia». Non dice come. Lo stesso libro ricorda che l'ammoniaca «is readily detectable by its smell». Certezza: alta sull'odore; il modo della dimostrazione resta ignoto.
- **Che cosa crede il lettore:** che non si sappia come Haber lo mostrò e che l'odore potesse bastare. È giusto. «Forse» dichiara l'ipotesi e nessun gesto è dato per avvenuto, quindi il cancello più stretto non è violato.
- **Intervento minimo:** nessuno sul testo; una voce nel registro sull'odore. Costo: nessuno.
- **Esito:** aperto

### A-02 · C16, C39 · ADVISORY

- **Paragrafo e citazione:** P66, «una parte dell'azoto non si ferma nelle piante»
- **Tipo e gravità:** FACT, P2 (solo da aggiungere al registro)
- **Prova:** sull'energia, Johnson 2022, p. 66, aperto: il processo «consumes 1–2% of the world's total energy production». Sulle perdite, il sommario per i decisori dello *European Nitrogen Assessment* (2011), §§ 17 e 21, aperto: ammoniaca e protossido di azoto dall'agricoltura vanno nell'aria, i nitrati nelle acque, con danni agli ecosistemi e alla salute. Certezza: alta. C16 riporta i costi delle perdite, ma non dice per esteso dove finisce l'azoto dei campi.
- **Che cosa crede il lettore:** che i concimi abbiano un costo in energia e in inquinamento. È vero, e «una parte» non promette una precisione che le fonti non hanno.
- **Intervento minimo:** nessuno sul testo; completare C16. Costo: nessuno.
- **Esito:** aperto

## 5. Fonti

- **Aperte in questa sessione:** serie giornaliera DWD di Karlsruhe con i suoi metadati; Johnson 2022 (PDF ad accesso libero su OAPEN), passi di cap. 12 e p. 66 e sull'odore; Smil, *Nature* 400 (1999), p. 415 (bullone, ore di ritardo, Bosch che riparte); sommario dello *European Nitrogen Assessment* 2011.
- **Non aperte:** la lettera di Haber alla BASF del 3 luglio 1909, nell'originale, e Smil, *Enriching the Earth* (2001), p. 81. Non servono a decidere nessuna delle tre frasi.
- **Bilancio:** nessuna fonte aperta smentisce il registro; una smentisce il testo reintegrato.

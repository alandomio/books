# Controllo delle regressioni — Capitolo 9: «Watt. Il condensatore separato»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1–P3):** 3 (`A-01` P2, `A-02` e `A-03` P3)
**Claim invalidati:** 0

## Rilievi chiusi in precedenza

`locked_findings.json` è vuoto: il testo approvato non aveva rilievi bloccanti, quindi non c'è nulla da dire mantenuto, tagliato o tornato indietro.

## Che cosa è cambiato e come l'ho controllato

Ho confrontato i due testi parola per parola. Dove è cambiata un'affermazione di fatto ho riaperto la fonte.

| Paragrafo | Cambiamento | Controllo | Esito |
|---|---|---|---|
| P04 | Ann non arriva più in groppa: «lì si spostava» così | Smiles, p. 235: «to go to some of the places we have been at» | Migliora (resta `A-02`) |
| P07, P77 | Nota spostata; «Con la data e il nome di Wilson la pubblicò Samuel Smiles» | Smiles, p. 236; Muirhead 1854, I, p. clxviii: stessa lettera, nome taciuto | Corretto |
| P09 | Dodici, diciotto, oltre trenta braccia | Smiles, pp. 242-243: 12, 18 e una frazione, poi 31 e 34 circa | Corretto, arrotondato |
| P15 | Spiegazione del condensatore: nella pentola calda rimane il vuoto | C22, C27 | Corretto e più chiaro |
| P23 | «Il cilindro che non perdeva vapore» | C35, solo registro: in Smiles non ho ritrovato il passo | Vedi `A-03` |
| P24 | Boswell a marzo, senza il giro della fabbrica | C20, solo registro | Taglio |
| P26, P27 | Il terzo del carbone risparmiato; i colpi si contavano, il carbone della macchina vecchia si calcolava | C05, C07, C09, solo registro | Coerente |
| P34 | Watt disegna «e intanto dubitava»: tolto il «siccome» | Smiles: spinta di Boulton nel 1781 e motivo della mancata causa; C21 per il dubbio del 1782 | Migliora |
| P42 | Il pensiero della morte è tornato al condizionale | Muirhead 1854, II, pp. 209-210: «perhaps, if other sentiments had not been stronger, should have thought of throwing off the mortal coil» | Corretto |
| P44 | Il carretto di Murdoch detto «un cavalluccio tutto suo» | Metafora del narratore | Nessun problema |
| P54, P55 | Frasi di passaggio riscritte | C56, C57, C94 | Nessun fatto cambiato |
| P57 | «Dopo il ritiro di Watt» | Senso identico a prima. Library of Birmingham: quasi duecento macchine; C80: spedizioni dal 1803 | Corretto |
| P59, P61, P72, P75 | Tolti giorno, luogo, oratori e altri dettagli | C53, C60, C70, C74 | Tagli che non ingannano |
| P69 | Utili «prima due terzi e un terzo, poi, su richiesta di Watt, a metà» | Smiles, p. 360, nota: «subsequently, at Watt's request, agreed to the profits being equally divided between them» | Corretto (vedi `A-01`) |
| P74 | «fa venire in mente altri lavori da darle» al posto di «la comprano tutti» | C72, C73 | Meno assoluto di prima |

Gli altri tagli (centocinquanta copiatrici, sconto alle miniere in perdita, «Non sembrava contarci», il motivo in più per non fare causa) non rendono fuorviante ciò che resta.

**Fonti aperte in questo controllo:** Smiles 1865; Muirhead 1854, volumi I e II; il PDF della Library of Birmingham sulla schiavitù negli archivi di Soho. Per il resto ho confrontato testo e registro senza riaprire le fonti. Le spedizioni dal 1803 (Mullen) non le ho rilette.

## Regressioni bloccanti

Nessuna.

## Note consultive

### A-01 · C82, C83 · dossier_misreading · ADVISORY
- **Dove:** P69, «prima due terzi e un terzo, poi, su richiesta di Watt, a metà»; P42, «Se altri sentimenti non fossero stati più forti, scriveva, forse avrebbe pensato anche di lasciare questa vita.»
- **Tipo e gravità:** FACT, P2.
- **Prova:** il capitolo è giusto, il registro è rimasto indietro. C82 riporta solo la divisione di partenza; C83 parla ancora di pensieri avuti, senza il condizionale. Certezza alta: ho riletto i due passi in Smiles e in Muirhead.
- **Il lettore crede** il vero.
- **Intervento minimo:** nessuno nel testo. Completare C82 con la nota di Smiles, p. 360, e C83 con il condizionale. **Costo:** nessuno.
- **Esito:** aperto.

### A-02 · C03 · manuscript_error · ADVISORY
- **Dove:** P04, «lì si spostava in groppa dietro di lui».
- **Tipo e gravità:** FACT, P3.
- **Prova:** Ann scrive «in some cases», per andare in alcuni posti. Certezza alta.
- **Il lettore crede** a un'abitudine più che a qualche gita. Non cambia nulla della storia.
- **Intervento minimo:** «che lì a volte si spostava in groppa dietro di lui». **Costo:** due parole. Si può lasciare com'è.
- **Esito:** aperto.

### A-03 · C35 · manuscript_error · ADVISORY
- **Dove:** P23, «Il cilindro che non perdeva vapore».
- **Tipo e gravità:** FACT, P3.
- **Prova:** il registro dice «abbastanza tondo», non a tenuta perfetta. Certezza media: non ho ritrovato il passo in Smiles. La frase richiama la macchina di prova che «perdeva vapore da ogni parte» e si capisce come contrasto.
- **Il lettore crede** a un cilindro perfetto. È una semplificazione che non inganna.
- **Intervento minimo:** «Il cilindro tondo, finalmente, lo fece John Wilkinson». **Costo:** si perde il richiamo diretto alla perdita di vapore. Si può lasciare com'è.
- **Esito:** aperto.

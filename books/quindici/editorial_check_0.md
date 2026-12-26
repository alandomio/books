# Controllo delle regressioni — Introduzione: «Il criterio»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1-P3):** 3 (`A-01`, `A-02`, `A-03`, tutte P2)
**Claim invalidati:** 0

## Oggetto del controllo

Il confronto parola per parola fra `.ralph/chapter_0/approved_text.md` e `chapter_0.md` mostra modifiche in undici paragrafi: `P06`, `P09`, `P12`, `P17`, `P18`, `P29`, `P30`, `P31`, `P32`, `P36` e la nota `P40`. Sono quelle elencate in `author_insertions_0.yaml`. Tutto il resto è identico al testo approvato.

## Rilievi chiusi in precedenza

`locked_findings.json` non contiene rilievi né claim invalidati: non c'è nulla da dire mantenuto, tagliato o tornato indietro.

## Le modifiche, una per una

| Paragrafo | Che cosa cambia | Claim | Esito |
|---|---|---|---|
| P06 | aggiunto «Se davvero quell'uomo ha bruciato un tempio per farsi nominare, non sarò io ad accontentarlo» | C06, C16 | Regge. «Se davvero» tiene il movente fra le tradizioni. Il nome non compare in nessun punto del testo. |
| P09 | aggiunto «Con i nomi quella città sapeva anche essere generosa»; tolti Proconneso ed Eraclea | C32, C33 | Regge. Vitruvio dà quattro marmi, due bastano. Il cambio di nome, *nomen mutaverunt*, è nello stesso passo e il testo lo racconta in P11. |
| P12 | gli architravi spiegati: «le pietre lunghe che vanno da una colonna all'altra» | C28 | Regge. La definizione è giusta; ruote e perni sono come in Vitruvio, X 2, 12. |
| P17 | tolta la polemica con Timeo; «un trattatello» → «chi ricorda» | C45, C46, C47, C49 | Regge. Il taglio non lascia niente di fuorviante, e «Può darsi» resta. |
| P18 | tolto «dice il trattatello»; «Firmò anche» → «Anche una donna di Sardi […] lasciò il suo nome su una pietra» | C48, C50 | Regge. Il testo non dice che la donna pagò il listino. Vedi `A-02`. |
| P29 | la confessione e la tortura; aggiunto «una confessione così vale quel che vale» | C07, C08, C81-C85 | Regge. Il dubbio è sul valore della prova: non dice che la confessione fosse falsa. Vedi `A-01`. |
| P30 | aggiunto «due vite troppo simili si tolgono la luce» | C75 | Regge. È un'immagine, e la sovrapposizione fra vite è fra i motivi del `PRD.md`, § 8. |
| P31 | tolta la spiegazione sui generali | C76 | Un taglio. Quello che resta è vero. |
| P32 | aggiunto «Qualcuna il nome l'ha lasciato lo stesso, e qui non c'è perché non l'ho scelta io» | C77, C78 | Regge. Tiene distinti chi ha lasciato tracce e chi è stato scelto. Il conto, undici in Europa e quattro in Asia, non è cambiato. |
| P36 | tolto «che non è una colonna ma» | C50 | Più esatto di prima: Hicks pensa che la donna avesse offerto anche la colonna. |
| P40 | il trattatello attribuito ad Aristotele passa in nota | C47, C48 | Regge. L'attribuzione tolta da P17 e P18 è qui. |

## Regressioni bloccanti

Nessuna.

## Note consultive

### A-01 · C08, C81, C83, C84 · manuscript_error · ADVISORY
- **Dove:** P29, «Che l'uomo confessò quella voglia di fama sotto tortura lo dice soltanto Valerio».
- **Tipo e gravità:** FACT, P2.
- **Prova:** la frase è vera se «soltanto» vale per la tortura. La confessione del movente, senza tortura, è anche in Solino (*sicut ipse fassus est*), in Girolamo e in Gregorio di Nissa. Il testo di prima separava le due cose: «della tortura parla soltanto lui». Certezza alta.
- **Il lettore crede** quasi sempre la cosa giusta. Qualcuno può capire che l'intera confessione stia solo in Valerio, e che quindi il movente dipenda tutto dalla tortura.
- **Intervento minimo:** «Che l'uomo confessò quella voglia di fama lo dicono in diversi, che la confessò sotto tortura soltanto Valerio, e una confessione così vale quel che vale.» **Costo:** la frase si allunga e perde un po' di secchezza. Si può lasciare com'è.
- **Esito:** aperto.

### A-02 · C48 · contested_interpretation · ADVISORY
- **Dove:** P18, «Per quelle nuove la città fissò una somma».
- **Tipo e gravità:** FACT, P2.
- **Prova:** il greco parla delle colonne «nel tempio» (τῶν ἐν τῷ νεῷ), senza una data e senza dire «nuove». Il legame con la ricostruzione è di Hicks, con un *Perhaps*, ed è probabile. «Nuove» c'era già nel testo approvato; è cambiato che la frase non dice più di chi è la notizia, e lo dice solo la nota. Certezza alta sul testo greco.
- **Il lettore crede** che la fonte stessa metta il listino dopo l'incendio. È probabile, non attestato.
- **Intervento minimo:** nessuno nel testo; nel C48, segnare che «nuove» è una deduzione. In alternativa: «Per le colonne del tempio la città fissò una somma». **Costo** dell'alternativa: si perde il contrasto fra vecchie e nuove.
- **Esito:** aperto.

### A-03 · C50 · dossier_misreading · ADVISORY
- **Dove:** solo nel registro delle prove; nel capitolo riguarda P36, «rimangono due lettere», che è giusto e non è cambiato.
- **Tipo e gravità:** FACT, P2.
- **Prova:** il C50 dice ancora «resta una lettera, una gamma». Hicks, pp. 173-174, ne descrive una seconda: dopo la gamma c'era una iota o una eta. Certezza alta sul numero, media su quale sia la seconda.
- **Il lettore crede** il vero. Il rischio è che una revisione futura, fidandosi del registro, rimetta l'errore nel testo.
- **Intervento minimo:** nel C50, «restano due lettere, una gamma e forse una iota o una eta». Il claim non è invalidato: donna, provenienza, dono e nome perduto sono confermati. **Costo:** nessuno.
- **Esito:** aperto; era già segnalato nel controllo precedente.

## Fonti: che cosa è stato aperto e che cosa no

- **Aperte per le frasi cambiate:** Valerio Massimo, VIII 14, ext. 5, e Solino, XL 2-5 (latino, thelatinlibrary.com); Vitruvio, X 2, 11-15 (latino, ed. Krohn, Perseus); Strabone, XIV 1, 22 (greco e inglese, Perseus); pseudo-Aristotele, *Economici*, II, 1349a (greco e inglese, Perseus; greco dell'ed. Susemihl, trascrizione di archive.org); Girolamo, *Contro Elvidio*, 18, e Gregorio di Nissa, *Contro Eunomio*, I 6 (solo inglese, newadvent.org); Hicks 1890, n. 519 (solo trascrizione automatica di archive.org, non l'immagine della pagina).
- **Non riaperte:** Karwiese e Borowitz (C85), Macrobio ed Eustazio (C81), Luciano, Eliano, Gellio, Plutarco e Cicerone (C08). Che la tortura non sia in questi testi qui poggia sul registro, non su una mia verifica.
- **Avvertenza:** durante il controllo ho letto anche `.ralph/chapter_0/passages/check.md`, la verifica dei singoli brani, che contiene già i punti di `A-01` e `A-02`. Li ho confrontati con le fonti elencate sopra.

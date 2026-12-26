# Controllo delle regressioni — Introduzione: «Il criterio»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1–P3):** 2 (`A-01` e `A-02`, P2)
**Claim invalidati:** 0

## Oggetto del controllo

Il confronto fra `.ralph/chapter_0/approved_text.md` e `chapter_0.md` mostra ritocchi in dieci paragrafi: `P17`, `P18`, `P22`, `P29`, `P30`, `P31`, `P32`, `P36`, `P37` e la nota in `P41`. Il resto è identico al testo approvato e non è stato ricontrollato.

## Rilievi chiusi in precedenza

`locked_findings.json` non contiene rilievi né claim invalidati: non c'è nulla da dire mantenuto, tagliato o tornato indietro.

## I ritocchi, uno per uno

| Paragrafo | Che cosa cambia | Claim | Esito |
|---|---|---|---|
| P17 | «le due storie» → «il dono e la legge» | C45, C47, C49 | Regge. L'accostamento resta un'ipotesi: «Può darsi». Hicks, p. 174, lo propone con un «Perhaps». |
| P18 | «Fra quelli che firmarono ci fu» → «Firmò anche» | C48, C50 | Regge. Che la donna abbia pagato il listino non è detto. |
| P22 | «Il denaro del re… il nome no» → «Il denaro… il nome del re no» | C55 | Più esatto di prima. In Arriano, I 17, Alessandro ordina agli Efesini di versare ad Artemide il tributo che davano ai Persiani: non paga lui. |
| P29 | «rivelò di volere la fama sotto tortura» → «quella voglia di fama, la rivelò sotto tortura» | C07, C08 | Regge, e cade un'ambiguità. Valerio, VIII 14, ext. 5: *quem quidem mentis furorem eculeo inpositus detexit*. |
| P30 | «che cosa è successo dopo ciascuna» → «che cosa ha messo in moto ciascuna di loro, che lo volesse o no» | C75, C78 | Regge. Il contributo causale resta distinto dall'intenzione e dal merito, come chiede il `PRD.md`, § 7. Resta anche l'altro criterio, i vicini. |
| P31 | aggiunto «dopo di lui e a modo loro» | C76 | Regge. Dà ai generali la loro parte. |
| P32 | aggiunto «prima ancora che qualcuno scegliesse» | C78 | Regge. Distingue chi ha lasciato tracce da chi è stato scelto. |
| P36 | «una lettera, una gamma» → «due lettere»; «una soglia» → «non è una colonna ma una soglia» | C50 | Le due lettere sono confermate, contro il registro (`A-02`). Sulla colonna vedi `A-01`. |
| P37 | tolto «a pagamento» | C48, C50 | Più esatto di prima: che la donna avesse pagato per l'iscrizione non è attestato. |
| P41 | «fu pubblicata da» → «si legge in» | C50 | Più esatto di prima. Hicks stesso rimanda a Röhl, 1876, e a Wood. |

### Le due lettere di P36
È il solo punto in cui il testo nuovo contraddice il registro delle prove, e ha ragione il testo.
- **Hicks, 1890, n. 519 a, pp. 173-174,** visto in immagine: nel disegno del primo frammento c'è una gamma seguita dalla parte alta di un'asta. Il commento dice: «The letter following Γ was either I or H».
- **Wood, 1877, iscrizioni del tempio, n. 17:** la trascrizione automatica dà due segni prima di «di Sardi».
- **Certezza** alta sul numero, media su quale sia la seconda lettera. Il capitolo non la nomina.

## Regressioni bloccanti

Nessuna.

## Note consultive

### A-01 · C50 · contested_interpretation · ADVISORY
- **Dove:** P36, «che non è una colonna ma una soglia».
- **Tipo e gravità:** FACT, P2.
- **Prova:** la dedica nomina solo la soglia, quindi la frase è vera di ciò che si legge. Hicks, p. 174, pensa però che la donna abbia offerto anche la colonna: «appears to have presented not only the column which bore her name, but also the marble step». Certezza alta su ciò che dice Hicks; la sua è una congettura.
- **Il lettore crede** che la colonna sia esclusa. La pietra non lo dice.
- **Intervento minimo:** «Si legge il dono, una soglia, la pietra su cui si mette il piede per entrare.» **Costo:** si perde il contrasto con le colonne del listino, che aiuta chi legge. Si può lasciare com'è.
- **Esito:** aperto.

### A-02 · C50 · dossier_misreading · ADVISORY
- **Dove:** solo nel registro delle prove; nel capitolo riguarda P36, «rimangono due lettere».
- **Tipo e gravità:** FACT, P2.
- **Prova:** il C50 dice ancora «resta una lettera, una gamma»; Hicks ne descrive due. Certezza alta.
- **Il lettore crede** il vero. Il rischio è che una revisione futura, fidandosi del registro, rimetta l'errore nel testo.
- **Intervento minimo:** nessuno nel testo. Nel C50, «restano due lettere, una gamma e forse una iota o una eta». Il claim non è invalidato: donna, provenienza, dono e nome perduto sono confermati. **Costo:** nessuno.
- **Esito:** aperto.

## Fonti: che cosa è stato aperto e che cosa no

- **Aperte:** Hicks 1890, pp. 173-174 (immagini e trascrizione di archive.org); Wood 1877, n. 17 (sola trascrizione automatica); Arriano, I 17 (inglese, Wikisource); Valerio Massimo, VIII 14, ext. 5 (latino, thelatinlibrary.com); Strabone, XIV 1, 22 (inglese Jones, Perseus).
- **Non aperta:** *Die Inschriften von Ephesos*, n. 1519. La copia di PHI su web.archive.org non ha risposto. La revisione avversaria la cita per le due lettere; qui non conta come verifica.
- **Non riaperto:** lo pseudo-Aristotele degli *Economici*, letto solo nel greco citato da Hicks. Le frasi che ne dipendono non sono cambiate.
- **Avvertenza:** ho letto `adversarial_review_0.md` durante il controllo, e il rilievo sulle due lettere era già lì. La lettura di Hicks l'ho rifatta sull'immagine della pagina.

# Controllo delle regressioni — Capitolo 10: «Napoleone. Il codice e la guerra»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1–P3):** 3 (`A-01`, `A-02` e `A-03`, tutte P2 e tutte sul registro delle prove)
**Claim invalidati:** 0

## Oggetto del controllo

Il confronto parola per parola fra `.ralph/chapter_10/approved_text.md` e `chapter_10.md` mostra quattro sole differenze, in `P10`, `P17`, `P39` e `P62`. Sono i quattro passaggi di `restored_10.yaml`; il resto, note comprese, è identico. Li ho controllati come affermazioni nuove, con la fonte aperta.

## Rilievi chiusi in precedenza

`locked_findings.json` non contiene rilievi: non c'è nulla da dire mantenuto, tagliato o tornato indietro. Il file elenca C28 fra i claim corretti nel registro; il P13, che lo usa, è identico al testo approvato.

## I quattro passaggi tornati

### P10 · C100 · F · confermato

«C'era stato un gruppo di politici in cerca di un generale per un colpo di Stato; quello a cui avevano pensato era morto, Bonaparte era appena tornato dall'Egitto, e il colpo riuscì così bene che i politici si ritrovarono un padrone.»

- **Bainville, *Le Dix-huit Brumaire*, cap. I e II** (Project Gutenberg 65213): Sieyès «avait choisi Joubert», che a Novi trovò «la défaite et la mort»; Bonaparte sbarca a Fréjus il 9 ottobre 1799, un mese esatto prima del colpo.
- **Wikipedia francese, «Coup d'État du 18 Brumaire»:** stessa successione, Joubert prima scelta, morto a Novi, poi Bonaparte.
- **Riscontro:** persone, ordine e tempi sono esatti. Dopo Joubert, Sieyès pensò anche a Moreau: tacerlo è una semplificazione, non un errore. «C'era stato» rimette il colpo prima dei «cinque anni dopo» e chiude il rilievo `A-01` del controllo precedente.

### P17 · C25, C103 · F · confermato

«Si votò: parità. Il Primo console fece rivotare, e passò l'altro.»

- **Fenet, IX, p. 312** (trascrizione di archive.org): «La priorité est mise aux voix. Il y a partage. Le Premier Consul fait une seconde épreuve, et le projet de M. Boulay obtient la priorité.» Poche righe prima, Regnaud dice che il progetto di Berlier «organise le système proposé par le Premier Consul».
- **Riscontro:** la frase segue il verbale passo per passo. Il testo non dice come votò lui, e non lo dice nemmeno il verbale. Chiude il rilievo `A-03` del controllo precedente.

### P39 · C53 · I, battuta del narratore · nessun problema

«I fratelli di solito si scambiano confidenze peggiori, ma raramente le mettono in archivio.»

- **Correspondance, XII, n. 10314, 5 giugno 1806:** la lettera a Giuseppe c'è, con la frase citata subito prima, e in calce porta la provenienza «Archives de l'Empire».
- **Riscontro:** la battuta non aggiunge fatti, e la parola «archivio» regge anche alla lettera.

### P62 · C75 · R, congettura dichiarata dal futuro · nessun problema

«Avranno imparato la cerimonia a memoria.»

- **Galicia, histoire-genealogie.com:** sette matrimoni l'11 marzo 1814, tutti «en présence de Bernard Fouga, Benoît Carrère, Barthélémy Vidalon et Pascal Marsan».
- **Riscontro:** «avranno» la presenta come supposizione. L'ironia tocca i quattro testimoni, non gli sposi costretti, che arrivano più avanti (P64 e P65).

## Regressioni bloccanti

Nessuna.

## Note consultive

Nessuna chiede di cambiare il capitolo.

### A-01 · C100 · inadequate_source · ADVISORY
- **Dove:** solo nel registro; nel capitolo riguarda P10, «quello a cui avevano pensato era morto».
- **Tipo e gravità:** FACT, P2.
- **Prova:** C100 poggia su una sola voce enciclopedica, Universalis, che si scarica senza testo leggibile. Il contenuto del claim è giusto: lo conferma Bainville. Certezza alta.
- **Il lettore crede** il vero.
- **Intervento minimo:** nessuno nel testo. Aggiungere Bainville a C100 e aggiornare «da lasciare fuori, salvo una mezza frase», ora che la mezza frase è nel capitolo. **Costo:** nessuno.
- **Esito:** aperto.

### A-02 · C113 · dossier_misreading · ADVISORY
- **Dove:** solo nel registro; nel capitolo riguarda P60, «più di un milione di uomini».
- **Tipo e gravità:** FACT, P2. Riportata dal controllo precedente (lì `A-02`): il registro non è stato corretto.
- **Prova:** C113 elenca tre leve, per 810.000 uomini, e gli manca quella di 300.000 del 15 novembre 1813, che sta nella stessa fonte, Pigeard. L'ha letta il controllo precedente; in questo non l'ho riaperta. Certezza alta.
- **Il lettore crede** il vero: il capitolo è giusto.
- **Intervento minimo:** nessuno nel testo. Aggiungere a C113 il senatoconsulto del 15 novembre. **Costo:** nessuno.
- **Esito:** aperto.

### A-03 · C76 · dossier_misreading · ADVISORY
- **Dove:** solo nel registro; nel capitolo riguarda P64, «a botte».
- **Tipo e gravità:** FACT, P2. Riportata dal controllo precedente (lì `A-05`): il registro non è stato corretto.
- **Prova:** C76 dice «bastonato». In Galicia, riletto adesso, il padre minaccia con il bastone e colpisce «à coups de poings et à coups de pieds». Certezza alta.
- **Il lettore crede** il vero: il capitolo è giusto.
- **Intervento minimo:** nessuno nel testo. Correggere «bastonato» in C76. **Costo:** nessuno.
- **Esito:** aperto.

## Fonti: che cosa è stato aperto e che cosa no

- **Aperte:** Fenet, IX, e Correspondance, XII (trascrizioni automatiche di archive.org); Galicia; Bainville; Wikipedia francese, voci su Joubert e sul 18 brumaio.
- **Non leggibile:** Universalis, «Dix-huit brumaire an VIII», la fonte di C100: la pagina risponde ma arriva senza testo. Non conta come verifica.
- Il resto del capitolo, identico al testo approvato, non è stato ricontrollato.

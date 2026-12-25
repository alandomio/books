# Controllo delle regressioni — Capitolo 10: «Napoleone. Il codice e la guerra»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1–P3):** 5 (`A-01` e `A-02` P2; `A-03`, `A-04` e `A-05` P3)
**Claim invalidati:** 0

## Rilievi chiusi in precedenza

`locked_findings.json` non contiene rilievi: non c'è nulla da dire mantenuto, tagliato o tornato indietro. Il file elenca C28 fra i claim corretti nel registro. Il P13, che lo usa, è identico al testo approvato.

## Che cosa è cambiato e come l'ho controllato

Ho confrontato i due testi parola per parola, note comprese. Le note sono identiche. Dove è cambiata un'affermazione di fatto ho riaperto la fonte, salvo dove la tabella dice «solo registro».

| Paragrafo | Cambiamento | Controllo | Esito |
|---|---|---|---|
| P10 | Tolti il generale morto e il ritorno dall'Egitto | C100, solo registro | Taglio che non inganna (vedi `A-01`) |
| P12 | Il bracciolo «già allora» si preoccupava | Battuta del narratore, con «immagino» | Nessun problema |
| P14 | La sposa doveva «promettere», non più «dire» la formula | C19, solo registro: la formula la pronuncia l'ufficiale e contiene la promessa di lei | Migliora |
| P17 | «Si votò due volte, e passò l'altro» | Fenet, IX, p. 312: parità, seconda prova, passa il progetto di Boulay | Corretto (vedi `A-03`) |
| P21 | Il Codice passa dal Consiglio di Stato alle assemblee; «Senza di loro» al posto di «Dopo» | C32, solo registro | Corretto (vedi `A-04`) |
| P26 | «Nel 1789 c'era la schiavitù. Il testo non la nominava» | C36, solo registro | Stesso senso, più chiaro |
| P40 | «Lui lo riteneva utile, scrisse a Giuseppe» | Correspondance, XII, n. 10314: «cependant je le crois utile» | Corretto |
| P41 | Murat «il divorzio lo tolse davvero» | Correspondance, XVIII, n. 14519, per la risposta di Napoleone; C57, solo registro, per la promulgazione | Corretto |
| P43 | Tolti il nome del podestà e l'età della sposa | C60, solo registro | Taglio che non inganna |
| P44, P45 | Un paragrafo diviso in due | — | Nessun fatto cambiato |
| P60 | «Più di un milione di uomini» al posto di ottocentomila | Pigeard: 350.000 (11 gennaio 1813), 180.000 (3 aprile), 280.000 (9 ottobre), 300.000 (15 novembre). Somma: 1.110.000 | Corretto, e meglio di prima (vedi `A-02`) |
| P62 | Della leva in massa «si seppe» | Galicia: la lettera del 5 marzo 1814 è per il cantone di Nestier; che la notizia arrivasse ad Aulon lo deduce l'autore | Migliora |
| P64 | «A botte» al posto di «a bastonate» | Galicia: pugni e calci; con il bastone il padre minacciava | Migliora (vedi `A-05`) |
| P65 | «Nell'estate del 1813» | Galicia: 13 agosto 1813 | Corretto |
| P67 | Cifre arrotondate: «quasi un milione», «centinaia di migliaia», «una parte, forse» | C84, solo registro: fra 900.000 e un milione; 706.000 sorti ignote | Corretto |
| P67, P68 | Tolti l'inchiesta e l'anno d'attesa; «almeno altri trenta» | Codice civile, artt. 115, 116, 119, 129 e 139 | Corretto: «almeno» copre l'anno tolto |
| P70, P73 | Frasi di passaggio riscritte; la riga aggiunta «riguardava la notte di Vincennes» | C52 e C118, solo registro | Nessun fatto cambiato |

**Fonti riaperte in questo controllo:** Pigeard su napoleon.org; Galicia su histoire-genealogie.com; Correspondance de Napoléon, voll. XII e XVIII, e Fenet, vol. IX, nelle trascrizioni automatiche di archive.org; Codice civile del 1804, libro I, titolo IV, su Wikisource. Le altre non le ho rilette.

## Regressioni bloccanti

Nessuna.

## Note consultive

### A-01 · C100 · manuscript_error · ADVISORY
- **Dove:** P10, «Un gruppo di politici cercava un generale per un colpo di Stato».
- **Tipo e gravità:** STRUCTURE, P2.
- **Prova:** il colpo di Stato è del 1799, due anni prima del momento in cui comincia il paragrafo. Il testo approvato lo diceva con «C'era stato». Certezza alta.
- **Il lettore crede**, per un attimo, che il colpo avvenga cinque anni dopo le nozze. Deve anche capire da solo che il generale scelto era lui.
- **Intervento minimo:** «Un gruppo di politici aveva cercato un generale per un colpo di Stato, aveva trovato lui, e il colpo riuscì così bene che i politici si ritrovarono un padrone.» **Costo:** quattro parole.
- **Esito:** aperto.

### A-02 · C113 · dossier_misreading · ADVISORY
- **Dove:** P60, «In un anno il Senato mise a disposizione più di un milione di uomini».
- **Tipo e gravità:** FACT, P2.
- **Prova:** il capitolo è giusto, il registro è incompleto. C113 si ferma al 9 ottobre 1813 e somma 810.000 uomini. La stessa fonte, Pigeard, aggiunge i 300.000 del 15 novembre. Certezza alta.
- **Il lettore crede** il vero.
- **Intervento minimo:** nessuno nel testo. Aggiungere a C113 il senatoconsulto del 15 novembre. **Costo:** nessuno.
- **Esito:** aperto.

### A-03 · C25 · manuscript_error · ADVISORY
- **Dove:** P17, «Si votò due volte, e passò l'altro.»
- **Tipo e gravità:** FACT, P3.
- **Prova:** Fenet, p. 312: il primo voto finì in parità e il secondo lo volle il Primo console. Certezza alta.
- **Il lettore crede** il vero, ma non sa perché si votò due volte.
- **Intervento minimo:** «Si votò: parità. Si rivotò, e passò l'altro.» **Costo:** due parole. Si può lasciare com'è.
- **Esito:** aperto.

### A-04 · C32 · manuscript_error · ADVISORY
- **Dove:** P21, «Senza di loro il Codice passò a larga maggioranza.»
- **Tipo e gravità:** CAUSALITY, P3.
- **Prova:** il registro dà una successione: prima l'epurazione, poi la larga maggioranza. Certezza media: non ho riaperto le fonti di C32.
- **Il lettore crede** che i venti usciti fossero l'ostacolo. È plausibile, e la frase non dice che fossero il solo.
- **Intervento minimo:** tornare a «Dopo, il Codice passò a larga maggioranza.» **Costo:** si perde il legame con la frase prima. Si può lasciare com'è.
- **Esito:** aperto.

### A-05 · C76 · dossier_misreading · ADVISORY
- **Dove:** P64, «ce l'aveva trascinato suo padre, a botte».
- **Tipo e gravità:** FACT, P3.
- **Prova:** il capitolo è giusto, il registro no. C76 dice «bastonato». Nelle carte citate da Galicia il padre colpisce con pugni e calci, e con il bastone minaccia. Certezza alta.
- **Il lettore crede** il vero.
- **Intervento minimo:** nessuno nel testo. Correggere «bastonato» in C76. **Costo:** nessuno.
- **Esito:** aperto.

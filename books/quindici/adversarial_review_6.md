# Revisione avversariale: capitolo 6, «Gutenberg. Il debitore di Magonza»

**Esito:** `PASS`
**Rilievi:** 0 BLOCKING (P0), 9 ADVISORY (1 P1, 6 P2, 2 P3)
**Claim invalidati:** nessuno

Questa revisione riguarda il testo attuale (paragrafi P01-P77) e sostituisce la precedente.

## Che cosa è stato aperto

**Karl Schorbach, *Die urkundlichen Nachrichten über Johann Gutenberg* (1900), testi originali tedeschi e latini, su Internet Archive (`festschriftzumfu00hart_0`).** È la fonte più vicina ai documenti: qui la precedente revisione si era fermata alle traduzioni.
- **Atto Helmasperger, trascrizione integrale (C05, C06).** Regge tutta la scena P38-P48: Jacob Fust che parla per il fratello, i frati da non disturbare, l'ex parroco («etwan pffarrer») e i due lavoranti mandati «zu hören vnd zu sehen», l'attesa fino a mezzogiorno («gewartet het vnd noch wartet»), le due versioni sul denaro, il giudizio, il giuramento sui 1.550 fiorini. La negazione che De Vinne perde («das nit uff vnser beder werck gangen ist») c'è, e il capitolo la rispetta.
- **Processo Dritzehn (C03).** Reggono i quattro pezzi, Sahspach a Santo Stefano, le forme, le pere, il vino, l'anello, la malattia, la clausola sugli eredi, i 410 fiorini, la sentenza e i quindici fiorini. Due dettagli presi dalla traduzione di De Vinne no: A-03 e A-04.
- **Conti di San Tommaso (C02).** Vedi A-01.
- **Nomina del 1465 e ricevuta di Humery (C10, C11).** Reggono il divieto di vendere e di regalare, l'impegno a stampare solo a Magonza e la preferenza a un compratore di Magonza a parità di offerta. Schorbach dice Humery «Stadtjurist», sindaco e cancelliere del consiglio: «giurista» e «cancelliere» (P70, P72) sono giusti.

**De Vinne, *The Invention of Printing* (1876), testo integrale su Internet Archive.** Pp. 378-389, 426-428, 438-443, 455-459, 474-477, 330-332, la nota su Keffer e il libro in pegno (C02, C03, C06, C08, C09, C10, C11, C21, C29).

**Altre fonti aperte:**
- John Rylands Library, traduzione inglese di Eric White (2025) della lettera di Piccolomini, dall'edizione Davies (C07): Bibbie intere non viste, quaderni nitidi e senza errori, leggibili «senza occhiali».
- regionalgeschichte.net: Humery giurista e sindaco di Magonza (C11).
- Wikipedia tedesca, *Mainzer Stiftsfehde*: Diether deposto il 21 agosto 1461; Fust e Schöffer stampano per entrambi (P54). Dà 400 morti dove Schaab, in De Vinne, ne dà circa 500: «circa cinquecento» può restare.
- Princeton, le indulgenze di Cipro (C17); HistoryofInformation, la supplica del 1472 e i 12.475 volumi (C21); schede su *Jikji* (C18), Pfister e Zainer (C21).

## Non accessibile, quindi non verificato
- **C07:** testo latino completo della lettera di Piccolomini. Vista la traduzione, con un'omissione.
- **C21:** testo latino della supplica del 1472. Verificati la richiesta e i numeri, non la frase sulla casa piena di fogli.
- **C15, C19:** studi integrali sulle matrici e sulle filigrane. Il capitolo non vi si appoggia.

Non riaperti: C01, C04, C12, C13, C14, C16, C20, C22-C28.

## Rilievi BLOCKING

Nessuno.

## Rilievi ADVISORY

### A-01 | FACT | P1 | `manuscript_error` (C02)
- **Dove:** P21, «poi per quattro anni e mezzo non lo segnò più nessuno»
- **Prova:** i conti del Capitolo di San Tommaso a Strasburgo segnano il suo nome proprio in quegli anni: «Johannes Gütenberg dat iiij libras» nel 1444/45, e di nuovo nel 1445/46 (Schorbach, Nr. XVII, pp. 246-247). Pagava gli interessi di un prestito; se di persona, non si sa. **Certezza:** alta.
- **Effetto sul lettore:** crede a un silenzio totale delle carte. Quello che manca è solo il luogo in cui stava.
- **Intervento minimo:** «per quattro anni e mezzo non lo segnò più nessuno» → «per quattro anni e mezzo non si sa più dove stesse». **Costo:** si perde la ripresa di «segnò»; la battuta che segue resta intatta.
- **Esito:** aperto

### A-02 | FACT | P2 | `manuscript_error` (C21)
- **Dove:** P71, «Quell'anno si stampava a Strasburgo, a Bamberga, a Colonia.»
- **Prova:** il tipografo di Bamberga, Albrecht Pfister, era morto prima del 13 aprile 1466. Per il 1468 non è emersa nessuna stampa in città. **Certezza:** alta sulla morte di Pfister, media sul vuoto.
- **Effetto sul lettore:** crede attiva un'officina che con ogni probabilità era chiusa. Il senso della frase non cambia.
- **Intervento minimo:** «a Bamberga» → «ad Augusta», dove nel 1468 esce il primo libro di Günther Zainer. **Costo:** nessuno.
- **Esito:** aperto

### A-03 | FACT | P2 | `inadequate_source` (C03)
- **Dove:** P18, «Negli ultimi due o tre anni, disse, aveva guadagnato da Gutenberg un centinaio di fiorini»
- **Prova:** il verbale dice «vor dryen joren oder dobij», tre anni prima o giù di lì, cioè verso il 1436 (Schorbach, p. 204 e commento). «Within the past two or three years» è della traduzione di De Vinne. **Certezza:** alta.
- **Effetto sul lettore:** pensa a un lavoro continuato e recente; la parola «stampare» risale invece a prima degli specchi rinviati.
- **Intervento minimo:** «Negli ultimi due o tre anni, disse, aveva guadagnato» → «Tre anni prima, disse, o giù di lì, aveva guadagnato». **Costo:** nessuno.
- **Esito:** aperto

### A-04 | FACT | P2 | `inadequate_source` (C03)
- **Dove:** P03, «Lo avevano fermato sulla piazza del mercato»
- **Prova:** Sahspach depone che Heilmann andò da lui «inn Kremer gasse», la via dei merciai, dove secondo Schorbach abitava. «Market square» è di De Vinne. **Certezza:** alta.
- **Effetto sul lettore:** nessuna conseguenza sulla storia; vede un luogo sbagliato.
- **Intervento minimo:** «sulla piazza del mercato» → «nella via dei merciai». **Costo:** nessuno.
- **Esito:** aperto

### A-05 | FACT | P2 | `contested_interpretation` (C07)
- **Dove:** P37, «L'uomo che lo mostrava, nella lettera, è un «uomo mirabile».»
- **Prova:** nella traduzione aperta la lettera dice soltanto che quell'uomo fu visto a Francoforte. Che mostrasse o vendesse i fascicoli è la lettura corrente degli studiosi, ed è ragionevole. **Certezza:** alta sul testo letto, che ha un'omissione.
- **Effetto sul lettore:** prende per detto dalla lettera un collegamento degli studiosi.
- **Intervento minimo:** «L'uomo che lo mostrava» → «L'uomo visto a Francoforte». **Costo:** si perde un poco il gioco fra mostrare e nascondere; si può anche lasciare.
- **Esito:** aperto

### A-06 | FACT | P2 | `manuscript_error` (C07)
- **Dove:** P54, «Il vescovo che leggeva senza occhiali era diventato papa»
- **Prova:** nella lettera, e in P35, chi potrebbe leggere senza occhiali è il cardinale Carvajal. **Certezza:** alta.
- **Effetto sul lettore:** per un attimo scambia i due, oppure crede che la frase sugli occhiali riguardasse Piccolomini.
- **Intervento minimo:** «Il vescovo che leggeva senza occhiali» → «Il vescovo degli occhiali». **Costo:** nessuno, il richiamo resta.
- **Esito:** aperto

### A-07 | FACT | P2 | `inadequate_source` (C09, C17, C21)
- **Dove:** P54, «Li stampavano Fust e Schöffer. Per tutti e due.»; P57, il libro in pegno; P33, lo spazio bianco; P58, «piena di fogli stampati»
- **Prova:** i primi tre reggono sulle fonti aperte, ma non sono nel registro. Il quarto è coerente con la supplica, di cui non ho visto le parole.
- **Effetto sul lettore:** nessuno.
- **Intervento minimo:** nessuna modifica al testo; aggiungere i quattro dettagli al registro. **Costo:** nessuno per la prosa.
- **Esito:** aperto

### A-08 | FACT | P3 | `manuscript_error` (C08)
- **Dove:** P51, «Nella stessa riga in cui spiegavano al mondo la meraviglia»
- **Prova:** il refuso è nella prima riga del colophon, l'invenzione è spiegata poco dopo (De Vinne, pp. 455-459). **Certezza:** alta.
- **Effetto sul lettore:** quasi nullo; la battuta sul refuso nella firma resta vera.
- **Intervento minimo:** «Nella stessa riga» → «Nelle stesse righe». **Costo:** nessuno.
- **Esito:** aperto

### A-09 | FACT | P3 | `manuscript_error` (C03)
- **Dove:** P07, «Li aveva già cercati il fratello del morto, senza trovarli.»
- **Prova:** Claus Dritzehn cercò i pezzi senza trovarli; Sahspach andò a Santo Stefano. Nessuna deposizione dice chi andò per primo (Schorbach, pp. 196-197). **Certezza:** alta sul silenzio dei verbali.
- **Effetto sul lettore:** riceve un ordine che le fonti non danno, senza conseguenze.
- **Intervento minimo:** «Li aveva già cercati» → «Li cercò anche». **Costo:** minimo.
- **Esito:** aperto

## Una nota che non è un rilievo
I verbali non concordano fra loro sui giorni: Dritzehn si sarebbe messo a letto a San Giovanni (27 dicembre), ma Sahspach dice di essere andato a cercare i pezzi, a socio già morto, a Santo Stefano (26 dicembre). «A Natale si mise a letto» (P16) è la soluzione giusta e non va precisata.

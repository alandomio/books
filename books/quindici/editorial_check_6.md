# Controllo delle regressioni (passaggio editoriale): capitolo 6, «Gutenberg. Il debitore di Magonza»

**Verdetto:** `PASS`
**Rilievi:** 0 BLOCKING (P0), 2 ADVISORY (1 P2, 1 P3)
**Claim invalidati:** nessuno

Questo controllo riguarda il testo attuale (P01-P77) e sostituisce il precedente.

## Rilievi chiusi (`locked_findings.json`)

L'elenco è vuoto: nessun rilievo da giudicare kept, cut o regressed. Il file ricorda però dieci claim un tempo invalidati e poi corretti nel registro (C02, C03, C06, C16, C17, C18, C19, C22, C25, C29). Il nuovo testo non riporta nessuno di quegli errori.

## Che cosa è cambiato

Venti paragrafi su 77. Gli altri 57, note comprese, sono identici al testo approvato e non sono stati riaperti.

| Paragrafo | Cambiamento | Esito |
|---|---|---|
| P03 | «sulla piazza del mercato» → «nella via dei merciai» | Più esatto: «inn Kremer gaffe» (Schorbach) |
| P04 | Le forme separate dai quattro pezzi | Regge; vedi A-02 |
| P07 | «Li aveva già cercati» → «Li cercò anche» | Più esatto: i verbali non dicono chi andò per primo |
| P12 | Tolti i 310 fiorini | Taglio; «rinunciò alla somma» si capisce ancora |
| P13 | «Gutenberg trattava. Dritzehn ci credeva.» | Interpretazione, coerente con C03 |
| P18 | «Tre anni prima, disse, o giù di lì» | Più esatto: «vor dryen joren oder dobij» (Schorbach, p. 204) |
| P21 | «non si sa più dove stesse» | Più esatto: i conti di San Tommaso lo nominano nel 1444/45 e nel 1445/46, ma il luogo resta ignoto |
| P24 | «Infila il rame» | Chiarimento, giusto per C13 |
| P25 | Composizione, inchiostro, stampa e riuso | Giusto; «cento volte» si legge come numero tondo |
| P27 | Tolti Wang Jie, i seicento anni e Cheongju | Taglio; date, materiali e ordine sono quelli di C18 |
| P46 | «Non è la somma da restituire: per sapere quella, bisogna prima fare i conti.» | Giusto per C06: si restituisce ciò che il rendiconto mostra non speso nell'opera comune |
| P48 | L'atto «non dice come finirono i conti» | Giusto, e coerente con la nota 4 |
| P51 | «Nella stessa riga» → «Nelle stesse righe» | Più esatto |
| P53 | «senza di lui» → «senza il suo nome»; «un orafo qualunque» | Più prudente e d'accordo con P52; l'ipotesi resta dichiarata |
| P54 | «Piccolomini, il vescovo dei fascicoli»; «Diether» senza cognome | Toglie lo scambio con il cardinale Carvajal |
| P59 | Tolte quattro città; resta Westminster | Taglio; «più di duecento città» regge su C22 |
| P62 | «una leggenda con un inventore tutto loro»; tolto il giuramento | La tradizione è più dichiarata di prima; il resto segue Junius in De Vinne |
| P63 | Tolti Thorvaldsen e la frase sui libri senza nome | Taglio; che nessuno ne conoscesse la faccia è coerente con C12 |
| P64 | «il saccheggio è di due anni fa» | Giusto: ottobre 1462, gennaio 1465 |
| P71 | Tolte Strasburgo, Bamberga e Colonia | Taglio; elimina il dubbio su Bamberga nel 1468 |

## Fonti aperte per le frasi cambiate

- **Karl Schorbach, *Die urkundlichen Nachrichten über Johann Gutenberg* (1900), testo su Internet Archive:** deposizioni di Schultheiss, Sahspach, Anton Heilmann e Dünne (C03); conti di San Tommaso e commento sugli anni 1445-47 (C02); nell'atto Helmasperger, il giuramento con la negazione «das nit uff vnfer beder werck gangen ift» (C06).
- **De Vinne, *The Invention of Printing* (1876), testo su Internet Archive:** il racconto di Junius su Coster, con la corteccia di faggio, i nipoti, la notte di Natale, il lavorante John e i fiaschi (C29).
- **Solo sul registro e sul dossier, senza riaprire la fonte:** C08, C12, C13, C18, C21, C22. Qui i cambiamenti sono tagli o precisazioni di parole.

## Rilievi BLOCKING

Nessuno.

## Rilievi ADVISORY

### A-01 | FACT | P2 | `inadequate_source` (C03)
- **Dove:** P03, «nella via dei merciai»; P18, «Tre anni prima, disse, o giù di lì»
- **Prova:** i due dettagli sono giusti sull'originale tedesco, ma C03 non li contiene. **Certezza:** alta.
- **Effetto sul lettore:** nessuno.
- **Intervento minimo:** nessuna modifica al testo; aggiungere i due dettagli a C03, con rimando a Schorbach. **Costo:** nessuno per la prosa.
- **Esito:** aperto

### A-02 | FACT | P3 | `contested_interpretation` (C03)
- **Dove:** P04, «Le forme, che erano un'altra faccenda»
- **Prova:** i verbali tengono distinti i due episodi: le forme ritirate poco prima di Natale, i quattro pezzi cercati dopo la morte di Dritzehn. Che cosa fossero gli uni e le altre, e se avessero a che fare, non lo dicono. **Certezza:** alta sul silenzio dei verbali.
- **Effetto sul lettore:** distingue bene i due episodi, che è lo scopo; può credere che il narratore sappia che i due oggetti non c'entrano fra loro.
- **Intervento minimo:** «Le forme, che erano un'altra faccenda, le aveva già mandate» → «Le forme, invece, le aveva già mandate». **Costo:** si perde un tocco di voce e la distinzione è meno netta; si può anche lasciare.
- **Esito:** aperto

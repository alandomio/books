# Controllo delle regressioni editoriali — Capitolo 6 («Gutenberg. Il debitore di Magonza»)

**Verdetto:** PASS (0 rilievi bloccanti, 1 nota consultiva P2)

## Ambito del confronto

Il confronto riga per riga fra `.ralph/chapter_6/approved_text.md` e `chapter_6.md` rileva una sola modifica, nel paragrafo **P59** (sezione *Il segreto in viaggio*), inserita per sostituzione esatta da `author_insertions_6.yaml` su approvazione dell'autore (REG-72):

- **Testo approvato precedente (P59):** «Il mestiere lo aveva imparato bene, il resto anche. A Parigi c'è un trattatello uscito forse dai torchi di Gutenberg, e una nota avverte che un Heinrich Keffer di Magonza, con ogni probabilità lui, lo ha lasciato in pegno per dodici giorni. Non era più passato a riprenderlo.»
- **Testo nuovo (P59):** «Il mestiere lo aveva imparato bene. A Parigi c'è un trattatello uscito forse dai torchi di Gutenberg, e una nota avverte che un Heinrich Keffer di Magonza, con ogni probabilità lui, ne aveva prestati i due fascicoli al proprietario e non era più passato a riprenderseli.»

Tutti gli altri paragrafi (**P01–P58**, **P60–P78**, comprese le cinque note finali `[^1]`–`[^5]`) sono identici al testo approvato e non vengono ridiscussi. Il taglio dell'inciso «, il resto anche» rimuove un'allusione ironica ai debiti che poggiava sulla traduzione errata precedente e non rende fuorviante ciò che resta.

## Rilievi chiusi (`locked_findings.json`)

Il file `.ralph/chapter_6/locked_findings.json` contiene **0 rilievi chiusi** (`"findings": []`): `kept: 0`, `cut: 0`, `regressed: 0`. I dieci claim storicamente invalidati elencati nel file (`C02`, `C03`, `C06`, `C16`, `C17`, `C18`, `C19`, `C22`, `C25`, `C29`) non sono stati toccati da questa modifica e restano coerenti con il testo e con il registro delle prove.

## Rilievi bloccanti (regressioni P0)

Nessuno. La modifica in **P59** non introduce alcuna regressione; al contrario, corregge un errore fattuale ereditato da Theodore Low De Vinne (*The Invention of Printing*, 1876, cap. XXII, che aveva reso *duos sexternos accommodavit* come «put this book in pledge for twelve days»).

## Note consultive (ADVISORY, P1–P3)

### A-01 · C06, C21 (claim assente nel registro) · inadequate_source · ADVISORY

- **ID:** `A-01`
- **Paragrafo:** `P59`
- **Citazione minima:** «A Parigi c'è un trattatello uscito forse dai torchi di Gutenberg, e una nota avverte che un Heinrich Keffer di Magonza, con ogni probabilità lui, ne aveva prestati i due fascicoli al proprietario e non era più passato a riprenderseli.»
- **Tipo:** `FACT`
- **Gravità:** `P2`
- **Classe:** `inadequate_source`
- **Prova e grado di certezza:** Alta certezza sul tenore della nota manoscritta nell'esemplare parigino del *Tractatus racionis et conscientiae* (*Dialogus rationis et conscientiae de frequenti usu communionis*) di Matteo da Cracovia (Magonza, tipi del *Catholicon*, ca. 1459–1460, 22 carte in-4°, ISTC `im00367000`, Hain `*5803`, Bibliothèque nationale de France, segnatura `Rés. D-7225`). La nota latina coeva, verificata tramite le trascrizioni bibliografiche accessibili (E. Gordon Duff, *Early Printed Books*; letteratura bibliografica su BnF/ISTC e Heidelberg; confrontata con la traduzione errata di De Vinne 1876, cap. XXII), recita: *«Hos duos sexternos accomidauit [accommodavit] mihi henrycus Keppfer de moguncia, numquam reuenit, ut reacciperetur etc.»*. Il testo inserito in P59 (approvato dall'autore in REG-72) rende fedelmente il senso dell'annotazione (prestito di due fascicoli/sesternioni non più ritirati, non pegno per dodici giorni) e conserva le cautele necessarie sia sull'attribuzione della stampa («forse dai torchi di Gutenberg») sia sull'identificazione dello stampatore («con ogni probabilità lui»). L'episodio della nota parigina, tuttavia, non è ancora registrato come voce in `evidence_chapter_6.yaml`, dove Keffer compare soltanto in `C06` (atto Helmasperger del 1455) e in `C21` (attività tipografica a Norimberga c. 1469–1473). (Nota metodologica: è stata verificata la trascrizione latina nelle fonti bibliografiche pubblicate, non la scansione diretta della pagina manoscritta alla BnF.)
- **Conseguenza sul lettore:** Nessuna distorsione nel capitolo: il lettore riceve un fatto vero e più accurato rispetto al testo approvato precedente. Resta scoperta soltanto la tracciabilità documentaria della frase nel registro delle prove.
- **Intervento minimo e costo:** Nessun ritocco a `chapter_6.md`. Aggiungere una nuova voce a `evidence_chapter_6.yaml` con il testo latino della nota nell'esemplare BnF `Rés. D-7225` (ISTC `im00367000`), la distinzione dall'errata resa di De Vinne (1876) e il limite della verifica su trascrizioni bibliografiche. Costo sulla prosa: nullo.
- **Esito:** aperto

## Fonti verificate

- **P59 (fuori registro, connesso a C06/C21):** trascrizione latina della nota manoscritta nella copia parigina (BnF `Rés. D-7225`, ISTC `im00367000`, Hain `*5803`) del *Tractatus racionis et conscientiae* di Matteo da Cracovia (*«Hos duos sexternos accomidauit mihi henrycus Keppfer de moguncia, numquam reuenit, ut reacciperetur etc.»*), verificata tramite E. Gordon Duff (*Early Printed Books*), schede bibliografiche BnF/ISTC e repertori universitari (Heidelberg), e messa a confronto con Theodore Low De Vinne (*The Invention of Printing*, 1876, cap. XXII) per accertare l'origine della versione precedente («in pledge for twelve days»).
- **C06:** riscontrato nel registro e nella letteratura sull'atto Helmasperger (6 novembre 1455, SUB Göttingen) il ruolo di Heinrich Keffer come *diner vnd knecht* inviato da Gutenberg a sentire e vedere.
- **C21:** riscontrata la successiva attività tipografica di Heinrich Keffer a Norimberga (c. 1469–1473, con Johann Sensenschmidt).

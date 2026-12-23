# Controllo editoriale delle regressioni — Capitolo 6 (*Gutenberg. Il debitore di Magonza*)

- **Verdetto:** `PASS`
- **Regressioni bloccanti (P0):** `0`
- **Rilievi consultivi (P1–P3, proposte per l'autore):** `2` (`A-01` P1, `A-02` P2)
- **Claim invalidati nel registro delle prove (`evidence_chapter_6.yaml`):** `0`
- **Fonti originali riaperte direttamente per i passi cambiati:** `7` (`Requin 1890`, `Requin 1902`, `Van der Linde 1896`, `Duff 1893`, `Hartwig 1900`, `Liebenau 1900`, `De Vinne 1876`); nessuna smentisce i claim del registro delle prove.

## Ambito del controllo

Il confronto fra `approved_text.md` e `chapter_6.md` mostra che l'intero testo è invariato tranne gli interventi approvati in `author_insertions_6.yaml` e applicati dal programma (nessun riscrittore ha toccato il capitolo):
- sostituzione del vecchio `P53` con `P53`–`P55` sul passaggio controfattuale di Procopio Waldvogel ad Avignone (`REG-61`);
- cinque tagli in «Il segreto in viaggio»: `P60` (Sweynheym e Pannartz a Subiaco e Roma), `P61` (taglio della frase sugli studenti), `P63` (taglio di due incisi su Schöffer e Tritemio), `P64` (taglio della passeggiata nel bosco e dei fiaschi di Coster, con formulazione esplicita del furto) ed eliminazione del paragrafo sulla statua di Thorvaldsen del 1837 (`REG-62`).

Nessun taglio rende fuorviante ciò che resta nel testo. I problemi eventualmente presenti parola per parola in `approved_text.md` sono fuori ambito in questa fase. Tutti i rilievi sotto sono proposte per l'autore.

## Esito dei rilievi bloccati (`locked_findings.json`)

`locked_findings.json` contiene `findings: []` (nessun rilievo bloccato dalla revisione mirata precedente). I claim elencati in `invalidated_claims` nel file (`C02`, `C03`, `C06`, `C16`, `C17`, `C18`, `C19`, `C22`, `C25`, `C29`) erano già stati sanati prima del testo approvato e nessuno dei passi toccati da `REG-61` o `REG-62` vi reintroduce errori (`P63`–`P64` toccano `C29`, verificato su `De Vinne 1876`, pp. 331–332 e 475, senza regressioni).

## Verifica sintetica dei passi modificati

- **`P53` (`REG-61`):** riprende fedelmente l'apertura del vecchio `P53` sul Salterio del 1457 senza il nome di Gutenberg. Nessuna regressione.
- **`P54` (`REG-61`):** verificato direttamente sugli atti notarili latini di Avignone (1444–1446) editi da Pierre-Henri Requin (1890, atti nn. 1, 3–4, 6, 13, 15, 17, 22–23, pp. 335–350): qualifica di argentiere di Praga (`argenterius`, `de civitate Praguensi`), elenco degli oggetti del 4 luglio 1444 (due alfabeti d'acciaio, vite, forme di stagno), formula attestata `«scrivere artificialmente»` (`artificialiter scribendi`), 48 lettere di ferro lasciate in pegno a Davin di Caderousse (`excepto uno mantello et quadringinta [recte: quadraginta] octo litteris gravatis in ferro`, confermato `quadraginta octo` in `Requin 1902` e `Van der Linde 1896`), raggio di trenta leghe (`per xxx leucas prope`, atto n. 17), giuramento di Manaud Vitalis su richiesta di Waldvogel (`veram et verissimam, esseque facilem, possibilem et utilem`, atto n. 15), assenza di libro, carta/foglio e inchiostro nei 23 atti e silenzio dopo l'agosto 1446 (atti nn. 22–23). Una sfumatura giuridica minore su «aveva in prestito» è segnalata come `A-02` (P2).
- **`P55` (`REG-61`):** l'ipotesi alternativa (scrittura a timbro lettera per lettera) è qualificata con `Forse` ed è sostenuta da `Hartwig 1900` (p. 18), `Duff 1893` (p. 79) e `Van der Linde 1896` (p. 728); il controfattuale sulle grammatichette e sulla Bibbia di milletrecento pagine (arrotondamento di 1.282, già `quasi milletrecento pagine` in `P31`) è dichiarato come ipotesi (`forse`, `non scommetterei`). La precisione numerica su `due mercanti che conoscevano Gutenberg` è segnalata come `A-01` (P1).
- **`P60` (`REG-62`):** «Stamparono i classici a Subiaco, poi a Roma, bene e tanti» regge: il primo libro superstite di Subiaco è il *De Oratore* di Cicerone (settembre 1465), seguito da Lattanzio e Agostino, e a Roma stamparono un ampio corpus di classici; il taglio di «Chiedevano un aiuto per mangiare» lascia intatto il senso della supplica del 1472 (`C21`, `De Vinne 1876`, pp. 86 e 501).
- **`P61` (`REG-62`):** taglio netto della frase sugli studenti; i dati superstiti (Westminster, più di duecento città, circa un terzo del prezzo) sono identici al testo approvato (`C21`, `C22`, `C23`).
- **`P63` (`REG-62`):** il taglio degli incisi su Schöffer («ormai anziano e rispettato», «quello che aveva reso perfetta l'arte») non altera il racconto di Tritemio (`C29`, `De Vinne 1876`, p. 475) e anzi elimina una caratterizzazione anagrafica non necessaria (Schöffer parlò a Tritemio intorno al 1484).
- **`P64` e taglio della statua del 1837 (`REG-62`):** la leggenda di Haarlem resta dichiarata leggenda (`si fecero una leggenda`); il furto notturno a Natale da parte del lavorante Johann verso Magonza corrisponde al racconto di Hadrianus Junius (*Batavia*) riportato in `De Vinne 1876` (pp. 331–332). La giuntura con `P65` («Ma sto correndo troppo. È il gennaio del 1465…») resta coerente dopo Lutero, Tritemio e Coster.

## Regressioni bloccanti (P0)

Nessuna regressione bloccante (`0`).

## Rilievi consultivi (ADVISORY, P1–P3)

### A-01 · C44, C45 · manuscript_error · ADVISORY (P1)
- **ID:** `A-01`
- **Paragrafo:** `P55`
- **Citazione:** `Se invece la cercava, può darsi che una voce gli fosse arrivata da Strasburgo, con due mercanti che conoscevano Gutenberg;`
- **Tipo:** `FACT`
- **Gravità:** `P1`
- **Classe:** `manuscript_error`
- **Prova e certezza:** Alta. Riaperta la fonte originaria della congettura, Theodor von Liebenau, *Ueberblick über die Geschichte der Buchdruckerei der Stadt Luzern* (1900, pp. 8–9 e p. 61 n. 3): Liebenau congettura che Waldvogel abbia avuto notizia di Gutenberg **a Lucerna** (non ad Avignone) tramite Jörg Dritzehen (`Handelsmann`, multato a Lucerna nel 1443, quattro anni dopo la cittadinanza di Waldvogel del 1439, senza alcun indizio di incontro) e «il ricco Johann Heilmann» (nel quale peraltro Liebenau confonde i fratelli Heilmann, attribuendogli la deposizione del 1439 che fu di Anton Heilmann). Nel testo (`P54`–`P55`) Lucerna non è mai nominata; gli unici due strasburghesi attestati ad Avignone (`C45`: il merciaio Arbogast Basilie nel 1446 e l'argentiere Walter Riffe) non risultano aver conosciuto Gutenberg.
- **Effetto sul lettore:** Pur retto da `può darsi`, il dettaglio numerico `due mercanti che conoscevano Gutenberg` comunica una precisione documentaria che le fonti non possiedono e, venendo subito dopo «Avignone, nel 1444», induce il lettore a collocare i due presunti mercanti di Liebenau ad Avignone.
- **Intervento minimo e costo:** Sostituire `con due mercanti che conoscevano Gutenberg` con `con qualche mercante di passaggio` (oppure `lungo le strade dei mercanti`). Costo: si rinuncia al numero «due» e al richiamo diretto a conoscenti di Gutenberg, mantenendo invariati ritmo, cadenza e apertura sul doppio scenario (eco da Strasburgo vs percorso autonomo).
- **Esito:** aperto (proposta per l'autore).

### A-02 · C30, C31 · manuscript_error · ADVISORY (P2)
- **ID:** `A-02`
- **Paragrafo:** `P54`
- **Citazione:** `Ci lavorava un argentiere di Praga, Procopio Waldvogel, che aveva in prestito due alfabeti d'acciaio, una vite e certe forme di stagno.`
- **Tipo:** `FACT`
- **Gravità:** `P2`
- **Classe:** `manuscript_error`
- **Prova e certezza:** Alta. Riaperti in `Requin 1890` l'atto n. 1 del 4 luglio 1444 (p. 335) e l'atto n. 15 del 5 aprile 1446 (p. 345), oltre a `Van der Linde 1896` (p. 726). L'atto del 1444 non parla di *mutuum* né di *commodatum*: dice che Waldvogel «tiene e possiede» (`teneat et possideat`) quegli strumenti da maestro Manaud Vitalis e promette di restituirli a prima richiesta (`promisit restituere ... ad primam requisicionem`); nell'atto del 1446 è lo stesso Waldvogel ad aver fabbricato gli strumenti comuni per gli studenti (e Van der Linde interpreta il 1444 come strumenti in uso a Waldvogel sui quali Vitalis aveva anticipato denaro). Benché lo stesso Requin (p. 288) riassuma l'atto con *avait emprunté*, `C30` (`narrative_usage`) raccomandava la formula più aderente: «Dire che li aveva in mano e doveva renderli».
- **Effetto sul lettore:** `aveva in prestito` può far credere che un altro artigiano o lo studente avesse fabbricato gli alfabeti e le forme e li avesse prestati a Waldvogel, sfumando il fatto che negli atti il tecnico fabbricante è Waldvogel.
- **Intervento minimo e costo:** Sostituire `che aveva in prestito` con `che aveva in mano, da restituire a richiesta,` (oppure `che teneva per conto di uno studente`). Costo: tre parole in più nella relativa; chiarisce il titolo giuridico senza appesantire la frase.
- **Esito:** aperto (proposta per l'autore).

## Fonti riaperte e fonti non accessibili

### Fonti originali riaperte direttamente
1. **C30–C39, C45–C46:** Pierre-Henri Requin, *Documents inédits sur les origines de la typographie*, in *Bulletin historique et philologique du Comité des travaux historiques et scientifiques*, 1890, pp. 288–289 e 330–350 (testo OCR su `archive.org`) — letti il commento e tutti i 23 atti notarili latini di Avignone (1444–1446); verificata l'assenza di `liber`, `papirus`, `carta`, `pergamenum`, `incaustum`, `atramentum`, `prelum`, `torcular`, `imprimere` e `Gutenberg` nei 23 atti.
2. **C34, C36, C39, C46:** Pierre-Henri Requin, *La question de l'imprimerie à Avignon en 1444 et en 1446. Réponse à M. Bayle*, Marsiglia 1902 (testo OCR su `archive.org`) — verificata la lettura `quadraginta octo littere gravate in ferro` e la prudenza di Requin sui risultati pratici.
3. **C36, C37, C40, C46:** Antonius van der Linde, voce *Waldvogel, Prokop*, *Allgemeine Deutsche Biographie*, vol. 40, 1896, pp. 725–728 (`de.wikisource.org`) — letta per intero.
4. **C42:** E. Gordon Duff, *Early Printed Books*, Londra 1893, cap. V (`gutenberg.org`) — letto il passo su Avignone e Waldfoghel.
5. **C42, C46:** Otto Hartwig, in *Festschrift zum fünfhundertjährigen Geburtstage von Johann Gutenberg*, 1900, pp. 16–19 (`archive.org`) — verificati i passi su Waldvogel, l'ipotesi delle legature e della stampigliatura di singole lettere, e la somiglianza con Strasburgo.
6. **C43, C44:** Theodor von Liebenau, *Ueberblick über die Geschichte der Buchdruckerei der Stadt Luzern*, Lucerna 1900, pp. 8–9 e p. 61 n. 3 (`archive.org`) — verificata la cittadinanza lucernese del 1439 e la natura congetturale del passo su Jörg Dritzehen e «Johann Heilmann».
7. **C21, C29:** Theodore Low De Vinne, *The Invention of Printing*, New York 1876 (`archive.org`) — verificati Subiaco e supplica del 1472 di Sweynheym e Pannartz (pp. 86 e 501), Tritemio su Schöffer (p. 475) e Hadrianus Junius (*Batavia*) sul furto di Natale a Haarlem (pp. 331–332).

### Fonti citate per i passi cambiati non aperte direttamente
- **C44:** Thomas Freivogel, *Waldvogel, Procopius*, *Dizionario storico della Svizzera* (`hls-dhs-dss.ch`, 2013) — risposta HTTP 403 Forbidden; non contata come verificata direttamente (il contenuto della congettura è però verificato a monte su `Liebenau 1900`).
- **C43, C44:** Fritz Blaser, *Luzerner Buchdruckerlexikon, Teil I* (1929, `e-periodica.ch`) — non aperto direttamente.
- **C37, C41, C42, C45, C46:** John Henry Hessels (*Encyclopaedia Britannica*, 11ª ed., 1911, sottopagine djvu su `en.wikisource.org`), Lucien Febvre e Henri-Jean Martin (*The Coming of the Book*), e i contributi di Schreiber e Labande in *Festschrift* (1900) — non aperti direttamente in questa verifica.
- **C21:** edizione primaria della supplica di Giovanni Andrea Bussi a papa Sisto IV (marzo 1472) — non aperta direttamente in questa verifica (verificati invece `De Vinne 1876` e le edizioni di Subiaco tramite repertori online).

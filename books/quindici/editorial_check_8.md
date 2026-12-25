# Editorial Check — Capitolo 8 (Newton. Il sistema del mondo)

**Verdetto:** PASS. Nessuna regressione P0; 1 nota advisory P2.

## Oggetto del controllo

Il confronto fra `.ralph/chapter_8/approved_text.md` e `chapter_8.md` mostra tre sole differenze, in `P20`, `P32` e `P61`. Sono i tre passaggi di `restored_8.yaml`; il resto è identico. Ognuno è stato controllato come affermazione nuova, con la fonte aperta.

## Rilievi chiusi (`locked_findings.json`)

La lista è vuota: nessun rilievo da giudicare kept, cut o regressed, e nessun claim invalidato.

## I tre passaggi tornati

### P20 · C49 · T · confermato

«Molti anni più tardi, a morti sepolti, gli amici e i parenti di Newton avrebbero sostenuto che era stato un tratto di penna distratto.»

- **Fonti aperte (The Newton Project):**
  - de Moivre, *Memorandums*, novembre 1727 (`OTHE00034`, f. 2r): «he drew a negligent stroke with his pen, from whence Dr Hook took occasion to imagine that he meant the Curve would be a Spiral».
  - Conduitt, Keynes Ms. 130.13 (`THEM00175`, ff. 1-2): stessa frase.
  - Brewster, *Memoirs*, I, pp. 291-292 (`OTHE00128`): riporta la scusa e la respinge, con la lettera di Newton a Halley del 27 luglio 1686.
- **Riscontro:** l'amico è de Moivre, il parente è Conduitt, marito della nipote. Nel novembre 1727 Hooke era morto da ventiquattro anni e Newton da otto mesi: «molti anni più tardi, a morti sepolti» è esatto.
- **Effetto sul lettore:** «avrebbero sostenuto» presenta la frase come una difesa tardiva, non come un fatto. `P45`, dove Newton ammette la correzione della spirale, la smentisce. Nessuna leggenda passa per vera.

### P32 · C16 · F · confermato

«Il segretario che copiava per lui, e che si chiamava Newton anche lui senza essergli parente, ricordava i pasti…»

- **Fonti aperte (The Newton Project):**
  - scheda di catalogo di Keynes Ms. 135 (`THEM00033`): «Humphrey Newton (no relation) was Newton's amanuensis from c. 1683-9».
  - lettere di Humphrey Newton a Conduitt (stesso numero): fu chiamato a Cambridge tramite il maestro di scuola di Grantham, ricopiò i *Principia*, racconta i pasti appena toccati e l'unica risata.
- **Riscontro:** cognome, mancanza di parentela e mansione sono esatti. L'inciso non tocca la frase sulla ghiaia, che resta «Si raccontava anche».

### P61 · C31, C43 · I · regge

«Per tutta quella parte della matematica l'Europa faceva a meno di Newton, con Newton vivo, in salute e in poltrona.»

- **Fonti aperte:**
  - G. E. Smith, «Isaac Newton», *Stanford Encyclopedia of Philosophy*: Leibniz trovò il calcolo da solo, «and ultimately more influentially»; attorno a lui lavorava sul calcolo, dagli anni Novanta del Seicento, un gruppo con Johann Bernoulli; la lite allargò la frattura fra Inghilterra e Continente; senza i *Principia*, la matematica di Newton sarebbe stata «not much more than a footnote to the achievements of Leibniz and his school».
  - Brewster, *Memoirs*, II, cap. XXVI (`OTHE00087`): «almost uninterrupted health» fino al 1722. Alla recensione del 1715 «vivo, in salute» è esatto; «in poltrona» è la presidenza della Royal Society.
- **Riscontro:** è un'interpretazione in forma di battuta, limitata a «quella parte della matematica», cioè al calcolo. Non nega che Newton l'avesse trovato per primo e non tocca la meccanica. Resta la larghezza di «l'Europa»: nota `A-01`.

## Regressioni bloccanti (P0)

Nessuna.

## Note advisory (P1-P3)

### A-01 · C43 · contested_interpretation · ADVISORY

- **Paragrafo:** `P61`
- **Citazione:** «l'Europa faceva a meno di Newton»
- **Tipo:** COUNTERFACTUAL
- **Gravità:** P2
- **Prova e grado di certezza:** alta sul fatto che la scuola di Leibniz e dei Bernoulli lavorasse con metodi e segni propri. Media sull'estensione: in Gran Bretagna si calcolava con le flussioni, come dice anche `C43`. Il capitolo di Guicciardini sul calcolo newtoniano non è stato letto: il file non era raggiungibile e se ne è visto solo il riassunto di una ricerca, secondo cui il peso di Newton sui matematici europei è ancora discusso.
- **Effetto sul lettore:** capisce il Continente, perché lo dice la frase prima. Preso alla lettera, «Europa» comprende anche l'Inghilterra.
- **Intervento minimo e costo:** nessuno necessario nel testo. Volendo, «l'Europa» → «il resto d'Europa»: due parole in più e un attacco un po' meno secco. Nel registro, aggiungere a `C43` l'interpretazione con il riferimento a Smith.
- **Esito:** [aperto]

## Fonti: che cosa è stato aperto e che cosa no

- Aperte: `OTHE00034`, `THEM00175`, `OTHE00128`, `THEM00033` (lettere e scheda di catalogo), `OTHE00087`, la voce della *Stanford Encyclopedia*.
- Non aperto: Guicciardini. Non conta come verifica.
- Claim smentiti dalle fonti: nessuno fra le affermazioni tornate. In `C16` restano due errori del registro già segnalati nel controllo precedente, che non toccano il testo: la seconda lettera di Humphrey Newton è del 14 febbraio 1727/8, non del 17, e l'aneddoto della ghiaia viene da Stukeley.

# Piano di correzione del capitolo 3: «Gesù. Il predicatore di Galilea»

**Origine:** revisione in sola verifica del 12 dicembre 2026, REWRITE 48/60 (8, 8, 8, 7, 8, 9).
**Testo:** `chapter_3.md`, sha256 `2f1177c9…aae51f898`, non modificato.

## Che cosa serve

**Non una riscrittura.** L'accuratezza è 8, sotto il minimo di 9, e per questo il contratto chiede un piano. Ma i difetti stanno in sei frasi e in una nota mancante. Architettura, ordine, apertura, chiusura e voce restano come sono.

## 1. Correzioni necessarie

Le formulazioni complete, con le citazioni esatte e le fonti, sono in `review_chapter_3_verifica.md`, § 6, con le stesse sigle.

| Sigla | Sezione | Che cosa non va | Che cosa fare | Claim |
|---|---|---|---|---|
| **F1** | I tavoli dei cambiavalute, nota 16 | «2.700.200 persone» è un errore di traduzione di Whiston: il greco ha 2.700.000. La battuta sui «duecento in coda» poggia su un fatto falso. | Correggere la cifra e la nota. Sostituire la battuta con quella vera: il conto di Giuseppe non torna (255.600 × 10 = 2.556.000). | C47 |
| **F2** | Il cartello | Tacito contato fra chi attesta la crocifissione a Gerusalemme, contro ciò che dice la prima sezione. | Dire che cosa porta ciascun testimone. | C48 |
| **F3** | I tavoli dei cambiavalute | In Marco Gesù entra nel Tempio già il giorno dell'arrivo (11,11). | Aggiungere la prima visita. | C44 |
| **F4** | Un accordo a Milano | «non è nemmeno lo stesso segno»: sogno e monogramma sono in tutte e due le versioni. | Spostare il contrasto sulla croce di luce, o usare la proposta minima. | C73 |
| **F5** | La tavola di Antiochia | La formula ricevuta da Paolo comprende Paolo stesso, e la resurrezione sembra detta dal narratore. | Due punti, e l'ultima apparizione come aggiunta di Paolo. | C14 |
| **F6** | Il regno | Socrate conosciuto «soltanto» dai discepoli: Martin dice «mainly». | Togliere il «soltanto». | C37 |
| **D1** | I tavoli dei cambiavalute | La tesi di Fredriksen non ha nota. | Una nota nuova: Fredriksen 2015, pp. 317-319 e 322, n. 12. Le note dalla 20 in poi scalano di uno. | C46 |

## 2. Prima di toccare il testo: il registro delle prove

1. **C47:** 2.700.000 persone; 255.600 vittime (256.500 come variante); fonte Niese o Loeb, vol. III, pp. 498-499.
2. **C48, C44, C73, C14, C37, C46:** le precisazioni elencate nel § 5 della revisione.
3. **Controllo esteso:** le altre cifre di Giuseppe lette solo in Whiston, cioè i duemila crocifissi da Varo e i tre cubiti della balaustra.
4. La cifra 2.700.200 è anche nella struttura validata, dove la battuta è raccomandata, nel dossier, in `chapter_index.md` e in `.ralph/chapter_3/ledger_entry.md`.

## 3. Che cosa non deve cambiare

- Le sette correzioni già chiuse (B-01 - B-07) e le sei frasi sistemate dopo il passaggio leggero.
- Le altre tre battute: il grado di Pilato, Cristo nato avanti Cristo, l'editto di Milano.
- I passi elencati in «Da non toccare».

## 4. Facoltative, a scelta dell'autore

In ordine di resa per il lettore: **R1** (il granello di senape), **B1** (perché Cefa smise), **B2** (che cosa sosteneva Ario), **R2** (la lettera di Costantino sulla Pasqua), **B9** (il rimprovero di Marco). R1 e R2 richiedono prima un claim.

## 5. Come procedere

L'autore decide e corregge a mano testo e registro, poi `./ralph.sh 3 adopt`: le fasi a valle si rifanno sul testo nuovo. Se preferisce la pipeline, il perimetro è la tabella del § 1, e niente altro.

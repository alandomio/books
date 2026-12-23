# REVISIONE DEL PILOTA: Quindici

> **Che cos'è questo file.** Il registro della revisione comparativa che l'autore fa dei tre capitoli pilota (Confucio, Gutenberg, Haber) prima di autorizzare gli altri. `ralph.sh` lo legge: finché qui non c'è `**Esito:** AUTORIZZATO` con le impronte delle versioni lette, nessuna fase dei capitoli diversi da 1, 6 e 13 può partire. L'autorizzazione non è mai automatica: la scrive l'autore.
>
> I criteri sono qualitativi e servono a decidere se il metodo regge, non a produrre nuove regole di stile universali.

## Versioni lette

Le impronte si ottengono con `./ralph.sh pilot_status` quando i tre capitoli sono APPROVED. Se un capitolo pilota cambia dopo la revisione, l'autore lo rilegge e aggiorna la sua riga. In questo file `APPROVED` è il nome interno del programma: vuol dire che un capitolo ha superato i controlli, non che l'autore lo ha approvato (REG-19).

- chapter_1.md: 5615de7dcedb7b7092aa11c4c2f75e978c143ac0dc120264874489601572a887
- chapter_6.md: d5a62c70a8df25b53923e9e8d06f6491afc61355cc0922c38a683a5759d90056
- chapter_13.md: cd6f48e3a45d1637f4bdd343cd898d1776660fcefbe02571927b52b7ef2bddac

## Criteri di accettazione (qualitativi)

| Criterio | Importanza | Confucio (1) | Gutenberg (6) | Haber (13) |
|---|---|---|---|---|
| Nessuna invenzione (scene, citazioni, dettagli) | Essenziale per tutti | | | |
| Incertezza resa visibile dove cambia la comprensione | Priorità: Confucio | | | |
| Chiarezza tecnica | Priorità: Gutenberg, Haber | | | |
| Attribuzione (persona, predecessori, collaboratori, successori) | Priorità per tutti | | | |
| Responsabilità morale distinta da influenza e merito | Priorità: Haber | | | |
| Architettura narrativa autonoma, non uno schema ripetuto | Essenziale per tutti | | | |

## Confronto fra i tre capitoli

(Che cosa funziona, che cosa si ripete, che cosa cambiare nel metodo prima degli altri dodici.)

## Materiale per la decisione

> Preparato a fine pilota, 11 dicembre 2026, come base per la lettura dell'autore. Non è un giudizio sul pilota e non compila le righe dell'autore qui sopra. Il dettaglio è in `PILOT_REPORT.md`.

**Impronte al momento del rapporto** (`./ralph.sh pilot_status`, superate: le versioni finali sono in «Versioni lette»). Allora solo il capitolo 13 era APPROVED:

- chapter_1.md: `f95e348524325ac787cfe87c0ac9601f39b4f85ed457704e60ee72815ab3cc3a` (stato derivato NONE: BLOCKED, congelato)
- chapter_6.md: `3223f2285ac093d22afb0a65d291a5d9637277f270f5e00d132a1b8b2702c23b` (stato derivato NONE: cricchetto fermo su un rilievo, congelato)
- chapter_13.md: `739f22a7b8850cbefd72844f75b9581960b5514f824a20a98b886336d6a173e2` (APPROVED, dopo il passaggio editoriale)

**Revisioni da leggere per ciascun capitolo**

| | Confucio (1) | Gutenberg (6) | Haber (13) |
|---|---|---|---|
| Revisione avversaria | `adversarial_review_1.md` (5 BLOCKING) | `adversarial_review_6.md`, `ratchet_report_6.md` (1 aperto) | `adversarial_review_13.md`, `editorial_check_13.md`, `ratchet_report_13.md` (0 aperti) |
| Editor / Reviewer | `feedback_chapter_1.md` (Editor FAIL, giro 7) | `review_chapter_6.md` (48/60, modalità EDIT) | `review_chapter_13_verifica.md` (51/60, sola verifica, 24 proposte all'autore) |
| Lettura indipendente | `reviews/indep_review_1.md` | `reviews/indep_review_6.md` | `reader_review_13.md` (prima), `reviews/indep_review_13_dopo.md` (dopo) |
| Book-level, passaggio leggero | — | — | `book_review.md` (PASS) |

**Fonti verificate e non accessibili.** Ogni revisione avversaria ha un registro delle fonti originali aperte e uno di quelle non accessibili, che non contano mai come verificate. Le non accessibili sono 8 nel capitolo 6 e 10 nel capitolo 13 (5 nel controllo delle regressioni). Fra queste ci sono gli archivi BASF, le monografie di Stoltzenberg, Szöllösi-Janze e Hayes e alcuni originali tedeschi.

**Questioni residue**

- **Capitolo 1:** 5 rilievi bloccanti. Il capitolo non è mai passato per il cricchetto. Ha 11 frasi sul processo di ricerca e 7.622 parole.
- **Capitolo 6:** resta aperto B-04 («quei prestiti» in P06). La ripresa esplicita è `./ralph.sh 6 ratchet --resume`.
- **Capitolo 13:** quattro formulazioni del testo dicono più del registro (Reviewer, proposte 1-4); una apre il paragrafo sui costi (proposta 5). Quattro aggiunte vanno prima registrate dal Researcher (proposte 20-23).
- **Revisione globale del Book-level Reviewer:** non eseguita, perché c'è un solo capitolo APPROVED.

**Test:** `python3 -m unittest discover -s tests` (macchina a stati con agente simulato, senza modelli né rete): 49/49 verdi; `bash -n` pulito su `ralph.sh` e `publish.sh`.

**Raccomandazione** (motivata in `PILOT_REPORT.md` § 10): non autorizzare ancora i dodici capitoli. Sui fatti il metodo regge, ma solo dove passa per il cricchetto. Sulla lettura non regge ancora: il passaggio editoriale ha portato il capitolo 13 da 7 a 8 per il lettore indipendente, ma non ha chiuso i suoi rilievi più gravi. Il prossimo passo proposto è il ciclo del lettore: Reader Advocate, Editor-in-Chief con cricchetto editoriale, contratto del capitolo con budget di parole. Poi vanno portati ad APPROVED i capitoli 1 e 6 e fatta la revisione globale. Solo dopo, la lettura dell'autore e la sua decisione qui sotto.

## Decisione

**Esito:** AUTORIZZATO
**Data:** 11/12/2026
**Note dell'autore:** Autorizzazione data dall'autore l'11/12/2026 alle 05:44, con queste parole: «ti ho detto di usare codex come revisore e andare avanti con i capitoli». Registrata dall'agente su indicazione del coordinatore (REG-05: queste parole autorizzano ad andare avanti, non dicono che l'autore abbia letto i tre testi), dopo che i capitoli 1 e 6 hanno chiuso il passaggio editoriale e i tre capitoli pilota il giro del lettore indipendente (Codex), tutti e tre APPROVED. Le impronte in «Versioni lette» sono quelle delle versioni finali. Valutazione del lettore indipendente: capitolo 1 da 7 a 7,5/10; capitolo 6 7,5/10; capitolo 13 da 7,5 a 8/10.

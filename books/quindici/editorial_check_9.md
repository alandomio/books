# Controllo delle regressioni — Capitolo 9: «Watt. Il condensatore separato»

**Verdetto:** `PASS`
**Regressioni bloccanti (P0):** 0
**Note consultive (P1–P3):** 2 (`A-01` e `A-02`, P2)
**Claim invalidati:** 0

## Oggetto del controllo

Il confronto parola per parola fra `.ralph/chapter_9/approved_text.md` e `chapter_9.md` mostra due sole differenze, in `P29` e `P34`. Sono i due passaggi di `restored_9.yaml`; il resto, note comprese, è identico. Li ho controllati come affermazioni nuove, con la fonte aperta.

## Rilievi chiusi in precedenza

`locked_findings.json` è vuoto: non c'è nulla da dire mantenuto, tagliato o tornato indietro.

## I due passaggi tornati

### P29 · C12 · F · confermato

«Quando una miniera era in perdita parlava di fare uno sconto.»

- **O'Sullivan, *Power & Profit*, 2021, p. 13, nota 68** (copia Wayback del PDF): Boulton a Watt, 7 marzo 1782, sulla miniera United Mines: «I shall give my consent for abating 1/3 of our dues so long as the Mine continues in a loosing State». Tornata la prosperità, doveva tornare anche la quota intera.
- **Smiles 1865, pp. 315, 320 e 331:** gli sconti ci furono, ma i soci li concedevano sotto pressione. A Chacewater il canone scese da 2.500 a 1.000 sterline.
- **Riscontro:** soggetto, condizione e sconto sono esatti. La frase è un po' più larga della prova: nota `A-01`.
- **Le frasi vicine reggono ancora.** «Watt cedeva di malavoglia» resta vero: Smiles, pp. 271-272, lo dice del canone fisso, e a p. 315 Watt prima rifiuta uno sconto e poi rinuncia al canone per sei mesi.

### P34 · C37 · F, con ironia del narratore · confermato

«Con un brevetto come il suo in tasca, conveniva rispettare i brevetti.»

- **Smiles 1865, p. 290:** Watt «did not like to set the example of assailing a patent, however disputable, as it might furnish a handle to those who were at the time seeking to attack his own». È il motivo che dà la frase.
- **Muirhead 1854, II, p. 128:** il 2 aprile 1781 Watt vuole il parere di un buon avvocato prima di esporsi a una causa sulla manovella. È coerente con la prudenza raccontata qui.
- **Riscontro:** «conveniva» parla di interesse, non di principio, e il testo ha appena detto che Watt si riteneva derubato. Il motivo è riferito da Smiles, non da una lettera di Watt che io abbia letto. Nessun rilievo.

## Regressioni bloccanti

Nessuna.

## Note consultive

### A-01 · C12 · manuscript_error · ADVISORY
- **Dove:** P29, «parlava di fare uno sconto».
- **Tipo e gravità:** FACT, P2.
- **Prova:** la lettera del 1782 riguarda una sola miniera. Smiles, p. 320, scrive che Boulton non voleva concedere sconti («Unwilling to concede this») e che resistette a lungo; O'Sullivan, p. 8, che all'inizio i soci li rifiutavano. Certezza alta.
- **Il lettore crede** a un Boulton che offre sconti di sua iniziativa e per abitudine. Era più morbido di Watt, ma spesso cedeva a una richiesta.
- **Intervento minimo:** «Quando una miniera era in perdita finiva per parlare di sconto.» **Costo:** Boulton appare un poco meno generoso, e il contrasto con Watt si attenua. Si può lasciare com'è.
- **Esito:** aperto.

### A-02 · C12 · dossier_misreading · ADVISORY
- **Dove:** solo nel registro delle prove; nel capitolo riguarda P29, «parlava di fare uno sconto».
- **Tipo e gravità:** FACT, P2.
- **Prova:** C12 rimanda a O'Sullivan, p. 11, nota 56. Quella nota cita la stessa lettera, ma per i conti «terribili» delle miniere. La frase sullo sconto è a p. 13, nota 68. Certezza alta.
- **Il lettore crede** il vero: il contenuto del claim è giusto.
- **Intervento minimo:** nessuno nel testo. Nel registro, correggere il rimando in «p. 13, nota 68» e aggiungere che la miniera è United Mines. **Costo:** nessuno.
- **Esito:** aperto.

## Fonti: che cosa è stato aperto e che cosa no

- **Aperte:** Smiles 1865 (trascrizione di archive.org), O'Sullivan 2021 (copia Wayback), Muirhead 1854, II (trascrizione di archive.org).
- **Non riaperta:** Boldrin e Levine, seconda fonte di C37. Non conta come verifica.
- Le lettere originali di Boulton e Watt non le ho viste: le leggo in Smiles, Muirhead e O'Sullivan.
- Il resto del capitolo, identico al testo approvato, non è stato ricontrollato.

# Controllo delle regressioni: Capitolo 2 (Aristotele. Il catalogo del mondo)

**Verdetto:** `PASS` (0 BLOCKING, 1 ADVISORY).

## Che cosa è cambiato

Ho confrontato parola per parola `.ralph/chapter_2/approved_text.md` e `chapter_2.md`. Le differenze sono solo i due passaggi rientrati nel testo per REG-97:

- **P08**: due frasi sui pescatori senza nome, in fondo al paragrafo.
- **P60 e P69**: il richiamo `[^6]` e la nota sui «vermi» di Nizza.

Tutto il resto, note 1-5 comprese, è identico e non è stato riesaminato. Nessun taglio, quindi nessuna cautela persa.

## Rilievi chiusi in precedenza

`locked_findings.json` ha `findings` vuoto: non c'è nessun rilievo da dichiarare mantenuto, tagliato o tornato.

## Verifica delle frasi nuove

| Frase | Tipo | Fonte aperta adesso | Esito |
|---|---|---|---|
| P08, «Nei suoi libri non hanno un nome, sono i pescatori e basta» | F | *Storia degli animali*, inglese, classics.mit.edu: scorse tutte le righe con «fisherman» o «fishermen», letti per intero i passi sul polpo. *Generazione degli animali* I.15, inglese, Wikisource | Regge. In quelle righe nessun pescatore ha un nome. Sul polpo si legge «the organ called by the fishermen its penis» e «the fishermen say». Gli altri libri di Aristotele non li ho cercati. |
| P08, «non risulta che qualcuno sia tornato sulla spiaggia ad avvertirli» | R | nessuna fonte possibile: è un'assenza | Regge. «Non risulta» lo dichiara. Che avessero ragione loro il lettore lo scopre in P61, come nel testo approvato. |
| P08, «Avranno continuato a pensarla a modo loro» | R | nessuna | Regge. Il futuro dice che è una supposizione. |
| P69, «da una sola specie, diversa dal polpo comune, e Cuvier lo aveva notato» | F | Cuvier, *Annales des sciences naturelles* 18, 1829, pp. 149-150, trascrizione di archive.org | Regge alla lettera: Laurillard li trovò sul «Poulpe granuleux»; «Ni le Poulpe vulgaire, ni l'Eledone, ni aucun autre Céphalopode ne lui en ont fourni». |

La nota 6 va d'accordo con P60: distingue i polpi in cui il braccio si stacca da quelli comuni, in cui resta attaccato. Il verme dell'Argonauta che Cuvier cita a p. 156 è di Delle Chiaje e non viene da Nizza, quindi non la contraddice.

**Fonti aperte: 3. Fonti che smentiscono il registro: 0.** Il risultato è una conferma. I due passi di Aristotele li ho letti in traduzione inglese, non in greco.

## Rilievi bloccanti

Nessuno.

## Rilievi consultivi

### A-01 · C18 · manuscript_error · ADVISORY

- **Dove:** P08, «disfacendo le reti».
- **Tipo e gravità:** COPY, P3.
- **Prova:** «disfare una rete» in italiano vuol dire scioglierne le maglie, cioè smontarla. Il gesto quotidiano è districarla o rammendarla. Sicurezza media: può essere una scelta voluta.
- **Che cosa crede il lettore:** per un attimo, che i pescatori distruggano le reti. Nessun fatto ne esce falsato.
- **Intervento minimo:** «districando le reti».
- **Costo:** una parola; ritmo e immagine restano. La frase è rientrata parola per parola per REG-97: cambiarla spetta all'autore.
- **Esito:** aperto.

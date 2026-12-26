# Controllo delle regressioni: capitolo 2, «Aristotele. Il catalogo del mondo»

**Esito: PASS.** Nessun rilievo P0, un rilievo consultivo P2, nessun claim invalidato. Il capitolo non è stato toccato.

Ho riapplicato con uno script le voci di `author_insertions_2.yaml` (REG-112) ad `approved_text.md`. Tolte le righe di servizio dei passaggi (`REPLACES`, `AFTER`, `SEAM`), il risultato è identico a `chapter_2.md`: non c'è nessun cambiamento fuori elenco. Richiami e note vanno da 1 a 10, nello stesso ordine.

«Aperta» vuol dire che ho scaricato e letto in questa sessione il passo che serve. Aristotele, Diogene Laerzio, Strabone ed Eusebio li ho letti in traduzione inglese, non in greco.

## 1. I rilievi chiusi

`locked_findings.json` non contiene rilievi: niente da giudicare come mantenuto, tagliato o tornato. Elenca soltanto claim invalidati in passato.

## 2. Le modifiche di REG-112, una per una

| Dove | Che cosa cambia | Esito | Fonte |
|---|---|---|---|
| P03 | «verso la metà del IV secolo a.C.», «una donna di nome Pizia» | regge | Le date di Lesbo sono in C04, non riaperto. Aristocle, in Eusebio XV 2 (aperta), mette le nozze dopo la morte di Ermia, ma «sposato da poco» era già nel testo approvato |
| P08 | «districando» le reti | regge | Ricostruzione, cambia una parola |
| P14 | Branchie, polmone, soffocamento nella rete, muso fuori | vero | *Storia degli animali* VIII 2 e *Parti degli animali* IV 13, aperte |
| P14 | Un piccolo, qualche volta due; il latte; la poppata vista | vero | *Storia* VI 12 e II, aperte: «this phenomenon has been actually witnessed». Che l'abbiano vista altri lo dice il greco citato in C73, non aperto |
| P14 | Un posto fuori dai pesci; la definizione da precisare | vero | *Storia* I 6 (uccelli, pesci e cetacei come generi distinti) e VIII 2 («supplement our definition»), aperte |
| P14 | «le cose in comune, e l'indirizzo non bastò» | regge come interpretazione | *Parti* I, aperta: non si spezzano i gruppi naturali. L'esempio di Aristotele sono gli uccelli; il testo non gli attribuisce la frase |
| P14 | «Qualcuno, annotò, lo aveva sentito russare» | vero | *Storia* IV, aperta |
| P18 | Retorica, ragionamento, indulgenza e gratitudine | vero | *Confutazioni sofistiche*, chiusa, aperta. Che prima non ci fosse niente è detto da lui, e il testo lo attribuisce |
| P18 | La regola del ragionamento | vero | *Analitici primi* I 1, aperta |
| P18 | Da un inizio sbagliato «si può» arrivare nel posto sbagliato | vero | *Analitici primi* II 2, aperta: da premesse false può uscire anche il vero. Il «si può» lo rispetta |
| P25 | Chi è schiavo soltanto per legge | vero, vedi A-01 | *Politica* I 6, aperta: viene subito dopo la conclusione, come dice il testo |
| P27 | «lo zio, o forse il padre, di sua moglie» | vero | Diogene V («his daughter or his niece») e Strabone XIII 1, 57 («his brother's daughter»), aperte. Eusebio la dice sorella e figlia adottiva |
| P38 | «pare, non tutto Aristotele era passato di lì» | regge, più prudente di prima | Strabone XIII 1, 54, aperta. Ateneo (C78) non aperto. Va d'accordo con la nota 5 |
| P51 | «adesso erano corsi obbligatori» | vero | Hasse, Stanford Encyclopedia, aperta: «mandatory reading for the students» |
| P52 | «rimaneggiato da qualcuno che scriveva in arabo» | vero | Hasse, aperta: autore anonimo che riordina passi di Proclo. Taylor (C80) non aperto |
| P59 | «ma non al palmo»: qualche metro, un batter d'occhio | vero, corregge una frase troppo larga | Calcolo rifatto con dati miei: fra 2,9 e 4,8 metri, fra 0,07 e 0,11 secondi |
| P67, nota 2 | I rimandi a uovo, api e delfino | veri | Uovo VI 3, delfino VI 12 e VIII 2, *Parti* IV 13: controllati. Il rimando alle api (III 10) non l'ho controllato |
| P68, nota 3 | *Politica* I, capitoli 5, 6 e 13 | vero | Aperta: i tre passi sono in quei capitoli |
| P72, nota 7 | Statuto del 1255, circolare di Tolosa, altri libri in elenco | vero | *Chartularium* I, trascrizione di archive.org, aperta: n. 246 e p. 131 |
| P73, nota 8 | Titolo e luogo di stampa dei *Discorsi* | regge | Non riaperta: C59 e C84 danno Leida 1638, giornata prima |
| P75, nota 10 | Delle Chiaje e l'argonauta | vero | *Memorie* II, pp. 223-224, trascrizione di archive.org, aperta: lo credette «qualche porzione de' cirri», poi usò il microscopio e cercò fra i vermi intestinali |

Le note 4, 5, 6 e 9 cambiano soltanto numero.

**Fonti che smentiscono il registro: nessuna.** Il risultato è una conferma. Le frasi nuove non tolgono cautele: P27, P38 e P59 ne aggiungono.

## 3. Rilievi bloccanti

Nessuno.

## 4. Rilievi consultivi

### A-01 · C75 · manuscript_error · ADVISORY

- **Dove:** P25, «chi è schiavo soltanto per legge, perché lo hanno preso in guerra, e per lui il discorso non vale».
- **Tipo e gravità:** FACT, P2.
- **Prova:** *Politica* I 6 distingue chi è schiavo per legge da chi lo è per natura, e il testo lo riporta bene. In I 8, però, Aristotele chiama giusta per natura la guerra contro chi è nato per essere comandato e non si sottomette («war of such a kind is naturally just»). La prova è certa; quanto pesi sulla lettura è un giudizio.
- **Che cosa crede il lettore:** può credere che Aristotele escludesse tutti i prigionieri di guerra. «Soltanto» lo evita a chi legge con attenzione, perciò non è un P0.
- **Intervento minimo:** «chi è schiavo soltanto per legge, perché lo hanno preso in guerra senza che lo fosse per natura, e per lui il discorso non vale».
- **Costo:** sei parole in più, e la frase perde un po' di secchezza.
- **Esito:** aperto.

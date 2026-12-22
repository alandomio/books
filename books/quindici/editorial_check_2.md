# Editorial check, chapter 2: regressions only

**Verdict: PASS.** 0 BLOCKING, 0 ADVISORY.

## What changed

I compared `chapter_2.md` with `.ralph/chapter_2/approved_text.md` using both a line diff and a word diff. I also confirmed that `.ralph/chapter_2/paragraphs.md` is the same text, split into paragraphs. Only two passages differ. Every other paragraph, including the timeline (P56) and all 27 footnote definitions (P57-P83), is word for word the approved text.

1. **P07, sentence cut.** The approved text opened the paragraph with: «La domanda è quanto, di ciò che si legge a 760b, sia di Aristotele, e quanto sia di chi lo ha ordinato, copiato, tradotto, commentato e infine prescritto.» The editorial pass removed it. The sentence framed a question and asserted no fact. What remains of P07 («Aristotele è stato letto e commentato per quasi due millenni. A farne una lettura obbligatoria nelle università fu, nel XIII secolo, una facoltà con i suoi statuti.») is unchanged and is no more misleading without it. This cut is not a regression.
2. **P27, clause reworded (C08).** «Da chi, le fonti tarde non lo dicono allo stesso modo:» became «Le fonti tarde non concordano sul nome:». After the colon, the wording is unchanged: Diogene Laerzio gives Eurimedonte or, according to Favorino, Demofilo; Ateneo combines the two names. The new clause states the same thing as the old one: the late sources disagree about who the accuser was. Substance, attribution and degree of certainty are the same, and the text still keeps Diogene Laerzio's alternative attribution apart from Ateneo's combined version. That distinction is what locked finding B-10 required.

## Locked findings

| Finding | Claim | Status | Sentence of the new text that keeps the correction |
|---|---|---|---|
| B-01 | C14 | kept | P29: «Lì, scrive Strabone, ebbero accesso a quei libri il grammatico Tirannione e alcuni librai, di cui non fa il nome.» P30: «La prima è una data: Silla prese la biblioteca di Apellicone nell'84, al ritorno da Efeso, due anni dopo la presa di Atene, e la portò in Italia solo dopo. […] In Strabone Andronico non compare.» P56: «**84 a.C.** Silla si impadronisce della biblioteca di Apellicone, poi portata a Roma (secondo Plutarco).» |
| B-02 | C21 | kept | P19: «Aristotele ragiona per rapporti, con grandezze indicate da lettere ed esempi come il doppio, ma senza equazioni e senza misure.» P65 ([^9]): «La frase finale, 216b20-21, […] non va confusa con la conclusione del capitolo 9, a 217b20.» |
| B-03 | C03 | kept | P12: «Il secondo riguarda il cambiamento: […] lo argomenta nella *Metafisica*.» P61 ([^5]): «In *Fisica* II.2, 193b35-194a12, la critica è un'altra […]» |
| B-04 | C17 | kept | P05: «Qua e là si sospettano le cuciture di un editore venuto dopo, difficili da isolare; la dottrina, però, nei trattati giudicati autentici è riconoscibilmente la sua.» |
| B-05 | C18 | kept | P16: «Nel *De generatione animalium* torna su quel braccio e smentisce proprio i pescatori […]» P17: «Gli esemplari non li aveva trovati lui: li aveva raccolti a Nizza Laurillard […]», with the name *Hectocotylus octopodis*. P63 ([^7]) unchanged. |
| B-06 | C38 | kept | P51: «Più tardi nello stesso mese, a Oxford, l'arcivescovo di Canterbury Robert Kilwardby condannò una serie di tesi fra le quali c'erano proprio quelle due. Nel 1325, due anni dopo la canonizzazione di Tommaso […]» |
| B-07 | C27 | kept | P36: «la Casa della Sapienza, la *Bayt al-Hikma*, non fu l'accademia di quelle traduzioni dal greco, ma una biblioteca e un archivio di corte, legati soprattutto ai testi persiani.» |
| B-08 | C31 | kept | P41: «Gundisalvo, con collaboratori come Avendauth, tradusse trattati di al-Farabi e di Avicenna, non opere di Aristotele.» |
| B-09 | C15 | kept | P31: «Secondo la ricostruzione tradizionale, quella che Barnes mette in dubbio, […] che l'etichetta risalga ad Andronico, però, è a sua volta discusso.» P72 ([^16]): «La ricostruzione tradizionale è criticata in Barnes 1997; […] Silvestre […] pp. 12-14.» |
| B-10 | C08 | kept (reworded) | P27: «Le fonti tarde non concordano sul nome: secondo Diogene Laerzio l'accusatore fu Eurimedonte, lo ierofante, oppure, secondo Favorino che lui stesso cita, Demofilo; Ateneo mette insieme i due nomi e fa di Demofilo l'accusatore, su istigazione di Eurimedonte.» |
| B-11 | C04 | kept | P13: «poi circa due anni sull'isola di Lesbo, a Mitilene, insieme a Teofrasto: fra il 345 e il 343, secondo la cronologia di Apollodoro che Diogene Laerzio riporta.» |
| B-12 | C32 | kept | P43 unchanged; P76 ([^20]) still cites Dod 1982 for Moerbeke's translations and keeps Hasse only for the Proclus translation of 1268. |
| B-13 | C39 | kept | P53: «C'era quasi tutto, ma non la *Retorica* e la *Poetica*: un'edizione greca completa uscì solo a Basilea, nel 1531.» P81 ([^25]) unchanged. |

Twelve of the 13 accepted wordings in `locked_findings.json` appear verbatim in the new text. B-10's wording differs only in the clause discussed above.

## Sources checked

- **C08, Diogene Laerzio V.5** (Hicks translation, Wikisource, *Lives of the Eminent Philosophers*, Book V): «he was indicted for impiety by Eurymedon the hierophant, or, according to Favorinus in his Miscellaneous History, by Demophilus». The two names are given as alternatives, which matches P27, so «non concordano sul nome» is supported by Diogene Laerzio alone.
- **C08, Ateneo XV.696a-b**: I could not reach an online text. Thayer has no English text of Book 15, and neither Perseus nor attalus.org has a usable text. The clause about Ateneo is word for word the approved text, which was already cleared under B-10, so it is not raised again. I have not verified it myself in this run.
- **C14 and the other locked claims**: the text is word for word the approved and accepted wording, so I did not reopen their sources.

## BLOCKING findings

None.

## ADVISORY notes

None.

# Editorial check, chapter 3: regressions only

**Verdict: PASS.** 0 BLOCKING, 0 ADVISORY.

## What changed

I compared `chapter_3.md` with `.ralph/chapter_3/approved_text.md` using a line diff and a word diff, and confirmed that `.ralph/chapter_3/paragraphs.md` is the same text as the chapter. Six sentences differ, in five paragraphs. Every other paragraph is word for word the approved text, including the timeline (P70) and all 59 footnote definitions (P71-P129). Nothing was added, cut or moved into a note, and no number, quote or name changed.

1. **P36, two sentences reworded (C33).**
   - «A Gesù quell'attesa la attribuisce Marco, in una frase:» became «Marco attribuisce quell'attesa anche a Gesù, in una frase:». The expectation is still Mark's attribution, not a fact about Jesus. «Anche» refers to the first Christians, named in the sentence before.
   - «Se le parole siano sue è discusso.» became «Gli studiosi discutono se le parole siano sue.» The saying is still disputed, and no majority is claimed for either side. The ledger gives the status as «contesa».
2. **P52, sentence reworded (C67).** «Della lingua di Gesù sono rimaste nel greco di Marco poche parole.» became «Il greco di Marco conserva poche parole della lingua di Gesù.» The claim is the same and is still limited to Mark.
3. **P57, sentence reworded (C70).** «Quanto grande, gli studiosi lo stimano da pochissimi dati:» became «Gli studiosi ne stimano il numero da pochissimi dati:». The figures are still estimates from very little data, the range is still 2 to 10% of the empire's population, and «secondo gli autori» is still there.
4. **P62, sentence reworded (C71).** «Che cosa sarebbe accaduto senza Costantino, il modello non può dirlo.» became «Il modello non può dire come sarebbe andata senza Costantino.» The limit on the model is as firm as before. «E riguarda soltanto il numero dei cristiani» still has the model as its subject.
5. **P64, clause reworded (C78).** «quanto fossero obbediti, famiglia per famiglia, è difficile saperlo» became «è difficile sapere quanto fossero obbediti, famiglia per famiglia». Only the word order changed.

None of the reworded sentences contains irony, a scene, a causal conclusion or a judgement of responsibility.

## Locked findings

| Finding | Claim | Status | Sentence of the new text that keeps the correction |
|---|---|---|---|
| B-01 | C78 | kept (last clause reordered) | P64: «Contro quelli c'erano già altre leggi. Nel 341 una ordinava di abolire «la follia dei sacrifici», ed entro il 356 altre due avevano chiuso i templi, vietato di entrarvi e stabilito la pena di morte per chi sacrificava.» and «Teodosio lo rinnovò e lo estese.» P70: «**391-392** Teodosio rinnova ed estende il divieto dei culti pagani.» P126 ([^56]) unchanged. |
| B-02 | C72 | kept | P58: «La tolleranza non aspettò l'accordo di Milano. Secondo Lattanzio, autore cristiano vicino alla corte imperiale, Costantino appena preso il potere, nel 306, per prima cosa restituì i cristiani al loro culto; è probabile che la misura valesse soltanto nei territori che allora governava.» P120 ([^50]), with Gallienus, unchanged. |
| B-03 | C07 | kept | P55: «I cristiani, rispose, non andavano ricercati; ma se erano denunciati e riconosciuti colpevoli andavano puniti, salvo chi negava di essere cristiano e lo dimostrava rendendo culto agli dèi.» P118 ([^48]), with the complete Latin, unchanged. |
| B-04 | C33 | kept (reworded) | P36: «Gli studiosi discutono se le parole siano sue. Chi le ritiene di Gesù può far valere che una profezia non compiuta era imbarazzante […] Per il biblista John P. Meier è invece più probabile che vengano da un profeta cristiano della prima generazione». The near expectation still rests on Paul. P99 ([^29]) unchanged. |
| B-05 | C36 | kept | P37: «L'origine della prima istruzione è discussa. Per John P. Meier è più probabile che venga da un gruppo di cristiani della prima generazione, contrari ad annunciare il vangelo ai non ebrei.» P100 ([^30]) unchanged. |
| B-06 | C71 | kept (reworded) | P62: «Secondo lo storico Bart Ehrman la sua conversione può avere contribuito, ma nella curva della crescita non si vede uno scatto.» and «uno è proprio il punto d'arrivo: trenta milioni di cristiani nel 400, circa metà dell'impero. Il modello non può dire come sarebbe andata senza Costantino.» P124 ([^54]) unchanged. |
| B-07 | C52 | kept | P13: «Pietro segue Gesù fin dentro il cortile del sommo sacerdote; il Vangelo di Giovanni vi fa entrare anche un altro discepolo. Per Martin nessuno di loro sarebbe stato ammesso agli interrogatori». |

Eleven of the fourteen accepted passages in `locked_findings.json` appear verbatim in the new text. The other three (P36, P62, P64) differ only in the sentences listed above.

## Sources checked

- **C33:** Mark 9:1 and 1 Thessalonians 4:15-17, in an English translation (bible-api.com), not the SBL Greek text the ledger cites. Mark puts the saying in Jesus' mouth. Paul writes «we who are alive, who are left until the coming of the Lord». Both match P36.
- **C67:** Mark 15:34 in the same translation, with 5:41, 7:34 and 14:36 for the other Aramaic words in Mark; Martin, lecture 13, transcript (Open Yale Courses): Jesus «spoke mainly Aramaic». Both match P52.
- **C70 and C71:** Lucero, arXiv:2111.08833v1, full text. Section 2 takes 30 million Christians in 400 as one of the four input estimates, and the paper calls the data «at the most, rough estimates of four data points». The conclusion says the conversion «may have contributed to the growth» but «does not seem to have produced a noticeable impact in the growth pattern». For C70 the paper gives Stark's and Ehrman's figures.
- **C78:** *Codex Theodosianus* XVI.10.10 and XVI.10.12, Latin text (The Latin Library): the dates, the ban on sacrifices and on entering temples, the domestic rites, and the treatment as *maiestas* match P64.

**Not reopened in this run:** Meier, *A Marginal Jew* (C33, C36), and O'Neill's review with the Harnack and MacMullen figures (C70). I do not count them as verified here. The sentences that rest on them are word for word the approved text, except that P36 and P57 have the rewordings described above.

For the other locked claims (C07, C36, C52, C72) the text is the accepted wording verbatim, so I did not reopen their sources.

## BLOCKING findings

None.

## ADVISORY notes

None.

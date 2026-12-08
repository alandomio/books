# Capitolo 13 — Struttura: "Haber. Il pane e il gas"

**Core question (da PRD.md § 4):** Come lo stesso chimico rende possibile nutrire metà dell'umanità e inaugura la guerra chimica, e che cosa della sintesi dell'ammoniaca appartiene a Bosch e alla BASF?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** narrazione parallela (il pane e il gas): due fili, l'ammoniaca di sintesi e la guerra chimica, si alternano e si toccano negli stessi anni e nello stesso uomo; nessuno dei due è epilogo dell'altro, e la biografia di Haber è il tronco comune da cui partono entrambi.
**Target indicativo:** circa 6500 parole

## Pre-flight checks (Architect)

- **Continuity check:** non applicabile all'impianto: `chapter_index.md` non esiste ancora.
- **Glossary check:** non applicabile all'impianto: `NARRATIVE_GLOSSARY.md` non esiste ancora.
- **Repertorio di metodo (PRD.md § 6):** l'ipotesi è che qui porti il peso la **linea**, forse tracciata due volte e in direzioni opposte: per il pane (l'ammoniaca di sintesi) potrebbe allontanarsi da Haber verso Bosch, Mittasch e l'industria; per il gas (la guerra chimica) potrebbe passare vicinissima alla persona, se le fonti confermano che Haber la volle, la organizzò e la difese. Il **grado di certezza** è alto per i fatti scientifici e militari e delicato per la vita privata (la morte di Clara Immerwahr). La **seconda vita** comprende il processo Haber-Bosch nel mondo, i fertilizzanti e la catena, da non collassare, che porta dai laboratori di Haber al Zyklon B.
- **Capitolo pilota:** è uno dei tre capitoli pilota del libro (con Confucio e Gutenberg); la sua architettura parallela è la prova che il libro non impone una sola forma narrativa.
- **Sovrapposizioni con altri capitoli:** l'energia e la macchina a vapore sono del capitolo 9 (Watt): qui l'industrializzazione è cibo e chimica. La Shoah è del capitolo 14 (Hitler): qui il Zyklon B entra solo come anello della catena tecnica e del destino della famiglia di Haber, senza raccontare lo sterminio. Pasteur (capitolo 12) ha già dato il laboratorio come luogo: qui il luogo nuovo è l'impianto industriale.

## Ipotesi di lavoro [HYPOTHESIS]

Ipotesi: Haber dimostrò in laboratorio che si poteva fissare l'azoto dell'aria, Bosch e la BASF ne fecero l'industria che oggi nutre circa metà dell'umanità, e lo stesso Haber, per scelta personale, mise la sua scienza al servizio della guerra chimica; se il dossier lo conferma, è il capitolo con il contrasto più netto del libro, con due linee opposte nello stesso uomo.

**Domanda di ricerca:** Per la sintesi dell'ammoniaca e per la guerra chimica, che cosa fu iniziativa e lavoro di Haber, che cosa di Le Rossignol, Bosch, Mittasch, della BASF, dei comandi militari e dello Stato, e quali anelli collegano, o non collegano, il suo istituto al Zyklon B?

**Che cosa la smentirebbe o la correggerebbe:**
- Se le fonti militari e d'archivio mostrassero che la guerra chimica fu chiesta e impostata dai comandi, e che Haber ne fu soprattutto un esecutore, la linea per il gas si allontanerebbe dalla persona.
- Se il contributo di Le Rossignol all'apparato del 1909, o quello di Bosch e Mittasch all'industria, risultasse diverso da quello supposto, o se i processi alternativi (Frank-Caro, Birkeland-Eyde) fossero stati vicini a una scala comparabile, la linea per il pane si sposterebbe.
- Se emergessero documenti coevi sulle ragioni di Clara Immerwahr, o un ruolo dell'istituto di Haber nello sviluppo del Zyklon B diverso da quello qui supposto, le parti corrispondenti andrebbero riscritte.

## Grado di certezza

Haber è documentato da pubblicazioni, brevetti, archivi della BASF, archivi militari tedeschi, corrispondenza e testimonianze. Il punto fragile è la vita privata, in particolare le ragioni del suicidio della prima moglie, che la letteratura e il teatro hanno spesso romanzato.

- **Documentato:** nascita a Breslavia (1868); conversione al cristianesimo (1892); Karlsruhe (dal 1894); dimostrazione della sintesi dell'ammoniaca al banco con circa 80-90 grammi l'ora (2 luglio 1909, cifra da verificare) davanti a Mittasch e Kranz della BASF, dopo che Bosch era ripartito per il guasto di un bullone; impianto di Oppau (1913); direzione del Kaiser-Wilhelm-Institut di chimica fisica (dal 1911); attacco al cloro a Ypres (22 aprile 1915); morte di Clara Immerwahr (2 maggio 1915) con la pistola di servizio del marito; Nobel per la chimica 1918 (assegnato nel 1919); dimissioni (aprile-maggio 1933) dopo le leggi razziali; morte a Basilea (29 gennaio 1934).
- **Tradizione:** che Clara Immerwahr si sia uccisa per protesta contro la guerra chimica (circola dalla biografia del 1993 di Gerit von Leitner e dal teatro; le fonti coeve non lo dicono esplicitamente); il progetto di estrarre oro dall'acqua di mare per pagare le riparazioni (documentato come progetto, 1920-1926; le motivazioni personali sono tradizione).
- **Ricostruzione:** il peso relativo di Haber, Le Rossignol e degli altri assistenti nella dimostrazione del 1909; il numero delle vittime di Ypres (le cifre variano molto); la frase "in tempo di pace lo scienziato appartiene al mondo, in tempo di guerra alla patria", attribuita a Haber (fonte da verificare).

## Aperture possibili

Sono opzioni, non un obbligo: l'Architect fase 2 sceglie in base al dossier. Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

1. **La scena documentata: Karlsruhe, laboratorio di chimica fisica, 2 luglio 1909** (data da verificare). Un apparato alto poco più di un metro, a pressione di circa 175 atmosfere e con un catalizzatore di osmio, fa gocciolare ammoniaca liquida. Ci sono Haber, il suo assistente britannico Robert Le Rossignol e gli uomini della BASF Alwin Mittasch e Julius Kranz. Carl Bosch era venuto anche lui, ma un bullone dell'apparato aveva ceduto, la prova era slittata di ore e Bosch se n'era andato prima che funzionasse: l'uomo che ne farà un'industria non vede il primo litro. **Grado di certezza:** la dimostrazione, il guasto del bullone e il ritardo sono nel racconto di Le Rossignol e nella lettera di Haber alla BASF del 3 luglio 1909; la partenza di Bosch prima della riuscita e la presenza di Mittasch e Kranz vanno confermate dal Researcher sulle stesse fonti. **Perché contiene il problema:** nella stanza ci sono già i due nomi del processo (Haber e Bosch), il collaboratore dimenticato (Le Rossignol), l'impresa che farà la scala (BASF) e l'alta pressione che servirà anche agli esplosivi.
2. **Il documento: la lettera di Haber alla BASF del 3 luglio 1909**, letta come testimonianza del giorno prima: che cosa dice Haber del risultato, a chi lo attribuisce, che cosa chiede. Adatta se il dossier ne dà il testo.
3. **Le due date accostate:** 2 luglio 1909 a Karlsruhe e 22 aprile 1915 a Ypres, il pomeriggio in cui, con il vento favorevole, si aprono circa 5.700 bombole di cloro e Haber, in uniforme da capitano, è al fronte (presenza sul campo e dettagli da verificare). È l'apertura più coerente con la narrazione parallela, purché nessuna delle due scene aggiunga dettagli che le fonti non danno. La scena di Ypres da sola aprirebbe sul gas e farebbe del pane un epilogo: meglio come apertura del filo del gas.

## Persona e seconda vita

- **Della persona:**
  - La termodinamica delle reazioni gassose (*Thermodynamik technischer Gasreaktionen*, 1905).
  - La dimostrazione di laboratorio della sintesi dell'ammoniaca da azoto e idrogeno ad alta pressione con catalizzatore (1908-1909), con Le Rossignol.
  - La direzione scientifica e organizzativa della guerra chimica tedesca (1915-1918): cloro a Ypres, poi fosgene e iprite; la difesa pubblica della sua legittimità.
  - L'istituto di Dahlem come centro della chimica fisica mondiale negli anni Venti.
  - Il patriottismo di un ebreo convertito e la rottura del 1933.
- **Della seconda vita (imprese, collaboratori, rivali, successori):**
  - **Carl Bosch** (Nobel 1931) e **Alwin Mittasch** alla BASF (1909-1913): alta pressione su scala industriale, reattori a doppia parete, ricerca del catalizzatore a base di ferro (circa 20.000 prove, cifra corrente da verificare); Oppau (1913), Leuna (1917).
  - **Predecessori e rivali:** Walther Nernst (misure 1904-1907 e polemica sulle costanti di equilibrio); Henry Le Chatelier (brevetto 1901, abbandonato dopo un'esplosione); processi alternativi già industriali e più energivori: Frank-Caro (calciocianammide, 1898-1905), Birkeland-Eyde (arco elettrico, Norvegia, 1903); il guano e il nitrato del Cile come fonte precedente.
  - **La guerra:** l'ammoniaca sintetica per i nitrati degli esplosivi che permise alla Germania di combattere nonostante il blocco del nitrato cileno (programma Bosch, 1914-1915).
  - **Il mondo dopo:** diffusione del processo dopo il 1918 e soprattutto dopo il 1945; la "rivoluzione verde"; circa il 48% della popolazione mondiale del 2008 nutrito grazie all'azoto di sintesi (Erisman e altri, *Nature Geoscience*, 2008); Vaclav Smil, *Enriching the Earth* (2001); costi ambientali (inquinamento da nitrati, gas serra).
  - **La catena del Zyklon:** l'istituto di Haber lavorò durante e dopo la guerra su fumiganti a base di acido cianidrico (Zyklon A, anni Venti, con la Degesch); il Zyklon B fu sviluppato da altri (Bruno Tesch, Walter Heerdt; anni Venti) per la disinfestazione e usato dalle SS ad Auschwitz dal 1941-1942. Membri della famiglia allargata di Haber morirono nei campi (da verificare chi e dove). Il capitolo dà gli anelli uno per uno.
- **Ipotesi sulla linea [HYPOTHESIS]:** per il pane la linea passerebbe lontano da Haber: la sua dimostrazione del 1909 era necessaria, ma senza Bosch e Mittasch non sarebbe esistito il processo industriale, e senza l'investimento della BASF non ci sarebbe stato nulla da nutrire; il dato del 48% sarebbe un risultato industriale collettivo. Per il gas la linea passerebbe vicinissima alla persona: se le fonti confermano che Haber propose, organizzò e diresse la guerra chimica e la difese fino alla fine, qui non c'è uno Stato o una scuola su cui spostare il peso, perché fu lui a convincere lo Stato. Per il Zyklon B la linea tornerebbe lontana: la catena tecnica esiste, ma il salto dalla disinfestazione allo sterminio sembra compiuto da altri, e il capitolo rifiuta di collassare la catena in una colpa. Due avvertenze di metodo: non essere responsabili di un uso successivo non rende equivalenti tutti gli usi di una tecnica; e un contributo causale, anche grande, non coincide con il merito né con la responsabilità morale. Se l'ipotesi regge, è il capitolo in cui una sola persona sta su due lati opposti della linea nello stesso decennio.

  Dimensioni da verificare nel dossier (categorie di analisi per il dossier e per `evidence_chapter_13.yaml`, non sezioni della prosa; per ciascuna vanno tenuti distinti i due fili):
  - **Origine:** pane: il "problema dell'azoto" (Crookes, 1898), la termodinamica di Haber, le misure di Nernst, il tentativo di Le Chatelier; gas: da verificare di chi fu l'iniziativa (Haber, comandi militari, industria chimica) e su quale precedente (gas irritanti, 1914).
  - **Realizzazione:** pane: ci aspettiamo che sia soprattutto di Bosch, Mittasch e della BASF (Oppau, Leuna); gas: di Haber con le unità di pionieri e l'industria.
  - **Diffusione:** pane: dopo il 1918 e soprattutto dopo il 1945, in tutto il mondo; gas: adottato da tutte le parti dopo Ypres.
  - **Controllo:** ci aspettiamo che Haber abbia controllato poco il pane dopo il contratto con la BASF, molto il gas fino al 1918 (da verificare), nulla dell'uso del Zyklon B da parte delle SS.
  - **Conseguenze:** pane: circa metà dell'umanità nutrita (Erisman e altri, 2008), munizioni per la guerra, costi ambientali; gas: morti e feriti, e la reazione internazionale contro le armi chimiche (per esempio il Protocollo di Ginevra del 1925, da verificare).
  - **Memoria:** Nobel contestato, commemorazione del 1935, lunga ambivalenza tedesca; la figura di Clara Immerwahr riletta dal teatro e dalla biografia del 1993.

## Punti contesi

1. **"Haber nutre metà dell'umanità."** Il dato di Erisman e altri (2008: circa il 48% della popolazione mondiale) riguarda un risultato industriale e agricolo collettivo; Smil (2001) dà stime vicine. Il capitolo dà il numero con la fonte e con la precisazione su chi lo ha reso possibile.
2. **Bosch.** Il processo si chiama Haber-Bosch, e Bosch ebbe il suo Nobel (1931) proprio per l'alta pressione industriale. Il capitolo dà a Bosch e Mittasch lo spazio dell'ingegnerizzazione, non una nota.
3. **Le Rossignol.** Il collaboratore britannico che costruì l'apparato del 1909 è spesso dimenticato; Haber gli riconobbe una parte delle royalties (da verificare). Il capitolo lo nomina.
4. **Alternative coeve.** Frank-Caro e Birkeland-Eyde fissavano già l'azoto, con più energia; senza Haber l'azoto di sintesi sarebbe arrivato comunque, più tardi o più caro? Il capitolo presenta il controfattuale con le prove, senza risolverlo.
5. **Il suicidio di Clara Immerwahr.** Prima donna dottore in chimica a Breslavia (1900). La lettura "suicidio per protesta contro il gas" si è affermata tardi (von Leitner, 1993); Bretislav Friedrich e Dieter Hoffmann (2016-2017) mostrano che le fonti coeve non permettono di affermarlo. Il capitolo dice che cosa è documentato (data, modalità, contesto) e che cosa è interpretazione.
6. **Ypres.** Numero dei morti del 22 aprile 1915: cifre diverse nelle fonti (da poche centinaia a 5.000, da verificare). Il capitolo dà la forbice e il suo perché. La Germania non fu la prima a usare gas irritanti (lacrimogeni francesi, 1914), ma fu la prima a usare un gas letale su larga scala.
7. **Haber e il Zyklon.** La frase "Haber inventò il gas di Auschwitz" è sbagliata: il capitolo dà la catena istituzionale e temporale degli anelli.
8. **Il Nobel del 1918.** Contestato all'epoca da scienziati francesi e britannici (alcuni boicottarono la cerimonia, da verificare); il capitolo lo usa come documento della ambivalenza, non come verdetto.

## NUF — Narrative Utility Functions

```
utility(factual) [BLOCCANTE]: Il filo del pane è dato con date, cifre e fonti: dimostrazione del 1909 (data, pressione, catalizzatore, resa, presenti), Oppau (1913) e Leuna (1917), blocco del nitrato cileno e programma Bosch (1914-1915), dati di Smil (2001) ed Erisman e altri (2008) → score += 1

utility(factual) [BLOCCANTE]: Il filo del gas è dato con date, cifre e fonti: Ypres (22 aprile 1915, bombole, cloro, forbice delle vittime), ruolo documentato di Haber, morte di Clara Immerwahr (2 maggio 1915) con ciò che dicono le fonti coeve, anelli della catena del Zyklon con le loro date (Zyklon A, Zyklon B di Tesch e Heerdt, uso delle SS dal 1941-1942) → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere, per ciascun filo, che cosa fu di Haber e che cosa di predecessori e rivali (Nernst, Le Chatelier), collaboratori (Le Rossignol), ingegneri e impresa (Bosch, Mittasch, BASF), comandi militari e Stato, e tenere separati per ciascun anello contributo causale e responsabilità per l'uso → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può dire che cosa è documentato, che cosa è tradizione e che cosa è ricostruzione (la parte di Le Rossignol, i morti di Ypres, le ragioni di Clara Immerwahr), e dove le fonti non permettono di sapere → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può spiegare in poche frasi perché fissare l'azoto dell'aria era un problema e che cosa servì per risolverlo (pressione, temperatura, catalizzatore, scala) → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: I due fili restano ugualmente vivi fino in fondo, nessuno ridotto a epilogo dell'altro; il contrasto nello stesso uomo emerge dall'accostamento dei fatti, non da formule.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)

Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro. La riga **Filo** indica a quale dei due racconti appartiene il beat; l'alternanza proposta è pane / tronco comune / pane / gas / incrocio / gas / pane, e l'ordine degli ultimi due beat è aperto.

### Beat 1 — "Il tubo che gocciola"
**Core question:** Che cosa vedono Mittasch e Kranz nel laboratorio di Karlsruhe il 2 luglio 1909, e perché Bosch non c'è più?
**Tag:** [ALL] [VITA]
**Filo:** pane
**Target:** 950 parole circa
**Funzione:** Scena → Problema (perché l'azoto contava)
**Key facts da cercare (Researcher):**
- Data, pressione (circa 175 atmosfere), temperatura, catalizzatore e resa della dimostrazione; ruolo di Le Rossignol; il bullone ceduto e la partenza di Bosch (racconto di Le Rossignol, lettera di Haber del 3 luglio 1909).
- Il contratto Haber-BASF (1908) e le royalties.
- Il "problema dell'azoto": discorso di William Crookes alla British Association (1898) sul grano e il nitrato cileno.

### Beat 2 — "Un ebreo di Breslavia"
**Core question:** Chi è Haber prima della fama, e che cosa vuole?
**Tag:** [GENERAL] [VITA]
**Filo:** tronco comune
**Target:** 850 parole circa
**Funzione:** Ritratto → Ambizione
**Key facts da cercare (Researcher):**
- Famiglia, morte della madre, rapporto con il padre commerciante di coloranti.
- Conversione (1892), carriera a Karlsruhe, il libro del 1905, la polemica con Nernst (1907).
- Clara Immerwahr: dottorato (1900), matrimonio (1901), rinuncia alla carriera.
- Il KWI di Dahlem (1911) e il ruolo di Haber come direttore.

### Beat 3 — "Da un metro a Oppau"
**Core question:** Come un apparato da laboratorio diventa una fabbrica, e di chi è il merito?
**Tag:** [GENERAL] [SECONDA VITA]
**Filo:** pane
**Target:** 900 parole circa
**Funzione:** Passaggio di scala → Debiti
**Key facts da cercare (Researcher):**
- Bosch, Mittasch, reattori, catalizzatore al ferro, numero di prove; Oppau (settembre 1913), produzione iniziale.
- Le Chatelier (1901), Frank-Caro, Birkeland-Eyde: rese e costi energetici a confronto.

### Beat 4 — "Il vento di Ypres"
**Core question:** Perché un chimico già celebre sceglie di dirigere la guerra chimica, e che cosa accade dieci giorni dopo?
**Tag:** [ALL] [VITA]
**Filo:** gas
**Target:** 1.100 parole circa
**Funzione:** Scelta → Conseguenze immediate
**Key facts da cercare (Researcher):**
- 22 aprile 1915: bombole, tonnellate di cloro, settore del fronte, truppe colpite (francesi e coloniali algerine), forbice delle vittime.
- Ruolo di Haber (grado, presenza sul campo), unità di pionieri (con Hahn, Franck, Hertz: da verificare).
- 2 maggio 1915: morte di Clara Immerwahr; partenza di Haber per il fronte orientale il giorno dopo; che cosa dicono le fonti coeve.

### Beat 5 — "Il pane e le munizioni"
**Core question:** Che cosa fece l'ammoniaca di sintesi durante la guerra, e come fu giudicato nel 1918-1919 l'uomo che stava su entrambi i fili?
**Tag:** [ALL] [SECONDA VITA]
**Filo:** incrocio dei due fili
**Target:** 850 parole circa
**Funzione:** Convergenza → Giudizio dei contemporanei
**Key facts da cercare (Researcher):**
- Blocco del nitrato cileno, programma Bosch (1914-1915), Leuna (1917).
- Nobel 1918 e le reazioni; l'oro dal mare (1920-1926).

### Beat 6 — "Gli anelli della catena"
**Core question:** Che legame c'è fra l'istituto di Haber e il gas usato ad Auschwitz, e che cosa accade a Haber e ai suoi quando il regime lo respinge?
**Tag:** [EXPERT] [SECONDA VITA]
**Filo:** gas
**Target:** 1.000 parole circa
**Funzione:** Catena anello per anello → Rottura del 1933
**Key facts da cercare (Researcher):**
- Ricerche sui fumiganti all'istituto e la Degesch (1917-1920); Zyklon A e B; Tesch, Heerdt.
- Uso del Zyklon B ad Auschwitz dal 1941-1942, con fonte.
- Dimissioni del 1933 e lettera a Bernhard Rust; esilio a Cambridge; morte a Basilea (1934).
- Membri della famiglia di Haber vittime della Shoah (nomi e luoghi da verificare); il figlio Hermann e la sua morte (1946) (da verificare).
- La memoria di Haber in Germania: il convegno commemorativo del 1935 vietato e tenuto lo stesso (da verificare).

### Beat 7 — "Metà dell'umanità"
**Core question:** Che cosa è diventato il processo dopo il 1918 e dopo il 1945, e a chi appartiene il pane di oggi?
**Tag:** [ALL] [SECONDA VITA]
**Filo:** pane
**Target:** 850 parole circa
**Funzione:** Allargamento → Bilancio con costi
**Key facts da cercare (Researcher):**
- Diffusione mondiale del processo, rivoluzione verde, dati di Smil (2001) ed Erisman e altri (2008); costi ambientali.
- Produzione mondiale di ammoniaca oggi.

## REVIEWER READINESS NOTES

- **Tension points:** (1) lo stesso tubo per il pane e per gli esplosivi; (2) Ypres (22 aprile 1915) e la morte di Clara Immerwahr (2 maggio 1915) a dieci giorni di distanza; (3) il patriota respinto dalla patria nel 1933.
- **Catene da rendere esplicite:** problema dell'azoto → dimostrazione 1909 → BASF → Oppau → nitrati per la guerra → fertilizzanti nel mondo → circa metà dell'umanità; Haber → organizzazione della guerra chimica → Ypres; istituto → fumiganti → Degesch → Zyklon B (altri) → uso delle SS (altri).
- **Guardie di proporzionalità:** la guerra chimica fu usata da tutte le parti dopo Ypres e causò una piccola quota dei morti della guerra (da dare con fonte): il capitolo dice entrambe le cose senza attenuare la scelta di Haber. La vita privata di Clara Immerwahr non si usa come strumento retorico: si dice quello che le fonti dicono. Le due linee, se il dossier le conferma, emergono dove il materiale lo permette, non in un paragrafo finale obbligato.

## RESEARCHER BRIEF

- **Web search terms:** "Haber ammonia demonstration July 1909 Bosch Mittasch Le Rossignol", "Oppau 1913 ammonia production tonnes", "Erisman 2008 Nature Geoscience century of ammonia synthesis 48%", "Smil Enriching the Earth", "Ypres 22 April 1915 chlorine casualties estimates", "Clara Immerwahr suicide sources Friedrich Hoffmann", "Zyklon B development Degesch Haber institute", "Haber resignation letter 1933 Rust"; italiano: "Haber Bosch processo ammoniaca storia"; tedesco: "Haber Ammoniaksynthese 2. Juli 1909", "Clara Immerwahr Quellen Freitod", "Kaiser-Wilhelm-Institut physikalische Chemie Gaskrieg".
- **Document types to prioritize:** Margit Szöllösi-Janze, *Fritz Haber 1868-1934* (1998); Dietrich Stoltzenberg, *Fritz Haber* (1994, trad. ingl. 2004); Daniel Charles, *Master Mind* (2005); Thomas Hager, *The Alchemy of Air* (2008); Vaclav Smil (2001); Bretislav Friedrich e Dieter Hoffmann sugli studi su Clara Immerwahr; archivio storico della BASF; archivio della Max-Planck-Gesellschaft.
- **Facts to hunt for:** resa della dimostrazione del 1909; produzione di Oppau nel 1913 e di Leuna nel 1918; tonnellate di cloro a Ypres e forbice delle vittime; quota dei morti da gas sul totale della prima guerra mondiale; produzione mondiale di ammoniaca oggi; nomi dei familiari vittime della Shoah; di chi fu l'iniziativa della guerra chimica (Haber, comandi, industria).
- Oltre al dossier, scrivere `evidence_chapter_13.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET

- **Word count:** circa 6500 parole (indicativo)
- **Apertura:** come opzione, il laboratorio di Karlsruhe il 2 luglio 1909, con un apparato alto un metro che fa gocciolare ammoniaca e Bosch già ripartito; in alternativa le due date, Karlsruhe 1909 e Ypres 1915, accostate senza commento.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. Può lasciare aperta la domanda su come pesare, nello stesso uomo, un contributo diffuso e collettivo e una scelta personale.

# Capitolo 5 — Struttura: "Gengis Khan. Il sistema della steppa"

**Core question (da PRD.md § 4):** Come un ragazzo abbandonato della steppa costruisce l'impero contiguo più vasto della storia, e che cosa dei suoi effetti appartiene a lui e che cosa ai suoi successori?
**Audience tag capitolo (PRD.md § 4):** [ALL]
**Stato struttura:** SCAFFOLDED — ipotesi d'impianto dell'8 dicembre 2026, scritta prima di qualunque dossier e prima del notebook NotebookLM. Diventa RESEARCH_VALIDATED solo dopo l'Architect fase 2 (INSTRUCTION.md § Architect). Tesi, linea e beat sono ipotesi: il Researcher può smentirle.
**Architettura suggerita (BOOK_ARCHITECTURE.md, non vincolante):** racconto sistemico: il protagonista è il sistema di potere (unità decimali, guardia, legge, posta, scrittura, kuriltai), raccontato in come nasce dalla steppa, come funziona in guerra e come sopravvive al fondatore; la persona entra come chi lo progetta, non come eroe di una cronaca di battaglie.
**Target indicativo:** circa 6500 parole

## Pre-flight checks (Architect)
- **Continuity check:** non applicabile all'impianto (`chapter_index.md` non esiste ancora). Alla revisione: l'ipotesi d'impianto è una linea vicina alla persona per la costruzione e lontana per gli effetti di lungo periodo; va confrontata con il capitolo 4 (Maometto), dove l'ipotesi è una linea che cambia posizione a una data, solo se i due dossier confermano le rispettive ipotesi.
- **Glossary check:** non applicabile all'impianto (`NARRATIVE_GLOSSARY.md` non esiste ancora). Candidati: *kuriltai*, *decimale (sistema)*, *yam*, *Pax Mongolica*, *Yassa*.
- **Repertorio di metodo (PRD.md § 6):** porta il peso la **seconda vita** in senso stretto: gli effetti attribuiti a Gengis Khan (rete eurasiatica, morti, trasferimenti tecnologici) sembrano in gran parte dei successori. Il **grado di certezza** è medio: una fonte mongola quasi coeva ma epica, fonti persiane e cinesi ostili o di corte.
- **Sovrapposizioni con altri capitoli:** Napoleone (capitolo 10) e Hitler (capitolo 14) hanno la stessa struttura dell'ascesa del conquistatore: questo capitolo non deve fare il modello generale del conquistatore, ma raccontare un sistema sociale e militare specifico della steppa. La presa di Baghdad (1258) chiude un'epoca anche per il mondo islamico del capitolo 4: qui si racconta come atto di Hülegü, una sola volta. La carta e la stampa sono del capitolo 6 (Gutenberg): qui al massimo la datazione della carta nel mondo islamico e in Europa, se serve.

## Ipotesi di lavoro [HYPOTHESIS]
Ipotesi: Temüjin costruì da sé, fra il 1180 e il 1227, un sistema politico e militare nuovo (unità decimali, pratica antica della steppa, usate per spezzare le tribù sotto comandanti scelti per lealtà, lealtà personale al posto del clan, una legge e una posta a cavallo) e con esso un impero; ma le distruzioni più grandi, la rete che collegò l'Eurasia e i trasferimenti di tecniche attribuiti a lui apparterrebbero in larga parte ai figli e ai nipoti, nei cinquant'anni dopo la sua morte.

**Domanda di ricerca:** quali elementi del sistema mongolo sono attestati come creati o riorganizzati da Temüjin entro il 1227, quali ereditati dalla steppa, e quali effetti (conquiste, morti, scambi) si collocano dopo la sua morte e sotto quali successori?

**Che cosa la smentirebbe o la correggerebbe:**
- Prove che l'uso delle unità decimali contro i clan, la guardia e la posta fossero già diffusi presso Khitan, Jurchen o altri vicini nella stessa forma: il sistema sarebbe meno suo e più ereditato.
- Prove che la posta (yam) e la Yassa come istituzioni siano state organizzate soprattutto sotto Ögedei: la parte personale si ridurrebbe all'unificazione e alla prima espansione.
- Stime per il solo periodo 1206-1227 che attribuiscano al fondatore una quota delle distruzioni molto maggiore di quella supposta: la responsabilità per la violenza si sposterebbe verso la persona.

## Grado di certezza
Gengis Khan è il primo dei quindici di cui esiste una biografia narrativa quasi coeva scritta dall'interno del suo mondo, la *Storia segreta dei Mongoli*, ma è un testo epico, scritto per la famiglia regnante; le fonti persiane e cinesi sono di poco successive e spesso ostili. Le cifre (eserciti, vittime) sono il punto più debole.
- **Documentato:** l'elezione a Gengis Khan nel kuriltai del 1206; le campagne contro gli Xi Xia (incursioni nel 1205 e 1207, campagna maggiore nel 1209), contro i Jin (dal 1211, presa di Zhongdu/Pechino nel 1215), contro la Corasmia (1219-1221); la morte nel 1227 durante la campagna contro gli Xi Xia. Fonti: *Storia segreta* (circa 1228-1252, datazione discussa: da pochi a 25 anni dopo), Juvayni (*Storia del conquistatore del mondo*, circa 1260, circa 35 anni dopo), Rashid al-Din (circa 1307, circa 80 anni dopo), *Yuanshi* (1370, circa 140 anni dopo), testimoni cinesi coevi (Zhao Hong, 1221).
- **Tradizione:** l'infanzia narrata dalla *Storia segreta* (il padre avvelenato dai Tatari, la famiglia abbandonata dal clan, l'uccisione del fratellastro Begter, la prigionia con la gogna); la nascita con un grumo di sangue nel pugno; le frasi attribuite (a Bukhara si sarebbe detto "il castigo di Dio", secondo Juvayni; "flagello di Dio" è l'epiteto di Attila e non va usato).
- **Ricostruzione:** la data di nascita (1155, 1162 o 1167); le dimensioni degli eserciti; le cifre dei morti; il contenuto della Yassa (nessun testo conservato: ricostruzione da citazioni successive).

## Aperture possibili
Opzioni, non obblighi. Tipo suggerito per questo capitolo: **l'istituzione**, cioè il sistema stesso nel momento in cui viene messo in ordine, più che la cerimonia.
- **Opzione A, l'ordinamento del 1206:** subito dopo la proclamazione nel kuriltai della primavera del 1206 presso le sorgenti dell'Onon, la riorganizzazione dei guerrieri in unità di dieci, cento, mille, diecimila, distribuite fra comandanti scelti per lealtà e non per nascita; la *Storia segreta* elenca le unità da mille e i loro comandanti (95 secondo la *Storia segreta*, da verificare). **Grado di certezza:** il kuriltai è documentato; i dettagli vengono dalla *Storia segreta* e sono tradizione. **Perché può funzionare:** la proclamazione è il mito; le unità decimali erano pratica antica della steppa (Xiongnu, Khitan, Jurchen), ma usarle per spezzare le tribù e affidarle a comandanti scelti per lealtà sembra la vera scelta personale, ed è ciò che rese possibile un impero che i nipoti avrebbero portato da Pechino a Kiev.
- **Opzione B, la cerimonia:** il kuriltai del 1206 come scena: lo stendardo bianco a nove code, i capi delle tribù riuniti, Temüjin proclamato Chinggis Khan. **Grado di certezza:** documentato il fatto, tradizione i dettagli; da usare solo con i dettagli che la fonte dà, senza paesaggio o clima inventati.
- **Opzione C, la seconda vita:** Baghdad, febbraio 1258: Hülegü, nipote di Gengis Khan, prende la città e fa uccidere il califfo. Documentata, ma è un atto della seconda vita: utile più avanti come esempio di ciò che non va attribuito al nonno.
- Se il dossier non permette una scena, si apre sul documento, sulla tradizione o sulla lacuna.

## Persona e seconda vita
- **Della persona:**
  - Nascita fra il 1155 e il 1167 (ricostruzione) nella valle dell'Onon; padre Yesügei.
  - Infanzia: morte del padre, abbandono, povertà, prigionia (tradizione della *Storia segreta*).
  - Ascesa per alleanze e tradimenti (Toghrul dei Kereit, Jamukha), 1180-1205.
  - Kuriltai del 1206: titolo, riorganizzazione delle unità decimali contro i clan, legge (Yassa). La guardia personale (keshig, verso il 1203-1204) e la scrittura uigura (verso il 1204) sono di poco anteriori, secondo la tradizione.
  - Campagne: Xi Xia (1209), Jin (1211-1215), Kara Khitai (1218), Corasmia (1219-1221).
  - Morte nel 1227; luogo di sepoltura ignoto.
- **Della seconda vita (scuole, Stati, chiese, collaboratori, successori):**
  - I comandanti: Jebe e Subotai, con la grande incursione fino al Caucaso e alla Kalka (1223).
  - Ögedei (1229-1241): Karakorum, fine dei Jin (1234), campagna in Europa (Legnica e Mohi, 1241).
  - Möngke e Hülegü: presa di Baghdad (1258), fine del califfato abbaside.
  - Kublai: dinastia Yuan (1271), conquista dei Song meridionali (1279).
  - L'Orda d'Oro in Russia (dal 1240), l'Ilkhanato in Persia.
  - La "Pax Mongolica": rete di stazioni di posta, mercanti (i Polo, 1271-1295), circolazione di tecniche e di malattie.
  - La memoria: lo Stato mongolo moderno e il culto di Gengis Khan dopo il 1990.
- **Ipotesi sulla linea [HYPOTHESIS]:** potrebbe cadere vicina alla persona per la costruzione e lontana per gli effetti. L'uso delle unità decimali (pratica antica della steppa) per spezzare i clan, la lealtà personale al posto del clan, la guardia, la posta e la prima espansione sembrano suoi, documentati e senza un sostituto credibile nella steppa del suo tempo. Ma i numeri che rendono "Gengis Khan" una parola per la distruzione di massa, la rete eurasiatica e i trasferimenti tecnologici sembrano venire quasi tutti dopo il 1227 e portano i nomi di Ögedei, Hülegü e Kublai. Il dossier verifica le due metà separatamente; in un racconto sistemico la linea può emergere nel momento in cui il sistema funziona senza il fondatore, non in un paragrafo finale obbligato.
  Dimensioni da verificare nel dossier (categorie di analisi per il dossier, non sezioni della prosa):
  - **Origine:** pratiche della steppa già esistenti (unità decimali, kuriltai; guardie personali presso altri capi, da verificare); da misurare la novità della scelta di usarle contro i clan.
  - **Realizzazione:** in vita ci si aspetta l'unificazione delle tribù, la keshig, la scrittura uigura, la posta e le prime conquiste (Xi Xia, Jin, Corasmia).
  - **Diffusione:** il sistema esteso da Ögedei e dai nipoti a gran parte dell'Eurasia; i comandanti (Jebe, Subotai) come portatori del sistema.
  - **Controllo:** diretto fino al 1227; poi il kuriltai elegge i successori, e dal 1260 circa (da verificare) l'impero si divide in khanati.
  - **Conseguenze:** morti (forbice con le riserve), rete eurasiatica, circolazione di tecniche e di malattie; da verificare quanto ricada nel periodo 1206-1227.
  - **Memoria:** fonti persiane ostili, *Storia segreta* di corte, riabilitazione moderna (Weatherford), culto nella Mongolia dopo il 1990.

## Punti contesi
Ogni punto si usa solo nella forma che il dossier conferma.
1. **La carta e la Pax Mongolica.** Attribuzione corrente: i Mongoli portarono la carta in Occidente. Ipotesi di correzione: nel mondo islamico dall'VIII secolo (Talas 751, racconto tradizionale contestato nei dettagli; cartiera a Baghdad 794-795), in Europa prima delle conquiste mongole. Polvere da sparo: tramite mongolo plausibile. Bussola: contestata. Se il dossier lo conferma, *il capitolo* usa le date dove parla della rete eurasiatica; non serve costruirlo come smentita di un luogo comune.
2. **I morti.** Nessuna stima accademica per i soli anni 1206-1227. Per l'arco 1206-1368 forbice 30-60 milioni, valore ricorrente 30-40: McEvedy e Jones (*Atlas of World Population History*, 1978, circa 37,75 milioni ricavabili: Cina da 115 a 85 milioni fra 1200 e 1300); Matthew White (2012) 40 milioni, per la Cina 30-60; Rummel (1994) circa 30 milioni, fino a Tamerlano; Pongratz e altri (*The Holocene*, 2011) circa 40 milioni; *Cambridge History of China*: da 90 a 60 milioni fra 1340 e 1368 (caduta Yuan). Riserve: i censimenti contano nuclei tassabili (Durand 1960; Ping-ti Ho; Kent Deng 2004); il calo riflette anche collasso amministrativo e migrazioni (Mote; Brook); Guinnane (2023) critica le basi di McEvedy e Jones; nel XIV secolo si sovrappone la peste nera (McNeill; Morgan). *Il capitolo* dà la forbice con i nomi, dice quale parte riguarda i successori e nomina le riserve.
3. **Le cifre delle cronache.** Nishapur 1.747.000 morti, Herat 1,6-2,4 milioni, Merv 0,7-1,3 milioni: "preposterous" per Weatherford, che contesta anche i 15 milioni in cinque anni in Asia centrale. Stime parziali: John Man 1,25 milioni in Corasmia (1219-1221) e distruzione quasi totale dei Tangut (circa 3 milioni di abitanti); Curtin oltre 18,5 milioni in Cina e fra i Tangut 1211-1223 (non verificato). *Il capitolo* le cita come cifre delle cronache, mai come dati (STYLE_BIBLE, Regole sui numeri).
4. **La riabilitazione.** Weatherford (*Genghis Khan and the Making of the Modern World*, 2004) presenta un Gengis Khan modernizzatore; critiche accademiche per eccesso di riabilitazione (da verificare: recensioni di Morgan, May). *Il capitolo* evita sia il "flagello" sia il "fondatore del mondo moderno".
5. **La Yassa.** Nessun testo conservato; ricostruita da citazioni di Juvayni e altri; alcuni studiosi (Morgan, 1986) dubitano che sia mai esistita come codice scritto. *Il capitolo* la presenta come ricostruzione.

## NUF — Narrative Utility Functions
```
utility(factual) [BLOCCANTE]: Le date della vita e delle campagne (1206, 1209, 1211-1215, 1218, 1219-1221, 1227), le fonti con la loro distanza (Storia segreta circa 1228-1252, Juvayni circa 1260, Rashid al-Din circa 1307, Yuanshi 1370, Zhao Hong 1221) e le date della seconda vita con il nome di chi comandava (Kalka 1223, Ögedei 1229-1241, fine dei Jin 1234, Legnica e Mohi 1241, Baghdad 1258, Yuan 1271, Song meridionali 1279) sono citate con fonte → score += 1

utility(factual) [BLOCCANTE]: La forbice dei morti 1206-1368 (30-60 milioni, valore ricorrente 30-40) è data con i nomi di almeno tre autori e con le riserve metodologiche, separata dal periodo 1206-1227 e dalle cifre delle cronache, citate come tali → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere che cosa del sistema mongolo Temüjin ereditò dalla steppa (unità decimali, kuriltai), che cosa riorganizzò lui, e che cosa fecero i comandanti e i successori → score += 1

utility(understanding) [BLOCCANTE]: Il lettore sa che cosa è documentato, tradizione o ricostruzione nella vita di Gengis Khan, e sa distinguere una cifra di cronaca da una stima storica → score += 1

utility(understanding) [BLOCCANTE]: Il lettore può distinguere, per le distruzioni raccontate, il contributo causale del fondatore (il sistema che le rese possibili) dalla responsabilità per gli ordini dati, sua o dei successori, e sa su quali fonti poggia ciascuna attribuzione → score += 1

utility(narrative) [QUALITATIVO, non bloccante]: il sistema si vede funzionare (un ordine che viaggia, un'unità che si muove) più che descritto in astratto; lo straniamento fra il ragazzo abbandonato della tradizione e l'uomo che riordina un popolo resta, dichiarato come tradizione.
```

## BEAT LIST (proposta per l'Architect fase 2, non vincolante)
Numero, ordine e proporzione dei beat sono una proposta coerente con l'architettura suggerita; l'Architect fase 2 li ridisegna dal dossier. I tag [VITA] e [SECONDA VITA] indicano la dimensione analitica prevalente, non un ordine: vita e seconda vita possono alternarsi, procedere in parallelo o all'indietro.

Qui il filo è il sistema: come è fatto, da dove viene, come lavora, come sopravvive al fondatore, che cosa produce.

### Beat 1 — "Dieci, cento, mille"
**Core question:** Che cosa fu deciso sull'Onon nel 1206, oltre a un titolo?
**Tag:** [ALL] [VITA]
**Target:** 1.000 parole
**Funzione:** mostrare il sistema come struttura: le unità, i comandanti, la guardia, la legge; separare subito il fatto documentato dai dettagli di tradizione.
**Key facts da cercare (Researcher):**
- Il kuriltai del 1206 nella *Storia segreta* (paragrafi 202 e seguenti) e in Rashid al-Din.
- Il sistema decimale: numero delle unità da mille (95 secondo la *Storia segreta*, da verificare), nomi dei comandanti.
- Keshig, scrittura uigura, Yassa: date e stato delle fonti.
- Steppa dell'Onon: paesaggio, clima di primavera, ger, cavalli (dettagli sensoriali, solo se documentati).

### Beat 2 — "La steppa prima del sistema"
**Core question:** Da quale mondo di clan, alleanze e tradimenti nacque il sistema, e che cosa sappiamo della giovinezza di chi lo progettò?
**Tag:** [ALL] [VITA]
**Target:** 1.100 parole
**Funzione:** la genesi del sistema dentro la società della steppa; la giovinezza della *Storia segreta* come fonte con data, scopo e distanza; le scelte di Temüjin nelle alleanze come prove del metodo.
**Key facts da cercare (Researcher):**
- Gli episodi: morte di Yesügei, abbandono, uccisione di Begter, prigionia presso i Tayichiud.
- Datazione e natura della *Storia segreta* (de Rachewiltz).
- Società della steppa nel XII secolo: clan, alleanze, razzie.
- L'alleanza con Toghrul dei Kereit e la rottura (1203); Jamukha, amico d'infanzia e rivale, e la sua fine (1205-1206).
- La sconfitta dei Tatari (1202) e dei Naiman (1204).
- Le scelte che le fonti attribuiscono a Temüjin: promozione per merito, ridistribuzione del bottino.

### Beat 3 — "Il sistema in guerra"
**Core question:** Quanto conquistò Gengis Khan in persona, e come lavorava il sistema nelle campagne?
**Tag:** [ALL] [VITA]
**Target:** 1.100 parole
**Funzione:** le campagne come prova del sistema (logistica, comando, informazione), non come cronaca di battaglie; la violenza con le cifre delle cronache come cifre delle cronache; la morte nel 1227.
**Key facts da cercare (Researcher):**
- Campagne contro Xi Xia (1209) e Jin (1211-1215, presa di Zhongdu).
- L'incidente di Otrar (1218) e la guerra contro la Corasmia (1219-1221): Bukhara, Samarcanda, Urgench, Merv, Nishapur.
- Le cifre delle cronache e il giudizio di Weatherford e John Man; morte nel 1227 e sepoltura ignota.

### Beat 4 — "Il sistema senza il fondatore"
**Core question:** Chi portò l'impero da Pechino a Kiev, quando, e perché il sistema resse alla morte del suo creatore?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.000 parole
**Funzione:** la prova del sistema dopo il 1227: successione, nuove campagne, divisione in khanati; ogni conquista con il nome di chi la comandò.
**Key facts da cercare (Researcher):**
- Jebe e Subotai, la Kalka (1223).
- Ögedei, Karakorum, fine dei Jin (1234), campagna in Europa (Legnica e Mohi, 1241), ritiro alla morte di Ögedei.
- Möngke, Hülegü, Baghdad (1258); Kublai, Yuan (1271), Song meridionali (1279); estensione massima dell'impero.
- Divisione in khanati (Orda d'Oro, Ilkhanato, Chagatai, Yuan).

### Beat 5 — "Il conto dei morti"
**Core question:** Quanti morti, con quale affidabilità, e sotto il comando di chi?
**Tag:** [ALL] [VITA] [SECONDA VITA]
**Target:** 1.100 parole
**Funzione:** la forbice con i nomi; le riserve sui censimenti, sulle migrazioni e sulla peste nera; che cosa si può dire del solo periodo 1206-1227; contributo causale e responsabilità tenuti distinti.
**Key facts da cercare (Researcher):**
- McEvedy e Jones 1978; White 2012; Rummel 1994; Pongratz e altri 2011; *Cambridge History of China*.
- Le riserve: Durand 1960, Ping-ti Ho, Kent Deng 2004, Mote, Brook, Guinnane 2023, McNeill.
- Che cosa le fonti dicono per i soli 1206-1227 (nessuna stima accademica complessiva).

### Beat 6 — "La rete"
**Core question:** Che cosa fece circolare il sistema dopo le conquiste (persone, merci, tecniche, malattie), e che cosa del suo nome è memoria costruita più tardi?
**Tag:** [ALL] [SECONDA VITA]
**Target:** 1.200 parole
**Funzione:** il sistema come infrastruttura: la posta, i viaggiatori, le tecniche con le loro date, la peste; poi la memoria (fonti persiane, Weatherford, Mongolia dopo il 1990). Il capitolo può finire sulla rete o sulla tomba ignota, senza verdetto riassuntivo.
**Key facts da cercare (Researcher):**
- Carta: Talas 751 (tradizione contestata), Baghdad 794-795, prime cartiere in Europa (Xàtiva, XII secolo; Fabriano, XIII secolo).
- Polvere da sparo e bussola: stato della discussione.
- La posta (yam) e i viaggiatori (Giovanni da Pian del Carpine 1245-1247, i Polo 1271-1295); peste nera e Caffa (1346, racconto di de' Mussis).
- Il culto di Gengis Khan nella Mongolia dopo il 1990; Weatherford (2004) e le critiche.

## REVIEWER READINESS NOTES
- **Tension points:** (1) la violenza documentata contro le cifre inventate: il capitolo deve essere preciso senza minimizzare; (2) la riabilitazione moderna (Weatherford, lo Stato mongolo) contro il "flagello" delle fonti persiane; (3) un uomo che riorganizza una società intera e muore senza tomba nota.
- **Catene da rendere esplicite:** frammentazione dei clan → alleanze personali → kuriltai del 1206 → sistema decimale che spezza i clan → esercito leale al khan → conquiste → impero che sopravvive al fondatore → successori → impero massimo → rete eurasiatica (e peste).
- **Guardie di proporzionalità:** le stragi documentate (Corasmia, Xi Xia) vanno raccontate senza attenuanti e senza sensazionalismo, con le cifre delle cronache dichiarate come tali; la violenza va collocata nel contesto delle guerre del tempo senza usarlo per assolvere. Le stime dei morti si danno come forbice, con le riserve. Non trasferire sul nonno le responsabilità documentate dei nipoti, e viceversa; aver costruito il sistema che i nipoti usarono è un contributo causale, non un'assoluzione né una condanna automatica. Il racconto sistemico non deve diventare ammirazione per l'efficienza.

## RESEARCHER BRIEF
- **Web search terms:** "Secret History of the Mongols dating de Rachewiltz", "kurultai 1206 decimal organization mingghan", "Juvaini History of the World Conqueror Bukhara", "Rashid al-Din Jami al-tawarikh Chinggis", "Mongol conquests death toll estimates McEvedy Jones", "Pongratz Holocene 2011 Mongol invasion carbon", "Matthew White Great Big Book of Horrible Things Mongol", "Weatherford Nishapur figures preposterous", "Yassa existence David Morgan", "paper mill Baghdad 794", "Talas 751 paper legend", "Caffa 1346 de' Mussis plague".
- **Documenti da prioritizzare:** de Rachewiltz, *The Secret History of the Mongols* (2004, traduzione commentata); Ratchnevsky, *Genghis Khan: His Life and Legacy* (1991); Morgan, *The Mongols* (1986, 2007); May, *The Mongol Conquests in World History* (2012); Allsen, *Culture and Conquest in Mongol Eurasia* (2001); Biran, *Chinggis Khan* (2007); Weatherford (2004) come posizione; *Cambridge History of China* vol. 6.
- **Fatti, date, numeri:** forbice della nascita; 1206, 1209, 1211-1215, 1218, 1219-1221, 1223, 1227, 1229, 1234, 1241, 1258, 1271, 1279, 1346; numero delle unità da mille; tutte le stime dei morti con autore e anno; date della carta in Islam ed Europa.
- Oltre al dossier, scrivere `evidence_chapter_5.yaml` (INSTRUCTION.md § Researcher): ogni claim materiale con fonti, prossimità temporale, indipendenza, confidenza, etichetta per il lettore (documentato/tradizione/ricostruzione) e quali ipotesi di questa struttura sostiene o smentisce.

## TARGET
- **Word count:** circa 6500 parole (indicativo)
- **Apertura:** come opzione, l'ordinamento del 1206 sulle rive dell'Onon: contare i guerrieri a dieci a dieci, come si faceva da secoli nella steppa, ma toglierli ai loro clan e affidarli a uomini scelti dal khan.
- **Chiusura:** naturale, decisa dall'Architect fase 2 e dal Writer; nessuna sintesi imposta, nessuna frase memorabile per effetto. Può lasciare aperto quanto della violenza del 1219-1221 sia attribuibile con certezza, se le fonti non permettono di dirlo.

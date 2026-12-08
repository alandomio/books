# Book PRD: Quindici

> **Che cos'è questo file.** Il contratto fra l'autore e la pipeline Ralph Loop per il libro `books/quindici/`. La genesi (elenco dei quindici, filo conduttore, lettore, voce, nemico, struttura, titolo) è stata decisa dall'autore l'8 dicembre 2026 dopo due consigli di revisione sulla scelta dei personaggi; le decisioni sono riassunte nel § 7. La genesi non è ancora verificata su un corpus: il notebook NotebookLM del libro è in costruzione (vedi `INSTRUCTION.md` § 1).

## 1. Vision
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **One-line pitch:** Quindici vite, da Confucio a Turing, raccontate due volte: prima la persona, con i suoi anni, i suoi luoghi e le sue scelte; poi la sua seconda vita, cioè quello che scuole, Stati, chiese, eserciti, imprese e collaboratori hanno costruito sul suo nome, separando con le fonti in mano ciò che appartiene all'uno e ciò che appartiene agli altri.
- **Enemy (what the book destroys):** Due miti opposti e complementari. Il primo è il **genio solitario**: la storia fatta da pochi individui eccezionali che da soli cambiano il corso delle cose. Il secondo è quello delle **forze impersonali**: la storia come prodotto inevitabile di economia, tecnica e demografia, dove le persone sono intercambiabili. Il libro non sceglie fra i due: misura, capitolo per capitolo, dove cade la linea fra la persona e chi è venuto dopo, e mostra che quella linea si sposta (vicinissima alla persona per Hitler, lontanissima per Confucio).
- **Promise (what the reader gains):** Un metodo per leggere qualunque "grande personaggio" (anche quelli di oggi): chiedersi che cosa è documentato, che cosa è tradizione e che cosa è ricostruzione; separare l'influenza dal merito; distinguere la vita di una persona dall'uso che altri ne hanno fatto.

## 2. Target Reader
- **Primary:** Adulto colto non specialista, il pubblico di Yuval Noah Harari e Alessandro Barbero: legge saggistica per piacere, accetta un po' di complessità, vuole storie vere e ragionamenti chiari, non manuali.
- **Secondary:** Insegnanti di storia e filosofia delle superiori e studenti universitari dei primi anni che cercano un racconto ben fondato da affiancare ai manuali; lettori che vogliono entrare in un solo capitolo (ogni capitolo si legge da solo).
- **Anti-target (who this book is NOT for):** Chi cerca una classifica o un'agiografia dei "grandi"; chi cerca una monografia specialistica con apparato critico completo su una sola figura; chi cerca conferme ideologiche o religiose (il libro non giudica la verità delle fedi, misura gli effetti storici).

## 3. Tone & Voice
- **Tone target:** Narrativa non-fiction con spina dorsale esplicativa. Ogni capitolo si apre su una scena precisa (un giorno, un luogo, un oggetto, una persona), poi segue la catena causale della vita. La seconda metà di ogni capitolo, quella sulla seconda vita, prende la precisione dello studioso che sa scrivere: fonti nominate, date esatte, distinzione esplicita fra record e tradizione.
- **Anti-tone:** Agiografia ed elogio ("il più grande", "un genio senza pari"); demolizione per partito preso; registro accademico distaccato; tono da classifica o da quiz; moralismo a fine capitolo; ammiccamenti al presente.
- **Style references:** Walter Isaacson (la vita raccontata dal dettaglio), Malcolm Gladwell (la catena causale leggibile), Mary Beard e Carlo Ginzburg (che cosa dice davvero la fonte), Alessandro Barbero (il racconto orale preciso per il lettore italiano).
- **Language:** Italiano.

## 4. Structure

Diciassette parti in ordine cronologico: un'introduzione, quindici capitoli, una conclusione. Circa **7.000 parole per capitolo** (introduzione e conclusione più brevi), circa **115.000 parole** in tutto, circa 350 pagine. I file seguono la numerazione della pipeline: l'introduzione è il capitolo 0, la conclusione è il capitolo 16.

| # | Chapter Title | Core Question | Audience Tag |
|---|--------------|---------------|--------------|
| 0 | Introduzione. Il criterio | Che cosa vuol dire "cambiare il mondo", e perché l'influenza non è un merito? | [ALL] |
| 1 | Confucio. Il trasmettitore | Come un funzionario mancato di un piccolo Stato, che diceva di non inventare nulla, diventa il programma di governo di metà dell'Asia per duemila anni? | [ALL] |
| 2 | Aristotele. Il catalogo del mondo | Quanto dell'Aristotele che ha governato le università per due millenni è Aristotele, e quanto è dei suoi editori, commentatori e traduttori? | [ALL] |
| 3 | Gesù. Il predicatore di Galilea | Che cosa si può dire con certezza di un predicatore ebreo giustiziato verso il 30, e chi ha costruito sul suo nome una religione universale? | [ALL] |
| 4 | Maometto. Il profeta e lo Stato | Come un mercante della Mecca diventa profeta, legislatore e capo di uno Stato, e quanto dell'espansione islamica appartiene a lui e quanto ai suoi successori? | [ALL] |
| 5 | Gengis Khan. Il sistema della steppa | Come un ragazzo abbandonato della steppa costruisce l'impero contiguo più vasto della storia, e che cosa dei suoi effetti appartiene a lui e che cosa ai suoi successori? | [ALL] |
| 6 | Gutenberg. Il debitore di Magonza | Che cosa inventò davvero un orafo indebitato di Magonza, e perché la stampa cambiò l'Europa e non altri luoghi dove si stampava da secoli? | [ALL] |
| 7 | Colombo. L'errore che unì due mondi | Come un calcolo sbagliato e una corona disposta a rischiare mettono in contatto due emisferi, e chi pagò il prezzo di quel contatto? | [ALL] |
| 8 | Newton. Il sistema del mondo | Che cosa c'è di Newton nella "rivoluzione scientifica" che porta il suo nome, e che cosa di Galileo, Keplero, Huygens, Hooke e Leibniz? | [ALL] |
| 9 | Watt. Il condensatore separato | Perché un tecnico di laboratorio di Glasgow diventa il simbolo della rivoluzione industriale, e che cosa devono quel simbolo a Newcomen, Boulton e al carbone britannico? | [ALL] |
| 10 | Napoleone. Il codice e la guerra | Che cosa resta di Napoleone quando si toglie la leggenda militare: lo Stato amministrativo, il Codice civile, i nazionalismi che le sue guerre risvegliarono? | [ALL] |
| 11 | Marx. Il critico e i suoi eredi | Quanto del "marxismo" che ha governato un terzo del mondo era in Marx, e quanto in Engels, Kautsky, Lenin, Stalin e Mao? | [ALL] |
| 12 | Pasteur. Il laboratorio contro la morte | Come un chimico che studiava i cristalli e il vino cambia la durata della vita umana, e che cosa della teoria dei germi appartiene a lui e che cosa a Koch, Lister e ai suoi collaboratori? | [ALL] |
| 13 | Haber. Il pane e il gas | Come lo stesso chimico rende possibile nutrire metà dell'umanità e inaugura la guerra chimica, e che cosa della sintesi dell'ammoniaca appartiene a Bosch e alla BASF? | [ALL] |
| 14 | Hitler. La linea più corta | Perché per Hitler la linea fra persona e seguaci passa più vicina alla persona che in qualunque altro capitolo, e perché questo non è un omaggio? | [ALL] |
| 15 | Turing. L'emblema di un'opera collettiva | Che cosa si deve all'articolo di Turing del 1936 e a Bletchley Park, e che cosa a Church, Post, von Neumann, ai crittografi polacchi e a Welchman? | [ALL] |
| 16 | Conclusione. Quindici linee | Messe in fila, dove cadono le quindici linee fra persona e seconda vita, e che cosa insegnano su come guardare i "grandi" di oggi? | [ALL] |

### 4.1 Lo schema del capitolo (vincolante per l'Architect)

Ogni capitolo biografico (1-15) ha due metà e quattro elementi fissi:

1. **Apertura su una scena** (Storyteller): un momento preciso, documentato o dichiaratamente tradizionale, scelto perché contiene in piccolo il problema del capitolo.
2. **La vita** (Storyteller + Analyst): la persona nel suo tempo, con la catena di cause e scelte. Circa metà del capitolo.
3. **La seconda vita** (Scholar Who Can Write): che cosa hanno fatto del suo nome scuole, Stati, chiese, imprese, collaboratori e avversari; quali attribuzioni correnti sono sbagliate o esagerate; dove sono i debiti verso altri. Circa metà del capitolo.
4. **La linea** (Analyst): un paragrafo finale, mai una lista, che dice dove cade in questo capitolo la linea fra persona e seconda vita, e perché lì e non altrove.

I quattro elementi fissi:
- **Grado di certezza** dichiarato nel testo, non in nota, con le tre etichette del libro: **documentato** (fonti coeve o quasi, indipendenti), **tradizione** (fonti tarde o di parte, accolte da una comunità), **ricostruzione** (ipotesi degli storici a partire da indizi). Quando una scena o un fatto è tradizione o ricostruzione, il testo lo dice nel momento in cui lo usa.
- **I debiti** verso predecessori, rivali e collaboratori, nominati con il loro contributo.
- **Le attribuzioni sbagliate** che circolano sulla figura, corrette con la fonte.
- **Una citazione o un documento** della persona o di un testimone coevo, quando esiste; quando non esiste, il testo dice che non esiste.

Introduzione (0) e conclusione (16) non hanno la doppia metà: l'introduzione fissa il criterio e il metodo, la conclusione mette a confronto le quindici linee.

## 5. Success Criteria
- A reader who finishes this book can: dire per ciascuno dei quindici che cosa è documentato e che cosa è tradizione; spiegare con un esempio la differenza fra influenza e merito; applicare a un personaggio contemporaneo la domanda del libro ("che cosa appartiene a lui e che cosa a chi è venuto dopo?").
- A reader who finishes this book feels: la vertigine di vedere persone reali, con debiti, errori e fortune, al posto delle statue; e insieme il rispetto per quanto una singola scelta, in certi momenti, ha pesato davvero.
- A reviewer would describe it as: un libro di storia raccontato come una serie di biografie che non si fida né del culto degli eroi né della storia senza persone; preciso sulle fonti senza essere pedante; leggibile capitolo per capitolo.

## 6. Repertorio di metodo (vincolante per Architect e Writer)

Il libro ha tre strumenti ricorrenti. Si usano in ogni capitolo biografico con le stesse parole, così il lettore li riconosce:

- **La seconda vita**: tutto ciò che accade al nome, alle idee e alle opere di una persona dopo che la persona non le controlla più (morte, esilio, perdita del potere, pubblicazione).
- **La linea**: il punto in cui, per una certa conseguenza, il contributo della persona finisce e comincia quello di altri. Non è una misura numerica; è una posizione argomentata.
- **Il grado di certezza**: documentato / tradizione / ricostruzione, come definiti nel § 4.1.

Nessuna nuova metafora canonica va introdotta senza aggiornare questo paragrafo.

## 7. Note di Grounding (decisioni di genesi, 8 dicembre 2026)

- **I quindici.** Confucio, Aristotele, Gesù, Maometto, Gengis Khan, Gutenberg, Colombo, Newton, Watt, Napoleone, Marx, Pasteur, Haber, Hitler, Turing. Scelti da una ventina di candidati (diciotto in una prima rosa, poi Confucio e il Buddha messi a confronto per l'ultimo posto) con due consigli di revisione indipendenti. Esclusi con motivazione: Tim Berners-Lee (stessa svolta di Turing, alternative coeve documentate), Alessandro Magno (tredici anni di regno, 336-323 a.C., undici dei quali in campagna in Asia, ellenismo costruito dai Diadochi, sovrapposizione con Aristotele e Gengis Khan), Charles Darwin (Wallace arrivò alla selezione naturale nello stesso 1858), Cai Lun (perfezionò e fece adottare una tecnica già esistente; sostituito da Confucio, che copre l'Asia orientale), il Buddha (il più forte degli esclusi, messo a confronto con Confucio per l'ultimo posto: Confucio ha l'effetto più ampio su governo e società).
- **Squilibrio dichiarato.** La rosa è per larga parte europea e tutta maschile, senza Africa, Americhe od Oceania come luoghi d'origine. L'introduzione lo dice apertamente e spiega che il criterio (effetto storico misurabile) produce questo squilibrio, che è esso stesso un dato sulla storia del potere.
- **Filo conduttore:** la persona e la seconda vita (§ 4.1).
- **Lettore:** adulto colto non specialista; ogni capitolo leggibile da solo.
- **Voce:** The Storyteller + The Analyst; seconda metà di ogni capitolo con la precisione di The Scholar Who Can Write.
- **Nemico:** entrambi i miti (genio solitario e forze impersonali); la linea si sposta di capitolo in capitolo.
- **Incognite note:** (a) dove le fonti sono tarde (Gesù, Confucio, Maometto) la linea può non essere misurabile: il capitolo lo dichiara con il grado di certezza; (b) Hitler letto come omaggio: l'introduzione separa influenza e merito, e il capitolo 14 lo riprende.
- **Lunghezza:** circa 7.000 parole per capitolo, circa 115.000 in totale.
- **Corpus:** il notebook NotebookLM con le fonti del libro è in costruzione; finché non c'è, l'Architect lavora da questo PRD e il Researcher dalle fonti 1, 2, 3 e 5 di `INSTRUCTION.md`.

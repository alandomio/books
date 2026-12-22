# Book PRD: Quindici

> **Che cos'è questo file.** Il contratto fra l'autore e la pipeline Ralph Loop per il libro `books/quindici/`. La genesi (elenco dei quindici, filo conduttore, lettore, voce, nemico, struttura, titolo) è stata decisa dall'autore l'8 dicembre 2026 dopo due consigli di revisione sulla scelta dei personaggi; le decisioni sono riassunte nel § 8. L'8 dicembre 2026 una revisione editoriale ha separato il contratto epistemico (rigido, verificabile) dal contratto narrativo (adattivo): "standardizzare il rigore, non la narrazione". La genesi non è stata verificata su un corpus: il notebook NotebookLM del libro (141 fonti, `INSTRUCTION.md` § 1) è stato completato dopo.

## 1. Vision
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **One-line pitch:** Quindici vite, da Confucio a Turing, raccontate insieme alla loro seconda vita, cioè quello che scuole, Stati, chiese, eserciti, imprese e collaboratori hanno costruito sul loro nome, separando con le fonti in mano ciò che appartiene alla persona e ciò che appartiene agli altri.
- **Enemy (what the book destroys):** Due miti opposti e complementari. Il primo è il **genio solitario**: la storia fatta da pochi individui eccezionali che da soli cambiano il corso delle cose. Il secondo è quello delle **forze impersonali**: la storia come prodotto inevitabile di economia, tecnica e demografia, dove le persone sono intercambiabili. Il libro non sceglie fra i due: misura, capitolo per capitolo e con la ricerca, dove cade la linea fra la persona e chi è venuto prima, accanto e dopo, e si aspetta che quella linea si sposti da un capitolo all'altro (l'ipotesi d'impianto è: vicinissima alla persona per Hitler, lontanissima per Confucio).
- **Promise (what the reader gains):** Un metodo per leggere qualunque "grande personaggio" (anche quelli di oggi): chiedersi che cosa è documentato, che cosa è tradizione e che cosa è ricostruzione; separare influenza, merito, contributo causale e responsabilità (§ 7); distinguere la vita di una persona dall'uso che altri ne hanno fatto.

## 2. Target Reader
- **Primary:** Adulto colto non specialista, il pubblico di Yuval Noah Harari e Alessandro Barbero: legge saggistica per piacere, accetta un po' di complessità, vuole storie vere e ragionamenti chiari, non manuali.
- **Secondary:** Insegnanti di storia e filosofia delle superiori e studenti universitari dei primi anni che cercano un racconto ben fondato da affiancare ai manuali; lettori che vogliono entrare in un solo capitolo (ogni capitolo si legge da solo).
- **Anti-target (who this book is NOT for):** Chi cerca una classifica o un'agiografia dei "grandi"; chi cerca una monografia specialistica con apparato critico completo su una sola figura; chi cerca conferme ideologiche o religiose (il libro non giudica la verità delle fedi, misura gli effetti storici).

## 3. Tone & Voice
- **Tone target:** Narrativa non-fiction con spina dorsale esplicativa, nella voce di un solo storico narratore (`STYLE_BIBLE.md`) che modula il registro: racconto dove le fonti permettono di raccontare, analisi dove serve capire, precisione dello studioso (fonti nominate, date esatte, documento distinto da tradizione) dove la certezza cambia la comprensione. La forma di ogni capitolo nasce dal suo materiale (`BOOK_ARCHITECTURE.md`): nessuno schema comune di apertura, sviluppo o chiusura.
- **Anti-tone:** Agiografia ed elogio ("il più grande", "un genio senza pari"); demolizione per partito preso; registro accademico distaccato; tono da classifica o da quiz; moralismo a fine capitolo; ammiccamenti al presente; la frase memorabile per effetto; lo stesso schema ripetuto per quindici capitoli.
- **Style references** (decisione dell'autore, 11 dicembre 2026): Alberto Angela (far vedere come funzionava, la scala resa con un paragone comune), Alessandro Barbero (il racconto orale preciso per il lettore italiano), Mario Seminerio (l'ironia asciutta che nasce dall'accostamento dei fatti, nei limiti di `STYLE_BIBLE.md` § Ironia); Mary Beard e Carlo Ginzburg per il metodo sulle fonti (che cosa dice davvero la fonte). Fino al 10 dicembre i riferimenti erano Isaacson, Gladwell, Beard, Ginzburg e Barbero.
- **Language:** Italiano.

## 4. Structure

Una prefazione sul metodo editoriale, poi diciassette parti in ordine cronologico: un'introduzione, quindici capitoli, una conclusione. Le lunghezze sono **indicative**, non vincolanti: dipendono dal materiale e dalla forma di ciascun capitolo (circa **109.500 parole** in tutto). I file seguono la numerazione della pipeline: la prefazione ha l'id `prefazione`, l'introduzione è il capitolo 0, la conclusione è il capitolo 16. I titoli sono di lavoro.

| # | Chapter Title | Core Question | Target indicativo | Audience Tag |
|---|--------------|---------------|------------------|--------------|
| P | Prefazione. Come è fatto questo libro | Come sono stati scelti i quindici e come è stato scritto il libro: chi ha deciso che cosa, e con quali strumenti? | 2.500 | [ALL] |
| 0 | Introduzione. Il criterio | Che cosa vuol dire "cambiare il mondo", e perché l'influenza non è un merito? | 3.000 | [ALL] |
| 1 | Confucio. Il trasmettitore | Come un funzionario di un piccolo Stato, che diceva di non inventare nulla, diventa il nome del programma di governo di metà dell'Asia per duemila anni? | 5.500 | [ALL] |
| 2 | Aristotele. Il catalogo del mondo | Quanto dell'Aristotele che ha governato le università per due millenni è Aristotele, e quanto è dei suoi editori, commentatori e traduttori? | 6.500 | [ALL] |
| 3 | Gesù. Il predicatore di Galilea | Che cosa si può dire con certezza di un predicatore ebreo giustiziato verso il 30, e chi ha costruito sul suo nome una religione universale? | 8.000 | [ALL] |
| 4 | Maometto. Il profeta e lo Stato | Come un mercante della Mecca diventa profeta, legislatore e capo di uno Stato, e quanto dell'espansione islamica appartiene a lui e quanto ai suoi successori? | 8.000 | [ALL] |
| 5 | Gengis Khan. Il sistema della steppa | Come un ragazzo abbandonato della steppa costruisce l'impero contiguo più vasto della storia, e che cosa dei suoi effetti appartiene a lui e che cosa ai suoi successori? | 6.500 | [ALL] |
| 6 | Gutenberg. Il debitore di Magonza | Che cosa inventò davvero un orafo indebitato di Magonza, e perché la stampa cambiò l'Europa e non altri luoghi dove si stampava da secoli? | 5.500 | [ALL] |
| 7 | Colombo. L'errore che unì due mondi | Come un calcolo sbagliato e una corona disposta a rischiare mettono in contatto due emisferi, e chi pagò il prezzo di quel contatto? | 6.500 | [ALL] |
| 8 | Newton. Il sistema del mondo | Che cosa c'è di Newton nella "rivoluzione scientifica" che porta il suo nome, e che cosa di Galileo, Keplero, Huygens, Hooke e Leibniz? | 7.000 | [ALL] |
| 9 | Watt. Il condensatore separato | Perché un tecnico di laboratorio di Glasgow diventa il simbolo della rivoluzione industriale, e che cosa devono quel simbolo a Newcomen, Boulton e al carbone britannico? | 5.500 | [ALL] |
| 10 | Napoleone. Il codice e la guerra | Che cosa resta di Napoleone quando si toglie la leggenda militare: lo Stato amministrativo, il Codice civile, i nazionalismi che le sue guerre risvegliarono? | 7.500 | [ALL] |
| 11 | Marx. Il critico e i suoi eredi | Quanto del "marxismo" che ha governato un terzo del mondo era in Marx, e quanto in Engels, Kautsky, Lenin, Stalin e Mao? | 7.500 | [ALL] |
| 12 | Pasteur. Il laboratorio contro la morte | Come un chimico che studiava i cristalli e il vino cambia la durata della vita umana, e che cosa della teoria dei germi appartiene a lui e che cosa a Koch, Lister e ai suoi collaboratori? | 6.500 | [ALL] |
| 13 | Haber. Il pane e il gas | Come lo stesso chimico rende possibile nutrire metà dell'umanità e inaugura la guerra chimica, e che cosa della sintesi dell'ammoniaca appartiene a Bosch e alla BASF? | 6.500 | [ALL] |
| 14 | Hitler. Volontà e apparato | Quanto della guerra europea e dello sterminio dipese dalla volontà di una persona e quanto dall'apparato che la eseguì, e perché misurarlo non è un omaggio? | 8.500 | [ALL] |
| 15 | Turing. L'emblema di un'opera collettiva | Che cosa si deve all'articolo di Turing del 1936 e a Bletchley Park, e che cosa a Church, Post, von Neumann, ai crittografi polacchi e a Welchman? | 6.500 | [ALL] |
| 16 | Conclusione. Quindici linee | Messe accanto, che cosa insegnano le quindici seconde vite su come guardare i "grandi" di oggi? | 4.000 | [ALL] |

Le architetture narrative suggerite per ciascun capitolo sono in `BOOK_ARCHITECTURE.md`: sono suggerimenti, non schemi.

### 4.1 Il contratto di contenuto (vincolante) e la forma (libera)

Ogni capitolo biografico (1-15) deve permettere al lettore di capire, nell'ordine che il materiale suggerisce:

- **la persona nel suo contesto**: chi era, che cosa poteva scegliere e con quali limiti;
- **che cosa è attribuibile alla persona**, sulla base delle fonti;
- **il contributo di predecessori, contemporanei, collaboratori e successori**, con i loro nomi;
- **come l'opera e la reputazione sono cambiate nel tempo** (la seconda vita);
- **i limiti di ciò che possiamo sapere**, con il grado di certezza quando cambia la comprensione;
- **il rapporto fra individuo e collettivo** per le conseguenze principali.

Questi sono requisiti di contenuto, non un ordine. Vita e seconda vita sono **dimensioni analitiche**: possono essere consecutive, intrecciate, parallele o raccontate all'indietro. Non ci sono un numero obbligatorio di beat, una proporzione fra le parti, un tipo obbligatorio di apertura o una forma obbligatoria di chiusura. La distinzione fra persona e collettivo deve essere chiara al lettore, ma non deve essere annunciata né confinata nell'ultimo paragrafo.

Il **grado di certezza** resta l'unico lessico fisso per il lettore: **documentato** (fonti coeve o quasi, indipendenti), **tradizione** (fonti tarde o di parte, accolte da una comunità), **ricostruzione** (ipotesi degli storici a partire da indizi). Il testo lo rende visibile quando cambia ciò che il lettore capisce, non a ogni frase.

Prefazione, introduzione (0) e conclusione (16) si scrivono **dopo** i capitoli biografici. La prefazione racconta il metodo editoriale (la scelta dei quindici con un consiglio di modelli di intelligenza artificiale e le decisioni dell'autore, la pipeline di scrittura e la revisione che l'ha cambiata); l'introduzione pone il problema dell'attribuzione, la conclusione mette a confronto ciò che i capitoli hanno davvero trovato.

## 5. Success Criteria
- A reader who finishes this book can: dire per ciascuno dei quindici che cosa è documentato e che cosa è tradizione; distinguere con un esempio influenza, merito, contributo causale e responsabilità; applicare a un personaggio contemporaneo la domanda del libro ("che cosa appartiene a lui e che cosa a chi è venuto prima, accanto e dopo?").
- A reader who finishes this book feels: la vertigine di vedere persone reali, con debiti, errori e fortune, al posto delle statue; e insieme il rispetto per quanto una singola scelta, in certi momenti, ha pesato davvero.
- A reviewer would describe it as: un libro di storia raccontato come quindici biografie diverse fra loro per forma e uguali per rigore, che non si fida né del culto degli eroi né della storia senza persone.

## 6. Strumenti di analisi (vincolanti per Researcher e Architect, non per la prosa)

- **La seconda vita**: tutto ciò che accade al nome, alle idee e alle opere di una persona dopo che la persona non le controlla più (morte, esilio, perdita del potere, pubblicazione).
- **La linea**: dove finisce il contributo della persona e comincia quello di altri, **per ciascuna conseguenza**. È multidimensionale: il dossier la analizza per **origine, realizzazione, diffusione, controllo, conseguenze, memoria**. È qualitativa: niente percentuali, niente punteggi. Sono categorie di analisi del dossier, non sezioni della prosa; la posizione della linea **emerge dalla ricerca**, non dalla struttura.
- **Il grado di certezza**: documentato / tradizione / ricostruzione (§ 4.1).

Le parole "seconda vita" e "linea" possono comparire nella prosa, ma non devono diventare un ritornello: il libro applica il metodo invece di raccontarlo.

## 7. Principio del libro

**Il contributo causale, il merito intellettuale, l'influenza storica e la responsabilità morale sono categorie distinte. Non possono essere dedotte automaticamente l'una dall'altra.**

- Molti contributori non riducono la responsabilità di chi ha voluto un esito (Hitler).
- Non essere responsabili degli usi successivi non rende tutti gli usi equivalenti (Haber).
- Un'influenza enorme non dice nulla sul merito; un merito grande può avere un'influenza piccola o tardiva.

## 8. Note di Grounding (decisioni di genesi, 8 dicembre 2026)

- **I quindici.** Confucio, Aristotele, Gesù, Maometto, Gengis Khan, Gutenberg, Colombo, Newton, Watt, Napoleone, Marx, Pasteur, Haber, Hitler, Turing. Scelti da una ventina di candidati (diciotto in una prima rosa, poi Confucio e il Buddha messi a confronto per l'ultimo posto) con due consigli di revisione indipendenti. Esclusi con motivazione:
  - Tim Berners-Lee: racconta la stessa svolta di Turing, con un effetto più breve.
  - Alessandro Magno: tredici anni di regno (336-323 a.C.), undici dei quali in campagna in Asia; l'ellenismo fu costruito dai Diadochi; sovrapposizione con Aristotele e Gengis Khan.
  - Charles Darwin: scelta di composizione, non giudizio sull'influenza. L'ultimo taglio era fra la storia della vita (Darwin), la svolta energetica (Watt) e l'Asia orientale; gli effetti che gli si attribuiscono di solito su genetica e medicina appartengono in buona parte ad altri (Mendel, la Sintesi moderna, Pasteur nel capitolo 12). La scoperta indipendente di Wallace (1858) **non** è una ragione di esclusione: la scoperta indipendente è proprio ciò che il libro studia per Newton, Watt, Gutenberg e Turing.
  - Cai Lun: perfezionò e fece adottare una tecnica già esistente; sostituito da Confucio, che copre l'Asia orientale.
  - Il Buddha: il più forte degli esclusi, messo a confronto con Confucio per l'ultimo posto; Confucio ha l'effetto più ampio su governo e società.
- **Squilibrio della rosa, come domanda.** La rosa è per larga parte europea e tutta maschile, senza Africa, Americhe od Oceania come luoghi d'origine. Il libro non lo presenta come una conseguenza oggettiva dell'impatto: la visibilità storica dipende dall'accesso all'istruzione, al potere, alle istituzioni e alla memoria. L'introduzione ne fa una domanda del libro: perché alcune persone diventano il simbolo di un lavoro collettivo e altre scompaiono?
- **Filo conduttore:** la persona e la seconda vita (§ 4.1, § 6).
- **Lettore:** adulto colto non specialista; ogni capitolo leggibile da solo.
- **Voce:** una sola persona narrante, "Lo storico narratore" (`STYLE_BIBLE.md`), che modula il registro.
- **Nemico:** entrambi i miti (genio solitario e forze impersonali); la linea si sposta di capitolo in capitolo, e dove si sposta lo dice la ricerca.
- **Incognite note:** (a) dove le fonti sono tarde (Gesù, Confucio, Maometto) la linea può non essere misurabile: il capitolo lo dichiara; (b) Hitler letto come omaggio: il principio del § 7 e l'introduzione separano influenza, merito e responsabilità.
- **Pilota:** prima Confucio (prova epistemica), Gutenberg (prova tecnica ed economica) e Haber (prova morale e causale), come banco di prova editoriale prima di autorizzare gli altri dodici (`INSTRUCTION.md` § 0).
- **Corpus:** il notebook NotebookLM con le fonti del libro (141 fonti, `INSTRUCTION.md` § 1) è pronto; la copertura è debole per i capitoli 2, 4, 5 e 8, che il Researcher integra con fonti web.

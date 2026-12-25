# Book PRD: Quindici

> Il contratto fra l'autore e la pipeline. Genesi dell'8 dicembre 2026 (§ 8), attribuita all'autore e da confermare (REG-40); il contratto con il lettore è stato riscritto il 23 dicembre 2026, dopo la revisione del primo capitolo. Su voce, scene e certezza vale `STYLE_BIBLE.md`.

## 1. Vision
- **Title:** Quindici
- **Subtitle:** Le persone che hanno cambiato il mondo, e quello che il mondo ne ha fatto
- **One-line pitch:** Quindici vite, da Confucio a Turing, raccontate come storie: uomini in carne e ossa, e quello che gli altri hanno fatto del loro nome.
- **Che cos'è:** narrativa storica vera, piacevole, ironica, capace di far pensare. Non è un manuale, un'enciclopedia, una biografia accademica o un romanzo storico.
- **Enemy:** due miti opposti: il **genio solitario** che cambia tutto da solo, e le **forze impersonali** per cui una persona vale l'altra.
- **Promise:** alla fine di ogni capitolo il lettore ha conosciuto una persona, ha capito qualcosa del suo mondo e si pone una domanda che prima non si poneva. Il libro si chiede anche quanta storia ci sarebbe stata senza di loro.

## 2. Target Reader
- **Primary:** Un adulto curioso, anche non specialista, che legge per piacere: la sera, in viaggio, senza prendere appunti. Vuole una storia che lo porti avanti, persone che ricorderà e qualcosa su cui ripensare. Sorride volentieri. Non sa quasi nulla del protagonista e non se ne vergogna. Smette di leggere quando si sente a lezione.
- **Non gli serve:** sapere chi ha studiato la questione, quante versioni esistono, che cosa è incerto in ogni frase. Se una cosa è leggenda, gli bastano due parole.
- **Ogni capitolo si legge da solo.**
- **Anti-target:** chi cerca una classifica o un'agiografia; chi cerca una monografia con apparato critico; chi cerca conferme ideologiche o religiose (il libro non giudica la verità delle fedi).

## 3. Tone & Voice
La voce è quella di `STYLE_BIBLE.md`: un narratore riconoscibile, ironico, vicino alle persone. **Anti-tone:** elogio, demolizione per partito preso, distacco accademico, moralismo a fine capitolo, scrupolo esibito, lo stesso schema ripetuto quindici volte.

## 4. Structure

Una prefazione, un'introduzione, quindici vite in ordine cronologico, una conclusione. Ogni vita: 2.500-4.000 parole, solo come orientamento; decide la storia (REG-91). La prefazione ha l'id `prefazione`, l'introduzione è il capitolo 0, la conclusione il 16. Titoli di lavoro; la domanda è una bussola, non un tema da svolgere. Le forme suggerite sono in `BOOK_ARCHITECTURE.md`.

| # | Chapter Title | Core Question |
|---|---|---|
| P | Prefazione. Come è fatto questo libro | Come sono stati scelti i quindici e come è stato scritto il libro: chi ha deciso che cosa, e con quali strumenti? |
| 0 | Introduzione. Il criterio | Che cosa vuol dire "cambiare il mondo", e perché l'influenza non è un merito? |
| 1 | Confucio. Il trasmettitore | Come un funzionario di un piccolo Stato, che diceva di non inventare nulla, diventa il nome del programma di governo di metà dell'Asia per duemila anni? |
| 2 | Aristotele. Il catalogo del mondo | Quanto dell'Aristotele che ha governato le università per due millenni è Aristotele, e quanto è dei suoi editori, commentatori e traduttori? |
| 3 | Gesù. Il predicatore di Galilea | Che cosa si può dire con certezza di un predicatore ebreo giustiziato verso il 30, e chi ha costruito sul suo nome una religione universale? |
| 4 | Maometto. Il profeta e lo Stato | Come un mercante della Mecca diventa profeta, legislatore e capo di uno Stato, e quanto dell'espansione islamica appartiene a lui e quanto ai suoi successori? |
| 5 | Gengis Khan. Il sistema della steppa | Come un ragazzo abbandonato della steppa costruisce l'impero contiguo più vasto della storia, e che cosa dei suoi effetti appartiene a lui e che cosa ai suoi successori? |
| 6 | Gutenberg. Il debitore di Magonza | Che cosa inventò davvero un orafo indebitato di Magonza, e perché la stampa cambiò l'Europa e non altri luoghi dove si stampava da secoli? |
| 7 | Colombo. L'errore che unì due mondi | Come un calcolo sbagliato e una corona disposta a rischiare mettono in contatto due emisferi, e chi pagò il prezzo di quel contatto? |
| 8 | Newton. Il sistema del mondo | Che cosa c'è di Newton nella "rivoluzione scientifica" che porta il suo nome, e che cosa di Galileo, Keplero, Huygens, Hooke e Leibniz? |
| 9 | Watt. Il condensatore separato | Perché un tecnico di laboratorio di Glasgow diventa il simbolo della rivoluzione industriale, e che cosa devono quel simbolo a Newcomen, Boulton e al carbone britannico? |
| 10 | Napoleone. Il codice e la guerra | Che cosa resta di Napoleone quando si toglie la leggenda militare: lo Stato amministrativo, il Codice civile, i nazionalismi che le sue guerre risvegliarono? |
| 11 | Marx. Il critico e i suoi eredi | Quanto del "marxismo" che ha governato un terzo del mondo era in Marx, e quanto in Engels, Kautsky, Lenin, Stalin e Mao? |
| 12 | Pasteur. Il laboratorio contro la morte | Come un chimico che studiava i cristalli e il vino cambia la durata della vita umana, e che cosa della teoria dei germi appartiene a lui e che cosa a Koch, Lister e ai suoi collaboratori? |
| 13 | Haber. Il pane e il gas | Come lo stesso chimico rende possibile nutrire metà dell'umanità e inaugura la guerra chimica, e che cosa della sintesi dell'ammoniaca appartiene a Bosch e alla BASF? |
| 14 | Hitler. Volontà e apparato | Quanto della guerra europea e dello sterminio dipese dalla volontà di una persona e quanto dall'apparato che la eseguì, e perché misurarlo non è un omaggio? |
| 15 | Turing. L'emblema di un'opera collettiva | Che cosa si deve all'articolo di Turing del 1936 e a Bletchley Park, e che cosa a Church, Post, von Neumann, ai crittografi polacchi e a Welchman? |
| 16 | Conclusione. Quindici linee | Messe accanto, che cosa insegnano le quindici seconde vite su come guardare i "grandi" di oggi? |

### 4.1 Che cosa deve restare al lettore

Di ogni vita, raccontato e non spiegato, nell'ordine e nella misura che la storia chiede:

- **una persona**: che cosa voleva, che cosa poteva scegliere, dove sbagliò;
- **che cosa fu davvero suo**, e chi altro c'era: solo i nomi che diventano personaggi;
- **che cosa ne fecero gli altri** dopo (la seconda vita);
- **una domanda** che continua dopo l'ultima riga.

Tradizione e incertezza si dicono in due parole; fonti e grado di certezza stanno nel registro delle prove, che resta dietro il testo, e in poche note finali. Nessuna proporzione fra vita e seconda vita, nessuna apertura o chiusura obbligatoria.

La prefazione racconta come il libro è stato fatto e dichiara il patto con il lettore: i fatti che contano sono veri, le leggende sono dette leggende, qualche gesto è immaginato. Prefazione, introduzione e conclusione si scrivono per ultime.

## 5. Success Criteria
- Il lettore arriva in fondo a ogni capitolo per il piacere di sapere come va a finire, e ne racconta un episodio a qualcuno.
- Di ciascuno sa dire che cosa fece e che cosa invece fecero gli altri nel suo nome.
- Si fida: ciò che ha letto come fatto regge a un controllo.

## 6. Strumenti di analisi (per Researcher e Architect, mai annunciati nella prosa)

- **La seconda vita**: ciò che accade al nome, alle idee e alle opere quando la persona non le controlla più.
- **La linea**: dove finisce il contributo della persona e comincia quello di altri, per **origine, realizzazione, diffusione, controllo, conseguenze, memoria**. Qualitativa, emerge dalla ricerca.
- **Il grado di certezza** nel registro delle prove: documentato / tradizione / ricostruzione.
- **Il mondo senza di lui**: quanto sarebbe successo comunque, e in che forma.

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
- **Nemico:** entrambi i miti (genio solitario e forze impersonali); la linea si sposta di capitolo in capitolo, e dove si sposta lo dice la ricerca.
- **Figure delicate:** Gesù, Maometto, Haber e Hitler hanno il cancello sui fatti più stretto e la lettura dell'autore prima di considerare chiuso il capitolo (REG-23; per Gesù e Maometto anche REG-15). Hitler non è un omaggio: § 7.
- **Riscrittura (23 dicembre 2026):** il Confucio che l'autore ha fatto revisionare diventa il capitolo 1 (REG-13); Gutenberg è il primo capitolo rifatto nella nuova voce; Aristotele è scritto (REG-64); seguono Gesù, Haber e tutti gli altri (REG-69, REG-70). La ricerca già fatta resta valida.
- **Corpus:** il notebook NotebookLM con le fonti del libro (141 fonti, `INSTRUCTION.md` § 1) è pronto; la copertura è debole per i capitoli 2, 4, 5 e 8, che il Researcher integra con fonti web.

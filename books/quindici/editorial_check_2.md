# Controllo delle regressioni — Capitolo 2 (Aristotele. Il catalogo del mondo)

**Verdetto:** `PASS` (`0` BLOCKING, `1` ADVISORY).

## Sintesi del confronto con il testo approvato

Il confronto byte per byte fra il testo approvato (`.ralph/chapter_2/approved_text.md`) e il nuovo testo (`chapter_2.md`) mostra esclusivamente quattro modifiche locali, corrispondenti agli inserimenti elencati in `author_insertions_2.yaml`:
- **P45** (`dal sasso che cade al moto del cielo` al posto di `dal sasso che cade al pulcino nell'uovo`, sistemazione approvata dall'autore in REG-67);
- **P47** (`chi voleva metterci di più era libero di farlo; di regola, di meno no.`, aggiunta approvata dall'autore in REG-67);
- **P57** (chiarimento su Galileo, aria, acqua, due sassi simili e proporzione delle dieci volte: l'intervento è stato approvato dall'autore in REG-67, con formulazione redatta dallo scrittore su delega REG-68);
- **P68** (`[^5]`, precisazione sul rapporto di velocità terminale per due sassi tondi della stessa pietra: stesso intervento approvato dall'autore in REG-67, formulazione redatta dallo scrittore su delega REG-68).

Nessun altro paragrafo o nota è cambiato. Tutti e quattro gli interventi eliminano imprecisioni del testo approvato senza introdurre regressioni P0.

## Esito dei rilievi bloccanti precedenti (`locked_findings.json`)

In `.ralph/chapter_2/locked_findings.json` il campo `findings` è vuoto (`[]`): non vi sono rilievi bloccanti chiusi da revisione mirata sul testo approvato da verificare contro regressioni.

## Fonti originali riaperte e verificate

Sono state riaperte e controllate direttamente **7** famiglie di fonti originali/primarie e tecnico-scientifiche per tutte le affermazioni modificate; **0** smentiscono il registro delle prove (`evidence_chapter_2.yaml`, inclusi `C61`–`C64`):

1. **C30, C31 (P45):** Dag Nikolaus Hasse, *Influence of Arabic and Islamic Philosophy on the Latin West* (SEP 2025) e cronologia delle traduzioni aristoteliche medievali — confermato che *Physica* (Giacomo da Venezia dal greco; Gerardo da Cremona dall'arabo, m. 1187) e *De caelo* (Gerardo da Cremona dall'arabo, m. 1187) erano già in latino prima del 1210, mentre il *De animalibus* (che contiene l'uovo di gallina) fu tradotto solo più tardi da Michele Scoto (ca. 1217–1220). Sostituire «al pulcino nell'uovo» con «al moto del cielo» corregge un anacronismo reale del testo approvato.
2. **C33, C55 (P45):** *Chartularium Universitatis Parisiensis*, vol. 1, n. 11, p. 70 (Denifle & Chatelain 1889, scansione OCR Internet Archive) — verificato il testo latino del decreto sinodale del 1210 (`nec libri Aristotelis de naturali philosophia nec commenta legantur Parisius publice vel secreto, et hoc sub pena excommunicationis inhibemus`).
3. **C36, C57 (P47):** *Chartularium Universitatis Parisiensis*, vol. 1, n. 246, pp. 277–279 (Denifle & Chatelain 1889, scansione OCR Internet Archive) — verificato il testo latino dello statuto parigino del 19 marzo 1255 (`Quilibet autem predictorum si per se legatur, non cum alio, poterit finiri in medietate temporis sue lecture pretaxati. In minori autem non licebit cuiquam predictos libros terminare. Plus tamen temporis licebit cuiquam apponere`). L'aggiunta «; di regola,» rende esatto il passo dando conto della deroga prevista per i corsi su un solo libro.
4. **C21, C61 (P57):** Aristotele, *Fisica* IV.8 (`215a–216a`, trad. Hardie & Gaye 1930, MIT Classics) e *De caelo* I.6 (`273b29–274a3`) e IV.6 (`313a14–23`, trad. Stocks 1922, MIT Classics) — verificata la proporzionalità diretta fra peso e velocità (inversa fra peso e tempo, con esempio del doppio) e il ruolo della forma dei corpi in acqua.
5. **C22, C58, C59, C64 (P57):** Galileo Galilei, *Discorsi e dimostrazioni matematiche intorno a due nuove scienze* (Leida, 1638, Giornata prima, pp. 62–75, trascrizione da scansione originale su `it.wikisource`) — verificati i passi di Simplicio («dieci volte», «Veggiamo il più grave»), Sagredo (palla d'artiglieria da 100–200 libbre e palla di moschetto da mezza libbra da 200 braccia, «non anticiperà di un palmo») e Salviati (differenza di «due dita» da 100 braccia, divario fortissimo in acqua a pp. 68–69, moto equabile/velocità terminale a p. 75).
6. **C23, C62 (P57, P68):** Carlo Rovelli, *Aristotle's Physics: a Physicist's Look* (`arXiv:1312.4057v2`, testo integrale HTML) — verificata la prospettiva dichiaratamente anacronistica, il regime stazionario a velocità terminale nei fluidi (eqq. 4–13) e l'osservazione sulla radice quadrata mancante ($n = 1/2$).
7. **C63 (P57, P68):** OpenStax *University Physics Vol. 1* § 6.4 (*Drag Force and Terminal Speed*, legge di Stokes), NASA Glenn Research Center (*Terminal Velocity*), sintesi di John Southard (MIT 12.090 § 3.9, *Settling of Spheres*) e verifica numerica diretta — confermato che in acqua, a regime quadratico, due sfere della stessa pietra con rapporto di peso 10:1 hanno rapporto di velocità terminali $10^{1/6} \approx 1{,}47$ (1,42–1,52 su ciottoli/sassi ordinari di 0,5–6,5 cm: «circa una volta e mezza» in P68 è fisicamente corretto e non attribuito impropriamente a Rovelli grazie all'attacco «Per la fisica,»).

## Regressioni (BLOCKING)

Nessuna regressione P0 rilevata.

## Note consultive (ADVISORY)

### A-01 · C63, C64 · manuscript_error · ADVISORY (P2)
- **ID:** `A-01`
- **Paragrafo:** `P57`
- **Citazione:** «In aria ha ragione lui: fra due palle così la differenza quasi non si vede.»
- **Tipo:** `FACT`
- **Gravità:** `P2`
- **Prova e grado di certezza:** Verifica diretta su Galileo, *Discorsi* (1638, pp. 63, 65–66, 72; `C64`) e calcolo della caduta in aria con resistenza quadratica ($F_D = \frac{1}{2} C_D \rho A v^2$, OpenStax § 6.4; `C63`); certezza alta. Su altezze ordinarie (20–50 m) il divario tra una palla di cannone da 100 libbre in ferro e una palla di moschetto da mezza libbra in piombo è dell'ordine dei decimetri o di un metro (~0,01–0,03 s), praticamente impercettibile. Sull'altezza estrema appena nominata da Sagredo in P56 («duecento braccia», ~117 m), invece, la resistenza quadratica fa accumulare alla palla di moschetto circa 4 m di ritardo (~0,09 s): una differenza comunque trascurabile rispetto alle ~199 braccia previste dalla proporzione aristotelica, e in tempo quasi istantanea, ma visibile in metri (ben oltre «un palmo»).
- **Che cosa induce il lettore a credere o sentire:** La frase precedente («anche quella palla di cannone cade dentro un libro») avvisa già che l'esperimento di Sagredo è polemica letteraria, quindi il lettore non viene fuorviato sul principio fisico né su chi abbia ragione in aria. Tuttavia, per prossimità con P56, un lettore attento alla fisica potrebbe intendere «fra due palle così» come riferito esattamente alla caduta da 200 braccia (~117 m), dove 4 m non sono propriamente invisibili.
- **Intervento minimo e suo costo:** «In aria ha ragione lui: da una torre, fra due palle così la differenza quasi non si vede.» (in alternativa: lasciare invariato, poiché il contesto di P57 già ridimensiona l'iperbole di Sagredo). Costo: tre parole in più che attenuano di poco la secchezza dell'attacco.
- **Esito:** `[aperto — proposta per l'autore]`

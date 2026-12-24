# Controllo delle regressioni — Capitolo 4 (`Maometto. Il profeta e lo Stato`)

- **Esito:** `PASS`
- **Regressioni bloccanti (P0):** 0
- **Rilievi non bloccanti (ADVISORY, P1–P3):** 0
- **Claim invalidati:** 0
- **Testo confrontato:** `.ralph/chapter_4/approved_text.md` vs `chapter_4.md` (numerazione da `.ralph/chapter_4/paragraphs.md`, `P01`–`P75`)

## Rilievi bloccati (`locked_findings.json`)

Il file `.ralph/chapter_4/locked_findings.json` non contiene rilievi bloccati (`"findings": []`, `"invalidated_claims": []`). Nessuna correzione precedente poteva quindi regredire.

## Verifica delle modifiche del passaggio editoriale

Il confronto riga per riga fra il testo approvato e `chapter_4.md` mostra interventi circoscritti su selezione, chiarezza dei riferimenti, ordine di due blocchi e ritmo. Nessun intervento introduce errori di fatto, alterazioni causali, ricostruzioni non attestate nei momenti decisivi, nelle parole di fede o sulle vittime, né ironia a spese di vittime o credenti:

- **`P06` (`C20`, `C53` — T):** «che lui, della tribù, era soltanto un alleato, e un alleato non può garantire contro chi ne è per sangue» (prima: «che lui era soltanto un alleato, e un alleato non può garantire contro gente di sangue»). Più chiaro e aderente alla distinzione *ḥalīf* / *ṣarīḥ* di al-Ṭabarī (I 1202–1203) e Ibn Hishām (I 381).
- **`P17` (`C20`, `C24`, `C53` — T/I):** aggiunto l'inciso «l'alleato» dopo «al-Akhnas». Richiamo corretto a `P06`.
- **`P18`, `P27`, `P28` (`C25`, `C26`, `C28`, `C29` — F/T):** i nomi delle tre grandi tribù ebraiche (Qaynuqa, Nadir, Qurayza) sono tolti da `P18` e introdotti al momento in cui entrano nell'azione in `P27`–`P28` («Delle tre grandi tribù ebraiche, a Medina ne restava una... la terza tribù, i Qurayza»). Taglio e riordino privi di distorsioni; resta chiara la distinzione di `P18` fra i gruppi ebraici legati ai clan arabi e le tre tribù maggiori.
- **`P29` (`C29`, `C58` — T):** «nell'assedio di Medina era stato ferito» (prima: «nell'assedio era stato ferito»). Migliora la precisione fattuale: scioglie l'ambiguità con l'assedio dei Qurayza, conformemente a *Ṣaḥīḥ al-Bukhārī* 3043 e 4121 e alla *Sīra* (ferita ricevuta al Fossato).
- **`P30` (`C30` — T):** «da quattrocento a novecento secondo i racconti.[^2]» (prima: «quattrocento secondo alcuni racconti, fino a novecento secondo altri.[^2]»). Conserva la qualificazione di tradizione, la forbice delle fonti (Ibn Isḥāq, al-Wāqidī, al-Ṭabarī; Kister 1986; Arafat 1976) e la nota `[^2]` (`P73`). Tono sobrio e privo di ironia sulle vittime.
- **`P33` (`C59` — T/I):** taglio della frase introduttiva ridondante «Un clan sarebbe stato un'altra cosa:»; resta «Un clan, di regola, non scappa.». Nessuna perdita fattuale.
- **`P49` (`C31`, `C35` — F/T):** «La tregua non durò due anni. Fu dichiarata rotta, e Maometto riprese la strada della Mecca, questa volta in armi. Nel gennaio del 630 ci entrò, quasi senza combattere.» Coerente con l'intervallo tra Ḥudaybiyya (febbraio–marzo 628) e l'ingresso alla Mecca (gennaio 630) e con il contrasto rispetto al pellegrinaggio del 628.
- **`P58` (`C39` — T):** aggiunto «per quelli venuti dalla Mecca» alla proposta degli uomini di Medina alla Saqīfa («un capo per noi e uno per voi»). Fedele a *Ṣaḥīḥ al-Bukhārī* 3668 e 6830 (*Anṣār* rivolti ai *Muhājirūn*/Quraysh).
- **`P60`–`P62` (`C42`, `C43` — T/I):** «non avrebbero più pagato quello che pagavano a Maometto» (`P60`), «Abu Bakr no» (`P61`), «Alla Mecca, al suo garante, la parola lui l'aveva restituita. Alle tribù la loro non la rese.» (`P62`). Aderente al rifiuto della *zakāt* in *Ṣaḥīḥ al-Bukhārī* 7284 e 1399–1400; il paragrafo successivo (`P63`, invariato) mantiene intatta la precisazione storiografica che fra i vinti vi erano anche tribù mai sottomesse prima a Medina (`C43`).
- **`P64` (`C13` — R/C):** sintesi di due frasi in una («un capotribù razziava l'Iraq per conto suo già prima di unirsi a Medina»). Coerente con al-Muthannā ibn Ḥāritha in Donner (1981).
- **`P66` (`C11`, `C37`, `C45` — F/T/R):** spostati in questo paragrafo sia il riferimento alla codificazione uthmanica del Corano (prima dopo `P69`) sia la spedizione di Maometto verso le terre di Bisanzio e il patto di Ayla (prima in coda alla sezione «La porta chiusa»).
  - «poi Othman, che secondo la tradizione fece preparare le copie ufficiali del Corano e bruciare le altre» mantiene l'intera proposizione sotto la qualificazione «secondo la tradizione» (evitando di dare per indiscussa la datazione della forma unica) ed è fedele a *Ṣaḥīḥ al-Bukhārī* 4987 (preparazione delle copie ufficiali, *maṣāḥif*, e rogo delle altre).
  - «Verso le terre di Bisanzio si era già mosso Maometto, di persona, e Ayla, una città cristiana sul Mar Rosso, aveva ottenuto la sua protezione in cambio di un tributo. Adesso molte città si arrendevano a condizioni simili: un tributo in cambio della vita, dei beni e delle chiese.» I tempi al trapassato prossimo collocano correttamente Tabūk/Ayla (630) prima delle conquiste dei successori (`C37`, Ibn Isḥāq, Donner 1981); «a condizioni simili» esprime un'analogia strutturale con i patti *ṣulḥ*/*amān* delle conquiste (`C45`, Levy-Rubin 2011) senza attribuire a Maometto un piano imperiale di conquista.
- **Note `P72`–`P75` (`[^1]`–`[^4]`):** invariate, richiami completi e in ordine.

## Fonti riaperte e controllate per i passi modificati

- **`C11`** (`P66`): verificato *Ṣaḥīḥ al-Bukhārī* 4987 (incarico di ʿUthmān a Zayd ibn Thābit e ai tre Quraysh di preparare le copie ufficiali del Corano e bruciare gli altri fogli/codici).
- **`C13`** (`P64`): verificata la ricostruzione di Fred M. Donner (*The Early Islamic Conquests*, 1981) sulle incursioni indipendenti di al-Muthannā ibn Ḥāritha in Iraq prima dell'accordo con Abū Bakr.
- **`C20` / `C53`** (`P06`, `P17`): verificato l'episodio del ritorno da al-Ṭāʾif in al-Ṭabarī e Ibn Hishām sul rifiuto di al-Akhnas ibn Sharīq in quanto alleato (*ḥalīf*) incapace di garantire contro membri di sangue puro (*ṣarīḥ*) dei Quraysh.
- **`C29` / `C58`** (`P29`): verificati *Ṣaḥīḥ al-Bukhārī* 3043 e 4121 sulla ferita di Saʿd ibn Muʿādh nella battaglia del Fossato (assedio di Medina) e sul suo arbitrato sui Banū Qurayẓa.
- **`C30`** (`P30`): verificato il dibattito storiografico tra W. N. Arafat (1976) e M. J. Kister (1986) e la forbice 400–900 delle fonti islamiche classiche sui Banū Qurayẓa.
- **`C37`** (`P66`): verificato il trattato di Tabūk (630) tra Maometto e Yūḥannā ibn Ruʾba di Ayla (protezione/*amān* in cambio di tributo/*jizya*) nella tradizione di Ibn Isḥāq.
- **`C39`** (`P58`): verificati *Ṣaḥīḥ al-Bukhārī* 3668 e 6830 sulla riunione alla Saqīfa e sulla proposta degli *Anṣār* ai *Muhājirūn* («un capo da noi e uno da voi»).
- **`C42`** (`P60`–`P62`): verificati *Ṣaḥīḥ al-Bukhārī* 7284 e 1399 sul rifiuto della *zakāt* pagata a Maometto e sulla risposta di Abū Bakr a ʿUmar (la corda del cammello / *ʿiqāl*).
- **`C45`** (`P66`): verificata la sintesi di Milka Levy-Rubin (*Non-Muslims in the Early Islamic Empire*, 2011) sui primi trattati locali di resa (*ṣulḥ*/*amān*) basati sullo scambio tra tributo e garanzia di vita, beni e chiese.

## Regressioni bloccanti (BLOCKING)

Nessuna.

## Rilievi non bloccanti (ADVISORY)

Nessuno.

# Controllo delle regressioni — Capitolo 4 (Maometto. Il profeta e lo Stato)

Esito: **PASS** — **0** regressioni bloccanti (`BLOCKING`), **2** note (`ADVISORY`, sul solo registro delle prove).

## Rilievi bloccati (`locked_findings.json`)

L'elenco è vuoto (`"findings": []`, `"invalidated_claims": []`): non c'è nessun rilievo da giudicare mantenuto, tagliato o tornato.

## Che cosa è cambiato

Il confronto fra `approved_text.md` e `chapter_4.md` dà tre aggiunte e nessun altro cambiamento. Sono i tre passaggi di `restored_4.yaml`, tornati alla lettera. Li ho controllati come affermazioni nuove, con le fonti aperte.

1. **P17 · C24** · «Bastava essere dentro il patto, e la parola dell'ultimo impegnava anche il primo.» **Regge.**
   - Il patto, in Ibn Hisham (testo arabo), dice: «وإن ذمة الله واحدة يجير عليهم أدناهم». La protezione di Dio è una sola, e il più piccolo di loro la concede con effetto su tutti.
   - Ovamir Anjum traduce «binding for all of them»; Serjeant «on behalf of them all».
   - Il principio torna in al-Bukhari 3179: la protezione dei musulmani è una, la può dare il più umile, e chi la viola è maledetto.
   - «Il primo» è solo il rovescio di «l'ultimo»: non aggiunge un fatto. La frase chiosa la riga citata in P16 e prepara P64 e P68.
2. **P25 · C28** · «vinsero i Meccani, e corse la voce che Maometto fosse morto.» **Regge.**
   - Al-Tabari, da Ibn Ishaq: un grido annunciò «Maometto è stato ucciso» (II 513). Più avanti: «si sparse fra la gente la voce che il Messaggero di Dio era stato ucciso» (II 520). Lo stesso racconto vi lega Corano 3,144.
   - In al-Bukhari 4043 Abu Sufyan, dopo la battaglia, chiede se Maometto è fra i vivi e conclude che è stato ucciso.
   - Il testo la chiama «voce», e le pagine seguenti mostrano Maometto vivo: nessuno può prenderla per vera. Non c'è un gesto né un pensiero ricostruito, e non c'è ironia sui caduti.
3. **P63 · C44** · «Altre ancora avevano un profeta loro: il più forte, Musaylima, ci è noto attraverso i vincitori, che lo chiamano il bugiardo.» **Regge.**
   - **«Il più forte».** In al-Tabari la forza degli uomini della Yamama è «dura» e la potenza di Musaylima è cresciuta (III 271). I suoi combattenti sarebbero quarantamila (III 281), cifra della tradizione che il capitolo non usa. I musulmani non avevano mai incontrato, fra le guerre degli Arabi, una guerra come quella (III 289).
   - **«Il bugiardo».** È l'epiteto *al-Kadhdhab*: al-Bukhari 3620, 4373 e 4378; al-Tabari III 146, nella lettera attribuita a Maometto.
   - **«Attraverso i vincitori».** Le fonti che ho aperto sono tutte musulmane, e il registro dice lo stesso nei limiti di `C44`. L'epiteto resta loro: il testo non lo fa proprio e non ride di chi seguiva Musaylima.

I numeri di pagina di al-Tabari sono quelli dell'edizione digitale Shamela (OpenITI), non quelli dell'edizione di Leida.

Le aggiunte non cambiano il senso di ciò che hanno intorno. In P17 «Quanto alle liti» riprende ancora il patto. In P63 Musaylima sta fra i vinti, com'è giusto, e la frase finale sull'Arabia resta quella approvata.

## Regressioni (BLOCKING)

Nessuna.

## Note (ADVISORY)

### A-01 · C28 · inadequate_source · ADVISORY
- **Dove:** P25, «corse la voce che Maometto fosse morto».
- **Tipo e gravità:** FACT, P2. Riguarda il registro, non il capitolo.
- **Prova:** certezza alta. La voce è attestata, ma Nallino, la prima fonte citata da `C28`, racconta la sconfitta di Uhud e della voce non parla. Le altre due fonti di `C28` (Rodwell e Margoliouth; Görke, Motzki e Schoeler) non le ho riaperte.
- **Il lettore crede** il vero: per lui non cambia nulla.
- **Intervento minimo:** nessuna parola del capitolo. Nel registro, aggiungere a `C28` al-Tabari II 513 e 520 (da Ibn Ishaq) e al-Bukhari 4043. **Costo:** nessuno per il testo.
- **Esito:** aperto.

### A-02 · C44 · inadequate_source · ADVISORY
- **Dove:** P63, «il più forte, Musaylima».
- **Tipo e gravità:** FACT, P2. Riguarda il registro, non il capitolo.
- **Prova:** certezza buona. `C44` dice che Musaylima fu «sconfitto a fatica», ma non che fosse il più forte dei profeti rivali. Il confronto è una sintesi ragionevole di al-Tabari III 271, 281 e 289, non una frase della fonte. L'articolo di Kister, citato da `C44`, non si è lasciato aprire.
- **Il lettore crede** il vero: fra i profeti rivali, Musaylima fu quello che costò di più a Medina.
- **Intervento minimo:** nessuna parola del capitolo. Nel registro, aggiungere a `C44` i tre passi di al-Tabari. **Costo:** nessuno per il testo.
- **Esito:** aperto.

## Fonti aperte

- Ibn Hisham, *al-Sira al-nabawiyya*, testo arabo (OpenITI/Shamela): la clausola del patto. In questa copia digitale il racconto di Uhud non si trova; per quello ho usato al-Tabari, che cita Ibn Ishaq.
- Al-Tabari, *Ta'rikh*, testo arabo (OpenITI/Shamela): Uhud, la lettera a Musaylima, la guerra della Yamama.
- Al-Bukhari 1870, 3179 e 4043 (arabo e inglese); 3620 e 4373 (inglese); 4378 (arabo e inglese).
- Corano 3,144 (arabo).
- C. A. Nallino, «Maometto», *Enciclopedia Italiana*, 1934 (Treccani).
- Il patto di Medina nelle traduzioni di O. Anjum (Yaqeen Institute) e di R. B. Serjeant (riproduzione in rete, letta per la sola clausola).

## Fonti non accessibili

- M. J. Kister, «The Struggle against Musaylima and the Conquest of Yamama», 2002, e la sua voce «Musaylima» nell'*Encyclopaedia of the Qur'an*: il sito dell'autore non ha dato i testi. Non contano come verificate.

Nessuna fonte aperta smentisce il registro. Le fonti dei passaggi rimasti identici non le ho riaperte.

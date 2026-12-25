# Controllo delle regressioni — Capitolo 5 (Gengis Khan. Il sistema della steppa)

Esito: **PASS** — **0** regressioni bloccanti (`BLOCKING`), **2** note (`ADVISORY`, tutte e due P2).

## Rilievi bloccati (`locked_findings.json`)

L'elenco dei rilievi è vuoto (`"findings": []`): non c'è nulla da giudicare mantenuto, tagliato o tornato. Il file ricorda però due claim smentiti in passato, `C23` e `C36`. Le frasi che ne dipendono (P70, P81 e la nota P98) sono identiche al testo approvato: nessuna correzione è stata disfatta.

## Che cosa è cambiato

Il confronto fra `approved_text.md` e `chapter_5.md` dà due aggiunte e nessun altro cambiamento. Sono i due passaggi di `restored_5.yaml`, tornati alla lettera. Li ho controllati come affermazioni nuove, con le fonti aperte.

1. **P37 · C54** · «Di Jamukha sappiamo quello che ha voluto raccontare la famiglia di chi lo sconfisse.» **Regge.**
   - La *Storia segreta*, da cui viene quasi tutto quello che il capitolo dice di Jamukha, è il libro della famiglia (P09).
   - Rashid al-Din racconta anche lui l'elezione di Jamukha a Gur Khan, nel 1201. Ma scrive per i discendenti di Gengis Khan (P96), e cita l'*Altan Daftar*, il registro custodito nel tesoro dei khan.
   - Le cronache cinesi che ho aperto, lo *Shengwu qinzheng lu* e il primo capitolo dello *Yuanshi*, raccontano Jamukha dalla parte di Gengis Khan. Non ho trovato una voce del campo di Jamukha, e `C54` dice lo stesso.
   - La frase non nega nessun fatto e prepara P41, dove il vinto dà ragione alla famiglia.
2. **P75 · C70** · «Comunque ci avrebbe pensato.» **Regge nella sostanza**, con una sfumatura (nota A-01).
   - Il diario, in cinese: «雖然，神仙之言在衷焉». Waley: «However, this time I have taken your words to heart».
   - La risposta c'è, sta in quel punto del dialogo e comincia proprio con un «comunque». Non è inventata.
   - Anche il seguito è confermato: «自後兩月不出獵», per due mesi non andò a caccia.

Le aggiunte non cambiano il senso di ciò che hanno intorno.

## Regressioni (BLOCKING)

Nessuna.

## Note (ADVISORY)

### A-01 · C70 · manuscript_error · ADVISORY
- **Dove:** P75, «Comunque ci avrebbe pensato.»
- **Tipo e gravità:** FACT, P2.
- **Prova:** certezza alta. Nel diario il khan dice di aver preso a cuore le parole del maestro. Poi, rivolto a un altro, aggiunge che in futuro farà come lui consiglia («以後都依也»). «Ci avrebbe pensato» promette meno.
- **Il lettore crede** a un rinvio cortese, dove la fonte ha un impegno. Il fatto che conta, i due mesi senza caccia, resta vero.
- **Intervento minimo:** «Comunque se ne sarebbe ricordato.» **Costo:** si perde un po' della comicità del rinvio; il ritmo resta. Si può anche lasciare com'è.
- **Esito:** aperto.

### A-02 · C54 · inadequate_source · ADVISORY
- **Dove:** P37, «Di Jamukha sappiamo quello che ha voluto raccontare la famiglia di chi lo sconfisse.»
- **Tipo e gravità:** FACT, P2. Riguarda il registro, non il capitolo.
- **Prova:** certezza buona. `C54` cita la *Storia segreta* e Ratchnevsky, ma non i passi di Rashid al-Din su Jamukha. Lì c'è anche un'altra fine: Gengis Khan lo consegna al nipote Elji'idai, e si riferisce che questi lo fece tagliare a pezzi. È una versione diversa da P42, che segue la *Storia segreta* ed era già nel testo approvato.
- **Il lettore crede** il vero: tutte e due le versioni vengono dalla parte dei vincitori.
- **Intervento minimo:** nessuna parola del capitolo. Nel registro, aggiungere a `C54` i due passi di Rashid al-Din. **Costo:** nessuno per il testo.
- **Esito:** aperto.

## Fonti aperte

- Li Zhichang, *Changchun zhenren xiyou ji*, parte seconda, testo cinese (Wikisource): l'8 del secondo mese.
- A. Waley, *The Travels of an Alchemist*, 1931 (scansione di Archive.org): lo stesso passo.
- *Storia segreta dei Mongoli*, traduzioni di F. W. Cleaves (1982) e di U. Onon (Archive.org): i passi su Jamukha, cercati per parola e non riletti per intero.
- Rashid al-Din, *Compendium of Chronicles*, parte I, trad. W. M. Thackston (Archive.org): Jamukha Gur Khan, la sua morte, l'*Altan Daftar*.
- *Shengwu qinzheng lu* e *Yuanshi*, capitolo 1, testo cinese (Wikisource): i passi su Jamukha, cercati per nome.

Non ho aperto P. Ratchnevsky, *Genghis Khan* (1991), citato da `C54`, né la traduzione di de Rachewiltz: non contano come verificati.

# PUBLISH_CONFIG.md — Il ritorno degli interessi

This file feeds `generate_cover.sh` and `publish.sh`. It is the one place to
edit when customizing the cover art or the ebook/PDF metadata for THIS book.

`Title` and `Language` are intentionally NOT duplicated here: they are read
straight from `INSTRUCTION.md` § METADATA so there is a single source of truth.

---

## Metadata (used by publish.sh)

- **Author:** Alan Domio
- **Description:** Dalla Jugoslavia di Tito ai dazi americani, dieci tesi scomode su un mondo in cui i modelli sovranazionali perdono presa e gli Stati tornano a muoversi per interesse. Ogni capitolo sostiene una tesi con i documenti in mano e la mette davanti alla sua obiezione più forte.

## Cover Brief (used by generate_cover.sh)

> **Copertina scelta (8 dicembre 2026): bozza D, "Il fascicolo".** `cover.png` è già
> pronta (1600x2560) ed è resa da `docs/cover/cover_d.html`. Non lanciare
> `generate_cover.sh`: sovrascriverebbe `cover.png` con un'immagine fatta sul brief
> fotografico qui sotto, che resta solo come alternativa scartata.

- **Visual style:** fotografia documentaria d'archivio, grana visibile, luce
  naturale radente, composizione sobria da copertina di saggistica.
- **Mood & palette:** freddo e asciutto. Grigio pietra e blu ardesia, con un
  solo accento rosso spento. Tensione trattenuta, niente dramma.
- **Key symbolic elements:** un lungo tavolo da vertice vuoto, visto di
  scorcio, con le sedie scostate e i segnaposto senza nome; in fondo una fila
  di aste portabandiera senza bandiere; sul tavolo un fascicolo di documenti
  aperto e una penna lasciata di traverso, come dopo una firma mancata.
- **What to avoid:** niente mappamondi, niente scacchiere o pezzi degli
  scacchi, niente bandiere riconoscibili, niente volti di leader, niente
  strette di mano, niente carte geografiche incrinate, niente testo
  nell'immagine.
- **Aspect ratio:** portrait ebook cover, 1600x2560 (1:1.6).

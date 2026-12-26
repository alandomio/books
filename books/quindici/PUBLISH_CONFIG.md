# PUBLISH_CONFIG.md — Quindici

This file feeds `generate_cover.sh` and `publish.sh`. It is the one place to
edit when customizing the cover art or the ebook/PDF metadata for THIS book —
never edit the scripts themselves for a per-book change.

`Title` and `Language` are intentionally NOT duplicated here: they are read
straight from `INSTRUCTION.md` § METADATA so there is a single source of truth.
Only fields that don't already live elsewhere go in this file.

---

## Metadata (used by publish.sh)

- **Author:** Alan Domio
- **Description:** Quindici vite, da Confucio a Turing, raccontate due volte: prima la persona, con i suoi anni, i suoi luoghi e le sue scelte; poi quello che scuole, Stati, chiese e collaboratori hanno costruito sul suo nome. Un libro che non si fida né del culto del genio solitario né della storia fatta da forze senza volto, e misura capitolo per capitolo dove passa la linea fra le due.

## Anteprima (used by publish_kobo.sh)

`publish_kobo.sh` builds a reader preview with only chapters 1, 6 and 13, the texts whose
sha256 `PILOT_REVIEW.md` records, and copies it to the Kobo folder as `QUINDICI_ANTEPRIMA`.

- **Preview:** Anteprima: 3 capitoli su 15
- **Preview description:** Anteprima di Quindici: tre dei quindici capitoli, Confucio, Gutenberg e Haber. Gli altri capitoli sono in lavorazione e non fanno parte di questa edizione.

## Bozza di lettura (used by publish_kobo.sh --bozza)

`publish_kobo.sh --bozza` builds the whole book, in the same order as `publish.sh`, for the
author to read on the Kobo, and copies it there as `QUINDICI_BOZZA`. Approval is not required.

- **Draft:** Bozza di lettura
- **Draft description:** Il libro intero in bozza: prefazione, introduzione, quindici capitoli e conclusione. Tranne la prefazione, i testi aspettano ancora l'approvazione dell'autore e possono cambiare.

## Metadata (not yet read by publish.sh)

`publish.sh` does not read these fields yet: filling them in does not change
the EPUB/PDF metadata. The subtitle is read from `INSTRUCTION.md` § METADATA
(`**Subtitle:**`) by this book's copy of `publish.sh`, which also uses an explicit reading
order (preface, introduction, the fifteen lives, conclusion), adds
`bibliografia.md` as back matter, and has two modes: `--draft` (default,
`dist/book-draft.*`) and `--release` (`dist/book.*`, only when every
manuscript is approved and the global review is current).

- **Publisher:** <opzionale — lascia la riga fuori se autopubblicato senza marchio editoriale>
- **ISBN:** <opzionale — lascia la riga fuori finché non assegnato>

## Cover Brief (used by generate_cover.sh)

**Not used for the current cover.** `cover.png` is the author's choice (REG-142): fifteen
solid lines that open into threads, drawn by `draw_cover.py` without AI-generated artwork. To
redraw it, run `draw_cover.py`; `generate_cover.sh --force` would replace it with the still
life described below, which was one of the drafts not chosen.

This is the actual creative brief for the AI-generated cover artwork.

- **Visual style:** natura morta fotografica, luce radente da una sola finestra, grana leggera; oggetti veri su un tavolo di legno scuro, nessuna figura umana.
- **Mood & palette:** ocra, inchiostro, ottone ossidato e carta antica su fondo quasi nero; calmo e serio, da archivio più che da museo.
- **Key symbolic elements:** otto oggetti piccoli disposti in fila, ciascuno legato a un capitolo e nessuno riconoscibile come ritratto: una tavoletta di bambù legata con lo spago, un carattere mobile di piombo, una bussola marina, un prisma di vetro, una valvola d'ottone, un sigillo di ceralacca, una provetta, una rotella di una macchina cifrante. La fila si interrompe a metà: alcuni oggetti sono nitidi, altri sono già fuori fuoco, come passati di mano.
- **What to avoid:** volti o ritratti dei quindici, statue, busti, allori, globi terrestri, collage di icone, simboli religiosi o politici in primo piano (croce, mezzaluna, svastica, falce e martello), testo o lettere visibili negli oggetti.
- **Aspect ratio:** portrait ebook cover, 1600x2560 (1:1.6) — override in
  `generate_cover.sh` via `COVER_WIDTH`/`COVER_HEIGHT` env vars if targeting a
  different platform.

---

## Notes for the human customizing this file

- `Description` doubles as the pandoc EPUB metadata description AND is a
  reasonable draft for the actual store listing — refine before real publication.
- If you regenerate the cover after editing the brief, run
  `./generate_cover.sh --force` (the script skips generation if `cover.png`
  already exists).
- `publish.sh` puts the preface (`chapter_prefazione.md`) first, then `chapter_N.md` in
  numeric order, from the introduction (`chapter_0.md`) to the conclusion (`chapter_16.md`).
- `publish.sh` looks for `cover.png` (the finished, typeset cover) — always
  the *composited* output of `generate_cover.sh`, never `cover_art.png`.

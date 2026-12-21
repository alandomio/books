# AGENTS.md

Monorepo for books written by AI agents through the Ralph pipeline: one book per folder in `books/`, shared tools in `packages/`, the canonical runner in `scripts/ralph.sh`.
`README.md` holds the layout, the `make` targets and the build and release commands; read it before running anything.

## Where to look

- **Wiki**: `wiki/` (LLM wiki, in preparation). When it exists, read its index before changing the pipeline, the prompts or a book's configuration; until then `README.md` and the guides below are the reference.
- **Starting a book**: the `new-book` skill, `.agents/skills/new-book/SKILL.md`. It grills the user against the NotebookLM corpus and writes `PRD.md`, `INSTRUCTION.md` and `STYLE_BIBLE.md`.
- **Pipeline roles**: `ralph/prompts/` (architect, researcher, writer, editor). `ralph/prompts/fractal-architect.md` is a manual interview prompt for a book with no corpus.
- **Method**: `ai_writing_guru_guide.md` (agent team, Writer Zoo, fractal fact-checking) and `RALPH_WRITING_SPEC.md` (stateless loop, NUFs, stop-hook).

## Books

Each book folder is self-contained: the agents of a chapter read and write only inside it, and its `PRD.md`, `INSTRUCTION.md` and `STYLE_BIBLE.md` rule over this file for that book.
Current books use English file names (`PRD.md`, `INSTRUCTION.md`, `chapter_N.md`, `chapter_N_struttura.md`, `dossier_chapter_N.md`); legacy books use `PLAN.md`, `INSTRUCTIONS.md` and `capitolo_N.md`, and run through the runner only after renaming. Keep each book in the naming it already has.
Write a book's prose and content files in the language its PRD names, usually Italian; agent-facing files (skills, prompts, this file) are in English.

## Writing framework

These principles hold for every book and every prompt you write or edit:

- **System 1 / System 2 split**: logic and truth (Architect, Researcher, Editor) live in separate agents from prose (Writer). One agent never plans, researches and writes the same chapter.
- **Enemy**: every book fights a named lie, myth or confusion; each chapter moves against it.
- **Beats, not books**: work happens chapter by chapter, beat by beat.
- **Tone Palette**: five keywords and five anti-keywords per book, in its `STYLE_BIBLE.md` or `INSTRUCTION.md`.
- **Prose**: narrative is continuous paragraphs that show through scenes, facts and actions; lists belong to structure and dossier files.

## Skills

Skills live in `.agents/skills/` (Codex reads them through the `.codex` link). `.claude/skills/new-book` is a symlink to `.agents/skills/new-book`: edit the files under `.agents/`.
`scripts/ralph.sh` is the canonical runner; the skill and some books keep copies, so a runner change goes to `scripts/ralph.sh` first and the copies follow.

## Git

The repository is public on GitHub.

- Work on a branch (firstmate uses `fm/<topic>`) and open a pull request into `main`; `main` changes only through merged PRs.
- Commit messages: `feat(<book>): ...`, `fix(<book>): ...`, `docs: ...`.
- PDF and EPUB outputs stay local (git ignores them); releases go through `npm run release` / `make publish`.
- Commit only material fit for a public repo: published sources and your own text. Personal data, private correspondence and paywalled or private source documents stay out of git.

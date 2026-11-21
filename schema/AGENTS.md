# Schema: Software Factories course wiki

An LLM wiki for the AI Hero course *Software Factories for Real Engineers* (cohort 005). The owner reads it offline, so every page must stand on its own without network access.

## Layers
- `raw/`: **immutable**. Never edit. Add new sources only.
  - `raw/lessons/<section>/`: lecture/solution markdown exactly as downloaded (filenames `NN - Title[ - Lecture|Solution].md`)
  - `raw/transcripts/`: video transcripts (whisper)
- `videos/` (outside raw, git-ignored): lecture videos as `NN-slug.mp4`, played in site.html
  - `raw/skills/`: skill files from the course repo, named `<skill>-<FILE>.md`
  - `raw/snapshots/<checkpoint-slug>/`: `GLOSSARY.md`, `adr/`, `COMMIT.txt`, selected `*.diff` from that checkpoint
- `wiki/`: you own it. `lessons/` (one page per lesson, `NN-slug.md`), `concepts/` (cross-lesson ideas), `cadence/` (the demo app), `practice/` (quiz, exercises, cheat sheet). Add a folder per course section only if lessons outgrow one folder; keep `lessons/` numbering global per section as `<section>-NN` if so.
- `index.md` catalogs every wiki page. `log.md` is append-only.

## Where sources come from
- Lecture markdown: the owner downloads it into `~/Nextcloud/nebechaunezzer/software-factories/<Section>/`. aihero.dev lesson pages need a login, so automated fetches 404.
- Course repo: `https://github.com/ai-hero-dev/cohort-005-project`, branch `live-run-through`. Each lesson checkpoint is a commit whose subject starts `<slug>: `. A lecture's `<CommitMap>` names the slugs. Find one with `git log --grep='^<slug>:'`. Order: `raw/all-course-checkpoints.txt`.
- Owner's working copy: `~/Nextcloud/nebechaunezzer/software-factories/repository/cohort-005-project`.

## Ingesting a lesson
1. Copy the downloaded `.md` into `raw/lessons/<section>/`. Copy any video into `videos/NN-slug.mp4` (NN = lesson number; the builder attaches it to lesson NN's pages; the folder is git-ignored). Transcribe it: `whisper <mp4> --model small --language en --output_format txt --output_dir raw/transcripts`.
2. Snapshot every checkpoint in its CommitMap into `raw/snapshots/<slug>/`.
3. Write or replace `wiki/lessons/NN-slug.md`: source line, the point, mechanics, tables of decisions, takeaways, prev/next links. For exercise+solution lessons, put the exercise first and a 🛑 marker before the solution.
4. If the page was **reconstructed** (no lecture text), say so in a ⚠️ banner at the top. When the real lecture arrives, rewrite it and drop the banner.
5. Update or create concept pages, and add new questions to `wiki/practice/quiz.md` (answers in `<details>`).
6. Update `index.md`, the coverage table and "Where I am" in `README.md`, then append to `log.md`.
7. Download any new lecture images into `assets/` (`python3 build-site.py --fetch-images`), then run `python3 build-site.py`.

## Conventions
- Links are relative markdown links (`../concepts/adr.md`), no `[[wikilinks]]` and no `#anchors`, because the site builder resolves only file paths.
- Use the course's own terms exactly (Refund Request, Platform Admin, Student…). This wiki should practise ubiquitous language too.
- Quote the course sparingly and accurately. Mark anything inferred as inferred.
- Keep pages short. Prefer tables for decisions.

# Schema: Software Factories course wiki

An LLM wiki for the AI Hero course *Software Factories for Real Engineers* (cohort 005). The owner reads it offline, so every page must stand on its own without network access.

## Layers
- `raw/`: **immutable**. Never edit. Add new sources only.
  - `raw/lessons/<section>/`: lecture/solution markdown exactly as published (`NN - Title[ - Lecture|Solution].md`; Domain Language 01, 03–05 keep the owner's original filenames)
  - `raw/transcripts/<section>/`: transcripts from Mux captions (`--rebuild-transcripts` regenerates them from the .vtt files); Domain Language 01 is a whisper transcript
- `videos/<section>/` (git-ignored): `NN-slug[-solution].mp4` + `.en.vtt` captions, played in site.html
  - `raw/skills/`: skill files from the course repo, named `<skill>-<FILE>.md`
  - `raw/snapshots/<checkpoint-slug>/`: `GLOSSARY.md`, `adr/`, `COMMIT.txt`, selected `*.diff` from that checkpoint
- `wiki/`: you own it. `lessons/` (one page per lesson, `NN-slug.md`), `concepts/` (cross-lesson ideas), `cadence/` (the demo app), `practice/` (quiz, exercises, cheat sheet). Add a folder per course section only if lessons outgrow one folder; keep `lessons/` numbering global per section as `<section>-NN` if so.
- `index.md` catalogs every wiki page. `log.md` is append-only.

## Where sources come from
- **Lessons, solutions, videos, captions:** `tools/fetch-course.py` downloads everything from aihero.dev into `raw/lessons/`, `videos/` and `raw/transcripts/`, and writes `raw/course-manifest.json`. Rerun it to pick up new or changed lessons; existing files are skipped. Lesson markdown is embedded in each page's Next.js RSC payload (the "Copy page" text); videos are public Mux streams (`stream.mux.com/<playbackId>.m3u8`) with English VTT captions.
- **Refreshing the download** needs a signed-in session cookie. Brave's cookies can't be decrypted, so: launch `chromium --user-data-dir=<tmp>/aihero-profile --password-store=basic https://www.aihero.dev`, sign in, wait ~30 s, then export only aihero.dev cookies with `yt_dlp.cookies.extract_cookies_from_browser('chromium', profile=..., keyring='BASICTEXT')` to a Netscape cookie file (mode 600, outside this repo). Never commit the cookie file. Delete it when done.
- **Course repo:** `https://github.com/ai-hero-dev/cohort-005-project`, branch `live-run-through`. Each lesson checkpoint is a commit whose subject starts `<slug>: `. A lecture's `<CommitMap>` names the slugs. Find one with `git log --grep='^<slug>:'`. Order: `raw/all-course-checkpoints.txt`.
- Owner's working copy: `~/Nextcloud/nebechaunezzer/software-factories/repository/cohort-005-project`.

## Distilling a lesson into the wiki
1. Its raw markdown, video and transcript are already in place (run the downloader if not). Use the transcript for anything the markdown leaves out.
2. Snapshot every checkpoint in its CommitMap into `raw/snapshots/<slug>/` (GLOSSARY.md, docs/adr/, COMMIT.txt, relevant diffs).
3. Write `wiki/lessons/NN-slug.md` (Domain Language) or `wiki/<section>/NN-slug.md` (every other section; folder name = the `raw/lessons/` folder), plus `wiki/<section>/README.md` as the section overview: source line, the point, mechanics, decision tables, takeaways, prev/next links. For exercise+solution lessons, put the exercise first and a 🛑 marker before the solution. `build-site.py` picks up `wiki/<section>/README.md` and `NN-*.md` automatically (nav title from the H1 after the em dash) and attaches that lesson's videos.
4. Update or create concept pages; add questions to `wiki/practice/quiz.md` (answers in `<details>`).
5. Update `index.md`, the coverage table and "Where I am" in `README.md`, then append to `log.md`.
6. `python3 build-site.py --fetch-images` (compress new images over 400 KB with `magick f -resize '1400x>' -strip -colors 256 f`), then `python3 build-site.py`.

## Conventions
- Links are relative markdown links (`../concepts/adr.md`), no `[[wikilinks]]` and no `#anchors`, because the site builder resolves only file paths.
- Use the course's own terms exactly (Refund Request, Platform Admin, Student…). This wiki should practise ubiquitous language too.
- Quote the course sparingly and accurately. Mark anything inferred as inferred.
- Keep pages short. Prefer tables for decisions.

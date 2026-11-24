# Log

## [2026-11-20] ingest | Domain Language section
- Sources: lecture markdown 01, 03, 04 (lecture + solution), 05 (lecture + solution) from `software-factories/Domain Language/`; whisper transcript of 01 video; upstream `ai-hero-dev/cohort-005-project` branch `live-run-through` checkpoints `add-grill-and-domain-skills` … `prune-the-adr-pile`.
- Lesson 02 (Using /grill-with-docs) and 06 (ADR pruning) not downloaded; reconstructed from commits and flagged.
- Created lessons 01–06, 9 concept pages, 3 Cadence pages, 3 practice pages, offline `site.html`.

## [2026-11-20] ingest | Whole course download
- Signed-in download of all 9 sections (72 lessons, lecture + solution markdown) via `tools/fetch-course.py`; videos at 720p with Mux captions → transcripts.
- Replaced the reconstructed lesson 02 and 06 pages with versions written from the real lectures; added lesson 07 (Q&A). Updated ADR, glossary and quiz pages.
- site.html now lists every lesson by section, with video, captions and transcript; images load from assets/ instead of being embedded.

## [2026-11-20] ingest | Wiki pages for every section
- Distilled Before We Start (one page), Wayfinder, Review, Codebase Design, Feedback Loops, Software Factory Part One and Two (overview + one page per lesson), and Office Hours (one page by theme).
- Builder: nav groups per section; lecture + solution videos attached to every `wiki/<section>/NN-*` page.

## [2026-11-24] restructure | Course order everywhere
- Checked the download against `raw/course-manifest.json`: all 72 lessons (lecture + 36 solutions) have markdown, all 108 videos are present with captions and transcripts (2.01 has no .vtt; its transcript is whisper).
- Section folders now carry their course position: `01-before-we-start` … `09-office-hours` under `raw/lessons/`, `raw/transcripts/`, `videos/` and `wiki/`; `wiki/lessons/` became `wiki/02-domain-language/`. File contents unchanged; links, manifest paths, `fetch-course.py` and the schema updated.
- New generated `COURSE.md`: every lesson in course order with lecture, solution, videos and notes.
- site.html nav follows the course: one numbered group per section, each lecture followed by its solution and my notes; eyebrow shows "Section N of 9 · Lesson N of M"; Next/←/→ walk the course; nav keeps the current page in view.

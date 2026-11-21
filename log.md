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

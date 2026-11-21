# Software Factories for Real Engineers: course wiki

My LLM wiki for the AI Hero course (cohort 005). Lessons, solutions and the course repo's checkpoints, distilled into linked pages.

**Where I am:** Domain Language → *Using /grill-with-docs* (lesson 02).

## Read offline
- **`site.html`**: one self-contained file (no network needed). Open it in any browser, phone included. Search with `/`.
- Or open this folder in Obsidian.
- **Videos** live in `videos/` (git-ignored, ~50 MB each) and play inside the lesson pages. Keep `site.html` and `videos/` together. If you copy the wiki to your phone, copy both.
- Rebuild after edits: `python3 build-site.py`

## Start here
| | Page | |
|---|---|---|
| 1 | [Lesson 01 — Domain Language](wiki/lessons/01-domain-language.md) | Invented names, drift, ubiquitous language |
| 2 | [Lesson 02 — Using /grill-with-docs](wiki/lessons/02-using-grill-with-docs.md) | **You are here.** Reconstructed |
| 3 | [Lesson 03 — ADRs](wiki/lessons/03-adrs.md) | Format, three criteria, primary vs secondary |
| 4 | [Lesson 04 — Writing an ADR](wiki/lessons/04-writing-an-adr.md) | Exercise + full solution |
| 5 | [Lesson 05 — Pruning the Glossary](wiki/lessons/05-pruning-the-glossary.md) | Exercise + full solution |
| 6 | [Lesson 06 — Pruning the ADR pile](wiki/lessons/06-pruning-the-adrs.md) | Reconstructed from commits |

Then: [Cheat sheet](wiki/practice/cheatsheet.md) · [Quiz](wiki/practice/quiz.md) · [Cruise exercises](wiki/practice/cruise-exercises.md) · [Full index](index.md)

## Coverage
| Course section | Status |
|---|---|
| 1. Before We Start | not ingested |
| **2. Domain Language** | ✅ lessons 01, 03, 04, 05 from lecture text · 02, 06 reconstructed from repo commits |
| 3. Wayfinder · 4. Review · 5. Codebase Design · 6. Feedback Loops · 7–8. Software Factory | not ingested (checkpoints listed in [raw/all-course-checkpoints.txt](raw/all-course-checkpoints.txt)) |

## Layout
```
raw/        immutable sources: lecture .md, skill files, GLOSSARY/ADR snapshots per checkpoint, transcripts
wiki/       LLM-maintained pages: lessons/ concepts/ cadence/ practice/
assets/     lecture images, downloaded for offline use
schema/     how agents maintain this wiki (read schema/AGENTS.md first)
index.md    catalog · log.md   ingest history
```

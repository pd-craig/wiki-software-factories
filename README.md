# Software Factories for Real Engineers: course wiki

My offline copy and LLM wiki of the AI Hero course (cohort 005). It holds every lesson and solution, with its video and transcript, plus distilled wiki pages for the sections I've worked through.

**Where I am:** Domain Language → *Using /grill-with-docs* (lesson 02).

## Read offline
- **Open `site.html`** in any browser. Search with `/`. The nav has wiki pages first, then the whole course by section (**Course: …**), each lesson with its video, captions and folded transcript.
- Keep **`site.html`, `assets/` and `videos/` together**. Copy all three to a phone or USB stick.
- Or open this folder in Obsidian (lecture markdown is in `raw/lessons/<section>/`).
- Rebuild after edits: `python3 build-site.py`

## Start here
| | Page | |
|---|---|---|
| 1 | [Lesson 01 — Domain Language](wiki/lessons/01-domain-language.md) | Invented names, drift, ubiquitous language |
| 2 | [Lesson 02 — Using /grill-with-docs](wiki/lessons/02-using-grill-with-docs.md) | **You are here.** One term or two, the Refund lifecycle |
| 3 | [Lesson 03 — ADRs](wiki/lessons/03-adrs.md) | Format, three criteria, primary vs secondary |
| 4 | [Lesson 04 — Writing an ADR](wiki/lessons/04-writing-an-adr.md) | Exercise + full solution |
| 5 | [Lesson 05 — Pruning the Glossary](wiki/lessons/05-pruning-the-glossary.md) | Exercise + full solution |
| 6 | [Lesson 06 — Pruning ADRs](wiki/lessons/06-pruning-adrs.md) | Exercise + full solution |
| 7 | [Lesson 07 — Q&A](wiki/lessons/07-q-and-a.md) | Bounded contexts, when to rename, who owns the glossary |

Then: [Cheat sheet](wiki/practice/cheatsheet.md) · [Quiz](wiki/practice/quiz.md) · [Cruise exercises](wiki/practice/cruise-exercises.md) · [Full index](index.md)

## Coverage
| Section | Lessons | Raw lectures + videos + transcripts | Wiki pages |
|---|---|---|---|
| 1. Before We Start | 7 | ✅ | — |
| **2. Domain Language** | 7 | ✅ | ✅ lessons, concepts, Cadence, practice |
| 3. Wayfinder | 10 | ✅ | — |
| 4. Review | 7 | ✅ | — |
| 5. Codebase Design | 8 | ✅ | — |
| 6. Feedback Loops | 9 | ✅ | — |
| 7. Software Factory Part One | 9 | ✅ | — |
| 8. Software Factory Part Two | 10 | ✅ | — |
| Office Hours | 5 | ✅ | — |

Downloaded 2026-11-20 with `tools/fetch-course.py` (72 lessons, 108 videos at 720p). An agent can distil the other sections into wiki pages the same way as Domain Language (see `schema/AGENTS.md`).

## Layout
```
raw/lessons/<section>/   lecture + solution markdown, as published
raw/transcripts/<section>/  from the video captions (01 Domain Language: whisper)
raw/skills/ raw/snapshots/  course-repo skill files, GLOSSARY/ADR snapshots per checkpoint
raw/course-manifest.json    every lesson: title, URL, video IDs, files
wiki/                    distilled pages: lessons/ concepts/ cadence/ practice/
videos/<section>/        NN-slug[-solution].mp4 + .en.vtt captions (git-ignored)
assets/                  lecture images
tools/fetch-course.py    the downloader (rerun to pick up new lessons)
schema/                  how agents maintain this wiki
```

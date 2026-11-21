# Index

## Lessons: Domain Language
- [01 — Domain Language](wiki/lessons/01-domain-language.md): invented names, drift, ubiquitous language
- [02 — Using /grill-with-docs](wiki/lessons/02-using-grill-with-docs.md): one term or two, the Refund lifecycle, renaming the code
- [03 — ADRs](wiki/lessons/03-adrs.md): format, three criteria, whole-days refund window
- [04 — Writing an ADR](wiki/lessons/04-writing-an-adr.md): refund approval, scenario testing, ADRs 0001–0004
- [05 — Pruning the Glossary](wiki/lessons/05-pruning-the-glossary.md): pruning rules, Student, Enrollment
- [06 — Pruning ADRs](wiki/lessons/06-pruning-adrs.md): delete vs deprecate, checking ADRs against code, 0012
- [07 — Q&A](wiki/lessons/07-q-and-a.md): bounded contexts, when to land renames, who owns the glossary

## Concepts
- [Ubiquitous language](wiki/concepts/ubiquitous-language.md): same term in talk, UI, code
- [Language drift & invented names](wiki/concepts/language-drift.md): why it happens, how to spot it
- [GLOSSARY.md](wiki/concepts/glossary.md): format and rules
- [Glossary pruning](wiki/concepts/glossary-pruning.md): what to cut, what to keep
- [ADR](wiki/concepts/adr.md): format, three criteria, what qualifies
- [Primary vs secondary sources](wiki/concepts/primary-vs-secondary-sources.md): code is truth; docs fill gaps
- [Grilling](wiki/concepts/grilling.md): design tree, frontier, rounds
- [/grill-with-docs](wiki/concepts/grill-with-docs.md): grilling + domain-modeling behaviours
- [Scenario testing](wiki/concepts/scenario-testing.md): named stories that expose glossary gaps

## Cadence (demo app)
- [Cadence](wiki/cadence/cadence.md): cast, refund rules, key files
- [Glossary evolution](wiki/cadence/glossary-evolution.md): v1→v4 full text
- [ADR log](wiki/cadence/adr-log.md): all 12 ADRs, kept and deleted

## Practice
- [Cheat sheet](wiki/practice/cheatsheet.md)
- [Quiz](wiki/practice/quiz.md)
- [Cruise exercises](wiki/practice/cruise-exercises.md)

## Other sections
- [Before We Start](wiki/before-we-start/README.md): course shape, model/plan, clean global config, repo setup, reset vs cherry-pick
- [Wayfinder](wiki/wayfinder/README.md): maps, decision tickets, frontier, fog of war; the Notifications feature end to end
- [Review](wiki/review/README.md): three brakes, `/pr` (door × blast radius), `/code-review` (standards + spec, fix what you find), `/retro`
- [Codebase Design](wiki/codebase-design/README.md): module, interface, depth, leverage, locality, seam, adapter; deep modules + dependency-cruiser
- [Feedback Loops](wiki/feedback-loops/README.md): pre-commit budget, fast checks, custom lint rules, mutation testing, data sources, agent-browser
- [Software Factory Part One](wiki/software-factory-part-one/README.md): GitHub Actions + Sandcastle factory: explore → implement → review, labels, retro
- [Software Factory Part Two](wiki/software-factory-part-two/README.md): five infrastructure slots; design patterns (loops, ratchet, rebase, pull not push, prototyping, implement-spec)
- [Office Hours](wiki/office-hours/README.md): Q&A from five sessions, by theme

## Raw sources
- `raw/lessons/<section>/`: every lecture + solution, all 9 sections (readable in site.html under "Course: …")
- `raw/transcripts/<section>/`: transcripts from video captions
- `raw/course-manifest.json`: every lesson's title, URL, video IDs and files
- `raw/skills/`: grill-with-docs, grilling, grill-me, domain-modeling (+ ADR/GLOSSARY formats) at `add-grill-and-domain-skills`
- `raw/snapshots/<checkpoint>/`: GLOSSARY.md, docs/adr/, commit message, selected diffs
- `raw/all-course-checkpoints.txt`: every lesson checkpoint slug in course order

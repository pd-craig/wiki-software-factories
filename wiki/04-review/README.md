# Review (section 4)

> Putting brakes on the factory so it isn't a "massive slop cannon". Sources: [raw lectures](../../raw/lessons/04-review) · 7 lessons · running example: a deliberately sloppy **Bookmarks and Notes** PR (#34).

## Three brakes
| Brake | What | Driven by | Covered in |
|---|---|---|---|
| **Automated checks** | Tests, typecheck, linters: deterministic | CPU (no tokens, so go nuts) | [Feedback Loops](../06-feedback-loops/README.md) |
| **Automated review** | An agent reviews the diff (`/code-review`) | tokens | here |
| **Human review** | You | your time | here |

Quality should rise at each stage. **Don't spend human attention on crap code.**

## Big ideas
- **Human review: speed + priority.** The `/pr` skill writes bodies you can absorb fast (visual summary + before/after evidence) and flags how much attention a PR needs (**door × blast radius**).
- **Implement ≠ review.** `/implement` = *make it work* (explore, build, debug). `/code-review` = *make it good*, in a **fresh sub-agent** that can be loaded with many instructions. Standards live in `CODING_STANDARDS.md` (deliberately not pushed onto the implementer).
- **Review on two axes:** **standards** and **spec**. And **"fix what you find"**: automated review shouldn't dump comments on humans.
- **Review the system, not just the diff.** *"You should never have to leave the same comment twice."* `/retro` turns human comments and session history into `CODING_STANDARDS.md` rules and environment fixes.

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [The Three Kinds Of Review](01-the-three-kinds-of-review.md) | Checks, automated review, human review |
| 02 | [The PR Skill](02-the-pr-skill.md) | Summary visuals, before/after evidence, one-way/two-way doors, blast radius |
| 03 | [Running The PR Skill](03-running-the-pr-skill.md) | PR body exposes a one-way door, a privacy contradiction, N+1 |
| 04 | [The /code-review Skill](04-the-code-review-skill.md) | Why review is a separate job; CODING_STANDARDS.md |
| 05 | [Testing Out The Code Review Skill](05-testing-out-the-code-review-skill.md) | Standards + spec review that fixes what it finds |
| 06 | [Why Retro](06-why-retro.md) | Improve the system that made the code |
| 07 | [Trying Out Retro](07-trying-out-retro.md) | Rule-shaped PR comments → new coding standards |

Prev section: [Wayfinder](../03-wayfinder/README.md) · Next: [Codebase Design](../05-codebase-design/README.md)

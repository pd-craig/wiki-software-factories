# Feedback Loops 06 — Mutation Testing (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/06%20-%20Mutation%20Testing%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/06%20-%20Mutation%20Testing%20-%20Solution.md) · `npm run reset -- relative-comment-links --unstaged` → `kill-one-survivor`

Green tests don't prove the suite would notice wrong code. **Mutation testing grades the tests**: mutate the code (`===`→`!==`, `-`→`+`), rerun; tests still green = a **surviving mutant** = a gap. A survivor is a comment on your **tests**, not your implementation.

Setup: **StrykerJS**; `"test:mutation": "tsx scripts/mutate-diff.ts"` mutates **only the changed hunks** (full runs are slow); the `/mutation-testing` skill teaches report reading. Prompt: *"Run the test mutation script and fix any surviving mutants."*

> 🛑 Try it first.

## Solution
| Run | Score before | after |
|---|---|---|
| Diff only (`comment-markdown.server.ts`), 51 s total | 55.56% | **100%** |
| Whole file (35 killed / 31 survived) | 50% | **90%** |

- Mutations in the HTML report (`reports/mutation/mutation.html`): `&&`→`||`, condition→`true`/`false`, `startsWith`→`endsWith`, string→`""`, removing `COMMENT_LANGS`/`SAFE_LINK_PROTOCOLS`…
- New tests: syntax highlighting per language, **highlighter failure fallback** (a real, unconsidered bug path; mock `shiki` to throw and assert escaped output), ampersand escaping, keeping `http:`/`mailto:`/relative links. *"Not garbage tests."*
- **Information, not a gate.** Matt doesn't chase 100%. Put it in the **agent's own verification steps** (not the hook). Optionally a threshold (85–90%) or CI if you want it strict.

Prev: [05](05-writing-a-custom-lint-rule.md) · Next: [07 Data Sources](07-data-sources.md)

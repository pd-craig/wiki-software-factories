# Software Factory 1·07 — Retro A Run (exercise + solution)

> Sources: [lecture](../../raw/lessons/07-software-factory-part-one/07%20-%20Retro%20A%20Run%20-%20Lecture.md) · [solution](../../raw/lessons/07-software-factory-part-one/07%20-%20Retro%20A%20Run%20-%20Solution.md) · `add-factory-workflows` → `retro-review-and-checks`

Problems: the verdict is a **wall of text** that **duplicates** the inline comments; the run logs hide where agents struggled. **`/retro` works on remote runs too.**

**Prompt:** `/retro <review-run-url> <implement-run-url> I found that the code review contains a lot of duplication between the summary and the code comments. The code review also pulled up a bunch of stuff that we could potentially add into coding standards. You should also check out the runs themselves to check for any inefficiencies.` (Ignore skipped sibling runs.)

> 🛑 Try it first.

## Findings → actions
1. **Verdict repeats inline comments** → the review prompt lists only *fixed* items, one line of reasoning per axis. Matt added: **the reviewer isn't aggressive enough**. It should have *fixed* the shallow module, the duplication and the server→UI import rather than hand them to a human. *Timid automated review slows human review.*
2. **Checks fight review**: the token hook forced a split that the reviewer then called scope creep → coding standard: *"A split the token check forced is in scope for any ticket. Confirm no behaviour changed and do not flag it as scope creep."* Rejected: a per-edit "run the token script before editing" prompt line (too noisy). An AGENTS.md note is fine, and Matt had to **correct the agent twice** to keep it to: *"…editing a large file means splitting it in the same change."*
3. **Mechanical rules → checks** (rolling down the automated-check hill; once checks live in the repo, agents know they're an option):

| Rule | Check |
|---|---|
| Parse request input with Zod, not `Number()` | custom oxlint `input/no-number-coercion` |
| Server code doesn't import components | dependency-cruiser `server-code-no-components` |
| Every module has tests | file-system check `npm run lint:modules` |
| Route doesn't query module data | **dropped as a check**: 24 routes would be exempt on day one, so it goes in standards instead |

   Judgement calls → standards: key controlled fields by entity; client and server share one normalisation function; **a PR that reverses a *why* comment says so**. Matt's view: *why* comments that record product decisions belong in **ADRs**; aggressively remove them.
4. Both runs installed **agent-browser + Chromium mid-run** → a workflow step with `actions/cache@v4` on `~/.agent-browser/browsers`. *Classic retro find; painful to spot by hand.*
5. Both worked out **how to sign in as an enrolled student** from scratch → a short sign-in section in the docs.
6. Useless reviewer screenshots → prompt: screenshot what *your fixes* change; check the PR's after-state.

Built as a PR to `main` (each check tried on a throwaway file; workflows can't be tested off `main`), two-way door, blast radius: factory. Merge, then `git checkout main && git pull`. Scale it up: *"look at the last 10 implement runs."* Human review → automated review + checks: **"the circle of life."**

Prev: [06](06-splitting-build-from-review.md) · Next: [08 Explore Before You Commit](08-explore-before-you-commit.md)

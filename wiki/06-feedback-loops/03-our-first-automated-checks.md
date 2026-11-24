# Feedback Loops 03 — Our First Automated Checks (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/03%20-%20Our%20First%20Automated%20Checks%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/03%20-%20Our%20First%20Automated%20Checks%20-%20Solution.md) · `coding-standards-feedback-loops` → `husky-and-file-size-hook` → `format-codebase-with-prettier`

**Run checks at commit time, not per edit**: per-edit hooks are slow, noisy and token-inefficient; commit time batches the feedback. Favourite custom check: **cap file size**, because agents build huge files and a 10k-token file is hard for an agent to navigate.

**Exercise prompt:** *"<gist> I want you to create a precommit hook that checks for prettier like we have described in the gist. Also… a custom script that checks whether the file is over five thousand tokens… error and… provide some guidance to the agent on how it should split up that file… bytes divided by four."* Hook must run in **< 3 s**. Verify: bad formatting blocked, a >20 KB file blocked with useful guidance, a small clean file goes through.

> 🛑 Try it first.

## Solution
- **Husky** (manages git hooks) + **lint-staged** (runs commands on staged files):
```json
"lint-staged": { "*": ["prettier --check --ignore-unknown", "node scripts/check-file-tokens.js"] }
```
- `check-file-tokens.js`: `MAX_TOKENS = 5000`, `BYTES_PER_TOKEN = 4`, ignoring `package-lock.json` and `drizzle/`. **Errors explain how to split**: routes keep loader/action/component, logic goes to `app/modules/`, sub-components to `app/components/`; tests split by behaviour (`<name>.refunds.test.ts`); then *"run `npm run check` and commit again."* This is **AGENTS.md loaded only when needed.**
- ~15 files were already over the limit (e.g. an 18k-token route). Staged-only means **each gets split when someone next edits it**, so adoption is gradual.
- **The agent over-reached**: it put the whole `npm run check` in the hook. *"The pre-commit hook should be maximum three seconds…"* Timings: lint-staged 1.4–2.1 s · typecheck 7.8 s · format:check 2.7 s · tests 2.0 s · boundaries 1.4 s → the hook becomes just `npx lint-staged`. Pre-commit is quick feedback; **CI is the backstop** for slow checks. Avoid pre-push hooks.
- The one-time Prettier reformat was blocked by the size check (seed.ts ~23k tokens), so the agent proposed `HUSKY=0 git commit`: **agents can bypass hooks; only CI is a hard stop.**

Prev: [02](02-pruning-coding-standards.md) · Next: [04 Speeding Up Our Automated Checks](04-speeding-up-our-automated-checks.md)

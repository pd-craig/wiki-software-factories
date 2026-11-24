# Feedback Loops 04 — Speeding Up Our Automated Checks

> Source: [lecture](../../raw/lessons/06-feedback-loops/04%20-%20Speeding%20Up%20Our%20Automated%20Checks.md) · `format-codebase-with-prettier` → `speed-up-pre-commit-hook` → `add-oxlint-to-hook`

*"People massively underestimate how much automated checks slow down the agent."* Faster checks mean faster feedback and more checks within the budget.

Prompt (no skill or grilling needed for a small, clear job): *"…look for two opportunities. First, to replace the ones that we have with faster versions, so possibly replacing Prettier with Biome, maybe going to version seven of TypeScript… And then… doing more in parallel. Remember that I have a three second budget…"*

- The agent timed each check twice for a baseline (tsc ~8 s was the blocker).
- **Gotcha:** dependency-cruiser couldn't load TS 7's API and **silently passed** (*"0 modules, 0 dependencies cruised"*, green while checking nothing). Fix: keep TS 5.9 as `typescript`, install TS 7 under an alias for typechecking → 147 modules checked. **Check that a green check actually checked something.**

| Check | Before | After |
|---|---|---|
| Format | Prettier 2.6 s | **Biome 0.03 s** |
| Typecheck | TS 5.9 ~8 s | **TS 7.0.2, 0.2 s** with `--incremental` |
| Boundaries | 1.8 s | 0.45 s (cache) |
| Tests | 2.1 s | unchanged (threads pool didn't help) |

- Run in **parallel** (`scripts/pre-commit.sh`). **Tests removed from the hook**: fine now, but they'll grow; they stay in `npm run check` and CI. The hook now runs lint-staged + typecheck + boundaries in parallel, **< 1 s** on a small commit.
- Oxlint then added to the hook and to `npm run check` (`.oxlintrc.json` holds the rules that used to be prose).
- Checks slow down as the repo grows, so **monitor the budget**.

Prev: [03](03-our-first-automated-checks.md) · Next: [05 Writing A Custom Lint Rule](05-writing-a-custom-lint-rule.md)

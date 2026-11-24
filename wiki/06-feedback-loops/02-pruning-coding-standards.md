# Feedback Loops 02 — Pruning CODING_STANDARDS.md (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/02%20-%20Pruning%20CODING_STANDARDS.md%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/02%20-%20Pruning%20CODING_STANDARDS.md%20-%20Solution.md) · `seed-bloated-coding-standards` → `split-and-prune-coding-standards` · [resulting lint-rules gist](https://gist.github.com/mattpocock/9ccd6319bb565428e01ceeaa9fbd0514)

**Pick determinism over probabilism**: automated review is an agent; checks behave the same every time. A big standards file also gathers sediment.

**Exercise:** `npm run reset seed-bloated-coding-standards` (~420 lines). Use `/retro` **without scanning sessions**: for each rule, delete it or propose an automated check (ideas only, no implementation). Then take a hatchet to it, and restore anything wrongly cut.

> 🛑 Try it first.

## Solution
Prompt: *"/retro I have an enormous CODING_STANDARDS.md… either delete it or turn it into an automated check. Don't worry about scanning any previous sessions… look at the repo as it is now."* The agent surveyed existing guardrails and **counted current violations** per mechanical rule (`: any` 3, `console.log` 3, `==` 1…), i.e. the cost of turning each on.

| Finding | Action |
|---|---|
| **No guardrails**: no pre-commit hook, no CI, Prettier configured but never run (37 files unformatted) | Pre-commit hook + `format:check` |
| **~30 mechanical rules** → existing lint rules (`@typescript-eslint/no-explicit-any`, `no-non-null-assertion`; **knip** for single-use exports) | Lint |
| **Stale** (`progressCache` doesn't exist), **contradictory** (`interface` for shapes vs `type` for props), **duplicate** (N+1 = "no DB reads in a loop") | Delete |
| Deterministic **schema/Drizzle facts** | One Vitest test |
| **Process** rules (not about the diff) | Don't belong here |
| **No-ops**: "measure before you optimize", "mobile first", "debounce keystrokes"… (already default or too vague) | Delete |
| Keep: throw responses; arrange tests through the module; wrap related writes in a transaction; parse untrusted input at the edge; check permission in the action | Fuzzy, so stays prose |

Result: **111 lines**. Tricks: **save session output to a secret gist** to hand to a later session. **Use a skill for its reference material, not its steps**: legitimate, since agents work out what you want.

Prev: [01](01-making-bad-code-nearly-impossible.md) · Next: [03 Our First Automated Checks](03-our-first-automated-checks.md)

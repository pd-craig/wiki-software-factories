# Software Factory 1·09 — Chaining The Whole Factory (exercise + solution)

> Sources: [lecture](../../raw/lessons/07-software-factory-part-one/09%20-%20Chaining%20The%20Whole%20Factory%20-%20Lecture.md) · [solution](../../raw/lessons/07-software-factory-part-one/09%20-%20Chaining%20The%20Whole%20Factory%20-%20Solution.md) · `npm run cherry-pick` → `chain-factory-end-to-end`, then `git push`

Automate two hand-offs: **explore → implement** and **implement → review**. The feedback button now adds `agent:explore` itself, so submitting feedback starts the factory.

**Explore VERDICT step**: exactly one tag per issue (in `plan-schema.ts`):
| Tag | Meaning | Next |
|---|---|---|
| `easy-call` | The right change is clear, nobody would disagree, you'd be happy for it to land without you | `agent:implement` (the *Apply the plan* step swaps labels) |
| `needs-a-human` | A decision is needed (migration, name, policy, trade-off) or the claims didn't hold | stop |
| `blocked` | Waiting on something external or the reporter | stop |

`agent-implement.yml` gains **Hand the pull request to the reviewer** (applies `agent:review`). Tweak the verdict criteria over time and add examples.

> 🛑 Try it first: file something easy (*"Landing Page… could use a little bit more left align… center align is kind of cheesy"*).

## Solution
- Explore (3 min) → **`needs-a-human`**: the claim holds, but it's a **design request**; someone must decide what "left-aligned" means. Screenshot, two-way door, no duplicates, **open questions** (it's grilling you).
- **Manual chaining:** comment *"Give it your best shot."* (agents read issue comments), remove `needs-a-human`, add `agent:implement`. A retro target; you could even chain a **prototype** workflow for design requests.
- Implement 4m37s → push → draft PR → auto `agent:review`. The retro'd reviewer: **concise summary, more fixing, fewer comments**. It caught the implementer **cheating again** (a `max-lines-per-function` exemption), fixed *derive, don't store* (a hard-coded "40% complete" now from `PREVIEW_LESSONS`), passed the spec, screenshot-proved nothing broke, **even tested mobile**.
- Left as a **Decision needed**: the hero shows four catalogue counts with no empty state, so a fresh deploy reads *"0 Courses · 0 Lessons · 0 Instructors · 0 Categories"*. A product choice, correctly not made by the agent. Plus marketing calls and a trade-off between two coding standards.

Prev: [08](08-explore-before-you-commit.md) · [Section overview](README.md) · Next section: [Software Factory Part Two](../08-software-factory-part-two/README.md)

# Software Factory 2·09 — Implement Spec (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/09%20-%20Implement%20Spec%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/09%20-%20Implement%20Spec%20-%20Solution.md) · [board](https://www.tldraw.com/p/j7EKdvEBztO8xiqwjAPuR) · [finished](https://www.tldraw.com/p/t7xPJ8TPCnFgghI8MhGir)

The most ambitious design: turn the text logic of `.agents/skills/implement-spec/SKILL.md` into **deterministic orchestration + runners**. Input: **a spec only** (the factory makes its own tickets). Explore notes accessible to all later runners; implement the **frontier** concurrently; merge; new frontier; repeat; optional final review. This is the **night shift** that builds what you wayfound on the day shift.

> 🛑 Draw it first.

## Solution
1. Spec labelled (`agent:implement`) or assigned to the agent → orchestrator.
2. **To-tickets loop:** no tickets → runner runs `/to-tickets` → back to start. A shortcut so humans skip busywork (great for specs from improve-codebase-architecture loops).
3. **Exploration runner** → markdown notes on a **remote branch** (cleaned up much later; Matt prefers this to a draft PR) + a **comment on the spec** pointing to them. Every later runner gets **the spec + its ticket + the exploration notes**.
4. **Frontier = deterministic** from blocking relationships (no agent needed, as in Wayfinder).

| Design | How | Trade-off |
|---|---|---|
| **One runner per frontier** | Build all frontier tickets in sub-agents in one sandbox; merge locally; close tickets; push; loop | Simple, but the runner must run N apps + N test suites at once |
| **One runner per ticket ✔** | Each ticket builds in its own sandbox → pushes a **branch** → orchestrator tracks completion → **merger runner** merges branches → loop or finish | Uglier orchestration; lighter runners. Matt's pick |

5. All done → **agent review** chain → an automatically reviewed PR.

**Watch where state lives**: branches, exploration notes (not on tickets), comments. Maximum parallelism from any spec.

Prev: [08](08-prototyping.md) · Next: [10 Wrapping Up](10-wrapping-up.md)

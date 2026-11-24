# Software Factory 2·04 — Improve Codebase Architecture (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/04%20-%20Improve%20Codebase%20Architecture%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/04%20-%20Improve%20Codebase%20Architecture%20-%20Solution.md) · [board](https://www.tldraw.com/p/SBHpQXr4cjRO7rc6rM6IN) · [finished board](https://www.tldraw.com/p/0cjVpMezFWVB5cmLVGuLF)

**Task:** once a day, run `/improve-codebase-architecture` and produce repo-improvement recommendations. Decide how it ends (PR or ticket), where the human comes in, and the **accelerator knobs**. Start slow to check the brakes work.

> 🛑 Draw it first.

## Solution
**Conservative design:** orchestrator **daily loop** → runner runs the skill → **create labelled tickets** (*came from improve-codebase-architecture*) → human reviews and labels → (out of scope: orchestrator spawns implementers).

Two fears and their fixes:
1. **Endless duplicates of the same ticket** → fetch existing labelled tickets as context; **stop if > 5 open** (if humans stop paying attention, the loop pauses).
2. The skill yields **multiple candidates** → either filter to one in the runner, or one ticket per candidate with the stop raised to ~20.

**Knobs:** loop frequency (daily, every 2 days) · stop threshold · "only strong candidates". Bounded by design.

**Less conservative design:** the runner also gives a **verdict per candidate**: all → labelled tickets (keep the record); needs review → human reviews the ticket; **ready → implement now** (sub-agents in the same runner) → PR → human reviews the PR. Worry: refactors are **context-hungry**, so implementing in the same runner risks the dumb zone.

| Design | Human reviews | Trade-off |
|---|---|---|
| Conservative | the ticket | slower, safer |
| Aggressive | the PR | more code before a human looks |

**Lessons:** orchestrators **run loops**; build **safeguards** so the factory can't outrun review; **labels** let a task find its own past output (dedupe + WIP limit).

Prev: [03](03-whiteboard-your-own-tasks.md) · Next: [05 The Ratchet](05-the-ratchet.md)

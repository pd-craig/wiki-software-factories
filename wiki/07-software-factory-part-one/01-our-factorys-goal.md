# Software Factory 1·01 — Our Factory's Goal

> Source: [lecture](../../raw/lessons/07-software-factory-part-one/01%20-%20Our%20Factory%27s%20Goal.md)

| | |
|---|---|
| **Brakes** | Slow agents down and raise quality (review, design, checks), covered in earlier sections |
| **Accelerators** | Speed agents up, schedule work autonomously: now |

**Trust ladder** (borrowed visual): trust lets you stack agents, from 1–5 to 50–100 concurrently, with outrageous PR counts. Find your *happy place* where speed and tokens-to-value feel right. How do you prompt 50 agents? You don't: **mechanics**.

**Steps to merge:** explore → approve → implement → review → merge. Today every step is **HITL** (human in the loop). Flip steps to **AFK**:
- implement and review are basically AFK already
- **explore** AFK: agents find and validate bugs, reproduce them, assess feature requests; **approve** automatically if the reproduction is satisfactory
- **merge** some PRs automatically: **two-way doors, small blast radius, no data migrations**

That's the **software factory**. It's only safe with brakes and humans keeping quality high; otherwise it's a slop cannon.

Next: [02 Sandboxing The Factory](02-sandboxing-the-factory.md)

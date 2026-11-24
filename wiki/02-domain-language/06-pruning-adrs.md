# Lesson 06 — Pruning ADRs (exercise + solution)

> Sources: [lecture](../../raw/lessons/02-domain-language/06%20-%20Pruning%20ADRs%20-%20Lecture.md) · [solution](../../raw/lessons/02-domain-language/06%20-%20Pruning%20ADRs%20-%20Solution.md) · checkpoints `seed-adr-pile` → `prune-the-adr-pile` · [before](../../raw/snapshots/seed-adr-pile/adr/) / [after](../../raw/snapshots/prune-the-adr-pile/adr/)

## The exercise
Same problem as the glossary: *"a huge steaming pile of ADRs"*, 11 of them, some stale, some never worth recording. `npm run reset seed-adr-pile`, fresh session, `/grill-with-docs`, and ask the agent to work out what can be pruned. Hold every ADR to the [three-part test](../concepts/adr.md).

| Choice | When |
|---|---|
| **Delete** | Remove the file. Totally fine (git history keeps it) |
| **Deprecate** | Valuable history, but no longer the current decision: mark it as not in the code any more |

Score these yourself first: 0005 integer cents · 0006 SQLite + Drizzle · 0007 lucide-react · 0008 ip-api lookup · 0009 country on the purchase · 0010 refund emails to the server log · 0011 Prettier.

> 🛑 Decide before reading on.

---

## Solution walkthrough
**Prompt:** *"We have a bunch of ADRs in this repo, and I want to prune them down a little bit, either by deleting them or deprecating them."*

**The crucial move:** the agent **checks each ADR against the code**. *An ADR that no longer matches the code is the one you most need to find.*

| Q | Issue | Decision |
|---|---|---|
| 1 | What do delete/deprecate mean? (A: delete = never worth it, deprecate = reversed. B: delete anything that no longer applies or never earned its place; record reversals in a **new ADR's Considered Options**) | **B**. *A superseded ADR sitting in `docs/adr/` is a trap: agents and new readers treat it as current.* |
| 2 | 0007 lucide-react, 0011 Prettier | **Delete**. Frivolous: not surprising, easy to back out of |
| 3 | 0008 ip-api: the code no longer does it, it charges full price (a *rejected* option became the real one) | **Delete 0008, write 0012** recording the reversal |
| 4 | 0010 emails to the server log: Postmark has since been chosen, behind a mail-transport interface | **Delete**. Out of date, and swapping providers isn't ADR-worthy |
| 5 | 0005, 0006, 0009 pass the bar | **Keep** (taken on trust) |
| 6 | ADR wording clashes with the glossary | **Update** to glossary terms ("Staff" → "Platform Admins, and the Instructor who owns the course") |

### Reviewing the implementation
- The agent also added `## Conventions — All icons come from lucide-react` to `AGENTS.md`. **Deleted it**: an instruction the agent can work out on its own. Don't let deleted ADRs leak into steering files.
- **0012 "Charge full price when the buyer's country is unknown"** lists the old approach under Considered Options: *"We did this, and dropped it."* → *"This is a great ADR. It's close to impossible to figure out from the code itself, because it records a decision **not** to do something."* Now the agent won't try ip-api again.

### Result: 8 ADRs
`0001 0002 0003 0004 0005 0006 0009 0012`. Numbers aren't reused. Full text: [ADR log](../cadence/adr-log.md).

## Takeaways
- Prune ADRs like glossaries, with the three-part test.
- **Verify ADRs against the code.** Stale ones are the dangerous ones.
- Prefer **delete + new ADR with Considered Options** over keeping superseded files around. Git keeps the history.
- Decisions *not* to do something are the best ADR material: the code can't show them.
- Keep ADR language in step with the glossary.
- Check what the agent adds elsewhere (AGENTS.md) while pruning.

Prev: [05](05-pruning-the-glossary.md) · Next: [Lesson 07 — Q&A](07-q-and-a.md)

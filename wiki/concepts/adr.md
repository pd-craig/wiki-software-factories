# ADR (Architectural Decision Record)

A record of a decision **and why**, including what was rejected. *"Code is the answer with the working rubbed out"*; ADRs are the working. Sources: [ADR-FORMAT.md](../../raw/skills/domain-modeling-ADR-FORMAT.md), [Lesson 03](../02-domain-language/03-adrs.md).

## Format
`docs/adr/NNNN-slug.md`, sequential numbering (scan for highest, +1; never reuse). Create the folder lazily.
```md
# {Short title of the decision}

{1-3 sentences: context, decision, why.}
```
Optional sections, only when they add real value:
- `Status` frontmatter: `proposed | accepted | deprecated | superseded by ADR-NNNN`
- `## Considered Options`: rejected alternatives worth remembering
- `## Consequences`: non-obvious downstream effects

## The three criteria
Offer an ADR only when **all three** hold:
1. **Hard to reverse**
2. **Surprising without context**
3. **Result of a real trade-off**

Easy to reverse → just reverse it. Not surprising → nobody will wonder. No alternative → nothing to record.

## What typically qualifies
- Architectural shape (monorepo, event-sourced write model)
- Integration patterns between contexts (events vs sync HTTP)
- Lock-in technology (DB, bus, auth, deploy target), not every library
- Boundary and scope decisions, **including explicit no's**
- Deliberate deviations from the obvious path (stops someone "fixing" it)
- Constraints invisible in code (compliance, partner SLAs)
- Non-obvious rejected alternatives (or someone suggests GraphQL again in six months)

## What doesn't
Library picks (icons, toasts, charts, formatter), temporary states ("emails go to the log for now"), easily reversed product rules (put them in the **PRD**).

## Pruning: delete, don't keep superseded ADRs (lesson 06)
- **Check every ADR against the code.** The ones that no longer match are the most dangerous.
- A superseded ADR left in `docs/adr/` is a trap: agents and new readers treat it as current. **Delete it** (git keeps history) and record the reversal in a **new ADR's Considered Options** ("We did this, and dropped it").
- Decisions *not* to do something make the best ADRs. The code can't show them.

## Practice notes
- Write them **while grilling**; that's when decisions happen.
- The agent may under-propose (lesson 04) or over-produce (lesson 06). Apply the criteria yourself.
- Use current glossary terms; rename ADRs when the language changes.
- An ADR is **not a spec**. → [Primary vs secondary sources](primary-vs-secondary-sources.md)

**See also:** [Cadence ADR log](../cadence/adr-log.md)

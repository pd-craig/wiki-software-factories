# Lesson 03 — ADRs

> Source: [raw lecture](../../raw/lessons/02-domain-language/03%20-%20ADRs.md) · checkpoint `create-glossary-and-fix-refund-drift`

The other half of `/domain-modeling`: **Architectural Decision Records**.

## Why they exist
Code tells you **what you ended up with**. It can't tell you what you **decided against**.

> "Code is like the answer with all of the working rubbed out."

ADRs are the working: a list of the major decisions, kept so nobody repeats a rejected approach.

## Format (tiny on purpose)
```md
# {Short title of the decision}

{1-3 sentences: what's the context, what did we decide, and why.}
```
Optional, only when they earn it: **Considered Options** (rejected alternatives worth remembering), **Consequences** (non-obvious downstream effects), **Status** frontmatter. → [ADR](../concepts/adr.md)

## Offer ADRs sparingly: all three must be true
1. **Hard to reverse**: changing your mind later is costly
2. **Surprising without context**: a future reader will ask "why did they do it this way?"
3. **Result of a real trade-off**: genuine alternatives existed

| Decision | Hard to reverse | Surprising | Trade-off | ADR? |
|---|---|---|---|---|
| Recharts for charts | No | No | No | No |
| Sonner for toasts | No | No | No | No |
| React → Vue | Yes | Yes | Yes | **Yes** |

The criteria exist because agents given a folder of markdown files keep adding to it.

## Worked example: the refund window
`asDayString` + `getRefundOffer` in `app/routes/courses.$slug.tsx` count the 14-day window in **whole days**, not hours:
- Bought 20 Sep at 9am → *hours*: closes 9am 4 Oct; *whole days*: closes at midnight ending 4 Oct.
- More generous, but **surprising**. An agent could switch to hours without noticing. The only record is a code comment.

## Why `docs/adr/` at the repo root
It's easy for an agent to find. Capture ADRs **while grilling**, because that's when decisions are made. That's why `/grill-with-docs` does glossary and ADRs together.

## ADRs vs secondary sources
- Code = **primary source** (large, but it is what runs).
- Specs/docs = **secondary source** (small, can go stale and mislead the agent).
- ADRs and the glossary fill only the gaps the code *can't* explain. They are **not** a spec. → [Primary vs secondary sources](../concepts/primary-vs-secondary-sources.md)

## Check yourself
- Colleague wants an ADR per npm package. Problem? *(Most package choices fail all three criteria → noise buries the real ones.)*
- Junior treats the refund-window ADR as the spec. Problem? *(ADRs are secondary; the code is the truth.)*

Prev: [02](02-using-grill-with-docs.md) · Next: [Lesson 04 — Writing an ADR](04-writing-an-adr.md)

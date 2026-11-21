# Lesson 06 — Pruning the ADR pile *(reconstructed, likely next lesson)*

> ⚠️ **Reconstructed from commits only**, no lecture text. Checkpoints `seed-adr-pile` ("Grow the ADRs until they are a problem") → `prune-the-adr-pile` ("Prune the ADRs"). Sources: [before](../../raw/snapshots/seed-adr-pile/adr/) · [after](../../raw/snapshots/prune-the-adr-pile/adr/)

It mirrors lesson 05: the ADR folder gets seeded with junk (`0005`–`0011`), and you prune it with the [three criteria](../concepts/adr.md).

## Try it first
For each seeded ADR, score it **Hard to reverse / Surprising / Real trade-off**:

- 0005 Store money as integer cents
- 0006 One SQLite file through Drizzle
- 0007 Use lucide-react for icons
- 0008 Look up unknown countries with ip-api.com
- 0009 Record the buyer's country on the purchase
- 0010 Refund emails go to the server log
- 0011 Use Prettier and leave its settings alone

> 🛑 Decide before reading on.

---

## What the course solution did
Commit message: *"Delete ADRs that record no real decision (icons, ip-api lookup, server-log emails, Prettier), update 0009, and add 0012: charge full price when the country is unknown."*

| ADR | Fate | Why (my reading of the criteria) |
|---|---|---|
| 0005 integer cents | **Kept** | Migrating every money column is costly; floats look "obvious" to a newcomer; real alternatives (`real`, decimal strings) |
| 0006 SQLite + Drizzle | **Kept** | Lock-in (sync queries everywhere); Postgres/Prisma were real options |
| 0007 lucide-react | Deleted | Easy to swap; not surprising (the Recharts/Sonner case from lesson 03) |
| 0008 ip-api lookup | Deleted **and reversed** → new **0012** | The decision itself changed (the lookup stalled pages at peak). 0012 records the *new* decision, with the old approach as a Considered Option ("We did this, and dropped it") |
| 0009 country on purchase | **Kept, updated** | Language brought in line: "learner" → **Student**; "Staff" → **Platform Admins, and the Instructor who owns the course** |
| 0010 emails to server log | Deleted | A temporary state, not a decision; the code shows it |
| 0011 Prettier | Deleted | Trivially reversible, nothing surprising |

## Lessons (inferred)
- ADR piles rot like glossaries. Prune with the same three tests.
- When a decision is **reversed**, don't leave the old ADR. Write the new decision and keep the rejected path under *Considered Options* (or use `Status: superseded by ADR-NNNN`).
- An ADR must use the current glossary terms, so pruning the glossary means updating ADRs too.
- Numbers aren't reused (0007, 0008, 0010, 0011 are gone; next is 0012).

Prev: [05](05-pruning-the-glossary.md) · Next section of the course: **Wayfinder** (not yet in this wiki)

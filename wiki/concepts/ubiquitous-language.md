# Ubiquitous Language

**Definition.** One agreed name per domain concept, used the same way in **conversation, the product UI, and the code**. From Eric Evans' *Domain-Driven Design*. The course takes only this idea from DDD, not aggregates or event sourcing.

**Why it matters with agents**
- Agents search by words. Three names for one concept → the agent can't find existing code → **duplication**.
- Agents read the glossary and ADRs every session, so consistent terms there are reinforced each time.
- The right name makes the thing easy to build: you can talk about it and frame it for the agent.

**Where it must show up**
| Layer | Example (Cadence) |
|---|---|
| Team talk / prompts | "Approve Liam's Open Refund Request" |
| UI copy | "Request a refund", badge "Open" |
| Identifiers | `getOpenRefundRequest`, `RefundStatus.Open` |
| Comments, ADRs | "the buyer loses their Enrollment" |

**Anti-patterns**
- The term is only in `GLOSSARY.md` and never reaches the code or UI.
- Different names per layer ("Cancel" in UI, "Reversal" in email, "Chargeback" in settings).
- Leaving "broken windows" because renaming felt expensive. With agents it's cheap.

**See also:** [Language drift](language-drift.md) · [Glossary](glossary.md) · [Lesson 01](../02-domain-language/01-domain-language.md)

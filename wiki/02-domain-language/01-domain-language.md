# Lesson 01 — Domain Language

> Source: [raw lecture](../../raw/lessons/02-domain-language/01%20-%20domain-language.md) · [transcript](../../raw/transcripts/02-domain-language/01-domain-language.txt) · [▶ video](../../videos/02-domain-language/01-domain-language.mp4) · checkpoint `seed-liams-refund`

## The point

The quality of what an agent builds is capped by the quality of the **communication** between you and it. Language (what you name things, how compressed or verbose the names are) is the lever most people underestimate.

## Two failure modes

1. **Invented names.** Ask "Can a learner get their money back?" and the agent answers with *"reversal eligibility envelope… cancellation gate… chargeback settlement handler… entitlement lease"*: four names that exist nowhere in the code. Agents do this because a compact name is **token-efficient**: it packs meaning in and can be reused without re-explaining. For the human, it's noise. → [Language drift](../concepts/language-drift.md)
2. **Drift across the product.** In Cadence, one concept has three names:

| Where | What the user sees | Identifier |
|---|---|---|
| Course page button | "Cancel my purchase" | `getCancellationOffer` in `app/routes/courses.$slug.tsx` |
| Confirmation email | "Reversal requested" | `buildReversalEmail` in `app/routes/courses.$slug.refund.ts` |
| Settings page | "Pending Chargeback" | `pendingChargebacks` in `app/routes/settings.tsx` |

It isn't a bug, it's a *language* problem. Three names is extreme; **two names for the same thing is very, very common** (video). It confuses users, and it confuses agents: an agent searching for "the refund code" can't find all three, so it **duplicates code**.

## The fix: a shared vocabulary

A `GLOSSARY.md` that both you and the agent use. It improves:
- your communication with the agent
- the agent's output
- the codebase
- the downstream user experience

Produced by **`/grill-with-docs`**, which layers two skills:
- **`/grilling`**: the relentless interview (same as `/grill-me`). → [Grilling](../concepts/grilling.md)
- **`/domain-modeling`**: challenges terms, invents edge-case scenarios, and writes `GLOSSARY.md` + `docs/adr/` entries *the moment they crystallise*. → [/grill-with-docs](../concepts/grill-with-docs.md)

Every other skill in the setup then **reads** the glossary so it uses consistent language.

## Ubiquitous Language (DDD)

From Eric Evans' *Domain-Driven Design*, taking only this one idea (no aggregates, no event sourcing). **Ubiquitous** = the same term is used *everywhere*:
- how the team talks about the product
- the product UI
- the code

From the video: on many pre-AI projects, users called a feature one thing and the team building it called it another. Ubiquitous language closes that gap.

> "The moment you figure out the right name for the thing you're building, you've basically built the thing."

→ [Ubiquitous language](../concepts/ubiquitous-language.md)

## Check yourself
- Where must a new glossary term appear? *(Conversation, UI, and code identifiers: all three.)*
- Why do agents invent names? *(Token efficiency: reusable compact names.)*

Next: [Lesson 02 — Using /grill-with-docs](02-using-grill-with-docs.md)

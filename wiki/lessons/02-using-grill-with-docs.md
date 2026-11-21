# Lesson 02 — Using /grill-with-docs  *(you are here)*

> ⚠️ **Reconstructed.** The lecture text for this lesson wasn't downloaded, and the page isn't publicly fetchable. This page is rebuilt from the course repo: the start checkpoint `seed-liams-refund`, the end checkpoint `create-glossary-and-fix-refund-drift`, and the skill files. Read the real lecture when you have it, then update this page. (Ingest instructions are in [schema/AGENTS.md](../../schema/AGENTS.md).)
>
> Sources: [skill files](../../raw/skills/) · [resulting glossary](../../raw/snapshots/create-glossary-and-fix-refund-drift/GLOSSARY.md) · [code diff](../../raw/snapshots/create-glossary-and-fix-refund-drift/code.diff)

## Starting state (`seed-liams-refund`)

Liam Thompson bought *Introduction to TypeScript* for **$79**. His course page offers **"Cancel my purchase"**; the email says **"Reversal"**; settings shows **"Pending Chargeback"**. No `GLOSSARY.md`, no `docs/adr/`.

## What you do

Run `/grill-with-docs` on the refund flow. The goal is to settle what this thing is *called* and how it behaves, and to let the agent write the glossary as terms are resolved.

What the skill does under the hood (from the skill files):
- `grill-with-docs/SKILL.md` is literally: *"Call the Skill tool twice, for 'grilling' and 'domain-modeling'."* (`/grill-me` is the same with only grilling.)
- **Grilling** asks the whole *frontier* of questions in numbered rounds, each with a recommended answer phrased so "yes" accepts it. → [Grilling](../concepts/grilling.md)
- **Domain modeling** challenges your terms against the glossary, sharpens fuzzy words, invents scenarios, cross-checks claims against code, and updates `GLOSSARY.md` *inline* (never batched). → [/grill-with-docs](../concepts/grill-with-docs.md)

## End state (`create-glossary-and-fix-refund-drift`)

### A first glossary: Refunds only
Eight terms: **Refund Request, Open / Approved / Declined Refund Request, Refund, Pending / Issued / Failed Refund**. Note the distinctions it forced:
- **Refund Request** (the *ask*) vs **Refund** (the *money*). `_Avoid_: Refund (for the ask itself), Cancellation, Reversal, Chargeback`.
- **Open** Refund Request vs **Pending** Refund: two different "pending" states, so the glossary bans bare "Pending" for the request.
- A **Failed Refund** leaves the Refund Request *approved*: the decision didn't change, only the money movement failed.

Full text: [glossary v1](../cadence/glossary-evolution.md).

### The code was renamed to match (ubiquitous!)
| Before | After |
|---|---|
| "Cancel my purchase" button, `CancelPurchase` | "Request a refund", `RequestRefund` |
| `getCancellationOffer`, `cancellation` | `getRefundOffer`, `refundOffer` |
| `buildReversalEmail`, "Reversal requested" | `buildRefundRequestEmail`, "Refund requested" |
| `pendingChargebacks`, "Pending Chargeback" | `openRefundRequests`, "Refund Requests" / "Open" |
| `RefundStatus.Requested` (`'requested'`) | `RefundStatus.Open` (`'open'`) + DB migration |
| `CANCEL_WINDOW_DAYS`, `CANCEL_*_LIMIT` | `REFUND_WINDOW_DAYS`, `REFUND_*_LIMIT` |
| `getOpenRefund` / `getRequestedRefund` | `getOpenRefundRequest` (both files) |

### A real behaviour bug surfaced by the language
The old code offered back a *different amount* depending on purchasing-power pricing: list price for full-price buyers, `amountPaid` for PPP buyers. Once the glossary said **"A Refund is always the full amount they paid"**, the code collapsed to `amount: purchase.amountPaid` everywhere. Settling a definition fixed a bug.

### Seed change
Liam now has an **Open Refund Request** ("Bought the wrong one, I meant the advanced course."), raised 4 days ago. This is the starting point for lessons 03–04.

## Takeaways
- Grill for *language* as well as for *features*. The output is a glossary + renamed code, not just a plan.
- Each `_Avoid_` line is a list of words that used to cause drift. Grep for them.
- Watch for one word doing two jobs ("pending"). Split it into two terms.

Prev: [01](01-domain-language.md) · Next: [Lesson 03 — ADRs](03-adrs.md)

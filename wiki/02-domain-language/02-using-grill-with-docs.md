# Lesson 02 — Using /grill-with-docs (exercise + solution)  *(you are here)*

> Sources: [lecture](../../raw/lessons/02-domain-language/02%20-%20Using%20Grill%20with%20Docs%20-%20Lecture.md) · [solution](../../raw/lessons/02-domain-language/02%20-%20Using%20Grill%20with%20Docs%20-%20Solution.md) · [code diff](../../raw/snapshots/create-glossary-and-fix-refund-drift/code.diff) · checkpoints `seed-liams-refund` → `create-glossary-and-fix-refund-drift`

## The exercise
One concept, three names: the course page button says **"Cancel my purchase"**, the email says **"Reversal"**, settings says **"Pending Chargeback"**. A confused user can't tell whether their request worked.

**The fix starts in the language, not the code.**
1. Fresh session → `/grill-with-docs`. Give the agent enough context for a real discussion, not just a synonym pick. Expect to try and discard a few candidates. *A good term is precise enough that two people can't quietly mean different things by it.*
2. Create `GLOSSARY.md` from scratch. Define what the term **means**, not how it's implemented, plus just enough surrounding words that it stands on its own. Test: *would a new developer know exactly what state the user is in and what they requested?*
3. Ask the agent to unify the code (`courses.$slug.tsx` button, `courses.$slug.refund.ts` email, `settings.tsx` heading), then check all three in the running app.

> 🛑 Try it yourself first. Solution below.

---

## Solution walkthrough
It's actually **four** names: the DB/route already said `refund` / `RefundStatus.Requested`, alongside "cancel", "Reversal" and "Chargeback". Even error messages said "cancel".

**Prompt:** *"/grill-with-docs There's a lot of confusion in the application around kind of what pending chargeback or reversal means… I want to start bootstrapping a glossary of the stuff around that… and firming up the language."* The agent greps `chargeback|reversal|refund|dispute|pending` and reads the route, schema and course page.

### Round 1: naming
| Q | Question | Decision |
|---|---|---|
| Q1 | What's it called? | **Refund**. From the learner's side, you want a refund, not to "cancel" |
| Q2 | One term or two? | Unsure, so **scenario test first** (see Round 2) |
| Q3 | Model real bank chargebacks? | No (YAGNI). Chargeback goes under `_Avoid_` |

### Round 2: scenario-testing one term vs two
| # | Scenario | Two terms (Refund Request + Refund) | One term (Refund + status) |
|---|---|---|---|
| A | Liam asks for $79, nobody has looked | "Liam has an open **Refund Request**." | "Liam has a **requested Refund**." |
| B | Admin declines | "Request declined; **no Refund issued**." | "His Refund was declined." Did money move? |
| C | Declined, Liam asks again | "One purchase, **two Refund Requests, zero Refunds**." | "One purchase, two Refunds, neither of which refunded anything." |
| D | Approved for $40, not $79 | "Request asked $79; Refund was $40." | "Refund's requested amount $79, refunded amount $40." |

C and D decide it → **two terms**. Also decided: always the full amount (for now), and learners may ask again after a decline.
> *"If you can talk about the edge cases, you can model them in code."* → [Scenario testing](../concepts/scenario-testing.md)

### Round 3: is "approved" the same as "money sent"? (Q6)
The agent recommended collapsing them, since no payment processor exists yet. **Push back:** model the lifecycle now; the gap will matter once Stripe is connected. Ask for scenarios:

| # | Scenario | (a) single step | (b) Refund lifecycle |
|---|---|---|---|
| 1 | Approved Monday, processor confirms Thursday; Liam looks Tuesday | "Refunded." A lie for 3 days | "Request approved · Refund **pending**" |
| 2 | Processor rejects (card closed) | Can't express it | "Request approved · Refund **failed**" |

→ **(b)**. The *decision* lives on the Refund Request, the *money* on the Refund. The agent also slipped a **Chargeback** entry into the glossary. Rejected: *"It doesn't feel like it belongs in our glossary."*

### Round 4: full vocabulary + UI copy
- **Refund Request**: Open / Approved / Declined. "Open" came from the code itself (`getOpenRefund`, "you already have a request open") and avoids the stutter "a Requested Refund Request". **"Pending" is reserved for Refunds.**
- **Refund**: Pending / Issued / Failed. A Failed Refund leaves the Request approved.
- **Q11 copy:** button **"Request a refund"**, email **"Refund requested — {course}"**, settings **"Refund Requests"** + status badge.
- Q10 (retrying failed refunds) and Q12 (what happens to the purchase) were **parked as out of scope**.

Glossary text: [v1](../cadence/glossary-evolution.md).

### Implementation: "Implement the code changes"
| Before | After |
|---|---|
| `RefundStatus.Requested` (`'requested'`) | `RefundStatus.Open` (`'open'`) |
| "Cancel my purchase", `CancelPurchase`, `getCancellationOffer` | "Request a refund", `RequestRefund`, `getRefundOffer` |
| `buildReversalEmail`, "Reversal requested" | `buildRefundRequestEmail`, "Refund requested" |
| `pendingChargebacks`, "Pending Chargeback" | `openRefundRequests`, "Refund Requests" / "Open" |
| `getRequestedRefund` / `getOpenRefund` | `getOpenRefundRequest` |
| "…too much of this course to cancel it." | "…to request a refund." |

**Migration gotcha:** the generated migration only changed the *default* for new rows. The agent appended a data fix for existing ones: `UPDATE refunds SET status = 'open' WHERE status = 'requested';`. Always check a rename migration touches existing data.

**Also in the diff** (not discussed in the video): the refund amount used to be the list price for full-price buyers and `amountPaid` for purchasing-power buyers. With "a Refund is always the full amount they paid", it became `purchase.amountPaid` everywhere.

## Takeaways
- Grill for **language**, not just features. Output = glossary + renamed code.
- When unsure between one term and two, **write scenarios in both vocabularies** and see which sentences are readable.
- Push back when the agent simplifies away a distinction you'll need soon (approved ≠ issued).
- Reject entries that don't belong (Chargeback), even when the agent adds them.
- Name states from words the code already uses where possible (Open).
- Renames are cheap with an agent: comments, error messages and locals all line up.
- **Left open:** "learner" is used but never defined. Picked up in lessons 04–05.

**Homework from the lesson:** pick a feature in one of your own repos whose language wasn't firm and rebuild its domain model with `/grill-with-docs` + scenario testing. → [Cruise exercises](../practice/cruise-exercises.md)

Prev: [01](01-domain-language.md) · Next: [Lesson 03 — ADRs](03-adrs.md)

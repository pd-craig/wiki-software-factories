# Lesson 04 — Writing an ADR (exercise + solution)

> Sources: [lecture](../../raw/lessons/02-domain-language/04%20-%20Writing%20an%20ADR%20-%20Lecture.md) · [solution](../../raw/lessons/02-domain-language/04%20-%20Writing%20an%20ADR%20-%20Solution.md) · checkpoints `create-glossary-and-fix-refund-drift` → `admin-refund-approval-adr`

## The exercise
Liam has an **Open Refund Request**, but nobody can approve or decline it. Before building that screen, decide: **when a Refund Request is approved, what happens to the learner's enrollment and progress?**

| Option | Trade-off |
|---|---|
| Hard-delete the enrollment | Simple; progress gone forever |
| Soft-delete | Recoverable; more complexity |
| Retain N days | Grace period; needs cleanup logic |

Steps: grill with `/grill-with-docs` **using existing glossary terms** (Refund Request, Open/Approved Refund Request, Issued Refund), build the screen, write any ADRs into `docs/adr/`.

> 🛑 Try it yourself first (offline: on paper, see [cruise exercises](../practice/cruise-exercises.md)). Solution below.

---

## Solution walkthrough

### Opening prompt
One `/grill-with-docs` prompt: admins need a screen listing refund requests with progress, to approve them; what happens to the money afterwards is **out of scope**; but decide access loss and progress removal.

### Round 1: the agent reads the code and finds 4 problems
1. **Confusing enrollments**: access comes from an Enrollment, not a Purchase. Keep the Enrollment after approval → the learner keeps the course and can never re-buy.
2. **Progress lives elsewhere**: lesson progress, watch history and quiz attempts are per learner+lesson. *Removing access* and *deleting progress* are separate decisions.
3. **"Admin" means two things**: `UserRole.Admin` (platform) vs `TeamMemberRole.Admin` (Team Licence).
4. **Security bug**: the course page hides the refund offer past 50% completion, but `courses.$slug.refund.ts` doesn't enforce it, so a direct POST still works.

Plus: the glossary says "**the team** approves", but "team" already means Team Licence. *Sentences that feel confusing to say are a signal to keep digging.*

| # | Question | Decision |
|---|---|---|
| Q1 | Who decides? | Platform Admins only. Mint **Platform Admin** vs **Team Admin** |
| Q2 | Declining in scope? | Yes, same screen |
| Q3 | When is access lost? | **On approval** |
| Q4 | Progress? | **Keep it** (irreversible to delete; it's the evidence) |
| Q5 | Re-buy after refund? | Yes, new purchase |
| Q6 | Progress shown to admin? | Live lessons/hours/days + flags for broken rules |
| Q7 | Which eligibility rule? | 50%-of-lessons applies; fix the server action |
| Q8 | Which requests listed? | Open by default, oldest first; filters for Approved/Declined |

→ glossary gains a `### People` section; every "the team" rewritten.

### Round 2: Team Licences get gnarly → scenario testing
Unclaimed Seat codes stay redeemable while a request is Open. The explanation was hard to follow, so ask: *"it feels like there are gaps in the glossary… Can we do some scenario testing?"* → [Scenario testing](../concepts/scenario-testing.md)

The code had **three names**: "coupon" (code), "seat" (refund code), "team licence" (you). Also: enrollment rows don't record which purchase granted them, and the refund flow picks the *most recent* purchase, which is wrong if the learner later bought a Team Licence.

| Scenario | Decision |
|---|---|
| S1 Priya pays $790 for 10 seats | **Individual Purchase** (grants access) vs **Team Licence** (grants **Seats**). "Seat", not "Coupon" (nothing is discounted) |
| S2 Priya regrets, none claimed | Approval ends what the Purchase granted → Unclaimed Seats never claimable |
| S3 Seat claimed while request Open | Can't: the licence is **frozen** while Open; works again if declined |
| S4 Liam buys individually, then a licence | A Refund Request belongs to **one specific Purchase** the buyer picks |
| S5 Ben claimed a seat, wants money | No. Only the **buyer** can request |
| S6 Refunded learner later gets a seat | Access + old progress return. Access belongs to learner+course |

### Pruning in the moment
The agent added **Void Seat** ("a horrible collection of words") and **Access** (too fuzzy/obvious). Both rejected. **Use your own taste.**

### Round 3: eight more questions, now easy to ask
Team Admin raises from team page · flags are info, **a Claimed Seat is the only hard block** · decisions final (raise a new request) · decline note **mandatory**, approve note optional · emails for both · Settings shows decided requests too · comments/ratings kept · concurrent decisions: **first wins**, second sees "already decided".

### The ADRs: push back on "none needed"
The agent first proposed **no** ADRs. Push back: real money + dense decisions → *"take a second pass at the ADRs"*. Four passed the three tests:

- **0001** Approving keeps progress (3 lines, no sections)
- **0002** Access ends **at approval** (+ Considered Options: at request / at issue)
- **0003** Team Licence refunds all-or-nothing; Seats freeze while Open (+ Considered Options)
- **0004** Place on a course not tied to a Purchase (+ Consequences: the wrong-purchase bug)

Full text: [Cadence ADR log](../cadence/adr-log.md).

What **didn't** make the cut (permissions, flags vs blocks, finality) is easy to reverse → belongs in the **PRD**, not an ADR.

### Lessons
- **Adding terms clarifies existing ones.** Minting "Platform Admin" made every fuzzy "admin"/"the team" fixable.
- Confusing sentences are a signal: run scenarios.
- The agent's ADR judgement isn't final. Apply the criteria yourself.
- Implementation (not shown): `app/routes/admin.refunds.tsx`, `app/lib/refunds.server.ts` + 23 tests.

Prev: [03](03-adrs.md) · Next: [Lesson 05 — Pruning the Glossary](05-pruning-the-glossary.md)

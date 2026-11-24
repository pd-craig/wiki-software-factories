# Lesson 05 — Pruning the Glossary (exercise + solution)

> Sources: [lecture](../../raw/lessons/02-domain-language/05%20-%20Pruning%20the%20Glossary%20-%20Lecture.md) · [solution](../../raw/lessons/02-domain-language/05%20-%20Pruning%20the%20Glossary%20-%20Solution.md) · checkpoints `seed-bloated-glossary` → `prune-the-glossary`

## The exercise
"Give an agent a markdown file and it will eventually fill it with garbage." `GLOSSARY.md` has grown an **"Other terms"** pile. `npm run reset seed-bloated-glossary`, read each entry, decide whether it belongs and **why**, then prune with `/grill-with-docs`. Don't accept the first answer: work out the *rules* and make the agent apply them to each entry.

The bloated pile ([full](../cadence/glossary-evolution.md)): Watch Limit, Refunds table, `refunded_at`, `resolved_by_user_id`, `RefundRequestCard`, Button, Component, `cwd`, Loader, Slug, Lapsed, Instructor, Watched.

> 🛑 Sort them into keep/cut yourself before reading on.

---

## Solution walkthrough
Prompt (kept simple): *"/grill-with-docs Could we take a look at the glossary.md? It feels a little bit bloated, and I think there's stuff in there that's not specific to our domain."*

| Q | Issue | Decision | Rule it illustrates |
|---|---|---|---|
| 1 | Refunds table, `refunded_at`, `resolved_by_user_id`, `RefundRequestCard` | Cut | **Implementation details**: change constantly; glossary would need updating with every refactor |
| 1 | Button, Component, `cwd`, Loader | Cut | **Too general**: not specific to Cadence's domain |
| 2 | Slug | Cut | Only a routing detail, **not ubiquitous** (users don't say it). Would belong if the UI made users "choose a slug" |
| 3 | Watch Limit said "two hours"; code says `60 * 60` | Keep, **drop the number** | Numbers are implementation details that go **stale** |
| 4 | "Enrollment" vs "place on a course" | Use **Enrollment** | Compress a phrase into one word |
| 5 | Lapsed | Keep, near Enrollment | Shown in UI (roster badge) → domain. Redefined: *a learner who lost their Enrollment but still has progress* |
| 6 | "learner" (undefined, in 8 definitions) vs "student" in code | First "learner"… | Define every term other definitions lean on |
| 7 | Heading structure | "Whatever you fancy" | Not everything needs your opinion |
| 9 | ADRs say "place on a course" | Update ADRs to Enrollment | Docs reinforce the language each time they're read |

### The learner/student reversal
Ask the agent to count: **learner 8**, **student 180**. "The code already agrees on student." Switch to **Student**, `_Avoid_: Learner, User`. *When you're 50/50, let the existing code break the tie.*

### Follow-through
- Code comments updated: *"comments are a really great place to reinforce domain language"*.
- ADR files renamed (`0002-an-enrollment-ends-at-approval.md`, `0004-an-enrollment-is-not-tied-to-a-purchase.md`).
- Glossary 113 → 87 lines.
- "Hardcore? These changes are so cheap with agents. Why wouldn't you fix all the broken windows?"

Final glossary: [v4](../cadence/glossary-evolution.md). Pruning rules distilled: [Glossary pruning](../concepts/glossary-pruning.md).

> "Building a glossary is an art, not a science." Keep it as short as you can.

Prev: [04](04-writing-an-adr.md) · Next: [Lesson 06 — Pruning the ADRs](06-pruning-adrs.md)

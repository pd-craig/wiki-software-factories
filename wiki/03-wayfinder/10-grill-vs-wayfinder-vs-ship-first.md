# Wayfinder 10 — Grill vs Wayfinder vs Ship First

> Source: [lecture](../../raw/lessons/03-wayfinder/10%20-%20Grill%20vs%20Wayfinder%20vs%20Ship%20First.md)

| Option | What |
|---|---|
| **One-shot** | Agent writes code with no grilling; you review after |
| `/grill-with-docs` | Agent questions you before work |
| `/wayfinder` | Align over many sessions, with prototypes, research and tasks |

**Decision tree**
1. **Is the diff tiny?** (button colour or text, an icon, margins, a failing test.) Quick to review and cheap to redo → **one-shot**, align after seeing the diff. Grilling exists to prevent *huge* wasted diffs; small ones don't matter. Matt one-shots more and more, especially UI QA tweaks.
2. Otherwise **start with `/grill-with-docs`**, every non-one-shot session.
3. Dumb zone looming, or more fog than expected → *"Let's turn this into a wayfinding map."*

**Never start with Wayfinder**: if the work proves simple you've built ceremony and assets that are hard to recover from. You can always graduate up.

> *"You don't have to grill everything. You certainly don't have to wayfind everything."*

Prev: [09](09-spec-implement.md) · [Section overview](README.md) · Next section: [Review](../04-review/README.md)

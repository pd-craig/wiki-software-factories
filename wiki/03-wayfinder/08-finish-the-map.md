# Wayfinder 08 — Finish The Map (exercise + solution)

> Sources: [lecture](../../raw/lessons/03-wayfinder/08%20-%20Finish%20The%20Map%20-%20Lecture.md) · [solution](../../raw/lessons/03-wayfinder/08%20-%20Finish%20The%20Map%20-%20Solution.md) · `remove-knock-spike` → `notification-feed` → `remove-notification-feed` · seeds `05-prototype-ticket`, `06a/b/c`, `06-finish-the-map`

Three tickets left (channels: grilling; feed: prototype; preferences: grilling, blocked by channels), then **clear the fog**. One session per ticket, `/clear` between.

> 🛑 Try it first.

## 1. Which channels? (grilling)
- Every Notification lands in the Feed. **No email or web push in v1**: keep scope small; the vendor can be extended later.
- Existing refund emails: the agent wanted a new term, *transactional email*. **Too complicated**: route them through Notifications and add email later. Even the "Refund requested" receipt becomes a Notification (an implementation breaking an earlier rule, deliberately).
- Email → **Out of scope** (not "not yet specified"): this map is bounded to v1. **Closed maps can be extended later** with what was out of scope. Issues are a good historical record.
- Independent frontier tickets can be grilled **in parallel** in two agents. It's fun, and it's two angles on one topic.

## 2. What does the Feed look like? (prototype, ~73k tokens)
- `/prototype` produces **variants** for UI: **A** bell popover, **B** drawer (too big), **C** inbox + toasts. A "Seed my feed" button tests realistic volumes.
- Asking about 100 notifications, the agent **asked questions back** (deleted comments disappear; keep badge counts; click goes to the most specific place; the refund receipt self-marks read). *Prototyping is high-fidelity grilling.*
- Pagination variants: A "Load more", **A2 infinite scroll ✔**, A3 latest + "See all". Dictated visual feedback (drop totals, per-item mark-read tick, explicit "Mark all as read" text, smaller icons).
- "When do read items disappear?" The agent **dropped to lower fidelity** and listed 4 options; chose **keep all history** (simple, predictable), spending no prototype tokens.

## 3. Preferences (grilling)
Short. Added: **keep Knock behind an interface** so the vendor can be swapped if pricing gets weird (more on this in Codebase Design).

## 4. Clear the fog
All 9 tickets closed **doesn't mean done**. `/wayfinder #<map> … Can we have a grilling session about [the not yet specified section]? I want to close all the fog before we close the map.` → ~10 mop-up yeses, recorded on **one** plumbing ticket. The map is now *"a beautiful index of every grilling session and every bit of prototyping"*, ready for a spec.

Prev: [07](07-prototype-ticket.md) · Next: [09 Spec → Implement](09-spec-implement.md)

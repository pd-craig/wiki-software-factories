# Wayfinder 09 — Spec → Implement (exercise + solution)

> Sources: [lecture](../../raw/lessons/03-wayfinder/09%20-%20Spec%20%E2%86%92%20Implement%20-%20Lecture.md) · [solution](../../raw/lessons/03-wayfinder/09%20-%20Spec%20%E2%86%92%20Implement%20-%20Solution.md) · `remove-notification-feed` → `ship-in-app-notifications` · seeds `06-finish-the-map` / `07b-tickets`

The map is too dense to hand to an implementer. Pipeline: **`/to-spec <map URL>` → `/to-tickets` → `/clear` → `/implement-spec #<spec>`**, then Knock setup (`KNOCK_SERVICE_TOKEN` in `.env`, `npm run knock:push-workflows`, `npm run knock:sync-users`) and QA.

> 🛑 Try it first.

## Solution
- `/to-spec` knows nothing about Wayfinder; it just reads all the decision tickets. It **proposes test seams** (see Codebase Design). Result: "In-app Notifications for Cadence", **61 user stories**, implementation decisions, prototype branches listed, the map linked. *Why a spec?* It **flattens** the map, spoon-feeding agents.
- `/to-tickets` gave 12; Matt asked for ~8 (numbers "out of the air"). **Tracer bullet first**, then 5 parallel tickets:

| # | Ticket | Blocked by |
|---|---|---|
| 1 | Prefactor: Comments, Enrollment, Seat-claim services | – |
| 2 | **Tracer bullet**: Discussion Reply → question author, end to end | 1 |
| 3–7 | Feed behaviour · Discussion Questions + deleted comments · Refund Request notifications · Seat claim → Team Admin · User sync + settings card | 2 |
| 8 | Enrollment → Instructor (opt-in) | 7 |

- **`/implement-spec` autopsy** (left alone for a couple of hours): exploration notes → implementer agents in worktrees → a **merger** merging each branch into `feature/notifications` as it finishes. The orchestrator spotted a test-count bug (vitest picking up `.claude/worktrees/`) and had the next agent exclude `.claude/**`.
- **Code review** (spec + standards): flagged **glossary violations** (`addLearner`, "Coupon"/`code` in seat-claim errors). A fix agent resolved 15 findings and left the 5 Matt said to keep.
- **Avoid the dashboard again:** asked what could be done without the wizard → Knock's **Management API** can create and commit workflows from code. `/compact` here is safe: *"we're working with a finished PR now"*, a new phase. Result: `npm run knock:push-workflows`.
- **Teach the agent**: wrote a ~25-line `knock-workflows` skill with `/writing-for-agents` (workflows are code; two sources of truth; steps; credentials).
- The push failed with `422: must have exactly one of: action_url, action_buttons`. *"Can you run it yourself and debug?"* Fixed: 8 workflows ✓. **Agents hill-climb when they can see results and safely retry.**
- **QA in the browser**: discussion question → instructor notified, links to the comment; reply → author notified with avatars, matching the prototype; turn off replies → no notification.

| Area | Planned at |
|---|---|
| Notification bell/popover | High fidelity (prototype + feedback), and the build matched it closely |
| Settings, feed details | Low fidelity (discussion); the agent used its own judgement |

Prev: [08](08-finish-the-map.md) · Next: [10 Grill vs Wayfinder vs Ship First](10-grill-vs-wayfinder-vs-ship-first.md)

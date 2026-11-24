# Software Factory 2·08 — Prototyping (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/08%20-%20Prototyping%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/08%20-%20Prototyping%20-%20Solution.md) · [board](https://www.tldraw.com/p/XtkLvS2agaKH3wK_UgdOq) · [finished](https://www.tldraw.com/p/OEaxgxXKKzWWN8klUXQ3r)

The explore verdict gets a third branch: **"if a prototype is needed"** (visual; neither simple nor complex). Design the first prototype **and the iteration loop**, drivable by a **non-technical person** through the ticket tracker.

> 🛑 Draw it first.

## Solution
- Prototype runner → **create/update the prototype** → **deploy it** (anyone can click through the variants) → code lives in a **draft PR labelled "don't merge"** → **then** comment on the ticket with the link (only once it exists) → the requester is notified via the tracker.
- **Loop:** the human reacts → a follow-up comment **tagging the agent** → the orchestrator spawns another prototype runner with the existing prototype + all tracker comments (the conversation history). The orchestrator must handle *prototype exists* vs *no prototype*.
- **Human route in:** a tracker watcher for a **"needs prototype"** label. *If an agent can trigger a workflow, give humans a way too.*
- Result: someone builds a working prototype **without a dev environment or expertise**, and the developer gets a draft PR **plus the full history of their wants**.
- **Non-technical people writing code: yes.** Treat the output as **a very detailed spec**, not production code. It goes through the proper system, review, grilling or wayfinding.
- **Lessons:** iterative create/update loops (some orchestrator complexity, "not that hard") · human + agent routes · the tracker as the human↔agent channel.

Prev: [07](07-the-slow-query-monitor.md) · Next: [09 Implement Spec](09-implement-spec.md)

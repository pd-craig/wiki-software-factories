# Software Factory 2·03 — Whiteboard Your Own Tasks

> Source: [lecture](../../raw/lessons/08-software-factory-part-two/03%20-%20Whiteboard%20Your%20Own%20Tasks.md) · [tldraw template](https://www.tldraw.com/p/f55y1hDczxC96pSFHiGTF)

| Term | Meaning |
|---|---|
| Runner | Disposable machine a run executes on |
| Run | One execution of a task on a runner |
| **Task** | What runs: explore, implement, review… (what we design now) |

Leave the agent for the **whiteboard**: system design, not implementation. Diagramming is *"essential, even in the age of AI."* Template: ⋯ → **Copy to my files** (read-only otherwise; free sign-up). Excalidraw works too.

tldraw hotkeys: **Ctrl/Cmd+scroll** zoom · **hold Space + drag** pan · **select, then Alt/Option-drag** duplicate.

Each box = a step **and where it runs**, tagged Human / Ticket Tracker / Runner / Git Host / Orchestrator. Example, *explore tickets*: tracker (user labels `agent:explore`) → orchestrator (schedules a runner) → runner (groups tickets, one sub-agent per group) → runner (verdict) → **branch**: needs input → comment on tracker; easy call → orchestrator → implement runner → … (use "…" for known continuations).

Picture your real stack while designing (Linear → Inngest → Daytona → Linear).

Prev: [02](02-choosing-your-infrastructure.md) · Next: [04 Improve Codebase Architecture](04-improve-codebase-architecture.md)

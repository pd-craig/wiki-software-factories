# Software Factory 2·07 — The Slow-Query Monitor (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/07%20-%20The%20Slow-Query%20Monitor%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/07%20-%20The%20Slow-Query%20Monitor%20-%20Solution.md) · [board](https://www.tldraw.com/p/Y7RbVZ9OhDWeMuC522vcl) · [finished](https://www.tldraw.com/p/NbErBozFoijRiQprLbUBv)

Turn slow-query alerts into fix PRs. Challenge: **unknown alert rate**. One runner per alert can burn your token budget.

> 🛑 Draw it first.

## Solution
- Goal: a runner finds a fix → **PR** (+ ticket explaining it).
- Naive **push** (alert → runner) is *acceleration beyond our control*: 100 alerts = 100 runners.
- **Queue** alerts; once a day the orchestrator pulls them → runner **groups related alerts** (same root cause), checks **existing slow-query tickets** (no duplicates), creates one ticket per new group → for each ticket without a PR → fix runner → PR, **updating** the ticket.
- Better still: **pull directly from the source's API** (e.g. PlanetScale's slow-query insights) and drop the queue entirely.

| | Push | **Pull** |
|---|---|---|
| Who starts work | third party | your factory |
| Control over pace | none | a lot |

- **Severity verdict** per group (mild/severe, like the explore verdict); **only fix severe**. Mild groups can escalate as data grows. Labels keep the tracker filterable.
- Knobs: schedule (2–3×/day) or a threshold (> 40 alerts).
- **Reusable for any health signal**: performance monitoring, logs, errors. A system that reads your app's metrics and improves it over time.

Prev: [06](06-the-morning-rebase.md) · Next: [08 Prototyping](08-prototyping.md)

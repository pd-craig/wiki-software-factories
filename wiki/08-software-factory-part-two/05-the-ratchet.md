# Software Factory 2·05 — The Ratchet (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/05%20-%20The%20Ratchet%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/05%20-%20The%20Ratchet%20-%20Solution.md) · [board](https://www.tldraw.com/p/YvwVDtTIcLevy-44NnXpb) · [finished](https://www.tldraw.com/p/dk0ngZhKYDJTA9veX7BwC)

How do you roll a new lint rule (e.g. the 5,000-token file cap, which only sees staged files) over an existing repo without one huge risky PR? A **ratchet**: it only turns one way, a bit safer each run. **Task:** *once a day, find a failing lint rule and make a PR fixing one instance; a human reviews.* Requirements: accelerator knobs, no duplicated work, and handling PRs that pile up unreviewed.

> 🛑 Draw it first.

## Solution
Orchestrator **daily loop** → runner fetches open **ratchet-labelled PRs** → **stop if > 5** → run strict lint, list failures → **fix one** → PR with the ratchet label → human reviews.

| Knob | Now | Faster |
|---|---|---|
| Frequency | daily | 4×/day |
| Stop threshold | > 5 open PRs | > 10 |
| Fixes per run | 1 | 5 (sub-agents, one PR each) |

- **Second trigger:** a **merge** event spawns the next runner immediately. It *adapts to the speed the dev wants that day.*
- **Two grades of lint** (hypothetical scripts): `lint:all` (includes known-failing rules) vs `lint:strict` (expected to pass). **Graduation step:** if a rule has no failures, open a PR moving it into strict. Eventually all = strict, so delete `lint:all`. Works for adopting **any** rule.
- Orchestrators can listen to almost any tracker or git-host event; runners can branch on what they find (*"if this, do this"*). Add auto-review and the codebase gets stricter by itself.

Prev: [04](04-improve-codebase-architecture.md) · Next: [06 The Morning Rebase](06-the-morning-rebase.md)

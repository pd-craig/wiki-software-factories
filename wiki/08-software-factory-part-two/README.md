# Software Factory Part Two (section 8)

> Make it *your* factory: choose infrastructure, then design tasks on a whiteboard. Sources: [raw lectures](../../raw/lessons/08-software-factory-part-two) · 10 lessons (mostly tldraw design exercises).

## Five infrastructure slots
| Slot | Job | GitHub course setup | Alternatives | Priority |
|---|---|---|---|---|
| **Ticket tracker** | Human↔agent interface: tickets, assignment, labels, agent access | GitHub Issues | Jira, Linear (MCP), Trello, Asana | Usually already decided |
| **Git host** | Branches, PRs, review | GitHub | GitLab, Bitbucket, Forgejo/Gitea | Already decided |
| **Runner** | Disposable sandbox where a **run** executes | GitHub Actions | E2B, Daytona, Vercel Sandbox, Fly Machines, own VPS + containers | **P1** |
| **Orchestrator** | Triggers runners on events, runs **loops/schedules**, handles errors | GitHub Actions | CI platform, own server + DB (OpenAI's **Symphony** spec), durable workflows (**Inngest**), hosted agent platforms | **P1** |
| **Observability** | Costs, success rates, transcripts for retros | per-run logs only | Langfuse, LangSmith, provider tools, existing Datadog/Grafana/Honeycomb | P2 |

Runners are **disposable**: all state goes back to the git host (commits, PRs) or the ticket tracker.

Matt's current setup: Linear · GitHub · Daytona · custom server (on Sandcastle) · Langfuse. Redesigned in lesson 02 as **Linear (agent app) · GitHub · Inngest + `connect()` worker on Fly.io · ephemeral Daytona sandbox per run · Langfuse Cloud** ([spec gist](https://gist.github.com/mattpocock/c7996d7d81541dde73f1ed8f60aee58e)).

## Task design vocabulary
**Runner** (disposable machine) · **Run** (one execution of a task) · **Task** (what runs: explore, implement, review…).

## Patterns from the design exercises
| Pattern | Where |
|---|---|
| **Loops** on a schedule (orchestrator) | 04, 05, 06, 07 |
| **Stop conditions / WIP limits** (stop if > N open labelled tickets/PRs) | 04, 05 |
| **Labels to find your own previous output** (no duplicates, a bounded queue) | 04, 05, 07 |
| **Knobs** to accelerate/decelerate: frequency, threshold, items per run | all |
| **Multiple triggers**: schedule + event (merge, label) | 05, 06, 08 |
| **Determinism first**, agent only on failure | 06 |
| **Pull, not push** for outside signals; group + rate severity | 07 |
| **Iteration loop through the ticket tracker**; human *and* agent routes in | 08 |
| **Fan-out runners per ticket** + a merger; state in branches and comments | 09 |
| Keep tracker and git host **in sync** | 06 |

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [What Infrastructure Do I Need?](01-what-infrastructure-do-i-need.md) | The five slots |
| 02 | [Choosing Your Infrastructure](02-choosing-your-infrastructure.md) | `/software-factory` skill; grill your stack; orchestrator trade-offs |
| 03 | [Whiteboard Your Own Tasks](03-whiteboard-your-own-tasks.md) | tldraw template; runner/run/task |
| 04 | [Improve Codebase Architecture](04-improve-codebase-architecture.md) | Daily loop → labelled tickets, stop at N |
| 05 | [The Ratchet](05-the-ratchet.md) | Fix one lint failure a day; `lint:all` vs `lint:strict` graduation |
| 06 | [The Morning Rebase](06-the-morning-rebase.md) | Script rebase first, agent on conflicts, human if stuck |
| 07 | [The Slow-Query Monitor](07-the-slow-query-monitor.md) | Push → pull; group + severity |
| 08 | [Prototyping](08-prototyping.md) | Deployed prototype iterated via tracker comments |
| 09 | [Implement Spec](09-implement-spec.md) | Night shift: to-tickets, explore, frontier fan-out, merge, review |
| 10 | [Wrapping Up](10-wrapping-up.md) | How each section feeds the factory |

Prev section: [Software Factory Part One](../07-software-factory-part-one/README.md) · Also: [Office Hours](../09-office-hours/README.md)

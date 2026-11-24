# Software Factory 2·01 — What Infrastructure Do I Need?

> Source: [lecture](../../raw/lessons/08-software-factory-part-two/01%20-%20What%20Infrastructure%20Do%20I%20Need.md)

GitHub was a teaching tool, but private repos mean paying for Actions. Port the concepts to **your** infrastructure via five slots (table in the [section overview](README.md)).

- **Ticket tracker**: any tool with tickets, assignment, labels or similar, and agent access (GitHub CLI; Linear and Jira MCP).
- **Git host**: GitHub, GitLab, Bitbucket (pairs with Jira), self-hosted Forgejo/Gitea if code can't leave the network.
- **Runner**: a sandbox where each **run** happens. E2B/Daytona (spawn programmatically), or your own VPS spawning fresh containers. **As disposable as possible**: state goes back to the git host or the tracker.
- **Orchestrator**: tracks runners, triggers on events, **runs loops/schedules**, handles errors. CI platform, own server + DB (OpenAI's *Symphony* spec), or a hosted agent platform (e.g. Claude Code on the web).
- **Observability**: global metrics (cost, success), which Actions lacks. Langfuse, LangSmith, your model provider's tools, or bundled into a custom orchestrator.

**Priority:** keep the tracker and git host you have (migrating is a big lift); **runner + orchestrator = P1**; observability = P2 (optional until the factory earns its keep).

**Matt's setup:** Linear → custom orchestrator (on Sandcastle; "a little buggy", so not shown) → Daytona runner (fast startup, customisable, well sandboxed; odd pricing) → PR or comment → Langfuse. Build vs buy is your call.

Next: [02 Choosing Your Infrastructure](02-choosing-your-infrastructure.md)

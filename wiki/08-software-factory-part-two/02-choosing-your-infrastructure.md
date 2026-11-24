# Software Factory 2·02 — Choosing Your Infrastructure (exercise + solution)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/02%20-%20Choosing%20Your%20Infrastructure%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/02%20-%20Choosing%20Your%20Infrastructure%20-%20Solution.md) · `npm run cherry-pick add-software-factory-skill` · [resulting spec](https://gist.github.com/mattpocock/c7996d7d81541dde73f1ed8f60aee58e)

**`/software-factory` skill**: a reference skill with the shared language (run, runner, slots) + surveys `TICKET-TRACKERS.md`, `GIT-HOSTS.md`, `RUNNERS.md` (types: CI runner, MicroVM API, bundled agent platform, bring-your-own worker), `OBSERVABILITY-PLATFORMS.md`. They may be stale, so the agent should research current details.

**Exercise:** `/grill-me about creating a new /software-factory. I want to move off this GitHub Actions-based setup into new infrastructure… just think about the services. Ask one question at a time.` Name your tracker and git host; decide the rest **at real fidelity** (pricing, usage).

> 🛑 Try it first.

## Solution (Linear + GitHub fixed)
*A classic Wayfinder case, done as a grilling for brevity.*
- The agent said "control plane" instead of the skill's terms because the **user-invoked skill wasn't loaded**. *"/software-factory use the language here"* → "what fills the orchestrator slot?"
- **Orchestrator options:** A durable-workflow product · B own server + Postgres · C a sandbox vendor doing both (lock-in; suspicious). Ask for trade-offs. An orchestrator must **capture every trigger, dedupe** (Linear and GitHub resend webhooks), **detect hung runs** (time out, retry), **cap concurrency** (no infinite loops), and **show state**. B's pain (Matt's reality): you own uptime, there's no UI, and **deploying mid-run orphans runs**. → **Inngest** (free tier 50k executions/month, 24 h traces). *Inngest doesn't run your code*: it's the brain and memory; you host a small worker (`serve`/`connect`) that holds the GitHub/Linear tokens → **`connect` worker on Fly.io** (needs git + a filesystem, so not serverless).
- **Runner:** Vercel Sandbox / Daytona / Fly Machines (Sandcastle supports them). **Model tokens cost far more than compute** (cents per run on a subscription). How runs get onto runners: A Sandcastle on the worker (a 60-min open step dies on deploy, and **you deploy factories often**) · **B whole script on a throwaway runner ✔** (needs a write token) · C bundled platform (Claude Managed Agents). Vendor: **Daytona** (leftover credits; "a decision only you can make"). Unsure? Fan out research agents.
- Linear **agent app**: delegate issues to the agent as a first-class teammate, replacing janky labels.
- **Observability:** ephemeral sandboxes delete their logs, so **retro would be impossible without it**. **Langfuse Cloud** (Hobby 50k units, 30 days; pricey for 5–8 runs/day; self-host possible; or pipe into your existing Datadog/Grafana/Honeycomb).
- One-at-a-time questions slid into the `/grill-me` failure mode (many trivial questions in a row): *"Ask in rounds again."*
- **The factory lives in its own repo**: one factory per company that can pull **many repos into one sandbox**.
- `/to-spec` → *"Move the Software Factory off GitHub Actions onto Linear, Inngest, Daytona and Langfuse."*

Prev: [01](01-what-infrastructure-do-i-need.md) · Next: [03 Whiteboard Your Own Tasks](03-whiteboard-your-own-tasks.md)

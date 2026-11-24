# Office Hours (5 recorded sessions)

> Sources, each with a video and transcript in the site: [Day 1 AM](../../raw/lessons/09-office-hours/01%20-%20Day%201%2C%20Morning.md) · [Day 1 PM](../../raw/lessons/09-office-hours/02%20-%20Day%201%2C%20Afternoon.md) · [Day 5 AM](../../raw/lessons/09-office-hours/03%20-%20Day%205%2C%20Morning.md) · [Day 5 PM](../../raw/lessons/09-office-hours/04%20-%20Day%205%2C%20Afternoon.md) · [Day 10 AM (20 Nov)](../../raw/lessons/09-office-hours/05%20-%20Day%2010%2C%20Morning.md). Q&A regrouped by theme; the session is in brackets.

## Domain language, glossary, ADRs, docs
- **Start a glossary late?** Work outwards from the feature you're on (billing first, then what it connects to). It grows with the codebase. [D5 PM]
- **Glossary across repos:** a glossary is a **bounded context** that may span repos. Put glossaries in a **home repo**, one per context, linked by a **glossary map**. [D10]
- **Pruning a real 170-term glossary live:** one-line definitions, drop common-sense terms; keep a single glossary; **ADRs stay until their feature is deleted or a new ADR supersedes them**. [D1 PM]
- **Stale docs:** first ask whether you need them (or whether they belong in a home repo); run a **scheduled cleanup task** (e.g. superseded ADRs). Implementers fatten docs, so a separate session prunes. [D5 AM]
- **Human docs?** Avoid as long as possible; ask the agent just-in-time. ADRs + glossary + code are often enough; if needed, automate updates. [D5 PM]
- **Ban code comments?** Matt is increasingly for it. In one feature 20% of the code was comments: ~5 worth an ADR, some stale, ~60 **justified workarounds the agent shouldn't have taken**, ~80% restated the code. Treating comments as a smell gave ~30 issues. [D10]

## Grilling, Wayfinder, planning
- **Obvious grilling questions:** you're in charge, so skip them. Give the **why**, not just the what, so the agent makes more of the calls itself. [D1 PM]
- **Accepting every recommendation** = alignment. Cue to stop early and implement, or ask "anything important left?" [D10]
- **Wayfinder vs Chief of Staff:** Wayfinder (mature) is *"a cheat code"* for foggy, ambitious destinations. Chief of Staff (experimental) is one long, often-compacted session delegating to sub-agents with a dated wiki; good memory, but **still tactical, rarely strategic**. [D1 AM, D5 AM]
- **Changing a spec mid-flight:** keep the code (unless bad), **delete the tickets**, grill to modify the spec, recreate tickets from where the code is. *The spec is the destination, tickets are the journey.* [D5 PM]
- **Wayfinder across repos:** one tracker (home repo, Linear, Jira) with repo labels. [D10]
- **Estimation:** tactical work → ~0, so you're estimating planning + review time. [D10]

## Context and skills
- **Is 150k still the smart zone?** Still where Matt gets nervous. Not a cliff: past it, more faithfulness hallucinations, more tokens, slower. Break work up. [D1 PM]
- **Writing skills:** **leading words** are the whole game: one compact term that traps meaning (grilling → *design tree*). Start from a small kernel; add only as needed; keep crunching. Well-known **design patterns work as leading words** too. [D5 AM]
- **TypeScript exemplars in skills:** one example in a well-known language is enough; models translate. [D10]
- **Skills to borrow:** Dex Horthy (`show-me`, the base of `/pr`), **Poteto's pstack** (verification-heavy; complements Matt's alignment focus). Secondary: Impeccable, Emil Kowalski. Mix stacks but don't bloat. [D10]
- **Knowledge-base growth:** progressive disclosure (entry file + pointers); lint file size in a pre-commit hook. Matt's wiki is ~2M words and still navigable. [D10]
- **Code graph?** No: re-indexing cost, and it doesn't make code navigable. Prefer **navigation pointers** in the file system. [D1 PM]
- **The vector method:** a grilling skill that turns a real-world process (email, job hunt, Discord answering) into agent-delegable steps: verifiable goal → map the existing process → context per step → what to trust → reorder → what to remember. Demoed on a job hunt; Matt's Discord helper runs every 30 min and **drafts** replies (posting is a one-way door). [D10]

## Testing, quality, security
- **TDD?** Red-green-refactor optimises for human working memory; agents don't need it. But "do TDD" is a **token-cheap way to make the agent care about tests**. [D1 PM]
- **Trusting agent tests:** don't read long test files; demand **full verifiability** (data, service access) and check the evidence. Tests alone were never enough. [D1 PM]
- **Cleaning up tests:** Peter Steinberger's **Test Audit** skill, weekly. Factories are full of *checkups on a loop*. [D5 PM]
- **Security:** say "always consider security" for sensitive surfaces (AGENTS.md or the skill), and add a **security axis to code review** next to spec and standards. [D5 AM] API keys: **Varlock** is popular. [D5 PM]
- **New repo guardrails:** crank all checks to strict *before* any code; agents find the strictest lint rules. **Effect**'s strict API makes agent mistakes hard. [D5 PM]
- **Classitis / disliked patterns:** lint it, review it, retro the reviewer; and check you're measuring what matters (performance, defect rate). [D5 PM]
- **Migrations via ratchet:** be "factory ready" (runs in a sandbox); run old and new tools side by side (ESLint + Oxlint); the new tool's error count never goes up. [D1 PM]
- **Legacy (30 years):** it's full of **Chesterton's fences**; finding the *why* is the hard part. Read Feathers. [D1 PM] **Vibe-coded project:** turn dislikes into checks and review, ratchet via a factory loop, add tests, deep modules. [D5 AM]
- **Formal verification:** Matt is exploring **Bend** (a "law" exercising the whole app as a check). [D5 AM]

## Review and trust
- **Which code to review?** **Every one-way door**; turn one-way doors into two-way where possible; **sample two-way doors** (~1 in 10) to stay connected and spot patterns. Human review = fast, prioritised, minimal (the costliest review), and also knowledge-sharing. [D5 AM, D5 PM]
- **Keeping up with agent PRs:** read PR bodies, but **align earlier**: collaborative grilling (even in Slack). Your two spots are **grilling and review**; *the spec is for the agent, not the human*. [D5 PM]
- **When should AFK agents ask you?** Don't optimise for pings (they'll overuse them). Climb the trust ladder instead; sandbox with a scoped token. [D5 PM]
- **Automated QA:** one agent implements, another reviews. Story: the office-hours app was tested against a **dummy Discord server + a second bot trying to break it**. [D1 AM]
- **Proving a retro helped:** checks are cheap (add many, keep them fast); review costs tokens (watch for no-ops and sediment); retro catches its own mistakes over time. Measure **delivery** (speed, defects; DORA if you have it), not each change. [D1 AM, D5 AM]

## Factories
- **Definition:** *a system of work where agent sessions are started by triggers rather than a human.* The term is a bandwagon, but the shift is real: teams moved up a layer to the thing that builds the product. [D5 PM]
- **Worth it solo?** Yes, if you have time; the practices pay off on every future project. **Skip it** under hackathon-style time pressure. [D1 AM]
- **Many repos:** skills, steering and wiki live in one **home/agent repo** that clones others as needed (progressive disclosure for hundreds). Retain sessions (e.g. in S3) for team retros. [D1 AM, D5 AM]
- **Teams:** need the most help. Grill where the team already talks (Slack, Teams, Discord); pair/mob with agents; build trust in small teams first (it's political). [D1 AM, D1 PM, D10]
- **Quality products?** Yes, but the agent repeats your codebase's status quo, so **quality before speed**. [D1 PM]
- **Why developers still matter:** dark factories don't work yet; someone saves the codebase, steers and feeds the factory; a bad mutation can poison later agents. [D5 AM]
- **A/B test the factory:** run a task with Opus and with Sonnet, judge the results, and build a dataset of *your* work. Use cheaper models where fine (Matt's wiki updates run on Sonnet). [D5 AM, D5 PM]
- Docker Sandboxes ≈ HITL; **Sandcastle ≈ AFK**. Harness-agnostic by design (skills + AGENTS.md, no harness hooks). IaC suits factories (it's testable code). Classifiers are fast but code review needs a real harness. [D1 AM, D5 AM, D5 PM]
- **Code-degradation metrics:** none settled; a metric turned target gets distorted. [D1 AM] **UI design:** agents are text-first, so lean on your instincts + prototyping. [D1 AM] **Architectural foresight** comes from owning something with real users and learning from mistakes. [D5 PM] **Solo product:** serve a community, learn *their* domain language, then Wayfinder. [D5 PM]

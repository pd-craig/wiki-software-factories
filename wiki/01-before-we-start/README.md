# Before We Start (section 1)

> Sources: [raw lectures](../../raw/lessons/01-before-we-start) · 7 lessons, all logistics. One page covers them.

## The course in one picture (01 Where We're Going)
Two questions: **how do you trust an agent enough to let it ship?** And once you do, **how do you press the accelerator without hitting a wall?**

| Week | Mode | Sections |
|---|---|---|
| 1 | **Brakes** | Review (human + automated), Codebase Design, Domain Language, Wayfinder |
| 2 | Brakes, then **accelerator** | Feedback Loops (checks, data sources: the agent verifies its own work) → Software Factory Part One (a concrete factory) → Part Two (your own infrastructure and jobs) |

- Brakes are traditional engineering fundamentals ("grabbing actual books off my bookshelf"), so you don't ship slop.
- Goal: from 1–5 hand-driven agents to workflows running **~50 agents at once**.
- Assumes the **AI Coding Crash Course**: context window, the smart zone, steering, grilling basics, skills.
- Any agent that runs in a terminal and uses skills works (demos use Claude Code).

## Model and plan (02, 03)
- Use an **Opus-class model**: the top group on the [DeepSWE leaderboard](https://deepswe.datacurve.ai/), a long-horizon SWE benchmark with the same harness for every model. Check its "updated" date.
- **Subscription, not API**: the API costs vastly more for the same work.

| Plan | Verdict |
|---|---|
| Free | Not enough |
| Pro | Squeaks by on a Sonnet-level model, rationing |
| Max ~$100/mo | Minimum for Opus-level |
| Max ~$200/mo | What Matt uses daily |

## Clean your global config (03)
Global skills with the same names as the repo's skills **shadow** them, and global `AGENTS.md`/`CLAUDE.md` rules ("always use pnpm") fight the repo. Matt gives a long prompt that reports the model, lists shadowing skills and global instructions, **asks before moving anything**, backs approved items up to `~/agent-config-backup-<date>/` with a `RESTORE.md`, and leaves auth alone (full prompt in the [raw lesson](../../raw/lessons/01-before-we-start/03%20-%20Setting%20Up%20Your%20Agent.md)). Alternative: point `CLAUDE_CONFIG_DIR` at a separate folder.
Check inside the repo: *"Which skills can you see, and where does each one come from?"* Every one should come from the repo.

> **Note for this machine:** Matt Pocock's skills are installed globally here as plugins (`mattpocock-skills:*`, e.g. `grilling`, `domain-modeling`, `code-review`, `tdd`, `prototype`). They may shadow the course repo's versions; run that check before the exercises.

Skills the course ships (now or later): ask-matt, code-review, codebase-design, database-migrations, diagnosing-bugs, domain-modeling, grill-me, grill-with-docs, grilling, handoff, implement, implement-spec, improve-codebase-architecture, knock-workflows, mutation-testing, pr, prototype, research, retro, setup-matt-pocock-skills, setup-ts-deep-modules, software-factory, tdd, teach, to-spec, to-tickets, wayfinder, wizard, writing-for-agents.

## Community (04, 05)
- **Discord**: search the cohort **questions** channel first, then post. You need the **cohort 005** role (role link; else email team@aihero.dev).
- **Office hours**: six 45-minute unlisted YouTube live streams, optional, with recordings kept. Ask in the **office hours** Discord forum; emoji reactions are votes. The five recorded sessions are in [Office Hours](../09-office-hours/README.md).

## Repo setup (06)
```bash
git clone https://github.com/ai-hero-dev/cohort-005-project && cd cohort-005-project
npx ai-hero-cli fork        # your own PUBLIC repo (free Actions); --private uses your minutes
npm install && npm run db:seed && npm run dev
```
`fork` removes the course `origin`, creates your repo and pushes `main` **with the course history**, so `reset`/`pull` keep lining up. Your fork's GitHub issues and PRs are the ticket tracker. Later sign-ups: **Knock** (free dev account, notifications) and **tldraw** (whiteboarding).

## Moving between lessons (07)
| Command | Effect |
|---|---|
| `npm run reset <slug>` | **Replaces** your work with the checkpoint (like `git reset`; asks first) |
| `npm run cherry-pick <slug>` | Puts the lesson's commit **on top** of your work (possible merge conflicts). Used a lot in the factory sections, so you keep your own model choices |
| `npm run pull` | Merges fixes Matt ships to the course repo |

After any reset: `npm install` → `npm run db:migrate` → `npm run db:seed`.

Next section: [Domain Language](../02-domain-language/01-domain-language.md)

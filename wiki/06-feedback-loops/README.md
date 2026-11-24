# Feedback Loops (section 6)

> The third brake: **automated checks**, plus **data sources** so the agent can verify its own work. Sources: [raw lectures](../../raw/lessons/06-feedback-loops) · 9 lessons.

## Big ideas
- **Prefer determinism.** Turn coding standards into checks wherever possible: *"trading tokens for CPU cycles… giving away probabilism and getting determinism."* Keep `CODING_STANDARDS.md` for the fuzzy rules only (420 → 111 lines).
- **Where checks run**

| Where | Budget | What |
|---|---|---|
| Per-edit hooks | – | Avoid: slow, noisy, token-inefficient |
| **Pre-commit** (Husky + lint-staged, staged files only) | **≤ ~3 s** | format, file-size cap, oxlint, typecheck, boundaries, **in parallel** |
| Pre-push | – | Matt avoids them ("extremely annoying") |
| **CI** | minutes (keep short) | full tests etc. **The only real hard gate**: agents can skip hooks (`HUSKY=0`) |
| Agent's own verification step | flexible | mutation testing, browser checks: information, not a gate |

- **Fast checks matter more than people think.** TypeScript 7 (native, 8 s → 0.2 s incremental), Biome (2.6 s → 0.03 s), caches.
- **Error messages are just-in-time `AGENTS.md`**: a failing check tells the agent exactly how to fix it.
- **Custom lint rules** are tiny and agents write them well; use them for anything detectable from code alone (e.g. `sql.raw` with dynamic input).
- **Mutation testing** grades the tests themselves. Run it on the diff only.
- **Data sources:** an agent with only files + tests is **blind**. Give it browser console, dev and prod logs, a DB (read-only prod), issue tracker, Sentry, client-meeting transcripts… *"When people say agents are bad at fixing bugs, it's usually that they don't have the right data."*

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [Making Bad Code (Nearly) Impossible](01-making-bad-code-nearly-impossible.md) | Checks + data sources = better feedback loops |
| 02 | [Pruning CODING_STANDARDS.md](02-pruning-coding-standards.md) | `/retro` sorts 420 lines into delete / lint / test / keep |
| 03 | [Our First Automated Checks](03-our-first-automated-checks.md) | Husky + lint-staged, Prettier check, 5,000-token file cap, 3 s budget |
| 04 | [Speeding Up Our Automated Checks](04-speeding-up-our-automated-checks.md) | TS 7, Biome, caches, parallel; tests out of the hook |
| 05 | [Writing A Custom Lint Rule](05-writing-a-custom-lint-rule.md) | SQL injection → `sql/no-dynamic-raw` (Oxlint) |
| 06 | [Mutation Testing](06-mutation-testing.md) | StrykerJS on the diff; survivors = test gaps |
| 07 | [Data Sources](07-data-sources.md) | Blind vs data-rich agents |
| 08 | [Diagnosing Bugs](08-diagnosing-bugs.md) | Browser console via Playwright; build the loop first; regression guard |
| 09 | [Verifying Frontend Apps](09-verifying-frontend-apps.md) | `agent-browser`; before/after screenshots in the PR |

Prev section: [Codebase Design](../05-codebase-design/README.md) · Next: [Software Factory Part One](../07-software-factory-part-one/README.md)

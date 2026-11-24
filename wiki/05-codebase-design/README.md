# Codebase Design (section 5)

> The codebase *is* the agent's environment. Make it easy to change, and make bad tests impossible. Sources: [raw lectures](../../raw/lessons/05-codebase-design) · 8 lessons · examples: Instructor Analytics loader, `access.server.ts` → a `permissions` module.

## The vocabulary (`/codebase-design` skill)
The skill exists to **lock agents into one set of terms** (instead of hexagonal one day, hardcore DDD the next).

| Term | Meaning | Source |
|---|---|---|
| **Module** | Anything with an interface and an implementation | |
| **Interface** | Everything a caller must know to use it correctly (incl. how it fails) | |
| **Implementation** | The body of code inside | |
| **Depth** | Behaviour a caller gets per unit of interface learned (`JSON.parse` = deep) | Ousterhout |
| **Leverage** | What *callers* gain from depth: one call does the whole job, the same way everywhere | |
| **Locality** | What *maintainers* gain: change it in one place, fixed for every caller | |
| **Seam** | Where a module's interface lives; a place you can alter behaviour without editing there | Michael Feathers |
| **Adapter** | A concrete thing satisfying an interface at a seam (live DB vs test DB; real vs fake clock) | Ports & Adapters |

**Deletion test:** imagine inlining the module into its callers. Equally simple → **delete** it (e.g. a `stringify` wrapping `JSON.stringify`). Callers repeat the same steps around it → **deepen** it.

## Big ideas
- **Complexity** = *"anything related to the structure of a software system that makes it hard to understand and modify"* (*A Philosophy of Software Design*). Good code = **easy to change**.
- **Agents are tactical tornadoes**: prolific and tactical, leaving wreckage. Benchmarks measure tactics (task done?), not whether the codebase got worse. **You own the strategic work**: general, not sergeant.
- **Blame the codebase, not the agent, for bad tests.** Tautological tests (`assert MAX_RETRIES === 3`) are possible because internals are exposed. Hide them in deep modules and only behaviour tests can be written. Shallow modules → unit tests per function, but no test of the real flow.
- **Vibe-coded code = legacy code** (Feathers): first job is to **add seams** so you can test.
- **Enforce boundaries mechanically** (dependency-cruiser) *and* in `CODING_STANDARDS.md` as a second line of defence: agents can cheat checks by editing configs.
- **Design it twice** (Ousterhout): costly before, just tokens now. Sub-agents propose alternative interfaces.
- Refactors are token-hungry, so default to **spec + tickets + `/implement-spec`** for them.

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [Rescuing A Legacy Codebase](01-rescuing-a-legacy-codebase.md) | Complexity, tactical vs strategic, tactical tornadoes |
| 02 | [A Language For Good Codebases](02-a-language-for-good-codebases.md) | Module, interface, depth, leverage, locality; making bad tests impossible |
| 03 | [Searching For Shallow Modules](03-searching-for-shallow-modules.md) | Delete or deepen; the access mess |
| 04 | [Seams & Adapters](04-seams-and-adapters.md) | `daysSince(iso, now)` |
| 05 | [Making Legacy Code Testable](05-making-legacy-code-testable.md) | 300-line loader → `getInstructorAnalytics(db, viewer, params, now)` |
| 06 | [Enforcing Module Boundaries](06-enforcing-module-boundaries.md) | `app/modules/`, dependency-cruiser, tests through entry points |
| 07 | [The /improve-codebase-architecture Skill](07-improve-codebase-architecture.md) | HTML report of deepening candidates |
| 08 | [/implement-spec For Refactors](08-implement-spec-for-refactors.md) | Person, Country Lock, design it twice, the `permissions` module |

Prev section: [Review](../04-review/README.md) · Next: [Feedback Loops](../06-feedback-loops/README.md)

# Codebase Design 06 — Enforcing Module Boundaries (exercise + solution)

> Sources: [lecture](../../raw/lessons/05-codebase-design/06%20-%20Enforcing%20Module%20Boundaries%20-%20Lecture.md) · [solution](../../raw/lessons/05-codebase-design/06%20-%20Enforcing%20Module%20Boundaries%20-%20Solution.md) · `extract-a-module-from-a-loader` → `wire-deep-module-boundary`

The next agent will happily undo the deep module. Human review is onerous and agent review isn't deterministic, so we want a **deterministic check**.

**Exercise:** `/setup-ts-deep-modules Use the directory app/modules. Move in the instructor analytics module… and stop that route from querying the database itself`. Check dependency-cruiser is configured, then **break the boundary on purpose** and watch `npm run lint:boundaries` fail.

```
app/modules/instructor-analytics/
  index.server.ts   ← entry point (only root files are public)
  lib/              ← hidden implementation
  tests/            ← co-located tests
```

> 🛑 Try it first.

## Solution
- Installs `dependency-cruiser` + `.dependency-cruiser.cjs`, plus an **example module** (`app/modules/example/`: `toSlug` over `lib/impl.ts`'s `slugify`) as a template agents can copy.
- Entry point: `createInstructorAnalytics(db)` returning `{ get(viewer, params, now) }`; `export const instructorAnalytics = /* @__PURE__ */ createInstructorAnalytics(db)` (pure, so the DB stays out of the client bundle). Loader: `instructorAnalytics.get(viewer, url.searchParams, new Date())`.
- `"lint:boundaries": "depcruise app"`. Violations:

| Attempt | Rule |
|---|---|
| Route imports `lib/…` | `entrypoint-boundary-from-app` |
| Module's **own test** imports `lib/…` | `tests-through-entrypoints` |

  **This closes the loop on bad tests**: tests can only import `createInstructorAnalytics`. *"An entire category of classic agent errors"* made much harder.
- **Gap found**: the route could still `import { db } from "~/db"`. *"You haven't made a dependency cruiser rule preventing instructor analytics from importing db. Fix that."* → rule `instructor-analytics-route-no-db` (from `^app/routes/instructor\.analytics\.tsx$` to `^app/db/`, drizzle-orm, better-sqlite3). Scoped to one route for now; widening it to all routes means a big refactor.
- `"check": "npm run typecheck && npm run lint:boundaries && npm run test"`, and documented in `AGENTS.md`.
- **Second line of defence**, because agents can cheat checks (comment out a config rule). Added to `CODING_STANDARDS.md`:
```md
## Import a module only through its entry points
… Import `~/modules/<name>/index.server`, never `~/modules/<name>/lib/...`, and have the module's own tests do the same.
## A route does not query data a module owns
… the route asks the module for it and does not import `~/db` or `drizzle-orm` itself.
```

Prev: [05](05-making-legacy-code-testable.md) · Next: [07 /improve-codebase-architecture](07-improve-codebase-architecture.md)

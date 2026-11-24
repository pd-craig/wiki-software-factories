# Codebase Design 05 — Making Legacy Code Testable (exercise + solution)

> Sources: [lecture](../../raw/lessons/05-codebase-design/05%20-%20Making%20Legacy%20Code%20Testable%20-%20Lecture.md) · [solution](../../raw/lessons/05-codebase-design/05%20-%20Making%20Legacy%20Code%20Testable%20-%20Solution.md) · `untestable-date-dependency` → `extract-a-module-from-a-loader`

`app/routes/instructor.analytics.tsx`: ~2,000 lines, a ~300-line `loader`, untested, querying the global `db` inline and calling `calendarDay(new Date())` itself. **Goal:** seams for DB + date; a tiny loader delegating to a module; tests.

> 🛑 Try it first. Prompt idea: *"/codebase-design Look at … The loader is very hard to test… add seams… Propose the interface before changing any code."*

## Solution
Prompt: *"…I want to test the wazoo out of it… insert some seams… Run the design of the interface by me before you continue."* (**Ask for the interface first.**)

Proposal: `app/lib/instructor-analytics.server.ts`
```ts
export function getInstructorAnalytics(db: Db, viewer: { userId: number; isAdmin: boolean },
  params: URLSearchParams, now: Date): InstructorAnalytics
export async function loader({ request, url }: Route.LoaderArgs) {
  const viewer = await requireInstructorOrAdmin(request);
  return getInstructorAnalytics(db, viewer, url.searchParams, new Date());
}
```
Design choices Matt endorsed:
- **Raw `URLSearchParams`**, so security rules (instructor pinning, ownership) are **inside** and reachable by tests. *It's pulling in more implementation to be deeper. "I love it."*
- **One function, not one per panel**: better locality.
- **No fake DB**: reuse the existing in-memory test DB.

Result: the route is ~1,000 lines of nearly pure JSX; logic moved unchanged; a co-located test file with fixtures (`seedBaseData`, `asInstructor()` / `asAdmin()` helpers). Example: *"pins an instructor to their own figures, whatever the URL says."* Short tests thanks to good setup and a deep module.

**The agent checked that its tests can fail**: it injected **12 deliberate bugs** one at a time; 10 were caught, and it added tests for the 2 that weren't (a manual mutation test; see Feedback Loops).

Prev: [04](04-seams-and-adapters.md) · Next: [06 Enforcing Module Boundaries](06-enforcing-module-boundaries.md)

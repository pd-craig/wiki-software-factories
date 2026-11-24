# Codebase Design 03 — Searching For Shallow Modules (exercise + solution)

> Sources: [lecture](../../raw/lessons/05-codebase-design/03%20-%20Searching%20For%20Shallow%20Modules%20-%20Lecture.md) · [solution](../../raw/lessons/05-codebase-design/03%20-%20Searching%20For%20Shallow%20Modules%20-%20Solution.md) · checkpoint `add-deep-modules-skills` · no code changes

| Fix | Meaning |
|---|---|
| **Delete** | Inline into callers (a `stringify` that just calls `JSON.stringify`; readers already know the original) |
| **Deepen** | Pull repeated caller steps behind one smaller interface |

**Exercise:** *"/codebase-design Take a look inside the codebase and give me a few potential candidates of shallow modules that we could either delete using the deletion test or deepen. I'm especially interested in the back end… security risk… test coverage."* Don't change code. Watch its use of the vocabulary; **judge each candidate yourself**; pick one to delete and one to deepen, and write down why.

> 🛑 Try it first.

## Solution
1. **Mega file** `courses.$slug.lessons.$lessonId.tsx`: `any` everywhere (*the agent cheating the type system*), and a **bug**: `submit-quiz` checks sign-in but not content access. Deepen into `submitQuizAttempt`; the route becomes `requireContentAccess` + one call.
2. **`access.server.ts`**: the most security-critical module, **zero tests**, hard to test (reads the cookie, calls `resolveCountry(request)`, uses global `db`). **Most routes bypass it** and copy the same userId/role/ownership checks. *"Under the deletion test, the inline copies are what should go… one missed copy means a hole."* Terrible locality. Proposal: thin request adapter + core `resolveAccess(db, userId, courseId, currentCountry)`.
3. Small modules that **pass** the deletion test, e.g. `MAX_NOTE_LENGTH` shared by front and back end.

Suggested order: quiz/progress → **access core** (biggest coverage return) → move instructor routes onto it. You're thinking strategically and deploying a tactical agent to scout.

Prev: [02](02-a-language-for-good-codebases.md) · Next: [04 Seams & Adapters](04-seams-and-adapters.md)

# Feedback Loops 08 — Diagnosing Bugs (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/08%20-%20Diagnosing%20Bugs%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/08%20-%20Diagnosing%20Bugs%20-%20Solution.md) · `diagnosing-bugs` → `move-the-helper`

**`/diagnosing-bugs`**: a discipline for hard bugs. **Build a feedback loop first** (failing test, curl/HTTP script, CLI call…). Whether it works depends on **access to the right data**.

Bug: in DevUI, "Switch user" won't open (PPP Country does) and Dark Mode does nothing. The dev-server logs show nothing.

> 🛑 Try it first: describe the symptoms without the cause, and point the agent at the **browser console**.

## Solution
Prompt: *"…My suspicion is that you don't have access to the data that would help you solve this. So see if you can connect to the browser console first. Dev server is running on localhost:5175 /diagnosing-bugs"* (explicit `/diagnosing-bugs`, because it didn't auto-trigger the first time).

- The agent used **Playwright** (real Chrome) and read the console: `[pageerror] promisify is not a function`. **Server-only code leaked into the client bundle**, broke hydration, and only non-JS controls worked (the PPP select is a plain form).
- It built a loop that **fails consistently**; had the hypothesis failed it would have tried others.
- Fix: `DevUI · {users.length} users` (the loader already passes users) instead of a client component querying the DB via `countSeededUsers()`; helper deleted.
- **Regression guard** using existing checks: dependency-cruiser rule `components-no-db-connection` (`^app/components/` ✗→ `app/db/index.ts`, better-sqlite3), confirmed **red on the bug, green on the fix**. A built-in mini-retro.

*"Once an agent has access to the right data sources, solving these bugs is absolutely trivial."*

Prev: [07](07-data-sources.md) · Next: [09 Verifying Frontend Apps](09-verifying-frontend-apps.md)

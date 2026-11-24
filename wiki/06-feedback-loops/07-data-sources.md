# Feedback Loops 07 — Data Sources

> Source: [lecture](../../raw/lessons/06-feedback-loops/07%20-%20Data%20Sources.md)

The environment is **more than the codebase**: it's full of data sources. Some are always available; some need work to expose; some the agent simply can't reach.

Often missing: read-only prod DB credentials, production/deploy logs, dev-server logs, the browser console.

**An agent with only the file system and tests is blind; a data-rich environment is incredibly productive.**

Sources to plug in: dev server logs · production logs · clicking around the front end · local DB · read-only production DB · issue tracker · bug reporter (Sentry, Bugsnag) · a **wiki of client meeting transcripts** (what people actually said about the app).

All of it feeds the **feedback loop**: agents gather feedback from the environment (checks or data) and act on it.

Prev: [06](06-mutation-testing.md) · Next: [08 Diagnosing Bugs](08-diagnosing-bugs.md)

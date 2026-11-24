# Feedback Loops 09 — Verifying Frontend Apps (exercise + solution)

> Sources: [lecture](../../raw/lessons/06-feedback-loops/09%20-%20Verifying%20Frontend%20Apps%20-%20Lecture.md) · [solution](../../raw/lessons/06-feedback-loops/09%20-%20Verifying%20Frontend%20Apps%20-%20Solution.md) · `agent-browser` → `fix-dev-ui-switcher`

**[agent-browser](https://github.com/vercel-labs/agent-browser)** gives the agent eyes: a native Rust CLI driving Chrome (not Playwright): `open`, `snapshot`, click, fill, get text, screenshot. Setup: `npm install -g agent-browser && agent-browser install`.

**Context pointer pattern:** `AGENTS.md` has a short section sending the agent to `docs/agents/agent-browser.md` before using the browser. That doc holds app-specific details and is where retro learnings go.

Bug: the DevUI user list stays open after picking a user, and outside clicks don't close it.

> 🛑 Try it first: ask for a fix **and a PR with before/after screenshots**, which forces self-verification.

## Solution
- The agent followed the AGENTS.md pointer, **reproduced the bug in the browser**, fixed it, and **re-verified** in the browser. ~38k tokens, not as expensive as browser verification's reputation. **Verification benefits from higher effort settings**: the asset you're producing is evidence.
- Fix: a `useRef` on the switcher + a `pointerdown` listener on `document` (only while open) that closes on outside clicks; each user's `<Form onSubmit={() => setOpen(false)}>`.
- PR body: show-me diff, **before/after screenshots** (open → closed after picking; open → closed after clicking outside), **two-way door, blast radius: DevUI only**.
- **The "before" matters**: it proves the agent found the right bug. Some teams narrate screenshot sequences into videos with TTS. Rich evidence becomes essential as PR volume rises.

Prev: [08](08-diagnosing-bugs.md) · [Section overview](README.md) · Next section: [Software Factory Part One](../07-software-factory-part-one/README.md)

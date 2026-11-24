# Wayfinder 07 — Prototype Ticket (exercise + solution)

> Sources: [lecture](../../raw/lessons/03-wayfinder/07%20-%20Prototype%20Ticket%20-%20Lecture.md) · [solution](../../raw/lessons/03-wayfinder/07%20-%20Prototype%20Ticket%20-%20Solution.md) · `add-wizard-skill` → `knock-spike` (branch `prototype/knock-spike`) → `remove-knock-spike` · seed `04-task-ticket`

Ticket **"Does Knock hold up against Cadence?"** has four checks. Done when **your decisions are integrated and the prototype looks the way you want**, not when it merely exists. Keep it on a **throwaway branch** (like the research files), so agents can reference it without confusing it for real code. **Spend tokens freely**: proper vibe coding, "no, give me that instead".

> 🛑 Try it first.

## Solution
- Matt's favourite stage: *high-fidelity communication makes everything after it better.*
- The agent reads the Knock docs, installs the SDK, pulls the linked research, builds a **throwaway route** on `prototype/knock-spike` and runs it at `localhost:5199`. Check 1 (signed user tokens) passes.
- Checks 2–4 need Knock config: *"Could you create a wizard for me…"* (the benefit of a model-invoked skill) → `scripts/prototype-knock-wizard.sh` creates the `discussion-reply` and `new-enrollment` workflows (save **and Commit to Development**).
- The wizard's preference-centre stage was confusing, so Matt pasted the stage back to the agent. **Workaround:** Cadence writes `enrollment: off` when syncing an instructor to Knock, so there's no Knock default to configure. *"All the frustration… is good validation of whether Knock is the right product."*
- Prototype code takes shortcuts (`.catch(() => null)`). Fine here, but code review would flag it.
- A **"does it behave right"** prototype: a messy UI full of buttons to try to break it. Bugs reported back in plain words. Learned that **seen ≠ read** in Knock (only read dims an item).
- About 107k tokens. *"Let's save our learnings back to the map."* Resolution: **"Knock passes. We commit to it."** Plus pitfalls for later tickets:
  - a workflow's category exists only once the workflow is **committed**; triggering an uncommitted one → 404
  - seen isn't read (`unread_count` unchanged)
  - `users.setPreferences` **replaces** the whole set, so merge first
- This is an agile **spike**: do the hard yards now so implementation is easy.

Prev: [06](06-task-ticket.md) · Next: [08 Finish The Map](08-finish-the-map.md)

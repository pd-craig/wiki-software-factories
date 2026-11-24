# Software Factory 1·05 — Your First Implementer (exercise + solution)

> Sources: [lecture](../../raw/lessons/07-software-factory-part-one/05%20-%20Your%20First%20Implementer%20-%20Lecture.md) · [solution](../../raw/lessons/07-software-factory-part-one/05%20-%20Your%20First%20Implementer%20-%20Solution.md) · checkpoint `add-factory-workflows`

**Exercise:** push local `main` to your fork (`git push`, or `--force-with-lease` if histories diverged). As Emma Wilson, use the DevUI **Send feedback** button to file a vague, user-style issue (*"Lesson notes look like garbage… amateurish… Maybe it could be more integrated with the bit at the bottom."*). Create the labels (`gh label create "agent:implement" …` etc.: blue/purple triggers, amber status, red `agent:blocked`, pink `needs-a-human`). Add `agent:implement` and **watch the run as it happens**.

> 🛑 Try it first.

## Solution
- The label flips to `agent:in-progress` (visible status across many issues).
- `agent-implement.yml` steps: transition labels → Node 22 → deps → install Claude Code → migrate + seed DB → **read the ticket** → **build the ticket** (`npx tsx .sandcastle/agent-workflows/implement/implement.ts`) → push → draft PR.
- `implement.ts`: `sandcastle.run({ name: "implement", agent: claudeAgent(), sandbox: noSandbox(), logging: { type: "stdout" }, promptFile: …/prompt.md })`.
- Key prompt rules: commit on the current branch; **when the hook rejects, fix the work, with no `--no-verify` and no edits to `.husky/`, `scripts/pre-commit.sh` or `core.hooksPath`**; finish with ≥1 commit and a clean tree (the workflow pushes and opens the PR); **leave `.github/` untouched**; *"When the change shows in the UI, save a before and an after screenshot as PNGs in /tmp/evidence/"*, which the workflow uploads for the PR.
- In the trace: browser screenshots, the token-limit hook forcing splits, `npm run test:mutation` all killed, the route cut to ~4,100 tokens, then a final browser pass. *"Sometimes I catch the agent being far more thorough than I would have been."* That's how confidence grows.
- Result: an issue comment linking the run, a PR with show-me summary, **before/after screenshots** (notes merged into the Questions & Discussion card, char counter, "Saved six minutes ago"), tests, **two-way door, blast radius: lesson page**. 22 files changed, including a new `app/modules/lesson-viewer/` (a "deep module" with no tests…).

Prev: [04](04-running-your-own-coding-agent.md) · Next: [06 Splitting Build From Review](06-splitting-build-from-review.md)

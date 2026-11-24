# Review 06 — Why Retro

> Source: [lecture](../../raw/lessons/04-review/06%20-%20Why%20Retro.md) · `npm run cherry-pick add-retro-skill` (cherry-pick, so the PR work is kept)

The third lens on human review: **improve the system that created the code**, not just the code. Look for patterns to warn the agent about next time. ***You should never have to leave the same comment twice.*** Human review feeds **automated review** (LLM-as-judge) and **automated checks** (deterministic).

**`/retro`**: *"You are suggesting improvements to the coding agent's **environment** to improve future runs."*

| Category | Looks at |
|---|---|
| Coding standards | Candidate rules for `CODING_STANDARDS.md` |
| Global `AGENTS.md` | What to prune |
| Tool economy | Custom tooling that could be streamlined |
| Automated checks | Checks that could catch the mistake |
| Navigation | How easily the agent found files; whether a pointer would help |

Works on one session or many (`/retro look at my last 25 sessions…`), because harnesses store session transcripts locally. **Agents suffer in silence**; regular retros reveal how poor their environment is.

Prev: [05](05-testing-out-the-code-review-skill.md) · Next: [07 Trying Out Retro](07-trying-out-retro.md)

# Review 02 — The PR Skill

> Source: [lecture](../../raw/lessons/04-review/02%20-%20The%20PR%20Skill.md) · checkpoints `ship-in-app-notifications` → `add-pr-skill`

Goals for human review: **speed** (understand a PR fast) and **priority** (not every PR deserves the same attention).

Agents write **terrible PR descriptions** that put you off reviewing. The fix came from **`show-me`** (Dex Horthy, HumanLayer): skip preamble, brief prose, **visual pseudocode explainers** (UI, file responsibilities, component interaction, Mermaid over time, diffs of component/file-layout/call-tree changes). You understand *why* before reading code.

**`/pr` skill** (description: *"Use when writing a PR body."*) is a template:
```md
## Summary
<diagram, diff-sketch, or tree>
## Evidence
- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>
## Merge Danger
**Door:** <one-way or two-way>
**Blast Radius:** <one-word description>
```
- **Evidence**: *before* proves it was broken; *after* proves it works. Screenshots are **S-tier** (visual changes); execution output and the exact failing→passing test are **A-tier**. It saves you checking out the branch.
- **Door** (from AWS): **two-way** = can merge and unmerge; **one-way** = something irreversible happens (data loss, cost, security, an email to 50,000 people, a breaking public-library change).
- **Blast radius**: how bad if it goes wrong. It's independent of the door.

| Door | Blast | Attention |
|---|---|---|
| Two-way | small | lowest; maybe no human review (review on `main`) |
| Two-way | large | bad but walk-back-able |
| One-way | large | **review very closely** |

Depends on the project: personal software is ~95% two-way doors; medical/finance has many one-way doors. Skipping human review only works once automated checks and review are solid.

Prev: [01](01-the-three-kinds-of-review.md) · Next: [03 Running The PR Skill](03-running-the-pr-skill.md)

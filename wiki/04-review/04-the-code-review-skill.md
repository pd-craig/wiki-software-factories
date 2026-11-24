# Review 04 — The /code-review Skill

> Source: [lecture](../../raw/lessons/04-review/04%20-%20The%20code-review%20Skill.md)

Most teams **under-use automated review**: it's token-efficient and saves human time. Pipeline: checks → automated review → human review, with quality rising each step.

**Why not just get the implementer right first time?** `/implement` has to **explore, implement and debug**. A reviewer with a cleared context starts *at* the diff: no searching, no exploring, few files to change. So you can **load it with instructions** (tweak this, find these patterns, remove or report them). `/code-review` runs as a **sub-agent** (a fresh context) called from the implementing session.

**Where the rules go:** step 3 of `/code-review` *"identifies the standards sources"*: `CODING_STANDARDS.md`, `CONTRIBUTING.md`… Cadence's starting rules:
1. No `any`, no `!` (stop the model cheating on TypeScript)
2. **Fail with a thrown response, not a return value** (`if (!course) throw data("Course not found", { status: 404 });`)
3. Parse untrusted input with a schema

**`CODING_STANDARDS.md` vs `AGENTS.md`:** Matt doesn't mind *hiding* standards from the implementer. Let it rough-draft, then the reviewer polishes.

| Skill | Job |
|---|---|
| `/implement` | Make it work |
| `/code-review` | Make it good |

Prev: [03](03-running-the-pr-skill.md) · Next: [05 Testing Out The Code Review Skill](05-testing-out-the-code-review-skill.md)

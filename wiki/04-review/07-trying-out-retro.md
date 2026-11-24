# Review 07 — Trying Out Retro (exercise + solution)

> Sources: [lecture](../../raw/lessons/04-review/07%20-%20Trying%20Out%20Retro%20-%20Lecture.md) · [solution](../../raw/lessons/04-review/07%20-%20Trying%20Out%20Retro%20-%20Solution.md) · `add-retro-skill` → `coding-standards-comment-drift-rule`

A fix only fixes things once; the **habit** remains. **Exercise:** do a brief human review of PR #34 focused on **process**: leave line comments that describe a **pattern or rule** (delete ones about one implementation detail; ask `/teach` if lost). Then:
```
/retro all the sessions that went into creating #<pr>. Grab all the PR comments too.
```

> 🛑 Try it first.

## Matt's rule-shaped comments
- Sidebar label **"Saved"** isn't a glossary term. **UI must use glossary terms** (Bookmarks/Notes).
- `TestDb` type should live somewhere shared.
- Tests set up via raw `db.insert(...)`. **Arrange tests through the module's own functions**, so swapping DB access doesn't break tests.
- A JSDoc that restates a simple function: comments drift, so **make the code obvious instead**.
- Distinguish **Markdown vs plain text** in the type system (**branded types**).

## The retro
- Loads `/writing-for-agents` first (how to judge skills, AGENTS.md, repo rules). Found all **6 sessions** behind the PR, including `/code-review`'s sub-agents, plus the PR comments. **Token-hungry**: for many sessions, batch across 4–5 sub-agents.
- **Don't let retro apply its own fixes unreviewed**: it can loop, endlessly "improving" into a worse state. Some items are wrong or overblown. Item 1 (rerun standards review after fixes, inside `/code-review`) was declined as "too hardcore".
- Item 2: **preferences weren't written down, and the existing code taught the opposite**. Banner-comment headers in server modules were copied (the fix commit *added* 32 comment lines). Suggested rules:
```md
## Let the code explain itself
Name and extract until a comment is unnecessary. A comment earns its place
only for a *why* the code cannot express.

## Arrange tests through the module under test
Test setup calls the module's own functions. When the function you need
doesn't exist, add it to the module rather than inserting rows directly.
```
  Matt: if code can't express the *why*, you probably want an **ADR**, not a comment.
- Also **delete the banner comments** from the five modules. Update the code, not just the rules, or **the implementer keeps imitating bad examples** and the reviewer keeps flagging them.
- Applied: #2, #5 (shared `TestDb` in `~/test/setup`), #6 (branded `Markdown` / `PlainText`, with schema columns typed via `.$type<Markdown>()`).

**Why it matters:** retro makes human review worth doing: each review powers up the automated review. Also run it on a session that produced a bug.

Prev: [06](06-why-retro.md) · [Section overview](README.md) · Next section: [Codebase Design](../05-codebase-design/README.md)

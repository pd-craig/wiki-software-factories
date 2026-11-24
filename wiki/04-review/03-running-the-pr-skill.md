# Review 03 — Running The PR Skill (exercise + solution)

> Sources: [lecture](../../raw/lessons/04-review/03%20-%20Running%20The%20PR%20Skill%20-%20Lecture.md) · [solution](../../raw/lessons/04-review/03%20-%20Running%20The%20PR%20Skill%20-%20Solution.md) · checkpoint `seed-bookmarks-notes-diff`

**Exercise:** `npm run create-pr` makes a draft PR (base branch + PR branch) from one big commit, *Add bookmarks and notes in one diff*. Ask: *"Take PR number <n> and write a PR body for it based on what's in the diff."* Can you follow the change without reading every file? Is the evidence convincing? Which door? How would you tailor the skill?

> 🛑 Try it first.

**Solution** (PR #34):
- The agent **loaded `/pr` by itself** and ran typecheck + tests for evidence.
- Summary = a JSX-style diff sketch: `<BookmarkToggle>`, `<LessonNote>`, Sidebar **Saved → /saved** (Students only), a Saved page, an instructor **Student notes** roster, new `bookmarks`/`notes` tables. It said **Students, not learners**, because `/pr` reads the glossary.
- **Evidence weak, and it said so**: typecheck and tests pass, but *no tests cover bookmarks or notes*.
- **Merge danger: one-way door** (migration `0012` adds tables; rolling back orphans tables or deletes what students wrote). **Blast radius: privacy**: the glossary says a Note is private, yet instructors see every student's notes.
- Other risks: **N+1** on `/saved` (~3 queries per row); FKs `ON DELETE no action` block deleting lessons/users.
- **Conclusion:** one-way, so it needs human review, but it's clearly low quality. **Run automated review first** before spending human energy.

Prev: [02](02-the-pr-skill.md) · Next: [04 The /code-review Skill](04-the-code-review-skill.md)

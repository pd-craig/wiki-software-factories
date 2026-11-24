# Review 05 — Testing Out The Code Review Skill (exercise + solution)

> Sources: [lecture](../../raw/lessons/04-review/05%20-%20Testing%20Out%20The%20Code%20Review%20Skill%20-%20Lecture.md) · [solution](../../raw/lessons/04-review/05%20-%20Testing%20Out%20The%20Code%20Review%20Skill%20-%20Solution.md) · `seed-bookmarks-notes-diff` → `merge-bookmarks-notes-review-fix`

**Key idea:** automated review should **fix what it finds** and only pass up what it's unsure about. Comments alone slow the human down.

**Exercise:** put the spec in an issue (`gh issue create --title "Bookmarks and Notes" --body "$(gh gist view ab4bc7adcc8a473054fdd9221d20359f --raw --filename bookmarks-and-notes.md)"`), then in a fresh session:
```
/code-review PR #<pr> And fix what you find. The original spec is issue number <issue>.
```
Three parts: the right PR, **fix it**, **the spec**. It's a two-axis review: standards + spec.

> 🛑 Try it first.

## Solution
Fixed point = `main`; **standards** and **spec** reviews run as background agents, then it starts fixing straight away: *"make it good" mode, not deferring to us.*

| Report | Findings |
|---|---|
| Standards (hard) | Missing lesson **returned** an error instead of throwing · "learner" vs glossary **Student** · Notes shown to Instructors, contradicting the glossary's *private* · ~12 comments contradicting adjacent code |
| Standards (judgement calls) | Duplication in `saved.tsx` · N+1 on `/saved` · logic in route files with no tests · **data clumps** (`{ body; updatedAt }` declared twice). Built-in smells from Fowler's *Refactoring*, so it works even without a CODING_STANDARDS.md |
| Spec: missing | Note's last-edited time not shown; note box under content instead of under the video |
| Spec: not asked for | Instructor "Student notes" section |
| Spec: wrong | Cap 5000 not **2000**; **no content-access check**, so any signed-in user could bookmark or note any lesson |

Result: new modules + tests; actions call `requireContentAccess`. Matt said fix all the judgement calls, agreed on empty-note handling, asked to **update the PR description** (it pulled in `/pr` again) and discussed the FKs (recommendation: leave them). *"Push to the PR yourself."* Code review is also a good moment to spot **follow-up issues**.

The updated body has `saveNote` pseudocode (trim → refuse empty → refuse >2000 → upsert), executed-test evidence, still a **one-way door**, but a much smaller privacy blast radius: no Instructor or Admin view reads Note bodies.

Prev: [04](04-the-code-review-skill.md) · Next: [06 Why Retro](06-why-retro.md)

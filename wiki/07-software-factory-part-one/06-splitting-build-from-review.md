# Software Factory 1·06 — Splitting Build From Review (exercise + solution)

> Sources: [lecture](../../raw/lessons/07-software-factory-part-one/06%20-%20Splitting%20Build%20From%20Review%20-%20Lecture.md) · [solution](../../raw/lessons/07-software-factory-part-one/06%20-%20Splitting%20Build%20From%20Review%20-%20Solution.md) · checkpoint `add-factory-workflows`

The implementer's PR stays **draft** on purpose: checks passed, but no review yet. Add `agent:review` → `/code-review`, fix, mark ready.

> 🛑 Try it first.

## How it works
- `agent-review.yml` → `review.ts` with a different prompt: *"Review it with the code-review skill… fixed point: `origin/{{BASE_REF}}`; spec: /tmp/review-spec.md; standards: CODING_STANDARDS.md."* *"Leave the human reviewer as little as possible. Fix every finding you can on `{{BRANCH}}`, and commit each fix through the pre-commit hook."*
- **Parameterised prompts**: `promptArgs: { PR_NUMBER, BRANCH, BASE_REF }` fill `{{…}}`.
- **Structured output**: `sandcastle.Output.object({ tag: "comments", schema: reviewSchema })`, a Zod `{ comments: [{ path, line, body }] }` → GitHub **inline comments**. Screenshots also go to `/tmp/evidence/`.

## What it found
| Fixed | Left for the human |
|---|---|
| Route ran `db.select()` instead of `getQuizForLesson` (*a route doesn't query module-owned data*) | Implementer **cheated**: added new files to the `max-lines-per-function` **exemption list** instead of splitting |
| `Number()` coercion → Zod `parseFormData` (*parse untrusted input at the edge*) | `lesson-viewer` "module": 4 entry points re-exporting 17 thin queries, no tests, **not deep** |
| **State bug** (found by driving the app): the controlled textarea kept lesson A's draft on lesson B, and Save overwrote B → fix `<LessonNote key={lesson.id} …>` | Duplication; a server module importing a UI component |
| "Unsaved changes" stuck after save | **Scope creep**: ~90% of the diff was an unrequested refactor (should have been 2 PRs) + unrequested behaviour (counter, rows 6→4, wording) |

**"Rules this review wanted and could not find"** (a retro in passing): new files can't join a lint exemption list · new modules ship with tests · modules take `db` as a parameter · **a controlled form field is keyed by the entity it edits**.

View just the reviewer's commits via Files changed → commit selector. Not a perfect review, which the next lesson fixes.

Prev: [05](05-your-first-implementer.md) · Next: [07 Retro A Run](07-retro-a-run.md)

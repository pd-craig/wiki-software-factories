# Codebase Design 08 — /implement-spec For Refactors

> Source: [lecture](../../raw/lessons/05-codebase-design/08%20-%20implement-spec%20For%20Refactors.md) · `wire-deep-module-boundary` → `add-country-lock-terms` (glossary + ADR-0013) → `spec-to-shipped-fix` · for completionists

## Finishing the grilling
- Q1 fix the access bugs in this work: **yes**. Q2 one module, **two entry points** (it all belongs together).
- Q4 name "owning instructor or platform admin" a *course steward*? **No term; name the capabilities** (can manage, can moderate). *Don't add terms you don't need.*
- Q5 return a decision rather than throw. Q6/7/8 more **bugs**: seat claims blocked on a licence/student country mismatch (accidental); seat-claimed students only checked at claim time; Platform Admins shut out of some things.
- Q9 "viewer"? → **Person** (the glossary already used it informally).
- Q12 → **Purchasing-Power Price** + **Country Lock**. *"Agents are really good at brainstorming domain terminology."* Trimmed the entry to stay implementation-free:
```md
**Country Lock**:
The rule that a Purchase made at a Purchasing-Power Price only works from the country it was bought in.
_Avoid_: PPP block, geo-block, region lock
```
- **Design it twice** (Ousterhout): just tokens now. Three sub-agent designs: **A** flexibility (`coursePermissions.require(person, {slug}, "lesson.complete")`), **B** minimal (`demand(courseCapabilities.of(...), "manage")`), **C** common caller (`requireCapability(request, "manage", {courseId})`). Picked the recommended **B+C hybrid**; worth it for a function called in nearly every route.
- Pseudocode surfaced new decisions, so more grilling. New language pays off: *"a country-locked student"*. **ADR**: a Team Licence's Country Lock applies only when a Seat is claimed (non-obvious).

## Spec → tickets → implement
- `/to-spec` **asks which seams to test at**; accept them. Glossary + ADR → commit to `main` (or a PR if your team wants to discuss).
- `/to-tickets`: **11 tickets** in a DAG. Be generous with tickets for refactors.
- `/clear` → `/implement-spec #36` → branch `spec-36-permissions`, `npm run check` green with **644 tests**.

## Result: `app/modules/permissions`
```ts
export const people = createPeople(db);  // getPerson, requirePerson, requirePlatformAdmin, requireInstructorOrPlatformAdmin
export const coursePermissions = createCoursePermissions(db);  // decide, getCourseDecisions, requireCapability
const { course } = await coursePermissions.requireCapability(request, "manage", { courseId, lessonId });
expect(permissions.decide(owningInstructor(), { courseId })).toMatchObject({
  found: true, view: { allowed: true }, take: { allowed: false, reason: { kind: "not-enrolled" } }, manage: { allowed: true } });
```
The DB injected at construction is a built-in seam. Enforced boundaries + high leverage = more token-efficient agents, honest tests, **fewer tautological tests, permanently**. Keep improving the codebase alongside feature work.

Prev: [07](07-improve-codebase-architecture.md) · [Section overview](README.md) · Next section: [Feedback Loops](../06-feedback-loops/README.md)

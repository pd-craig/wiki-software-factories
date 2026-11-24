# Codebase Design 07 — The /improve-codebase-architecture Skill (exercise + solution)

> Sources: [lecture](../../raw/lessons/05-codebase-design/07%20-%20The%20improve-codebase-architecture%20Skill%20-%20Lecture.md) · [solution](../../raw/lessons/05-codebase-design/07%20-%20The%20improve-codebase-architecture%20Skill%20-%20Solution.md) · checkpoint `wire-deep-module-boundary` · no code changes

Design improvements are hard to *see* in raw text. The user-invoked skill:
1. loads `/codebase-design` (shared vocabulary)
2. explores: scopes before it scans, finds hotspots, reads the glossary
3. presents candidates as an **HTML report** (before/after visuals)
4. grills you (`/grilling`)
5. names things (`/domain-modeling`): merging modules means naming them

Normally run it **with no prompt** on any codebase. Here it's targeted: *"/improve-codebase-architecture I think our access.server.ts file is getting a little bit out of control and is a good candidate for deepening."* Proposed modules should live in `app/modules/`.

> 🛑 Try it first.

## The report: "Deepening Course Access"
Stats: **4** routes import `access.server` · **~25** re-implement access · **15** copies of `getUserById` · **0** tests.

| # | Candidate | Verdict |
|---|---|---|
| 1 | One deep module answering **"may they?"** (per-course access), DB injected like instructor-analytics. *Locality:* delete 9 copied checks. *Leverage:* 1 interface, 15 call sites. Also fixes the lesson route sending lesson bodies to people who can't view them | Top pick |
| 2 | Split **"who is asking"** (request → viewer, one place for all 401s; today there are 18 throws with 4 wordings) from **"what may they do"** | Very good |
| 3 | **Name and unify the purchase-country (PPP) rule**: no glossary term; 3 sites with different logic for unknown countries | Worth it, and it improves the glossary |
| 4 | One definition of Team Admin | Skipped (self-marked speculative) |

*"I'd like to explore one, two, and three."* → grilling → then spec/tickets/implement. **Refactors are token-hungry, so default to spec + tickets.**

Prev: [06](06-enforcing-module-boundaries.md) · Next: [08 /implement-spec For Refactors](08-implement-spec-for-refactors.md)

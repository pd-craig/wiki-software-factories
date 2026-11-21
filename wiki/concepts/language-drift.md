# Language drift & invented names

Two ways language goes wrong in an agent-built codebase.

## Invented names (agent → you)
The agent coins compact, unexplained terms (*"entitlement lease", "cancellation gate"*). **Cause:** token efficiency. A dense name can be reused without re-explaining. **Cost:** you can't follow it, and the names may leak into code.
**Fix:** a glossary the agent must use. When a term isn't in it, the agent asks or proposes one, and you accept or reject it.

## Drift (one concept, many names)
Cadence before lesson 02: **Cancel** (button) / **Reversal** (email) / **Chargeback** (settings), and in code `getCancellationOffer` / `buildReversalEmail` / `pendingChargebacks`. Later: **coupon** / **seat** / **team licence**; **learner** / **student**; **place on a course** / **enrollment**.

**How to spot it**
- `grep` for every synonym; the `_Avoid_` lines in the glossary are your grep list.
- A sentence that's hard to say out loud ("the team approves…" when "team" means Team Licence).
- The same rule implemented twice (the 50% check on the page but not the server action).
- Counting occurrences settles ties (learner 8 vs student 180).

**Drift hides bugs.** In lesson 02 the refund *amount* differed by code path; in lesson 04 refunds attached to the wrong purchase. Both came out of settling definitions.

**See also:** [Ubiquitous language](ubiquitous-language.md) · [Scenario testing](scenario-testing.md)

# Software Factory 2·06 — The Morning Rebase (design exercise)

> Sources: [lecture](../../raw/lessons/08-software-factory-part-two/06%20-%20The%20Morning%20Rebase%20-%20Lecture.md) · [solution](../../raw/lessons/08-software-factory-part-two/06%20-%20The%20Morning%20Rebase%20-%20Solution.md) · [board](https://www.tldraw.com/p/H1qN_Q3Tov1uSuWLRg3Nq) · [finished](https://www.tldraw.com/p/Y_-kF2v3VMVvujXYZwKmj)

**Auto-Rebase:** once a day (midnight), rebase all open PRs on their bases so mornings start conflict-free. Consider **determinism** (try without an agent), conflicts, superseded PRs, and work per runner (100 PRs?).

> 🛑 Draw it first.

## Solution
1. Orchestrator at **midnight** (quiet CI, one timezone) fetches PRs **out of date with their base** (filter in the orchestrator).
2. **One runner per PR** (runners are cheap; you need the code anyway to verify a rebase).
3. Runner: **rebase via a script first, no agent**. It often just works (GitHub out of sync) → `git push --force-with-lease` (lands only if nobody pushed since) → done with **zero tokens**.
4. **Conflicts → spin up an agent** to resolve → force-with-lease push.
5. **Can't resolve, or superseded by `main`** → create a **tracker issue** for a human **and label the PR blocked**; the orchestrator **skips blocked PRs** next time.
6. **Second trigger:** a label on a PR runs it on demand (e.g. after a merge causes a conflict).

**Knobs:** loop frequency or start conditions (when N PRs are stale); fetch limits.

**Lessons:** multiple triggers · filter in the orchestrator · branching logic · ***determinism first: "If you have the option for determinism, take it"*** · an error path that ends with a human · **keep tracker and git host state in sync** (Linear vs GitLab drift is frustrating).

Prev: [05](05-the-ratchet.md) · Next: [07 The Slow-Query Monitor](07-the-slow-query-monitor.md)

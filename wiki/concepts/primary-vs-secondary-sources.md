# Primary vs secondary sources

| | Primary | Secondary |
|---|---|---|
| What | The codebase (what actually executes) | Specs, docs, READMEs, ADRs, glossary |
| Size | Large | Small |
| Truth | True by definition | Can go stale and mislead the agent |

**Rule:** secondary docs in a repo should only fill gaps the code **can't** answer:
- **Glossary** → what words mean, so you can navigate the code.
- **ADRs** → why, and what was rejected.

Neither is a source of truth for *what the code does*. If an ADR and the code disagree, the code is what happens. Then decide whether the ADR or the code is wrong.

Stale-detail example: glossary said "under two hours watched", code had `REFUND_WATCH_LIMIT_SECONDS = 60 * 60`. A number was copied into a secondary source and went stale.

**See also:** [ADR](adr.md) · [Glossary](glossary.md)

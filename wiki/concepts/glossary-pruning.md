# Glossary pruning

Agents add things to markdown files until they're cluttered. Real glossaries can reach thousands of lines of sediment. Pruning is an ongoing skill. *"An art, not a science."*

## Rules (distilled from lessons 04–05)
| Cut it if… | Examples |
|---|---|
| It's an **implementation detail** (it changes with refactors) | `refunds` table, `refunded_at`, `resolved_by_user_id`, `RefundRequestCard` |
| It's a **general programming term** | Button, Component, `cwd`, Loader |
| It's **not ubiquitous** (only devs say it) | Slug (unless the UI makes users deal with slugs) |
| It's **fuzzy or obvious** | Access |
| It's an **ugly coinage** the agent invented | Void Seat |

| Keep / fix it if… | Examples |
|---|---|
| Users see it in the UI | Lapsed (roster badge) |
| Other definitions lean on it but it's undefined | learner/Student, used in 8 definitions |
| A phrase can become one word | "place on a course" → **Enrollment** |
| It holds a **number** | Watch Limit: keep the concept, **drop the number** |

## Process
1. Ask the agent to prune via `/grill-with-docs`. Keep the prompt simple.
2. Don't accept the first pass; make it state the rule behind each cut.
3. Break ties with data: count occurrences in code.
4. **Propagate**: update ADR text, ADR filenames, code comments, identifiers.
5. Trust your taste. Rejecting a term is a valid answer.

**See also:** [Glossary](glossary.md) · [Lesson 05](../02-domain-language/05-pruning-the-glossary.md) · [ADR pruning](../02-domain-language/06-pruning-adrs.md)

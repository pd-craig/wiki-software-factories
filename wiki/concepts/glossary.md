# GLOSSARY.md

The shared vocabulary between you and the agent. **A glossary and nothing else**: not a spec, not a scratch pad, not a place for implementation decisions. Source: [GLOSSARY-FORMAT.md](../../raw/skills/domain-modeling-GLOSSARY-FORMAT.md).

## Format
```md
# {Context Name}

{One or two sentences: what this context is and why it exists.}

## Language

### {Optional group}

**Term**:
One or two sentences: what it IS, not what it does.
_Avoid_: synonym, other synonym
```

## Rules
- **Be opinionated.** Pick one word; list the losers under `_Avoid_`.
- **Tight definitions.** 1–2 sentences.
- **Only project-specific terms.** Ask: is this unique to this context, or a general programming concept? Only the former.
- **Totally devoid of implementation details**: no tables, columns, components, or magic numbers.
- **Group** under subheadings when clusters emerge (Cadence: People / Enrollment / Purchases / Refunds).
- **Create lazily**: only when the first term is resolved.
- **Update inline** during grilling, not batched at the end.

## Single vs multi-context
- Most repos: one root `GLOSSARY.md`.
- Multiple bounded contexts: root `GLOSSARY-MAP.md` lists each context's glossary + relationships (e.g. "Ordering emits `OrderPlaced`; Fulfillment consumes it"). Context-specific ADRs live beside each one.

## One word, two meanings? (lesson 07)
- A few clashes → **prefix**: Quiz Question vs Discussion Question, Platform Admin vs Team Admin.
- Prefixing everywhere → you have two **bounded contexts** (e.g. Product vs Finance meanings of "Refund"). Split into a `GLOSSARY-MAP.md` + one glossary per context.

## Where words come from, and who owns them (lesson 07)
- The best terms come from **users**. Mine their words.
- Start with no glossary; add only what the current work needs; it's never finished.
- Land glossary changes **and code renames before the spec**.
- **A human owns it.** An agent left alone invents terms and splits the language.

## Good entry patterns (from Cadence)
- **Split overloaded words**: Refund Request (ask) vs Refund (money); Open Refund Request vs Pending Refund.
- **State variants as their own terms**: Open / Approved / Declined Refund Request; Pending / Issued / Failed Refund; Claimed / Unclaimed Seat.
- **Encode rules that are domain truth, not numbers**: "A Refund is always the full amount they paid." ✔ vs "under two hours watched" ✘.
- **Disambiguate roles**: Platform Admin vs Team Admin, `_Avoid_: Admin (on its own)`.

**See also:** [Glossary pruning](glossary-pruning.md) · [Glossary evolution in Cadence](../cadence/glossary-evolution.md)

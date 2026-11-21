# Cheat sheet: Domain Language

**Core idea:** one name per concept, everywhere (talk, UI, code). The glossary is the contract between you and the agent.

**`/grill-with-docs`** = `/grilling` + `/domain-modeling`
- Grilling: rounds over the **frontier**; numbered Qs + recommended answers; "yes" accepts; agent finds facts, you decide; done when frontier empty.
- Domain modeling: challenge terms · sharpen fuzzy words · scenarios · cross-check code · update glossary **inline** · ADRs **sparingly**.

**GLOSSARY.md entry**
```md
**Term**:
What it IS, in 1–2 sentences.
_Avoid_: synonym, synonym
```
✘ tables/columns/components ✘ general programming terms ✘ numbers ✘ fuzzy words ✘ ugly coinages
✔ UI-visible concepts ✔ state variants as terms ✔ role disambiguation ✔ domain-truth rules

**ADR**: `docs/adr/NNNN-slug.md`, 1–3 sentences; + Considered Options / Consequences only if valuable.
Offer only if **hard to reverse ∧ surprising ∧ real trade-off**.

**Signals**
| You notice… | Do |
|---|---|
| Agent uses words not in the glossary | Ask what it means; accept or reject the term |
| A sentence is hard to say | Scenario testing |
| A word means two things | Split into two terms |
| 50/50 between two words | Count occurrences in the code |
| Agent says "no ADRs needed" | Apply the criteria yourself |
| Decision reversed | New ADR; old path → Considered Options |
| Glossary/ADR changed | Propagate: identifiers, comments, ADR filenames, UI copy |

**Quotes**
- "Code is like the answer with all of the working rubbed out."
- "The moment you figure out the right name for the thing you're building, you've basically built the thing."
- "Give an agent a markdown file and it will eventually fill it with garbage."
- "Building a glossary is an art, not a science."

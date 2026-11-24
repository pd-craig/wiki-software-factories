# /grill-with-docs (= grilling + domain-modeling)

The entire skill: *"Call the Skill tool twice, for 'grilling' and 'domain-modeling'."* `disable-model-invocation: true`, so only you can trigger it. Sources: [grill-with-docs](../../raw/skills/grill-with-docs-SKILL.md), [domain-modeling](../../raw/skills/domain-modeling-SKILL.md).

Layering skills like this keeps each one small. Every other skill reads `GLOSSARY.md` as a "one-line habit"; **domain-modeling** is for when you're *changing* the model.

## Domain-modeling behaviours during a session
| Behaviour | Example prompt it produces |
|---|---|
| **Challenge against the glossary** | "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?" |
| **Sharpen fuzzy language** | "You're saying 'account': do you mean the Customer or the User?" |
| **Discuss concrete scenarios** | Invents edge cases to force precise boundaries → [Scenario testing](scenario-testing.md) |
| **Cross-reference with code** | "Your code cancels entire Orders, but you said partial cancellation is possible. Which is right?" |
| **Update GLOSSARY.md inline** | As soon as a term resolves, not batched |
| **Offer ADRs sparingly** | Only when all three criteria hold → [ADR](adr.md) |

## File layout it maintains
```
/GLOSSARY.md            (or GLOSSARY-MAP.md for multi-context repos)
/docs/adr/0001-*.md
```
Both created lazily.

## Tips from the course
- Use existing glossary terms in your prompt; it makes the grilling sharper.
- State scope explicitly ("what happens to the money afterwards is out of scope").
- Expect the agent to find **bugs** while reading code to check language (50% rule not enforced; wrong purchase refunded).

**See also:** [Grilling](grilling.md) · [Lesson 02](../02-domain-language/02-using-grill-with-docs.md)

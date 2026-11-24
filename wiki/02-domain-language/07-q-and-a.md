# Lesson 07 — Q&A: Domain Language

> Source: [lecture](../../raw/lessons/02-domain-language/07%20-%20Q&A.md)

## Is one glossary always enough?
- **Prefix the entity** when one word means two things: Cadence has quiz questions *and* lesson discussion questions → always **Quiz Question** / **Discussion Question**, never bare "question" (like Platform Admin / Team Admin).
- When you're prefixing everything, you probably have **two conversations**: two **bounded contexts** (DDD). Example: Product says "Refund" for request + outcome; Finance has a deeper model that separates refund from chargeback. *Both are right.*
- `/domain-modeling` handles it: one root `GLOSSARY.md`, **or** a `GLOSSARY-MAP.md` pointing to a glossary per context. ADRs can be global or per-context.
- **Rule:** split when two bounded contexts are trying to fit into one glossary. → [Glossary](../concepts/glossary.md)

## When do glossary changes ship?
In the loop **grill → spec → tickets → implement → review**: land the glossary change **and the code rename** as soon as the decision is made, **before the spec**. Then the spec and tickets point at already-renamed files, and implementation starts on a codebase that already speaks the new language.

## How do you pick good words?
**The best domain language comes from your users.** Listen and mine their words, especially early on. A product that matches how users think is easy to use *and* easy to work on.

## Do you need a glossary first?
No. Start with none and build it up. It's never finished. **Go slowly**: only add entries you need for what you're building; rushing produces poor entries you'll prune later.

## Can an agent own the glossary?
*"The fastest way to turn your glossary into an absolute dumpster fire."* The team is humans **and** agents; an unsupervised agent invents terms the humans don't use, and the language splits. **Glossary work is one of the highest-value things a human can do for a codebase.**

## Quiz (from the lesson)
1. Product and Finance define "Refund" incompatibly, and both are right. → **Separate glossaries + `GLOSSARY-MAP.md`.** Not picking one, not prefixing everything, not letting an agent merge them.
2. When to land a rename? → **Before writing the spec.**
3. Agent maintains the glossary with no review. Problem? → **It invents terms the team doesn't use, splitting the language.**

## Further reading
Eric Evans, *Domain-Driven Design* ("the blue book") · Vaughn Vernon, *Implementing Domain-Driven Design*.

Prev: [06](06-pruning-adrs.md) · Next section: [Wayfinder](../03-wayfinder/README.md)

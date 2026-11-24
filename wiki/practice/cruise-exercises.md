# Cruise exercises (no internet, no agent needed)

Practice offline, then run the real thing with an agent when you're back online.

## A. Re-do the course exercises cold
1. **Lesson 04 on paper.** Read only the [exercise half](../02-domain-language/04-writing-an-adr.md). Write the 8 questions *you* think the agent should ask, with your answers. Then compare with the solution table. Did you spot the "admin means two things" problem?
2. **Lesson 05 sort.** Copy the bloated "Other terms" list from [glossary v3](../cadence/glossary-evolution.md). Mark each keep/cut/fix with the rule that applies. Compare.
3. **Lesson 06 scoring.** Score ADRs 0005–0011 on the three criteria ([lesson 06](../02-domain-language/06-pruning-adrs.md)) before reading the answer.
4. **Scenario writing.** Invent S7–S9 for Cadence that the course didn't cover (e.g. a Team Admin leaves the company; a Student refunds, re-buys at a PPP price in another country; two Open requests on two Purchases of the same course). Does the v4 glossary answer them unambiguously? If not, which term is missing?

## B. Apply it to your own repos
The repos are on your laptop already: `~/Projects/chronus`, `~/Projects/omega`, `~/Projects/enoch`, `~/Projects/vereveil`.

5. **Drift hunt.** Pick one repo and one concept (e.g. chronus "note"/"entry"/"memo", or time "session"/"entry"/"log"). Find all the synonyms:
   ```bash
   grep -rniE 'entry|record|session|log' --include=*.ts src | wc -l   # per word
   ```
   Count each, like learner 8 vs student 180. Pick the winner.
6. **Write a v1 GLOSSARY.md** for that repo in the [format](../concepts/glossary.md): 8–15 terms, 1–2 sentences each, `_Avoid_` lines, no implementation details, no numbers.
7. **Prune your own draft** a day later with the [pruning rules](../concepts/glossary-pruning.md).
8. **Find 2–3 ADR-worthy decisions** already in that codebase (lock-in tech, deliberate deviations, invisible constraints). Write them in the 1–3 sentence format, and write down 3 decisions that *fail* the criteria and why.
9. **Prepare your grilling prompt.** Write the `/grill-with-docs` prompt you'll run when back online: name the feature, state what's out of scope, use your new glossary terms.

## C. Back online checklist
- [ ] Read the real lesson 02 lecture and update [lesson 02](../02-domain-language/02-using-grill-with-docs.md) (see [schema](../../schema/AGENTS.md)).
- [ ] Run your prepared `/grill-with-docs` prompt on the real repo.
- [ ] Compare your own Wayfinder map with [Matt's](../03-wayfinder/README.md) once you have run it.

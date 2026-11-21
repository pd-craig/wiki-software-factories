# Grilling (`/grilling`, `/grill-me`)

A relentless interview until you and the agent reach **shared understanding**. Source: [grilling SKILL.md](../../raw/skills/grilling-SKILL.md).

## Mechanics
- **Design tree**: every decision branches into decisions that hang off it.
- **Frontier**: every decision whose prerequisites are already settled, i.e. answerable *now* without guessing.
- **Rounds**: ask the *whole* frontier at once, numbered, each with a **recommended answer**. Word questions so **"yes" accepts the recommendation**. Wait for answers, recompute the frontier, repeat.
- A question that depends on another open question in the same round belongs in a **later** round.
- **Facts are the agent's job, decisions are yours.** It looks things up itself (via sub-agents with fresh context) and doesn't block on them; only downstream questions wait.
- **Done** when the frontier is empty. Don't act until the user confirms shared understanding.

## Round format
```
❓ **Q1** - **<title>**: <body, may include choices>

➡️ <recommended answer>

---

❓ **Q2** - ...
```

## Answering well (from the solutions)
- Answer by number: "Q3 agree", "Q7 whatever you fancy, I don't care".
- Push back: "take a second pass at the ADRs".
- Redirect when it gets gnarly: "Can we do some scenario testing?"
- Ask for data: "How often does learner occur in the codebase?"
- Change your mind when the data says so (learner → student).

`/grill-me` = grilling only. `/grill-with-docs` = grilling + domain modeling. → [/grill-with-docs](grill-with-docs.md)

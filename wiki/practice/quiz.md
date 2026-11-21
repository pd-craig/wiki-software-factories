# Self-test quiz

The four course quizzes (lessons 01 & 03), plus extra questions drawn from the solutions. Answers are folded; expand after you've committed to one.

## From the course

**1. You add a term to GLOSSARY.md. Where must it appear to be truly ubiquitous?**
a) GLOSSARY.md only · b) code identifiers only · c) team conversation, product UI and code · d) agent prompts only
<details><summary>Answer</summary>

**c.** A term that never reaches the UI or the identifiers has only gone part of the way.
</details>

**2. Why do agents invent their own names?**
a) match codebase conventions · b) compact names are token-efficient and reusable · c) random training-data pick · d) to sound authoritative
<details><summary>Answer</summary>

**b.** Dense names can be reused without re-explaining, but the user has no idea what they mean.
</details>

**3. A colleague wants an ADR for every new npm package. What's wrong?**
<details><summary>Answer</summary>

Most package choices fail **all three** criteria (hard to reverse, surprising, real trade-off). The folder fills with noise and the important decisions get buried.
</details>

**4. A junior treats the whole-days refund ADR as the definitive spec. Problem?**
<details><summary>Answer</summary>

ADRs are **secondary sources**. They can go stale. The code is the primary source of truth; the ADR only explains what the code can't.
</details>

## Extra

**5. What does `/grill-with-docs` actually contain?**
<details><summary>Answer</summary>

One instruction: call the `grilling` skill and the `domain-modeling` skill. `/grill-me` calls only `grilling`.
</details>

**6. In a grilling round, which questions get asked?**
<details><summary>Answer</summary>

The whole **frontier**: every decision whose prerequisites are already settled. Questions that depend on another open question wait for a later round. Each has a recommended answer, worded so "yes" accepts it.
</details>

**7. Who finds facts and who makes decisions during grilling?**
<details><summary>Answer</summary>

The agent finds facts (it dispatches sub-agents and doesn't block on them); the user makes the decisions.
</details>

**8. Refund Request vs Refund?**
<details><summary>Answer</summary>

The Refund Request is the **ask** (with a reason) and gets approved or declined. The Refund is the **money** returned after approval, always the full amount paid.
</details>

**9. A Refund fails to send. What's the state of the Refund Request?**
<details><summary>Answer</summary>

Still **Approved**. The decision hasn't changed, only the money movement failed (a Failed Refund).
</details>

**10. Why does a learner lose access at *approval*, not at request or at issue?**
<details><summary>Answer</summary>

At request: a declined buyer would have been locked out for nothing. At issue: a Failed Refund would leave them holding both the course and an approved request, and it ties access to money movement handled elsewhere. (ADR 0002)
</details>

**11. Glossary entry: "A Refund is only offered on a course with under two hours watched." What's wrong?**
<details><summary>Answer</summary>

It holds a number, which is an implementation detail. It went stale (code had one hour). Keep the concept (**Watch Limit**), drop the number.
</details>

**12. Learner or student?**
<details><summary>Answer</summary>

It was 50/50 on taste, so they counted: learner 8, student 180. The code already agreed on **Student**. Let the existing code break ties.
</details>

**13. Name three signals that it's time to run scenario testing.**
<details><summary>Answer</summary>

A sentence that's hard to understand or say; one word with two meanings ("team", "admin"); the code having several names for one thing (coupon/seat/team licence).
</details>

**14. The agent says none of the decisions need an ADR. What do you do?**
<details><summary>Answer</summary>

Check the criteria yourself. In lesson 04 the user pushed back ("take a second pass"), real money was involved, and four ADRs passed.
</details>

**15. A decision recorded in an ADR gets reversed. What happens to the ADR?**
<details><summary>Answer</summary>

Record the **new** decision (Cadence: delete 0008, add 0012) and keep the old approach under *Considered Options* ("We did this, and dropped it"). Alternatively mark it `superseded by ADR-NNNN`.
</details>

**16. Which decisions belong in the PRD, not an ADR?**
<details><summary>Answer</summary>

Easily reversible product rules: who has permission, flags vs hard blocks, whether decisions are final.
</details>

**17. Where should domain language be reinforced besides the glossary?**
<details><summary>Answer</summary>

UI copy, identifiers, **code comments**, ADR text **and ADR filenames**, email copy, DB enum values (`requested` → `open`).
</details>

**18. Product and Finance define "Refund" incompatibly, and both are right. What do you do?**
<details><summary>Answer</summary>

Two bounded contexts → a glossary each, listed in a root `GLOSSARY-MAP.md`. (Lesson 07)
</details>

**19. Grill → spec → tickets → implement → review: when do the glossary change and rename land?**
<details><summary>Answer</summary>

Before the spec, so tickets point at already-renamed files. (Lesson 07)
</details>

**20. One term or two for "the ask" and "the money"? How did lesson 02 decide?**
<details><summary>Answer</summary>

Scenario tests written in both vocabularies. "One purchase, two Refunds, neither of which refunded anything" is unreadable, so two terms: Refund Request and Refund.
</details>

**21. A rename migration only changes the column default. What's missing?**
<details><summary>Answer</summary>

Existing rows: `UPDATE refunds SET status = 'open' WHERE status = 'requested';`
</details>

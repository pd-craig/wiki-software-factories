# Day 5, Morning

<Prerequisites title="Crash Course Prerequisites">
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/pruning-db28fc2c">
    Why docs the agent relies on only ever grow, and how pruning keeps them from going stale.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/what-are-agent-skills-20f91a4e">
    What a skill is and how progressive disclosure loads it, before you write your own.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/the-grill-execute-clear-loop-fac85414">
    How a grilling session works, so you can steer what it asks about.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/enforcing-your-coding-standards-f1656d67">
    How automated checks and an automated code review enforce code quality.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/statelessness-1fdb45c1">
    Why the codebase is the state the next agent reads, which is why dark factories drift.
  </Prerequisite>
</Prerequisites>

This is the morning session from Day 5 of office hours, edited down to the useful parts. Each chapter below covers one topic, so you can skip straight to whatever you need.

## What we covered

- **Keeping docs from going stale:** First ask whether you need the docs at all, or whether they belong in a home repo. Then run the cleanup in a [software factory](https://www.aihero.dev/ai-coding-dictionary/software-factory) on a schedule, checking your ADRs for anything superseded. Your implementer [agent](https://www.aihero.dev/ai-coding-dictionary/agent) is in the middle of things and tends to fatten docs out, so you need another [session](https://www.aihero.dev/ai-coding-dictionary/session) to come in and clean them up.
- **Wayfinder or chief of staff?** Both keep memory across many sessions. Wayfinder is mature: when you have a foggy, ambitious destination, it feels like a cheat code. Chief of staff is one long session you keep [compacting](https://www.aihero.dev/ai-coding-dictionary/compaction), delegating to [subagents](https://www.aihero.dev/ai-coding-dictionary/subagent), for day-to-day work. It's experimental, and it still thinks tactically, not strategically.
- **Writing good skills:** For me, leading words are the whole game when you write a [skill](https://www.aihero.dev/ai-coding-dictionary/skill): a compact concept that traps a bunch of meaning into a single word. For [grilling](https://www.aihero.dev/ai-coding-dictionary/grilling), that's the design tree. Start from a small kernel of leading words, only add stuff as you need to, and keep crunching it.
- **Do design patterns still matter?** Yes, though I'd call it code quality. A well-known pattern works as a leading word. You enforce it with [automated checks](https://www.aihero.dev/ai-coding-dictionary/automated-check), [automated review](https://www.aihero.dev/ai-coding-dictionary/automated-review), lint rules and codebase design that leads the agent towards good patterns.
- **Baking in security:** Tell the agent to always consider security when grilling about a security-sensitive surface, in your [AGENTS.md](https://www.aihero.dev/ai-coding-dictionary/agents-md) or in the skill itself. Then add a security axis to code review, next to the [spec](https://www.aihero.dev/ai-coding-dictionary/spec) and standards axes. With it at the start and the end, the rest of the flow follows along.
- **A/B testing your factory:** Run a factory task twice, say once with Opus and once with Sonnet, and have a judge (or a human) pick the better result. You burn more [tokens](https://www.aihero.dev/ai-coding-dictionary/token), but you build up a data set that is perfectly matched to your work, because it is your work.
- **Why we still need developers:** A [dark factory](https://www.aihero.dev/ai-coding-dictionary/dark-factory) doesn't work with the current generation of agents. You need someone to save the codebase, set up and steer the factory, and feed it. And because it's a [stateful](https://www.aihero.dev/ai-coding-dictionary/stateful) process, a bad mutation in the code can end up poisoning the agent that works in it.
- **Factories for infrastructure as code:** Absolutely. It's just code that can be tested, and anything where the agent can edit code, run it and see its outputs is fantastic for producing anything.
- **Classifiers in a factory:** A classifier like JEV takes in some data and returns structured data, very fast. That's great where latency matters, but factories usually don't have to be that fast. Code review needs text and [tool calls](https://www.aihero.dev/ai-coding-dictionary/tool-call), so it needs a proper coding [harness](https://www.aihero.dev/ai-coding-dictionary/harness).
- **Do we still read code?** It's a box you don't have to look in every minute of every day. You don't need [human review](https://www.aihero.dev/ai-coding-dictionary/human-review) on every line, but review the one-way doors, and sample the two-way doors to spot patterns.
- **Refactoring a vibe-coded project:** Find the things you want to improve and turn them into automated checks and automated review. You can't fix everything on day one, so ratchet it up with a software factory loop, add tests, and refactor into deep modules.
- **Is your factory getting better?** Tracking it per retro change is very hard. Look at delivery instead: how fast you complete tasks, the defect risk and the number of bugs. If your team already uses metrics like DORA, keep using them before and after AI.
- **Sharing a setup across a team:** Keep your skills and tooling in a home repo, which clones the other repos and works within them. And retain your sessions, for instance in an S3 bucket, so whoever runs retros can look at patterns over time.
- **What about formal verification?** I didn't have the idea in time for this course, and I'm annoyed about it. I've been looking into Bend, where a law exercises your whole application as an automated check, kind of like a test. Expect content on it once I've given it a go.

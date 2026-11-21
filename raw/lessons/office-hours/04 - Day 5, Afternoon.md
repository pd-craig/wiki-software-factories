# Day 5, Afternoon

<Prerequisites title="Crash Course Prerequisites">
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/models-harnesses-agents-environments-2b9a99a1">
    What a harness is, so you can see why the workflows carry across harnesses.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/enforcing-your-coding-standards-f1656d67">
    How automated checks and an automated code review stop patterns you don't like, such as classitis.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/pruning-db28fc2c">
    How pruning keeps ADRs and the other docs the agent relies on from growing out of control.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/choosing-a-model-c28af0b7">
    How to choose a model for a task, before you A/B test Opus against Sonnet.
  </Prerequisite>
  <Prerequisite href="https://www.aihero.dev/workshops/ai-coding-crash-course/rerouting-when-the-destination-changes-4605f531">
    How to change direction mid-project by editing the spec and recreating the tickets.
  </Prerequisite>
</Prerequisites>

This is the afternoon session from Day 5 of office hours, edited down to the useful parts. Each chapter below covers one topic, so you can skip straight to whatever you need.

## What we covered

- **Is software factory just marketing?** Yes, the term [software factory](https://www.aihero.dev/ai-coding-dictionary/software-factory) is kind of a bandwagon, and it's really just a bunch of loops attached to the stuff you're already doing with your [agents](https://www.aihero.dev/ai-coding-dictionary/agent). But it refers to a real change: state-of-the-art teams have moved up a layer to the thing that builds the product, and that needs a word. My definition: a system of work where agent [sessions](https://www.aihero.dev/ai-coding-dictionary/session) are started by triggers rather than a human, so more work runs [AFK](https://www.aihero.dev/ai-coding-dictionary/afk).
- **When your agent has classitis:** Lint the thing you don't like with [automated checks](https://www.aihero.dev/ai-coding-dictionary/automated-check), use [automated review](https://www.aihero.dev/ai-coding-dictionary/automated-review), and if the review agent gets it wrong, run a retro on it. Then make sure you're caring about the right things: how the agent is performing and what your defect rate is. I'm not necessarily sure classitis is a bad thing.
- **Starting a glossary late:** That's exactly what we do in the course. Work outwards from the feature you're on: if it's billing, get the billing language sorted first, then the user or the organization it connects to. Your glossary grows as you work on the codebase.
- **Switching between harnesses:** The workflows are very [harness](https://www.aihero.dev/ai-coding-dictionary/harness)-agnostic. Everything's in [skills](https://www.aihero.dev/ai-coding-dictionary/skill) or [AGENTS.md](https://www.aihero.dev/ai-coding-dictionary/agents-md), I avoid teaching harness-specific things like hooks, and Sandcastle lets you plug in different harnesses. It should just work.
- **Keeping up with agent PRs:** It's not a solved problem, especially in a team. Read the PR bodies coming through, but align earlier too, with collaborative [grilling](https://www.aihero.dev/ai-coding-dictionary/grilling) sessions, even grilling an agent together in Slack. The two spots for you are the grilling and the review. The [spec](https://www.aihero.dev/ai-coding-dictionary/spec) is a document for the agent, not the human.
- **Protecting API keys:** I'm basically not, because my keys don't protect any sensitive data. People are pretty happy with a tool called Varlock, and lots of people are investing time into this problem.
- **Which code should you review?** In [human review](https://www.aihero.dev/ai-coding-dictionary/human-review), review every one-way door PR, the ones you can't pull back, and turn one-way doors into two-way doors where you can. Beyond that, sample PRs at a solid tempo, say one in 10, instead of being the blocker. That's how you stay connected to the code and suggest strategic improvements.
- **Guardrails for a new repo:** A brand new repo isn't really brand new, because you bring the stack and guardrails you like. Before you add any code, crank up all of the automated checks: agents are really good at finding the strictest lint rules. I love Effect for this, because its strict API makes it very hard for agents to screw up.
- **Starting a solo product:** Find a community that needs something, talk to them, listen to their domain language, and build a very specific tool for them. Think of yourself as a community servant: a solo developer who never speaks to another human will never make a good product. Then use Wayfinder to work your way there.
- **Self-hosting a factory:** Not my area of expertise. But if you put your constraints into your software factory grilling, it will find you ways of handling them, and you should get a spec out at the end that you're happy with.
- **When should agents ask?** When you're running AFK rather than [human in the loop](https://www.aihero.dev/ai-coding-dictionary/human-in-the-loop), don't optimize for the agent pinging you: give it that option and it'll use it a lot. Climb the trust ladder instead, with automated checks, automated review and human review at the end, and lock the agent down in a [sandbox](https://www.aihero.dev/ai-coding-dictionary/sandbox) with a scoped-down GitHub token.
- **Cleaning up agent tests:** Peter Steinberger's Test Audit skill sweeps over your test suite and kills the tests that aren't relevant anymore. Run it on a cadence, say once a week. A lot of software factory work is running checkups on a loop, so your codebase stays within healthy limits.
- **Stopping ADRs growing forever:** The course answers this. There's literally a lesson about pruning the ADRs.
- **Building architectural foresight:** That's strategic programming, and you develop it by making mistakes: having control over a thing, watching it grow, and being responsible for its issues. AI has eaten the tactical work, so own something with real users who report bugs to you. There's no cheat code: read the books, take responsibility, and learn from your mistakes.
- **Factories for data engineering:** I'm not a data engineer, so I don't know which automations you'd need. But the basics of data sources from the course apply: an agent with a good set of data sources performs better, and agents are really good at spooling through data and finding patterns.
- **Do you always need Opus?** Some workflows you can take down: I update my wiki on Sonnet, which is perfectly capable and an order of magnitude cheaper. To measure a change in [model](https://www.aihero.dev/ai-coding-dictionary/model) or [effort](https://www.aihero.dev/ai-coding-dictionary/effort), A/B test it: run Opus and Sonnet side by side and pass both to a judge.
- **Changing a spec mid-flight:** Keep the code unless it's really bad, delete the [tickets](https://www.aihero.dev/ai-coding-dictionary/ticket), grill to modify the spec, and recreate the tickets from where the code is. The spec is the destination and the tickets are the journey, so if the destination changes, you delete the journey.
- **Do humans need docs?** Try to get away without human-facing docs as long as you can, or you'll burn a ton of [tokens](https://www.aihero.dev/ai-coding-dictionary/token) keeping them up to date. Use just-in-time docs instead: ask the agent how something works. The ADRs, the glossary and the code are often more than enough. If you do need human docs, have an automation keep them up to date.
- **The human role in review:** Human review should be fast, prioritized well and as small as you can get away with, because it's the most costly review: automated checks use CPU cycles, automated review uses tokens, and human review uses human brains and time. It's also how you share knowledge. Keep it on one-way door PRs, and sample the code so you can direct the factory better.

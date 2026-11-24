# Software Factory 1·02 — Sandboxing The Factory

> Source: [lecture](../../raw/lessons/07-software-factory-part-one/02%20-%20Sandboxing%20The%20Factory.md)

Many agents on your machine eat resources, endanger your system and mean worktree juggling.

| | Local | Remote |
|---|---|---|
| Best for | **HITL**: you can interrupt and answer | **AFK** |
| Scale | Fights over CPU, worktrees | One server per agent; create and destroy on demand |
| Safety | A rogue agent can lose everyone's progress | Damage contained to one server |
| Collaboration | One dev | Team infrastructure everyone can observe and improve |

Providers: AWS EC2/Kubernetes, or managed **Daytona, E2B, Vercel**. The course uses **GitHub Actions**: free for public repos and already next to your issues/specs (private forks use your Actions minutes; draft PRs on private repos need a paid plan).

**Sandcastle** (`@ai-hero/sandcastle`, Matt's library) runs coding agents from TypeScript, wrapping Claude Code/OpenCode/Codex CLIs:
```ts
await run({ agent: claudeCode("claude-opus-4-8"), sandbox: docker(), promptFile: ".sandcastle/prompt.md" });
```
Keep local for prototypes and tight HITL work; remote is indispensable for a fast factory. All you really need is a remote box that can run an agent.

Prev: [01](01-our-factorys-goal.md) · Next: [03 Setting Up Secrets And Permissions](03-setting-up-secrets-and-permissions.md)

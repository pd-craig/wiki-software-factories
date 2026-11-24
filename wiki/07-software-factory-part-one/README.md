# Software Factory Part One (section 7)

> Now the **accelerator**: take the human out of more steps, running agents remotely in GitHub Actions via Sandcastle. Sources: [raw lectures](../../raw/lessons/07-software-factory-part-one) · 9 lessons.

## The model
**Trust ladder:** the more you trust agent output, the more agents you can run: 1–5 → 50–100 at once. Your spot depends on token appetite and value.

| Step | Before (all HITL) | Factory |
|---|---|---|
| Explore | You grill or investigate | **AFK**: agent verifies claims, reproduces, groups duplicates |
| Approve | You | AFK for **easy calls**; a human for decisions |
| Implement | Mostly AFK already | AFK (`agent:implement`) |
| Review | Agent + you | AFK automated review (`agent:review`) |
| Merge | You | You, or **auto-merge** two-way doors with small blast radius and no data migrations |

*It only feels safe when you can also brake. Otherwise it's a slop cannon, but done right it's "the fastest way to create high quality code on the planet."*

## Infrastructure
| | Local | Remote |
|---|---|---|
| Best for | HITL: interrupt, ask, prototype | AFK |
| Scaling | Agents fight for CPU; you manage worktrees | One server/sandbox per agent; spin up and tear down |
| Blast radius | One agent can wreck everyone's work | Contained to one server |
| Team | One dev | Shared, observable |

Options: EC2/Kubernetes, Daytona, E2B, Vercel… The course uses **GitHub Actions** (free on public repos; has your issues and specs) + **Sandcastle** (`@ai-hero/sandcastle`: run Claude Code/Codex/OpenCode/Pi/Copilot from TypeScript with a prompt file).

## The label-driven factory
| Label | Effect |
|---|---|
| `agent:explore` | Batch-explore issues → comment per issue, close duplicates, tag `easy-call` / `needs-a-human` / `blocked` |
| `agent:implement` | Read ticket → build → commit through the hook → push → draft PR → (chained) `agent:review` |
| `agent:review` | `/code-review` vs spec + standards, **fix what it can**, inline comments for the rest, mark ready |
| `agent:implement-spec` | Work a spec's tickets as a queue |
| `agent:in-progress` / `agent:queued` / `agent:blocked` / `needs-a-human` | Status |

Secrets: **`FACTORY_PAT`** (fine-grained PAT: Actions, Issues, PRs, Contents, Workflows RW; needed because `GITHUB_TOKEN` can't open PRs or trigger other workflows) + the agent's token (`CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token`, or an API key). **Workflows run from the default branch** (push to `main` to test). Restrict issue and PR creation to **collaborators**; the label is the approval.

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [Our Factory's Goal](01-our-factorys-goal.md) | Trust ladder; HITL → AFK; auto-merge criteria |
| 02 | [Sandboxing The Factory](02-sandboxing-the-factory.md) | Local vs remote; GitHub Actions + Sandcastle |
| 03 | [Setting Up Secrets And Permissions](03-setting-up-secrets-and-permissions.md) | FACTORY_PAT, OAuth token, collaborator-only |
| 04 | [Running Your Own Coding Agent](04-running-your-own-coding-agent.md) | Swap harness/model in `common.ts`; cherry-pick from now on |
| 05 | [Your First Implementer](05-your-first-implementer.md) | Vague feedback → labelled → PR with screenshots |
| 06 | [Splitting Build From Review](06-splitting-build-from-review.md) | `agent:review`: structured inline comments, real bugs found |
| 07 | [Retro A Run](07-retro-a-run.md) | `/retro` on Actions runs → new checks, sharper reviewer |
| 08 | [Explore Before You Commit](08-explore-before-you-commit.md) | Batch explore, duplicates, prompt-injection warning |
| 09 | [Chaining The Whole Factory](09-chaining-the-whole-factory.md) | Verdict tags; explore → implement → review |

Prev section: [Feedback Loops](../06-feedback-loops/README.md) · Next: [Software Factory Part Two](../08-software-factory-part-two/README.md)

# Codebase Design 01 — Rescuing A Legacy Codebase

> Source: [lecture](../../raw/lessons/05-codebase-design/01%20-%20Rescuing%20A%20Legacy%20Codebase.md)

- Karpathy's **vibe coding**: *"forget that the code even exists… I 'Accept All' always…"*, which he called fine for **throwaway weekend projects**. Many orgs now ship this way, and those codebases are disastrous to work in.
- Model + harness = **agent**; the agent works in an **environment**. For a coding agent, **the codebase is the environment**: code, data, tests, typecheck, checks. Built without care, the agent struggles.
- Ousterhout, *A Philosophy of Software Design*: **complexity** makes a system hard to understand and modify. Good codebase = **easy to change**, predictable, no unexpected ripples.

| | Tactical | Strategic |
|---|---|---|
| Goal | Get it working | Keep the codebase healthy |
| Role | Sergeant (battle) | General (war) |

- **Tactical tornado** (2018): *"pumps out code far faster than others… leave behind a wake of destruction."* That's **agents**: they see only the task, never ask whether the codebase got worse. Benchmarks (DeepSWE) measure tactics only.
- You now command ~100 tactical programmers. **Someone must think strategically: you.**

Next: [02 A Language For Good Codebases](02-a-language-for-good-codebases.md)

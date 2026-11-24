# Software Factory 1·04 — Running Your Own Coding Agent (optional)

> Source: [lecture](../../raw/lessons/07-software-factory-part-one/04%20-%20Running%20Your%20Own%20Coding%20Agent.md) · checkpoint `add-factory-workflows`

The one place every workflow picks its agent: `.sandcastle/agent-workflows/shared/common.ts`
```ts
export const claudeAgent = () =>
  sandcastle.claudeCode("claude-opus-5-5", { env: { CLAUDE_CODE_OAUTH_TOKEN: required("CLAUDE_CODE_OAUTH_TOKEN") } });
```
Supported harnesses: Copilot, Claude Code, Codex, OpenCode, Pi.

**Four steps for any harness:** (1) which env vars it needs → (2) switch `common.ts` → (3) change the workflows' *Install* step → (4) change the workflows' env/secret names. Then add the repo secret.

| Setup | Agent / model | Secret | Install |
|---|---|---|---|
| Claude Code, subscription (default) | `claudeCode`, `claude-opus-5-5` | `CLAUDE_CODE_OAUTH_TOKEN` | `@anthropic-ai/claude-code` |
| Claude Code, API key | same | `ANTHROPIC_API_KEY` (delete the OAuth token, since the API key wins) | same |
| Codex | `codex`, `gpt-5.4` | `OPENAI_API_KEY`, passed as **`CODEX_API_KEY`** (what `codex exec` reads) | `@openai/codex` |
| OpenCode | `opencode`, `anthropic/claude-opus-5-5` (provider/model) | per provider | `opencode-ai` |
| Pi | `pi`, `anthropic/claude-opus-5-5` | per provider (Google: `GEMINI_API_KEY`) | `@mariozechner/pi-coding-agent` |
| Copilot | `copilot`, `claude-opus-5.5` (dots) | `COPILOT_GITHUB_TOKEN` (PAT with Copilot Requests) | `@github/copilot` |

The lesson ships a **`.git/swap-agent.mjs`** script (kept inside `.git`, never committed) that makes all the edits atomically:
`node .git/swap-agent.mjs --agent <export> --model <id> --env <VAR>=<SECRET> --install <pkg> --name "<Name>"`, then `npx tsc --noEmit -p .sandcastle/agent-workflows`, commit, push, `gh secret set <NAME>`. Full script in the [raw lesson](../../raw/lessons/07-software-factory-part-one/04%20-%20Running%20Your%20Own%20Coding%20Agent.md). OpenCode and Copilot can't resume sessions; Copilot fails on very large prompts.

**From here on use `npm run cherry-pick`, not `reset`**, or a reset puts your agent back to Claude.

Prev: [03](03-setting-up-secrets-and-permissions.md) · Next: [05 Your First Implementer](05-your-first-implementer.md)

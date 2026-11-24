# Software Factory 1·03 — Setting Up Secrets And Permissions

> Source: [lecture](../../raw/lessons/07-software-factory-part-one/03%20-%20Setting%20Up%20Secrets%20And%20Permissions.md) · `add-dev-feedback-button` → `add-factory-workflows`

`npm run reset add-factory-workflows` → `.github/workflows/`: **agent-explore.yml, agent-implement.yml, agent-implement-spec.yml, agent-review.yml**, each with a big header comment (*WHAT IT NEEDS*…).

**Triggered by labels**: `on: issues: types: [labeled]` + `if: github.event.label.name == 'agent:implement'` (every other label exits for free).

## FACTORY_PAT
The built-in `GITHUB_TOKEN` **can't open PRs, and labels it applies don't trigger workflows** (GitHub prevents infinite loops on purpose), but chaining is exactly what the factory needs. Create a **fine-grained PAT**: GitHub → Settings → Developer settings → Personal access tokens → Fine-grained; ~90-day expiry; **only this repo**; read/write on **Actions** (start other workflows), **Issues**, **Pull requests**, **Contents** (push), **Workflows** (edit its own workflows); nothing else. Save as repo secret **`FACTORY_PAT`** (exact casing). `GITHUB_TOKEN` is then used only for checkout, with a shrunk `permissions:` block.

## Agent token
Remote agents can't use your local login. `claude setup-token` gives a 1-year token. **Watch for line breaks** when copying a token that wraps in the terminal. Save as `CLAUDE_CODE_OAUTH_TOKEN`; it goes **only to the agent step's env**.

## Gotchas and security
- **Workflows run from the default branch**: push to `main` before testing.
- Labels are the trigger, so **who can label matters** (triage role and up). The header admits the PAT isn't walled off from the agent (same machine, no sandbox); **the real defence is who can reach the agent**: only collaborators' issues, comments and labels get in. On a public demo repo, **limit issue and PR creation to collaborators** so stray agents can't spam you.

Prev: [02](02-sandboxing-the-factory.md) · Next: [04 Running Your Own Coding Agent](04-running-your-own-coding-agent.md)

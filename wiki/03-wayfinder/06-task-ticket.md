# Wayfinder 06 — Task Ticket (exercise + solution)

> Sources: [lecture](../../raw/lessons/03-wayfinder/06%20-%20Task%20Ticket%20-%20Lecture.md) · [solution](../../raw/lessons/03-wayfinder/06%20-%20Task%20Ticket%20-%20Solution.md) · checkpoint `add-wizard-skill` · seed `03-grilling-ticket-2`

Ticket: **Sign up for the notification vendor and provision dev keys** (`wayfinder:task`). A task is resolved when the **work is done**, not when something is decided.

**`/wizard` skill** (model-invoked): generates an **interactive bash wizard** that walks a human through steps only they can do: provisioning, credentials and CI secrets, unfamiliar dashboards, one-off migrations.

> 🛑 Try it first: `/wayfinder #<ticket>`, check it builds a wizard, then run it **in a separate terminal** (interactive, so not inside the agent's Bash).

## Solution
- The agent picked the skill by itself (*"I'll build you a wizard…"*), having read the research, the map and the blockers. It checked **Knock's docs for exact dashboard paths** so it wouldn't invent steps. About 44k tokens.
- `bash scripts/knock-setup-wizard.sh` opens the right URLs and gives numbered instructions; you paste values into prompts. Stages: account (stay on the free Developer plan, Development env) → in-app feed channel → API keys → signing key (base64 single line) → enhanced security mode (the wizard admits the docs don't say where the toggle is).
- **Secrets never reach the agent**: the script only does what it's written to do.
- Result in `.env` (gitignored): `KNOCK_FEED_CHANNEL_ID`, `KNOCK_PUBLIC_API_KEY`, `KNOCK_SECRET_API_KEY`, `KNOCK_SIGNING_KEY`.
- **Then ask the agent to verify**: it checks formats **without reading the values**. It caught a **truncated signing key**; re-pasting fixed it, and the agent made a real signed-token call to Knock to confirm.
- Resolution recorded on the map.

Prev: [05](05-grilling-ticket-2.md) · Next: [07 Prototype Ticket](07-prototype-ticket.md)

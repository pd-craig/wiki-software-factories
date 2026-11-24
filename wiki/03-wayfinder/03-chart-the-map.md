# Wayfinder 03 — Chart The Map (exercise + solution)

> Sources: [lecture](../../raw/lessons/03-wayfinder/03%20-%20Chart%20The%20Map%20-%20Lecture.md) · [solution](../../raw/lessons/03-wayfinder/03%20-%20Chart%20The%20Map%20-%20Solution.md) · checkpoints `add-wayfinder-skill` → `add-notification-terms` → `add-seed-wayfinder-issues` → `research-*` → `remove-research-docs`

## Exercise
Feature: **in-app notifications** (students need a reason to come back; instructors need to know about comments), via a real third-party service. Unsure what to send and how it looks, and that nervousness is the cue for Wayfinder. Run `/wayfinder` + a prompt; **the destination is a spec, so say so**. "I don't know" is a fine answer. Watch for research tickets.

> 🛑 Try it first.

## Solution
**Prompt:** *"/wayfinder I want to build in-app notifications inside Cadence. I want a real third-party service to handle this. I want to figure out what kind of notifications I want to send. We'll need to figure out what it actually looks like in the application."* Well-known feature, so don't over-specify.

| Round | Q | Answer |
|---|---|---|
| 1 | What does done look like? | **A spec** |
| 1 | What counts as in-app? | In-app feed yes, push yes, maybe email (no mobile app exists) |
| 1 | Vendor still open? | Choosing it is part of the map, via research. Hosted, not self-hosted |
| 1 | Production-grade? | Yes (even though Cadence uses a dev user switcher) |
| 2 | Second channel? | Research ticket. *Note how it knows to go and find information* |
| 2 | Roles in scope? | All four glossary roles (domain modelling paying off) |
| 2 | Vendor must support? | Don't care about React components; **needs a usable free dev tier** |
| 2 | Try vendors hands-on? | Sign up for as few as possible: pick one, prototype it |
| 2 | Preferences? | Per category and per channel |
| 2 | Name? | **Notification** + **Notification Feed** (rejected "Inbox", now under `_Avoid_`) |

~7 tickets covering all four types. "Yes, go ahead and create the map" → **two research agents launch immediately**.

**Map layout:** Destination (a spec for production-grade notifications through one hosted vendor) · Notes · Decisions so far · Not yet specified · Out of scope (no native mobile, no self-hosting, no own delivery infra) · tickets with open/blocked/claimed state.

**Research results:** **Knock** was the only candidate meeting every criterion on its free plan (vs Novu Cloud, MagicBell): signed RS256 user tokens, category × channel preferences, a headless feed API. Web push: *email should be the default out-of-app channel; web push only as an opt-in extra.* Summaries go in comments; full research goes in a file on a **throwaway branch**.

Glossary gained a Notifications section (Notification; Notification Feed, `_Avoid_: Inbox, Activity feed`).

Prev: [02](02-charting-the-way.md) · Next: [04 Grilling Ticket](04-grilling-ticket.md)

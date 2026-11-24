# Wayfinder (section 3)

> Planning work too big or too foggy for one grilling session. Sources: [raw lectures](../../raw/lessons/03-wayfinder) · 10 lessons · feature built: **in-app Notifications for Cadence** (Knock).

## Why it exists
- **The bottleneck moved**: agents can do the work, so *planning* is now the constraint. You need plans big enough to saturate many agents.
- **One grilling session doesn't scale.** At 200–300k tokens you're in the dumb zone; compacting throws away rich answers; splitting across sessions breaks when questions depend on each other; prototyping forces session juggling; and you must know the work's shape up front to split it.
- **Fidelity** (from Ryan Singer's *Shape Up*). Agents make prototypes cheap, so you can plan higher up the ladder when it helps:

| Fidelity | Looks like | Commitment |
|---|---|---|
| Discussion | Grilling, naming | lowest |
| Breadboarding | Boxes and arrows of actions | |
| Wireframes | Page layout and links | |
| Prototyping | Half-working code | |
| Working code | Production | highest |

## The model
| Thing | What it is |
|---|---|
| **Map** | One issue labelled `wayfinder:map`: **destination**, notes, *Decisions so far* (one line each), **Not yet specified** (the fog), Out of scope. A low-res **index**. |
| **Destination** | Named in the first session; shapes every ticket. For code: **a spec**. (Works for non-code too: Matt's map for this course has "the finished course".) |
| **Decision tickets** | Child issues of the map, holding the full detail. Linked with native **blocked-by**. |
| **Frontier** | Open, **unblocked, unclaimed** children. Can be worked in parallel. |
| **Fog of war** | You only see a few decisions ahead; resolving tickets reveals new ones, so the map grows (a DAG; maps can reach 50–60 tickets). |

### Four ticket types
| Type | For | Mode |
|---|---|---|
| `wayfinder:grilling` | Answer a list of questions (= `/grill-with-docs`, glossary updates included) | with you |
| `wayfinder:prototype` | "How should it look/behave?" Raise fidelity via the `/prototype` skill, on a **throwaway branch** | with you |
| `wayfinder:research` | Third-party facts (docs, APIs, KBs) | **AFK** sub-agent, launched immediately; summary comment + full file on a throwaway branch |
| `wayfinder:task` | Manual work before a decision (sign-ups, keys) | a checklist for you (often via `/wizard`) |

### Invocation
```
/wayfinder <prompt>      # chart a new map (a grilling session about the destination)
/wayfinder #<ticket>     # work one ticket, in a FRESH session (/clear first)
```

## When to use what (lesson 10)
1. **Tiny diff** (button text, icon, margins, making a failing test pass): **one-shot** it and review the diff.
2. Anything else: **start with `/grill-with-docs`**.
3. Heading into the dumb zone, or more fog than expected: *"Let's turn this into a wayfinding map."*

**Don't start with Wayfinder.** If the work turns out simple you've built a pile of ceremony that's hard to unwind; graduating up is easy.

## Lessons
| # | Lesson | One line |
|---|---|---|
| 01 | [The Limits Of One Session](01-the-limits-of-one-session.md) | Why grilling alone stops scaling; fidelity |
| 02 | [Charting The Way](02-charting-the-way.md) | Map, destination, frontier, fog, ticket types |
| 03 | [Chart The Map](03-chart-the-map.md) | First session: destination = spec, research fires off |
| 04 | [Grilling Ticket](04-grilling-ticket.md) | Notification catalogue; Discussion Question/Reply |
| 05 | [Grilling Ticket 2](05-grilling-ticket-2.md) | Vendor choice at the wrong fidelity → add a prototype ticket |
| 06 | [Task Ticket](06-task-ticket.md) | `/wizard`: secrets stay out of the agent |
| 07 | [Prototype Ticket](07-prototype-ticket.md) | Knock spike; pitfalls recorded for implementers |
| 08 | [Finish The Map](08-finish-the-map.md) | Channels, feed prototype variants, preferences, clear the fog |
| 09 | [Spec → Implement](09-spec-implement.md) | `/to-spec` → `/to-tickets` → `/implement-spec`; autopsy |
| 10 | [Grill vs Wayfinder vs Ship First](10-grill-vs-wayfinder-vs-ship-first.md) | The decision tree |

**Following along:** Path 1 = seed Matt's issues with `npm run seed-wayfinder-issues <checkpoint>` (close any open map first: `gh issue close <n>`). Path 2 = your own map. Checkpoints: `01-chart-the-map`, `02-grilling-ticket`, `03-grilling-ticket-2`, `04-task-ticket`, `05-prototype-ticket`, `06a-channels-ticket`, `06b-feed-prototype`, `06c-preferences-ticket`, `06-finish-the-map`, `07b-tickets`.

Prev section: [Domain Language](../02-domain-language/01-domain-language.md) · Next: [Review](../04-review/README.md)

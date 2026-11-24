# Wayfinder 02 — Charting The Way

> Source: [lecture](../../raw/lessons/03-wayfinder/02%20-%20Charting%20The%20Way.md) · checkpoint `add-wayfinder-skill` (adds `wayfinder`, `prototype`, `research` skills)

The skill opens: *a loose idea has arrived, too big for one agent session and wrapped in fog.*

- **Map** = one GitHub issue labelled `wayfinder:map`; **decision tickets** = its child issues. Resolve (close) them all and the map is done: *you've found your way.*
- **Destination** first: *"naming it is the first act of charting. It shapes every ticket."* For code, make it **a spec**, then run the normal spec → tickets → implement loop. `/grill-with-docs` stays the pre-spec ritual for **neatly scoped** work; Wayfinder for **large** work.
- The map is a **low-resolution index**: destination, notes, decisions so far, fog. **Tickets hold the detail.** `/to-spec` later uses the map as the spec's entry point.
- **Blocking**: native *blocked by*. **Frontier = open, unblocked, unclaimed children**, so they can run in parallel.
- **Fog of war**: decisions reveal more decisions; new tickets get added as you go. A DAG.

| Type | When | Who |
|---|---|---|
| Grilling | A list of questions (calls grilling + domain-modeling) | you |
| Prototype | "How should it look / behave?" (`/prototype`) | you |
| Research | Facts you don't have locally | AFK sub-agent, immediately |
| Task | Manual prerequisites (sign-ups, provisioning) | your checklist |

`/wayfinder <prompt>` charts a new map; `/wayfinder #2` works ticket 2 in a new session.

**Quiz highlights:** a claimed ticket is *not* on the frontier · decision detail lives in the **ticket**, not the map · layout question → prototype, API rate limits → research.

Prev: [01](01-the-limits-of-one-session.md) · Next: [03 Chart The Map](03-chart-the-map.md)

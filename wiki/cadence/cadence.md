# Cadence (the course's demo app)

A course platform: it **sells video courses to Students**. React Router + Drizzle + SQLite (`data.db`), React UI with shadcn/ui. Lives in `cohort-005-project`; each lesson is a checkpoint commit on the upstream `live-run-through` branch (`npm run reset <slug>`, `npm run cherry-pick <slug>`).

## Cast
| Who | Role in the story |
|---|---|
| **Liam Thompson** | Bought *Introduction to TypeScript* for $79; raises an Open Refund Request ("Bought the wrong one, I meant the advanced course.") |
| **Priya** | Team Admin; pays $790 for 10 Seats (scenario S1–S3) |
| **Ben** | Claimed a Seat; wants his money back → no, he isn't the buyer (S5) |

## Refund rules (as of `prune-the-adr-pile`)
- **Window**: 14 days, counted in **whole calendar days** (bought 23:00 still gets the full 14th day).
- **Completion limit**: past 50% of lessons → no Refund (enforced server-side after lesson 04).
- **Watch Limit**: past some Watched time → no Refund (value lives in code, `REFUND_WATCH_LIMIT_SECONDS`, not in the glossary).
- A **Refund is always the full amount paid**; no partial refunds.
- Team Licence with any **Claimed Seat** can't be refunded; Seats **freeze** while a request is Open.
- Only a **Platform Admin** decides; first decision wins; decline note mandatory.
- Approval ends the Enrollment **at approval**; progress, comments and ratings are kept.
- A Refund Request belongs to **one specific Purchase**, chosen by the buyer.

## Key files
`app/routes/courses.$slug.tsx` (refund offer) · `app/routes/courses.$slug.refund.ts` (raise request) · `app/routes/admin.refunds.tsx` (decide) · `app/lib/refunds.server.ts` · `app/routes/settings.tsx` · `app/routes/team.tsx` · `app/routes/redeem.$code.tsx` · `GLOSSARY.md` · `docs/adr/`

## Pages
[Glossary evolution](glossary-evolution.md) · [ADR log](adr-log.md)

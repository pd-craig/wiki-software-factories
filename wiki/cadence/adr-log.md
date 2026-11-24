# Cadence ADR log

Every ADR the course created, with its fate. Final set = state at `prune-the-adr-pile`.

| # | Title | Created | Fate |
|---|---|---|---|
| 0001 | Approving a Refund Request keeps progress | lesson 04 | Kept (reworded: Enrollment, Student) |
| 0002 | A place on a course / an Enrollment ends at approval | lesson 04 | Kept, **renamed** in lesson 05 |
| 0003 | Team Licence refunds are all-or-nothing | lesson 04 | Kept |
| 0004 | A place on a course / an Enrollment is not tied to a Purchase | lesson 04 | Kept, **renamed** in lesson 05 |
| 0005 | Store money as integer cents | seeded (06) | Kept |
| 0006 | One SQLite file through Drizzle | seeded (06) | Kept |
| 0007 | Use lucide-react for icons | seeded (06) | **Deleted** |
| 0008 | Look up unknown countries with ip-api | seeded (06) | **Deleted**, reversed by 0012 |
| 0009 | Record the buyer's country on the purchase | seeded (06) | Kept, language updated |
| 0010 | Refund emails go to the server log | seeded (06) | **Deleted** (stale: Postmark now, behind an interface) |
| 0011 | Use Prettier, leave settings alone | seeded (06) | **Deleted** |
| 0012 | Charge full price when the country is unknown | lesson 06 | New |

Criteria refresher → [ADR](../concepts/adr.md). Exercise → [Lesson 06](../02-domain-language/06-pruning-adrs.md).

## Final ADRs

### 0001-approving-a-refund-request-keeps-progress

#### Approving a Refund Request keeps the student's progress

When a Platform Admin approves a Refund Request on an Individual Purchase, the buyer loses their Enrollment but keeps their lesson progress, watch history, quiz attempts, comments and rating. Deleting it can't be undone, the watch history is the evidence the approval was decided on, and a student who buys again or claims a Seat later should pick up where they left off. Rows for a student with no Enrollment are expected, not orphans to clean up.

### 0002-an-enrollment-ends-at-approval

#### An Enrollment ends when the Refund Request is approved

The buyer keeps their Enrollment while their Refund Request is Open and loses it the moment a Platform Admin approves it, not when the Refund is issued.

##### Considered Options

- **When the request is raised**: rejected, because a buyer whose request is declined would have been locked out for nothing.
- **When the Refund is issued**: rejected, because a Failed Refund would leave the buyer holding both an Enrollment and an approved Refund Request, and it would tie the Enrollment to money movement that is handled separately.

### 0003-team-licence-refunds-are-all-or-nothing

#### Team Licence refunds are all-or-nothing, and Seats freeze while one is Open

A Refund is always the full amount paid, so a Team Licence with any Claimed Seat can't be refunded, and there are no partial refunds for its Unclaimed Seats. To stop a Seat being claimed between the request and the decision, a Team Licence's Unclaimed Seats can't be claimed while it has an Open Refund Request. If the request is declined they work again. If it's approved they can never be claimed.

##### Considered Options

- **Let Seats be claimed while Open, and only allow Decline afterwards**: rejected, because the Team Admin's request would be quietly defeated by a colleague.
- **Refund part of the money for the Unclaimed Seats**: rejected, because it breaks "a Refund is always the full amount" and needs a per-Seat price.

### 0004-an-enrollment-is-not-tied-to-a-purchase

#### A student's Enrollment is not tied to the Purchase that granted it

A student has one Enrollment per course, whether it came from an Individual Purchase or a Claimed Seat, and the Enrollment doesn't record which. A Refund Request, by contrast, belongs to one specific Purchase. So approving a refund on an Individual Purchase must check whether the student also holds a Claimed Seat for that course, and leave their Enrollment alone if they do.

##### Consequences

The code used to attach a Refund Request to the buyer's newest Purchase of the course. A student who bought for themselves and then bought a Team Licence would have refunded the wrong one. The buyer now chooses the Purchase: Individual Purchases from the course page, Team Licences from the team page.

### 0005-store-money-as-integer-cents

#### Store every amount of money as integer cents

Every amount Cadence stores — `courses.price`, `purchases.amount_paid`, `refunds.amount_refunded` — is a whole number of cents in an `integer` column, and only `formatPrice(cents)` turns it into dollars for the screen. A floating-point dollar amount drifts under arithmetic (a 30% purchasing-power discount on $79.00 is not exactly representable), and SQLite has no true decimal type to fall back on. Discounts are worked out in cents and rounded once, with `Math.round`, at the point of sale.

##### Considered Options

- **`real` columns holding dollars.** Rejected: rounding errors show up in totals and refunds.
- **Decimal strings.** Rejected: every comparison and sum would need parsing, and SQLite would sort them as text.

##### Consequences

Any new money column must be an integer of cents, and any new screen must go through `formatPrice`. Moving away from this later means migrating every money column and every place that compares amounts.

### 0006-one-sqlite-file-through-drizzle

#### Keep all data in one SQLite file, reached through Drizzle

Cadence runs as one server process, so its data lives in a single SQLite file (`data.db`), opened with `better-sqlite3` and queried through Drizzle ORM. SQLite needs no database server to run, back up or pay for, and `better-sqlite3` is synchronous, so a loader reads its data without a round trip. We picked Drizzle over Prisma because its queries read like the SQL they run, its schema is plain TypeScript in `app/db/schema.ts`, and it needs no separate query engine binary.

##### Considered Options

- **Postgres.** Rejected for now: a second service to run, for load we do not have.
- **Prisma.** Rejected: a generated client and an engine binary, and queries that hide the SQL.

##### Consequences

There is one writer at a time, and the app cannot run on more than one machine against the same data. Moving to a networked database later means a data migration, a new driver, and making every synchronous query async.

### 0009-record-the-buyers-country-on-the-purchase

#### Record the buyer's country on the purchase, at the moment of sale

A purchasing-power price is only fair in the country it was given for. So every purchase stores the country it was made from (`purchases.country`), and later checks read it from there: a discounted purchase only plays in that country (`checkPppAccess`), and a refund on it gives back what was paid. We could have resolved the country again on every visit instead, but then a Student's price and access would change as they travel, and nobody could say afterwards what a purchase was sold at.

##### Consequences

A purchase made before this column existed has no country, and there is no way to recover it. Platform Admins, and the Instructor who owns the course, are exempt from the country check.

### 0012-charge-full-price-when-the-country-is-unknown

#### Charge full price when the buyer's country is unknown

Purchasing-power prices depend on the buyer's country, which `resolveCountry` takes from the `CF-IPCountry` header and nothing else. When the header is missing, the country is unknown and the buyer pays full price, so a page never waits on a network call to learn where the buyer is.

##### Considered Options

- **Look up the first `X-Forwarded-For` address on ip-api.com.** We did this, and dropped it: the course list, the purchase page and lesson pages for discounted purchases waited on the lookup and stalled at peak. The free endpoint is also plain HTTP and limited to 45 requests a minute.
- **Bundle a MaxMind GeoLite2 database.** Rejected: it needs a licence key, a download of tens of megabytes, and an update every month.

##### Consequences

A Student who would qualify for a purchasing-power price, but whose request does not come through Cloudflare, is charged full price.

## Deleted ADRs (what junk looks like)

### 0007-use-lucide-react-for-icons — deleted

#### Use lucide-react for icons

We looked at Heroicons, Phosphor and Lucide. Lucide has the widest set and matches the shadcn/ui components we already use, so all icons come from `lucide-react`. Do not add a second icon library.

### 0008-look-up-unknown-countries-with-ip-api — deleted

#### Look up a buyer's country with ip-api.com when the request does not carry one

Purchasing-power prices depend on the buyer's country. Behind Cloudflare the request carries it in the `CF-IPCountry` header, but not every request comes through Cloudflare. When the header is missing, `resolveCountry` looks up the first `X-Forwarded-For` address on ip-api.com's free endpoint, and only falls back to full price if that lookup fails.

##### Considered Options

- **Bundle a MaxMind GeoLite2 database.** Rejected: it needs a licence key, a download of tens of megabytes, and an update every month.
- **Charge full price whenever the country is unknown.** Rejected: it overcharges exactly the learners purchasing-power pricing is for.

##### Consequences

The course list, the purchase page and every lesson page for a discounted purchase can wait on a network call. The free endpoint is plain HTTP and limited to 45 requests a minute.

### 0010-refund-emails-go-to-the-server-log — deleted

#### Refund emails go to the server log until we choose a mail provider

A learner who asks for a refund is promised a confirmation email, but Cadence has no mail transport. `raiseRefundRequest` builds the full message and the refund route writes it to the server log, and the settings page stays the learner's record of a pending Refund. Sending from our own SMTP server would mean running SPF, DKIM and a sender reputation ourselves, and signing up with a provider now would commit us to a pricing tier before we know our volume.

##### Consequences

No learner actually receives the confirmation, and the line "we will email you again when it is done" is a promise we cannot keep yet. When a provider is chosen, it replaces the `console.log` in the refund route.

### 0011-use-prettier-and-leave-its-settings-alone — deleted

#### Use Prettier, and leave its settings alone

Every file is formatted with Prettier, with the `.prettierrc` the repo started with. We will not argue about quotes, semicolons or print width, and nobody changes the settings to suit their own taste.

## Original lesson-04 wording (before the Enrollment rename)

### 0001-approving-a-refund-request-keeps-progress

#### Approving a Refund Request keeps the learner's progress

When a Platform Admin approves a Refund Request on an Individual Purchase, the buyer loses their place on the course but keeps their lesson progress, watch history, quiz attempts, comments and rating. Deleting it can't be undone, the watch history is the evidence the approval was decided on, and a learner who buys again or claims a Seat later should pick up where they left off. Rows for a learner with no place on the course are expected, not orphans to clean up.

### 0002-a-place-on-a-course-ends-at-approval

#### A place on a course ends when the Refund Request is approved

The buyer keeps the course while their Refund Request is Open and loses it the moment a Platform Admin approves it, not when the Refund is issued.

##### Considered Options

- **When the request is raised**: rejected, because a buyer whose request is declined would have been locked out for nothing.
- **When the Refund is issued**: rejected, because a Failed Refund would leave the buyer holding both the course and an approved Refund Request, and it would tie the course to money movement that is handled separately.

### 0003-team-licence-refunds-are-all-or-nothing

#### Team Licence refunds are all-or-nothing, and Seats freeze while one is Open

A Refund is always the full amount paid, so a Team Licence with any Claimed Seat can't be refunded, and there are no partial refunds for its Unclaimed Seats. To stop a Seat being claimed between the request and the decision, a Team Licence's Unclaimed Seats can't be claimed while it has an Open Refund Request. If the request is declined they work again. If it's approved they can never be claimed.

##### Considered Options

- **Let Seats be claimed while Open, and only allow Decline afterwards**: rejected, because the Team Admin's request would be quietly defeated by a colleague.
- **Refund part of the money for the Unclaimed Seats**: rejected, because it breaks "a Refund is always the full amount" and needs a per-Seat price.

### 0004-a-place-on-a-course-is-not-tied-to-a-purchase

#### A learner's place on a course is not tied to the Purchase that granted it

A learner has one place per course, whether it came from an Individual Purchase or a Claimed Seat, and the place doesn't record which. A Refund Request, by contrast, belongs to one specific Purchase. So approving a refund on an Individual Purchase must check whether the learner also holds a Claimed Seat for that course, and leave their place alone if they do.

##### Consequences

The code used to attach a Refund Request to the buyer's newest Purchase of the course. A learner who bought for themselves and then bought a Team Licence would have refunded the wrong one. The buyer now chooses the Purchase: Individual Purchases from the course page, Team Licences from the team page.


# Scenario testing

Stress-testing a domain model with **concrete stories about named people and amounts**, until each one has an unambiguous answer in the glossary's language.

**When:** a sentence about the domain is hard to understand or say. *"As soon as a sentence is hard to understand, that's a signal: there are gaps in the glossary."*

**How:** ask the agent: *"Can we do some scenario testing?"* It checks the relevant code first, then writes S1…Sn with recommendations.

**Shape of a good scenario** (lesson 04):
> **S3 — A seat gets claimed while the request is Open.** → Seats can't be claimed while a Refund Request is Open; the Team Licence is frozen. If declined, Seats work again.

Each scenario should:
- use named actors (Liam, Priya, Ben) and real amounts ($79, $790 / 10 seats)
- probe a **boundary** between concepts (buyer vs seat-holder, individual vs licence)
- end in a **decision** and usually a **new or sharpened term**

**Output of the lesson 04 run:** Individual Purchase vs Team Licence; Seat (not Coupon); Claimed vs Unclaimed Seat; "a Refund Request belongs to one specific Purchase"; "only the buyer can raise one".

**See also:** [/grill-with-docs](grill-with-docs.md) · [Lesson 04](../02-domain-language/04-writing-an-adr.md)

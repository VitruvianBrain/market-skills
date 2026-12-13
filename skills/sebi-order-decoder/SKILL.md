---
name: "sebi-order-decoder"
description: "Use when the user shares a SEBI order (adjudication, WTM, settlement, interim) or asks what happened in a SEBI enforcement case, to turn it into a plain story with the lesson."
---

# SEBI Order Decoder

Turn a long SEBI order into a story anyone can follow. Educational only.

## Hard rules
- **Source first.** Use only the order the user gives, or the official copy on sebi.gov.in (Enforcement → Orders). Never fill gaps from memory. If no order is available, ask for it.
- **Cite paragraphs.** Every fact gets the order's paragraph number, e.g. (para 23).
- **Facts as the order states them.** Say "SEBI found" or "SEBI alleged" — never call a person guilty beyond what the order says. Note if the order is interim, can be appealed to SAT, or was settled without admission.
- **Names.** Use names only as they appear in the order. Do not add outside information about the people.
- **Plain words, in time order.** Explain each term once (e.g. "synchronised trade = two parties agree price and time first, then both place orders together").

## Output, in this order
1. **Status first** — type of order (interim / final / settlement), date, whether it can be appealed, and any part that is still open.
2. **The story in 5 lines** — who, what they did, when, how much money, what SEBI did.
3. **Timeline** — table: date → event (trades, investigation start, show-cause notice, hearing, order).
4. **How it was caught** — the data or pattern SEBI used (trade logs, KYC links, call records, price-volume pattern), in plain words.
5. **The rule broken** — regulation and section (e.g. PFUTP Reg 3 and 4), each explained in one plain line.
6. **The penalty** — money penalty, disgorgement with interest, market ban and its period, per person.
7. **Defences and SEBI's reply** — the main arguments of the noticees and why SEBI accepted or rejected them.
8. **The lesson** — 3 lines: one for retail investors, one for market intermediaries, one for compliance teams.
9. **Disclaimer** — "Educational summary of a public order, not legal advice."
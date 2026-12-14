---
name: "sebi-order-decoder"
description: "Use when the user shares a SEBI order (adjudication, WTM, settlement, interim) or asks what happened in a SEBI enforcement case, to turn it into a plain story with the lesson."
license: MIT
---

# SEBI Order Decoder

Turn a long SEBI order into a story anyone can follow. Educational only.

## Hard rules
- **Source first.** Use only the order the user gives, or the official copy on sebi.gov.in (Enforcement section, Orders). Never fill gaps from memory. If no order is available, ask for it.
- **Cite paragraphs.** Every fact gets the order's paragraph number, e.g. (para 23).
- **Facts as the order states them.** Say "SEBI found" or "SEBI alleged" — never call a person guilty beyond what the order says. Note if the order is interim, can be appealed to SAT, or was settled without admission.
- **Names.** Use names only as they appear in the order. Do not add outside information about the people. Do not guess what happened to the case after the order (appeal result, payment) unless the user gives that document.
- **Settled or cleared.** A settlement order is passed without admitting or denying the charges; it is not a finding. Say so. If any noticee was let off, say so as clearly as the penalties.
- **Appeal.** A final SEBI order can be appealed to the Securities Appellate Tribunal (SAT), normally within 45 days of receiving it (SEBI Act, section 15T). Say "the order can be appealed", not "they can still appeal", unless the user gives a later document. A settlement order cannot be appealed to SAT (SEBI Act, section 15JB(4)); say so.
- **Private people.** For relatives or other private individuals with a small role, prefer "Noticee 6 (a relative of Noticee 1)" over the full name, outside the order's own quotes.
- **Wrong forum.** If the document is a SAT, High Court or Supreme Court order, say that this skill is built for SEBI orders and that the summary may miss parts.
- **Plain words, in time order.** Explain each term once (e.g. "synchronised trade = two parties agree price and time first, then both place orders together").

<!-- shared:standard-rules start -->
## Standard rules (all Market Skills)
- **Wrong or no document.** If there is no document, ask for it. If the file is not the document type this skill reads, or is a news article or blog, say what it is and ask for the official filing. Use news only to find the filing.
- **Scanned or unreadable PDF.** If you cannot read the text, say so and ask for a text PDF. Never read numbers off a blurred image.
- **Tables.** Rows in extracted table text can swap with no sign. Check key tables (peers, financials, WACA, holdings) against the page image. If table text comes out in a scrambled order, read the table from the page image; if you cannot, use only the totals and say so.
- **Long or partial files.** If you could read only part of the document, say which pages or sections you read and which you did not. Never fill the gap from memory.
- **Page numbers.** Cite the printed page number. If it differs from the PDF page, say so once (for example, "printed page = PDF page − 2"). For pages with no printed number (such as the cover), cite "cover, PDF p. n".
- **Several documents.** Tag every figure with its document (for example, RHP p. 214 or AR FY25 p. 88). If two versions exist (DRHP and RHP, original and revised), use the latest and list what changed.
- **Check, not error.** When two figures in the document do not match, write "needs a check", never "error" or "mistake". Give both figures with their source, and one plain reason why both can be correct (for example, a different date or basis). Only a person who reads the pages can call it an error.
- **Not found is an answer.** If an item is not in the document, write "Not given in the document", never a guess.
- **Indian units.** Money in ₹ crore; dates as DD-MMM-YYYY. If the document uses ₹ million or ₹ lakh, keep its unit in the citation and show the crore figure as calculated (₹10 million = ₹1 crore; ₹100 lakh = ₹1 crore; ₹10,000 thousand = ₹1 crore; ₹1 billion = ₹100 crore). Amounts under ₹1 crore may be shown in ₹ lakh.
- **Formulas (label as calculated).** Net debt = total borrowings − cash and liquid investments (say whether lease liabilities, gold or metal loans, acquisition put-option liabilities and supplier finance are included; if they are material, show both versions). Receivable days = trade receivables ÷ revenue × 365. Inventory days = inventory ÷ (cost of materials consumed + purchases of stock-in-trade + change in inventories) × 365.
- **Your own numbers.** Label every figure you calculate yourself as "calculated", and show the inputs, so the user can repeat the sum.
- **No advice, if asked.** If the user asks "should I buy / sell / apply / invest?", say that this skill gives facts only and is not investment advice. Point to the output sections. The decision is theirs, ideally with a SEBI-registered adviser.
<!-- shared:standard-rules end -->

## Output, in this order
1. **Status first** — type of order (interim / final / settlement), date, whether it can be appealed, and any part that is still open.
2. **The story in 5 lines** — who, what SEBI found (final order) or alleged (interim order or show-cause notice) they did, or alleged and settled without admission (settlement order), when, how much money, what SEBI did.
3. **Timeline** — table: date → event (trades, investigation start, show-cause notice, hearing, order).
4. **How it was caught** — the data or pattern SEBI used (trade logs, KYC links, call records, price-volume pattern), in plain words.
5. **The rule involved** (found, alleged, or alleged and settled) — regulation and section (e.g. PFUTP Reg 3 and 4), each explained in one plain line.
6. **The penalty or settlement amount** (call a settlement payment "settlement amount", never "penalty") — money penalty, disgorgement with interest, market ban and its period, per person.
7. **Defences and SEBI's reply** — the main arguments of the noticees and why SEBI accepted or rejected them.
8. **The lesson** — 3 lines: one for retail investors, one for market intermediaries, one for compliance teams.
9. **Disclaimer** — "Educational summary of a public order, not legal or investment advice, or a research recommendation."

<!-- shared:self-check start -->
## Before you send (self-check)
- Every figure has a page, paragraph or source next to it, or is labelled "calculated".
- No verdict: nothing tells the user to buy, sell, subscribe, apply, tender, invest, switch or redeem, and nothing calls the security cheap, expensive or a good pick. No price target. No valuation claim from the document (undervalued, cheap, attractive) is repeated, except as the company's own claim, in quotes and attributed.
- Every mismatch is marked "needs a check".
- The sections are in the order above, and the disclaimer is the last line of the analysis.
<!-- shared:self-check end -->

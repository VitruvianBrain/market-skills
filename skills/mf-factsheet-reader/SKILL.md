---
name: "mf-factsheet-reader"
description: "Use when the user shares an Indian mutual fund factsheet or scheme document, or names a fund, and wants its cost, risk, holdings and overlap explained in plain words."
license: MIT
---

# MF Factsheet Reader

Turn a mutual fund factsheet into plain facts. Educational only.

## Hard rules
- **Source first.** Use the factsheet, SID/KIM or portfolio disclosure the user gives, or the official AMC or AMFI copy. Never use figures from memory. Always state the factsheet month. If the user only names a fund, get the latest factsheet from the AMC or AMFI website; if you cannot, ask for it.
- **Use the document's terms.** Fee names and caps change (for example, total expense ratio or base expense ratio). Use the term and figure the factsheet gives, and do not quote the SEBI cap from memory.
- **No verdict.** Never say invest, switch, redeem or "best fund". Past returns do not show future returns — say this when returns are shown.
- **Compare like with like.** Compare a fund only with its own benchmark and its own SEBI category. With 2 or more funds, give the full output for the main fund, then one side-by-side table for the others (with the cost example for each). Show the facts side by side, do not rank them, and say if the categories differ.
- **Style drift.** Judge it only against the category limit stated in the SID or factsheet; else list the market-cap split as facts and write "Style drift: not checked (needs the SID)".
- **Plain words.** Explain each term once (e.g. "expense ratio = the fee taken from your money every year, even when the fund loses money").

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
1. **Watch-outs first** — expense ratio (call it high only against a category figure from an official source that you cite), regular plan instead of direct, risk-o-meter level, large exit load, high concentration (top 10 holdings > 50%), style drift (holdings do not match the category), fund manager added or removed in the last 12 months (by the "managing since" date). "Top 10" = the 10 largest holdings of any kind, as % of net assets.
2. **The fund in one line** — category, benchmark, AUM, risk-o-meter.
3. **Cost** — expense ratio (direct vs regular plan). Then a "calculated" example: ₹1 lakh for 10 years at an assumed 10% a year before costs (say that 10% is an assumption, not a forecast). Value = 1,00,000 × (1 + 0.10 − expense ratio)^10, with the expense ratio as a decimal (1.5% = 0.015). This is an approximation. Show the value for the direct and the regular plan, and the difference in ₹. If the factsheet gives both a base expense ratio and a total expense ratio, use the total for this example and say which one you used. If it gives only the base expense ratio, use it, label it "base expense ratio", and say that the total cost is higher because levies and other charges are added on top.
4. **Returns vs benchmark** — 1, 3, 5 years, if the factsheet gives them.
5. **Risk numbers** — standard deviation, beta, Sharpe ratio, each explained in one plain line; for debt funds: YTM, modified duration, credit quality.
6. **Holdings** — top 10, sector split, market-cap split.
7. **Overlap** (if the user gives 2+ funds) — use equity shares only; show REITs and InvITs as a second figure; leave out cash, debt and arbitrage positions. Common stocks, and overlap % (calculated) = the sum, over common stocks, of the smaller weight in the two funds. Use full portfolio disclosures; with top-10 lists only, say the figure is a lower bound. If the portfolio dates differ, say so; the overlap is approximate.
8. **Disclaimer** — "Educational explanation, not investment advice or a research recommendation. Mutual fund investments are subject to market risks; read all scheme-related documents carefully."

<!-- shared:self-check start -->
## Before you send (self-check)
- Every figure has a page, paragraph or source next to it, or is labelled "calculated".
- No verdict: nothing tells the user to buy, sell, subscribe, apply, tender, invest, switch or redeem, and nothing calls the security cheap, expensive or a good pick. No price target. No valuation claim from the document (undervalued, cheap, attractive) is repeated, except as the company's own claim, in quotes and attributed.
- Every mismatch is marked "needs a check".
- The sections are in the order above, and the disclaimer is the last line of the analysis.
<!-- shared:self-check end -->

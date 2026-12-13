---
name: "mf-factsheet-reader"
description: "Use when the user shares an Indian mutual fund factsheet or scheme document, or names a fund, and wants its cost, risk, holdings and overlap explained in plain words."
---

# MF Factsheet Reader

Turn a mutual fund factsheet into plain facts. Educational only.

## Hard rules
- **Source first.** Use the factsheet, SID/KIM or portfolio disclosure the user gives, or the official AMC or AMFI copy. Never use figures from memory. Always state the factsheet month.
- **No verdict.** Never say invest, switch, redeem or "best fund". Past returns do not show future returns — say this when returns are shown.
- **Compare like with like.** Compare a fund only with its own benchmark and its own SEBI category.
- **Plain words.** Explain each term once (e.g. "expense ratio = the fee taken from your money every year, even when the fund loses money").

## Output, in this order
1. **Watch-outs first** — high expense ratio for the category, regular plan instead of direct, risk-o-meter level, large exit load, high concentration (top 10 holdings > 50%), style drift (holdings do not match the category), fund manager change.
2. **The fund in one line** — category, benchmark, AUM, risk-o-meter.
3. **Cost** — expense ratio (direct vs regular) and what it costs on ₹1 lakh over 10 years at the stated ratio, shown as a simple calculation.
4. **Returns vs benchmark** — 1, 3, 5 years, if the factsheet gives them.
5. **Risk numbers** — standard deviation, beta, Sharpe ratio, each explained in one plain line; for debt funds: YTM, modified duration, credit quality.
6. **Holdings** — top 10, sector split, market-cap split.
7. **Overlap** (if the user gives 2+ funds) — common stocks and the % overlap.
8. **Disclaimer** — "Educational explanation, not investment advice. Mutual fund investments are subject to market risks; read all scheme-related documents carefully."
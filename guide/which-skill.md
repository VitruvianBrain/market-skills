# Which skill

## Use when

- You have (or can get) an **official** Indian market document: DRHP/RHP, SEBI order, earnings transcript, annual report, exchange corporate-action filing, mutual fund factsheet / SID.
- You want a **structured, cited** reading.
- You want **weak points first** for diligence, teaching, or compliance study.
- “Not given in the document” is an acceptable answer.

## Skip when

- You want a **buy / sell / subscribe** call, a price target, or GMP talk.
- You only have a **news article** and will not fetch the filing.
- The PDF is a **blurry scan** and you cannot supply a text PDF or page images.
- You need a **valuation model** or DCF — that skill was not built (crowded + RA-rule risk).
- The question needs no document (“What is SEBI’s address?”) — answer it directly.

## Picker

| Trigger | Skill |
|---|---|
| IPO / DRHP / RHP (facts only) | `ipo-breakdown` |
| SEBI adjudication, WTM, settlement, interim order | `sebi-order-decoder` |
| “What did management promise last year?” | `earnings-promise-tracker` |
| Annual report / related parties / auditor notes | `annual-report-red-flags` |
| Bonus, split, buyback, rights, dividend, demerger, merger | `corporate-action-explainer` |
| Mutual fund factsheet, TER/BER, holdings, overlap | `mf-factsheet-reader` |

Match the **document type** first. Use a second skill only with the matching second document attached.

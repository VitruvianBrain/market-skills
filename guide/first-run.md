# First run

## 1. Load the skills

```bash
npx skills add VitruvianBrain/market-skills

# Or from a local clone:
bash tools/install-skills.sh
```

Restart the agent. Other paths: [setup.md](./setup.md).

## 2. Attach the filing

Use the official document, not a news summary.

| Goal | Document | Invoke |
|---|---|---|
| IPO red flags | DRHP / RHP PDF | `/ipo-breakdown` |
| SEBI order reading | SEBI order PDF | `/sebi-order-decoder` |
| Promise vs delivery | Call transcripts | `/earnings-promise-tracker` |
| Accounts / governance | Annual report | `/annual-report-red-flags` |
| Bonus / split / buyback | BSE/NSE announcement | `/corporate-action-explainer` |
| Fund cost and holdings | Factsheet / SID | `/mf-factsheet-reader` |

## 3. Read in order

Weak points or status first, then cited facts, then the short disclaimer. Missing items say **Not given in the document**.

## 4. Spot-check one figure

Open the cited page. Match → keep the run. Wrong page or a scan-only PDF → re-run with a clearer text PDF.

## Related

- [Which skill](./which-skill.md)
- [Reading loop](./reading-loop.md)
- [Rules](./rules.md)
- [`examples/`](../examples/)

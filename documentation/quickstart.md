# Quickstart

[← back to README](../README.md)

## Install

```bash
npx skills add VitruvianBrain/market-skills

# Or, from a local clone of this repo:
bash tools/install-skills.sh
```

Restart the agent. Paths for Claude.ai zip upload, Codex, Cursor, and manual copy: [install.md](./install.md).

## Attach the filing

Use the official document — not a news write-up.

| Goal | Document | Command |
|---|---|---|
| IPO red flags | DRHP / RHP PDF | `/ipo-breakdown` |
| SEBI case reading | SEBI order PDF | `/sebi-order-decoder` |
| Promise vs delivery | Call transcripts | `/earnings-promise-tracker` |
| Accounts / governance | Annual report | `/annual-report-red-flags` |
| Bonus / split / buyback | BSE/NSE announcement | `/corporate-action-explainer` |
| Fund cost and holdings | Factsheet / SID | `/mf-factsheet-reader` |

## Read the answer in order

Weak points or status come first, then cited facts, then the short disclaimer. Missing items are **Not given in the document** — not guessed.

## Spot-check one number

Open the cited page for any figure. Match → keep the run. Mismatch or scan-only PDF → treat as a draft and re-run with a clearer text PDF.

## More

- [When to use](./when-to-use.md)
- [How it works](./how-it-works.md)
- [The standard](./the-standard.md)
- [`examples/`](../examples/)

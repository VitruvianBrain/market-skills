# Quickstart

[← back to README](../README.md)

## 1. Install the pack

```bash
# When the repo is public (or you have access):
npx skills add VitruvianBrain/market-skills

# Or from a local clone:
bash tools/install-skills.sh
```

Restart your agent. See [install.md](./install.md) for Claude.ai zip upload, Cursor, Codex, and manual paths.

## 2. Attach an official document

Give the skill the filing itself — not a news article.

| You want | Attach | Invoke |
|---|---|---|
| IPO red flags | DRHP / RHP PDF | `/ipo-breakdown` or “run ipo-breakdown on this RHP” |
| SEBI case story | SEBI order PDF | `/sebi-order-decoder` |
| Promise vs delivery | Call transcripts | `/earnings-promise-tracker` |
| Accounts / governance flags | Annual report | `/annual-report-red-flags` |
| What a bonus/split does | BSE/NSE announcement | `/corporate-action-explainer` |
| Fund cost and holdings | Factsheet / SID | `/mf-factsheet-reader` |

## 3. Read the output in order

Every skill puts **weak points / status first**, then the facts with page or paragraph citations, then a short disclaimer. If something is missing from the document, it says **Not given** — it does not invent a figure.

## 4. Check one citation

Pick any number in the output. Open the cited page. If it matches, the run is useful. If not, treat the whole run as a draft and re-run with a clearer PDF (text, not a scan).

## Next

- [When to use](./when-to-use.md)
- [How it works](./how-it-works.md)
- [The standard](./the-standard.md)
- Real runs: [`examples/`](../examples/)

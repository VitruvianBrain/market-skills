# Market Skills

Six AI skills for reading Indian market filings: IPO offer documents, SEBI orders, earnings calls, annual reports, corporate-action notices, and mutual fund factsheets.

Each skill is a fixed reading procedure — official document only, every figure cited to a page or paragraph, weak points before narrative, and no buy / sell / subscribe language.

**Author:** Abhilash Rathod — trade surveillance and compliance, NISM PGDM (Securities Markets) · [abhilashrathod.com](https://abhilashrathod.com)

---

## Skills

| Skill | Input | Output |
|---|---|---|
| [ipo-breakdown](skills/ipo-breakdown/SKILL.md) | IPO DRHP / RHP | Red flags first, issue structure, financials, peers, risks — no price from memory |
| [sebi-order-decoder](skills/sebi-order-decoder/SKILL.md) | SEBI enforcement order | Story, timeline, detection method, penalty, lesson |
| [earnings-promise-tracker](skills/earnings-promise-tracker/SKILL.md) | Earnings call transcripts | Promise-vs-delivery scorecard |
| [annual-report-red-flags](skills/annual-report-red-flags/SKILL.md) | Annual report | Accounting, governance, related-party flags |
| [corporate-action-explainer](skills/corporate-action-explainer/SKILL.md) | Bonus / split / buyback / rights / dividend / demerger / merger filing | What happens to shares, step by step |
| [mf-factsheet-reader](skills/mf-factsheet-reader/SKILL.md) | Mutual fund factsheet | Cost, risk, holdings, overlap in plain words |

Worked runs on public filings: [`examples/`](./examples/).

---

## Install

```bash
npx skills add VitruvianBrain/market-skills
```

Or from a clone:

```bash
bash tools/install-skills.sh
```

Restart the agent, attach an **official** PDF, then invoke by name (`/ipo-breakdown`, “run sebi-order-decoder on this order”, …) or let the skill match the document type.

Claude.ai: zip a skill folder → Settings → Capabilities → Skills → upload.

Agent-specific paths (Codex, Cursor, plugin marketplace, manual copy): [documentation/install.md](./documentation/install.md).

---

## Try one

1. Install the pack.
2. Attach a public RHP or SEBI order PDF.
3. Run `/ipo-breakdown` or `/sebi-order-decoder`.
4. Open one cited page and spot-check a figure.

More detail: [documentation/quickstart.md](./documentation/quickstart.md).

---

## Reading rules

Every skill follows the same rules (also in [`shared/`](./shared/) and synced into each `SKILL.md`):

1. **Source first** — official document only; no numbers from memory.
2. **Cited** — page or paragraph on every figure.
3. **Weak points first** — red flags and “needs a check” before the story.
4. **No verdict** — no buy / sell / subscribe / price target.
5. **Plain words** — terms explained once, in time order.
6. **Check, not error** — mismatches wait for a human page read.

How a run proceeds: [documentation/how-it-works.md](./documentation/how-it-works.md) · When to use which skill: [documentation/when-to-use.md](./documentation/when-to-use.md) · Full standard: [documentation/the-standard.md](./documentation/the-standard.md).

---

## Tested filings

| Skill | Filing | Result |
|---|---|---|
| sebi-order-decoder | SEBI final order (front-running, 78 pp.) | Pass |
| earnings-promise-tracker | Titan — 5 calls, Q2 FY26 → Q2 FY27 | Pass with gaps → fixed |
| annual-report-red-flags | Titan AR FY26 | Pass with gaps → fixed |
| mf-factsheet-reader | PPFAS Nov 2026 | Pass with gaps → fixed |
| ipo-breakdown | German Green Steel full RHP | Pass with gaps |
| corporate-action-explainer | Tech Mahindra BSE filings | Pass with gaps |

A mismatch found by the agent is logged as **needs a check**, not as a proven error, until a person reads the page.

---

## Docs & policy

| Page | Contents |
|---|---|
| [Quickstart](./documentation/quickstart.md) | Install → attach → invoke → spot-check |
| [Install](./documentation/install.md) | `npx skills add`, local script, Claude.ai, Codex, manual |
| [How it works](./documentation/how-it-works.md) | Gate → read → cite → weak points → no verdict |
| [When to use](./documentation/when-to-use.md) | Use / don’t use, skill picker |
| [The standard](./documentation/the-standard.md) | Six pack rules + shared ops rules |

Also: [DISCLAIMER.md](./DISCLAIMER.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [SECURITY.md](./SECURITY.md)

---

## Disclaimer

See [DISCLAIMER.md](./DISCLAIMER.md). Education only. Not investment, tax or legal advice. Not research recommendations or investment advice under the SEBI (Research Analysts) or (Investment Advisers) Regulations. Author is not a SEBI-registered RA or IA. Personal project — not related to any employer.

## License

MIT — see [LICENSE](./LICENSE).

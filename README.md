# Market Skills — AI skills for Indian markets

Six AI skills that read Indian market documents the way a compliance analyst does: source first, weak points first, no verdicts.

Built by **Abhilash Rathod** — trade surveillance and compliance, NISM PGDM (Securities Markets). [abhilashrathod.com](https://abhilashrathod.com)

## The skills

| Skill | Give it | You get |
|---|---|---|
| [ipo-breakdown](skills/ipo-breakdown/SKILL.md) | An IPO DRHP / RHP | Red flags, issue structure, financials, peer valuation, risks |
| [sebi-order-decoder](skills/sebi-order-decoder/SKILL.md) | A SEBI enforcement order | The story, timeline, how it was caught, penalty, lesson |
| [earnings-promise-tracker](skills/earnings-promise-tracker/SKILL.md) | Earnings call transcripts | Promise-vs-delivery scorecard |
| [annual-report-red-flags](skills/annual-report-red-flags/SKILL.md) | An annual report | Accounting, governance and related-party flags |
| [corporate-action-explainer](skills/corporate-action-explainer/SKILL.md) | A bonus, split, buyback, rights, dividend, demerger or merger announcement | What happens to your shares, step by step |
| [mf-factsheet-reader](skills/mf-factsheet-reader/SKILL.md) | A mutual fund factsheet | Cost, risk, holdings and overlap in plain words |

## The standard every skill follows

1. **Source first** — reads only the official document. No figures from memory.
2. **Cited** — every number has a page or paragraph number.
3. **Weak points first** — red flags come before anything else.
4. **No verdict** — no buy / sell / subscribe calls, no price targets.
5. **Plain words** — each term explained once, in the order things happen.
6. **Check, not error** — a mismatch in a document is marked "needs a check" until a person reads the page.

## How to use

**Claude (claude.ai):** Settings → Capabilities → Skills → upload the skill folder (zipped).
**Claude Code:** copy a skill folder into `~/.claude/skills/`.
**Other AI tools:** paste the contents of `SKILL.md` as instructions, then attach your document.

## Examples

See [`examples/`](examples/) — test runs on real public documents, with their known gaps. (4 of 6 done, 2 drafts)

## Disclaimer

See [DISCLAIMER.md](DISCLAIMER.md). These skills are for education. They are not investment, tax or legal advice, and not research recommendations or investment advice under the SEBI (Research Analysts) or (Investment Advisers) Regulations.

## License

MIT — see [LICENSE](LICENSE).

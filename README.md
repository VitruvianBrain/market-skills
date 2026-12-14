# Market Skills — AI skills for Indian market filings

[![license](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![skills](https://img.shields.io/badge/skills-6-0EA5E9)](./skills)
[![standard](https://img.shields.io/badge/standard-source%20first-111111)](./documentation/the-standard.md)
[![docs](https://img.shields.io/badge/docs-documentation%2F-0EA5E9)](./documentation/quickstart.md)

> **Teach an agent to read Indian market documents the way a compliance analyst does — source first, weak points first, no verdicts.**

Generic chat invents numbers, buries red flags, and ends with soft advice. **Market Skills treat that as a procedure problem, not a prompting one.** Each skill is a locked playbook: official document only, every figure cited to a page or paragraph, mismatches marked “needs a check”, and a hard ban on buy / sell / subscribe language.

Reach for them on **IPO RHPs, SEBI orders, earnings transcripts, annual reports, corporate-action filings, and mutual fund factsheets**.

**Author:** Abhilash Rathod — trade surveillance and compliance, NISM PGDM (Securities Markets) · [abhilashrathod.com](https://abhilashrathod.com)

---

## Side-by-side: baseline chat vs Market Skills

Same document class, two behaviours. Full transcripts of real runs live in [`examples/`](./examples/).

> **Document.** A public SEBI final order on front-running (78 pages).

<details>
<summary>Expand the full side-by-side</summary>

<br/>

<table>
<tr>
<th width="50%">🟦 Baseline (generic chat)</th>
<th width="50%">🟧 With <code>sebi-order-decoder</code></th>
</tr>
<tr>
<td valign="top">

Summarises “who did what” from memory-shaped prose.

- Mixes interim and final facts without status.
- Soft-labels people “guilty” beyond the order’s wording.
- Drops paragraph citations.
- Often ends with “investors should be careful” advice tone.

**What’s missing:** appealability, settlement-vs-finding, how SEBI caught it, per-noticee penalty table, and a lesson split for retail / intermediary / compliance.

</td>
<td valign="top">

Runs the locked output order:

- **Status first** — final vs interim vs settlement; SAT appeal note (incl. s.15JB(4) for settlements).
- **Story in 5 lines** with para cites.
- **Timeline**, **how it was caught**, **rule**, **penalty table**, **defences**, **lesson** (3 audiences).
- Ends with the educational disclaimer — **no investment advice**.

See the worked example: [`examples/sebi-order-decoder.md`](./examples/sebi-order-decoder.md).

</td>
</tr>
</table>

</details>

---

## The skills

| Skill | Give it | You get |
|---|---|---|
| [ipo-breakdown](skills/ipo-breakdown/SKILL.md) | IPO DRHP / RHP | Red flags first, issue structure, financials, peers, risks — no price from memory |
| [sebi-order-decoder](skills/sebi-order-decoder/SKILL.md) | SEBI enforcement order | Story, timeline, detection method, penalty, lesson |
| [earnings-promise-tracker](skills/earnings-promise-tracker/SKILL.md) | Earnings call transcripts | Promise-vs-delivery scorecard |
| [annual-report-red-flags](skills/annual-report-red-flags/SKILL.md) | Annual report | Accounting, governance, related-party flags |
| [corporate-action-explainer](skills/corporate-action-explainer/SKILL.md) | Bonus / split / buyback / rights / dividend / demerger / merger filing | What happens to shares, step by step |
| [mf-factsheet-reader](skills/mf-factsheet-reader/SKILL.md) | Mutual fund factsheet | Cost, risk, holdings, overlap in plain words |

---

## Install

One command (agent auto-detect via the [`skills`](https://github.com/vercel-labs/skills) CLI):

```bash
npx skills add VitruvianBrain/market-skills
```

From a local clone:

```bash
bash tools/install-skills.sh
```

Then restart the agent. Attach an **official** PDF and invoke by name (`/ipo-breakdown`, “run sebi-order-decoder on this order”, …) or let the skill match the document type.

Claude.ai: zip a skill folder → Settings → Capabilities → Skills → upload.

Full paths (Codex, Cursor, manual curl, plugin marketplace): **[documentation/install.md](./documentation/install.md)**.

---

## Quickstart

```text
1. Install the pack
2. Attach German Green Steel RHP (or any official filing)
3. /ipo-breakdown
4. Open one cited page and spot-check a figure
```

More: **[documentation/quickstart.md](./documentation/quickstart.md)**.

---

## How it works

A single-agent procedure with a hard wall against hallucination:

1. **Gate** — refuse news blogs and wrong document types; ask for the official filing.
2. **Read** — use only the attached / official source. No numbers from memory.
3. **Cite** — page or paragraph on every fact; label calculations.
4. **Surface risk first** — red flags and “needs a check” before narrative.
5. **No verdict** — facts only; educational disclaimer last.

Deep dive: **[documentation/how-it-works.md](./documentation/how-it-works.md)** · Standard: **[documentation/the-standard.md](./documentation/the-standard.md)** · When to use: **[documentation/when-to-use.md](./documentation/when-to-use.md)**.

---

## Results (real filings)

All six skills have been run on official public documents. Spot checks matched the cited pages; remaining gaps are listed in each example (and skills were patched from those gaps).

| Skill | Filing used | Outcome |
|---|---|---|
| sebi-order-decoder | SEBI final order (front-running, 78 pp.) | Pass |
| earnings-promise-tracker | Titan — 5 calls, Q2 FY26 → Q2 FY27 | Pass with gaps → fixed |
| annual-report-red-flags | Titan AR FY26 | Pass with gaps → fixed |
| mf-factsheet-reader | PPFAS Nov 2026 | Pass with gaps → fixed |
| ipo-breakdown | German Green Steel full RHP | Pass with gaps |
| corporate-action-explainer | Tech Mahindra BSE filings | Pass with gaps |

Worked outputs: [`examples/`](./examples/). Methodology note: a mismatch found by the agent is logged as **needs a check**, not as a proven error, until a person reads the page.

---

## Documentation

| Page | What’s in it |
|---|---|
| [Quickstart](./documentation/quickstart.md) | Install → attach filing → invoke → spot-check |
| [Install](./documentation/install.md) | `npx skills add`, local script, Claude.ai zip, Codex, manual |
| [How it works](./documentation/how-it-works.md) | Gate → read → cite → weak points → no verdict |
| [When to use](./documentation/when-to-use.md) | Use / don’t use, skill picker |
| [The standard](./documentation/the-standard.md) | The six pack rules + shared ops rules |

Also: [DISCLAIMER.md](./DISCLAIMER.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [SECURITY.md](./SECURITY.md) · [`.claude-plugin/`](./.claude-plugin/)

---

## The standard (short)

1. **Source first** — official document only.
2. **Cited** — page or paragraph on every number.
3. **Weak points first** — flags before story.
4. **No verdict** — no buy / sell / subscribe / price target.
5. **Plain words** — terms explained once, in time order.
6. **Check, not error** — mismatches wait for a human page read.

---

## Disclaimer

See [DISCLAIMER.md](./DISCLAIMER.md). Education only. Not investment, tax or legal advice. Not research recommendations or investment advice under the SEBI (Research Analysts) or (Investment Advisers) Regulations. Author is not a SEBI-registered RA or IA. Personal project — not related to any employer.

---

## License

MIT — see [LICENSE](./LICENSE).

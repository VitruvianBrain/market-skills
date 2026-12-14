# How it works

[← back to README](../README.md)

Market Skills are **document procedures**, not a second model. Each skill is a strict playbook the agent must follow when you attach an Indian market filing.

## The loop

1. **Gate the document.** If there is no official filing, or the file is news / a blog / the wrong type, the skill stops and asks for the right document.
2. **Read only what is given.** Figures come from the attached PDF or official URL. Memory is banned for numbers.
3. **Cite every claim.** Page number (or SEBI paragraph). Calculated figures are labelled `calculated` with inputs shown.
4. **Surface weak points first.** Red flags, status, missing pages, and “needs a check” mismatches appear before the narrative.
5. **No verdict.** No buy / sell / subscribe / tender / switch. Facts and structure only.
6. **Self-check.** Before sending, the skill re-reads its own output against the shared checklist (citations, no advice language, mismatches marked).

Shared rules live in [`shared/`](../shared/) and are synced into every `SKILL.md` by `python3 tools/sync-shared.py`.

## Why this shape

Generic chat answers on markets fail in three ways:

- They invent a number that “sounds right”.
- They bury the bad news under a summary.
- They end with a soft recommendation.

These skills invert that: **source → cite → weak points → plain story → disclaimer**.

## Isolation from advice risk

The pack is built for education and document literacy under SEBI Research Analyst / Investment Adviser rules as interpreted for a **non-registered** author:

- Facts only; no price targets; no GMP; no “cheap / expensive”.
- A mismatch in the document is **needs a check**, not an “error”, until a person reads the page.
- The [disclaimer](../DISCLAIMER.md) states the author is not a SEBI-registered RA or IA.

## Cost

One skill run ≈ one long document read in your agent. There is no multi-agent fan-out. Cost scales with PDF length and how much of the file the agent can load. For RHPs and annual reports, upload the file; do not rely on a partial web fetch.

## Companion pieces

| Piece | Role |
|---|---|
| `skills/*/SKILL.md` | Runnable skill |
| `shared/*.md` | Master rules, synced into skills |
| `examples/` | Real test runs on public filings |
| `tools/pdf2txt.js` | Local PDF → text helper (macOS PDFKit) |
| `tools/sync-shared.py` | Keep shared blocks identical across skills |
| `tools/install-skills.sh` | Copy pack into `~/.claude/skills/` |

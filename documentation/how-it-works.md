# How it works

[← back to README](../README.md)

Market Skills are document playbooks. The agent follows a fixed order when you attach an Indian market filing; it is not a second model or a multi-agent swarm.

## Steps in a run

1. **Gate.** No official filing, or a news/blog/wrong type → stop and ask for the right document.
2. **Read.** Numbers come only from the attached PDF or official URL. Memory is not allowed for figures.
3. **Cite.** Page number (or SEBI paragraph). Self-calculated figures are labelled `calculated` with inputs shown.
4. **Weak points first.** Red flags, status, unread pages, and “needs a check” mismatches before the narrative.
5. **No verdict.** No buy / sell / subscribe / tender / switch. Facts and structure only.
6. **Self-check.** Before send, the shared checklist in each skill is applied (citations, no advice language, mismatches marked).

Pack-wide rules live in [`shared/`](../shared/) and are written into every `SKILL.md` by `python3 tools/sync-shared.py`.

## Why the order is fixed

Unconstrained chat on market PDFs often:

- invents a plausible number,
- hides the bad news under a summary,
- ends with soft “be careful” advice.

These skills force the opposite path: **source → cite → weak points → plain story → disclaimer**.

## Advice boundary

The pack is for education and document literacy. The author is not a SEBI-registered Research Analyst or Investment Adviser ([DISCLAIMER.md](../DISCLAIMER.md)):

- Facts only; no price targets; no GMP; no “cheap / expensive” verdicts.
- A document mismatch is **needs a check**, not an “error”, until a person reads the page.

## Cost

One run ≈ one long document read inside your existing agent. There is no parallel fan-out. Cost grows with PDF length and how much of the file the agent can load. Prefer uploading RHPs and annual reports over partial web fetches.

## Repo layout

| Path | Role |
|---|---|
| `skills/*/SKILL.md` | Runnable skill |
| `shared/*.md` | Master rules, synced into skills |
| `examples/` | Real test runs on public filings |
| `tools/pdf2txt.js` | Local PDF → text helper (macOS PDFKit) |
| `tools/sync-shared.py` | Keep shared blocks identical across skills |
| `tools/install-skills.sh` | Copy pack into a skills directory |

# Security

## Scope

Market Skills are Markdown playbooks. They do not open network sockets, store credentials, or run a server. Risk is mainly **incorrect document handling** and **accidental advice language**.

## Report

If you find a way a skill instructs the agent to invent figures, skip citations, or produce buy/sell guidance, open a private report to the maintainer via GitHub Security Advisories on this repo (when enabled), or email via [abhilashrathod.com](https://abhilashrathod.com).

## Please do not

- Upload non-public filings into public issues or PRs.
- Paste API keys, broker credentials, or KYC data into examples.

## Maintainer response

Document-integrity issues (hallucination instructions, missing “needs a check” rules) are treated as high priority and patched in `shared/` + all skills via `tools/sync-shared.py`.

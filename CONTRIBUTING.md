# Contributing

Thanks for improving Market Skills.

## In scope

- Fixes to a skill’s **procedure** (citation habit, hard rule, output order).
- Shared-rule edits in `shared/`, then `python3 tools/sync-shared.py`.
- New **examples** from public official filings, with known gaps listed at the end.
- Clearer install / docs under `documentation/`.

## Out of scope

- Buy / sell / subscribe language, price targets, GMP, or valuation verdicts.
- Figures from memory or news without the official filing.
- Employer data, private orders, or non-public material.
- A general “company valuation” skill (RA-rule and crowdedness).

## Editing a skill

1. Change `shared/*.md` for pack-wide rules, or `skills/<name>/SKILL.md` for one skill.
2. After `shared/` edits, run `python3 tools/sync-shared.py` (`--check` before commit / in CI).
3. Keep YAML `description` on one line (≤600 characters) for Codex compatibility.
4. Re-run on a public filing when output shape changes; update `examples/` if needed.
5. Do not call a mismatch an “error” until a human has read the cited page.

## Style

- Simple English. Weak points first.
- Cite pages / paragraphs.
- Educational disclaimer last in the analysis output.

## License

MIT. Contributions are under the same license.

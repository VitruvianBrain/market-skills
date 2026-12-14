# Contributing

Thanks for wanting to improve Market Skills.

## What belongs here

- Fixes to a skill’s **procedure** (wrong citation habit, missing hard rule, clearer output order).
- Shared-rule improvements in `shared/`, then re-sync with `python3 tools/sync-shared.py`.
- New **examples** from public official filings, with known gaps listed at the end.
- Install / docs clarity in `documentation/`.

## What does not belong here

- Buy / sell / subscribe language, price targets, GMP, or valuation verdicts.
- Figures copied from memory or from news without the official filing.
- Employer data, private orders, or anything that is not public.
- A general “company valuation” skill (rejected for RA-rule and crowdedness reasons).

## How to change a skill

1. Edit `shared/*.md` for pack-wide rules, or `skills/<name>/SKILL.md` for skill-specific rules.
2. If you touched `shared/`, run `python3 tools/sync-shared.py` (use `--check` in CI / before commit).
3. Keep YAML `description` on **one line** (Codex-friendly, ≤600 chars).
4. Re-run the skill on a public filing when the change affects output; update `examples/` if the story changes.
5. Do not claim a mismatch is an “error” until a human has read the cited page.

## Style

- Simple English. Weak points first.
- Cite pages / paragraphs.
- Educational disclaimer stays last in the analysis output.

## License

MIT. By contributing you agree your changes are under the same license.

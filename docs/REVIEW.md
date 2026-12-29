# Review Process

How changes are reviewed in this repository. For a reading order and review checks, see docs/REVIEWER_GUIDE.md; for decision-making, see docs/GOVERNANCE.md.

## What gets reviewed

- Pull requests: code, docs, parameters, experiment design, results, and figures.
- Direct commits by the maintainer follow the same checks as a self-review; the commit message records what changed and why.
- Design-level changes (method, tiers, metrics, parameters) are discussed in an issue before implementation (docs/COMMUNITY.md).

## Review checklist

Correctness and honesty:

- [ ] Claims match evidence; no invented data, results, or citations
- [ ] Placeholders remain labeled; plans are not written as completed work
- [ ] Numbers have units, tier/variant context, and denominators for rates
- [ ] Figures/tables are generated from logged data, not hand-edited

Consistency:

- [ ] Terms match docs/TERMINOLOGY.md; formatting matches docs/STYLE.md
- [ ] New or renamed docs are synced in docs/INDEX.md, README, and CHANGELOG.md
- [ ] Cross-references updated (e.g. METHOD, EXPERIMENTS, PARAMETERS stay in agreement)
- [ ] Links work; headings and alt text pass docs/ACCESSIBILITY.md

Code and experiments (when present):

- [ ] Tests added or updated at the right level (docs/TESTING.md)
- [ ] Parameter changes state old and new values and the reason
- [ ] Experiment changes keep the protocol valid (docs/EVALUATION_PROTOCOL.md); invalid-run rules are not loosened to drop bad results
- [ ] No personal data, credentials, or private recordings (docs/PRIVACY.md)

## How review works

1. Author opens a PR with the template filled in: what, why, how checked.
2. Reviewer reads for the checklist above, comments on specific lines, and distinguishes blocking issues from suggestions ("nit:").
3. Author addresses comments or explains disagreements; unresolved design questions go back to an issue.
4. Merge when checks pass and discussion is resolved. The maintainer merges (docs/GOVERNANCE.md).

## Tone

Review the work, not the person. Be specific, assume good intent, and explain the reasoning behind requested changes (CODE_OF_CONDUCT.md). Small, focused PRs get faster, better reviews than large mixed ones.

## Self-review

Before requesting review - or before a direct commit - re-read your own diff as a stranger would: check the checklist, preview rendered Markdown, and verify every link and number you touched.

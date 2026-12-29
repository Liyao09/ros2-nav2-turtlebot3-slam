# Governance

How decisions are made in this project. It is a small, single-maintainer research repository; this document keeps that lightweight but explicit, and can grow if contributors join.

## Roles

- Maintainer: @Liyao09. Final decisions on scope, method, experiment design, releases, and merges.
- Contributors: anyone sending issues or pull requests (CONTRIBUTING.md). Contributors are credited in the GitHub contributors graph and, for paper-related work, discussed in docs/ACKNOWLEDGMENTS.md.
- Users/readers: feedback via issues (docs/SUPPORT.md).

## Decision making

- Day-to-day changes (docs fixes, clarifications, small improvements): maintainer discretion, recorded in commit messages and CHANGELOG.md.
- Substantive changes (method, experiment tiers/metrics, parameters, roadmap): discussed in a GitHub issue first; the decision and rationale are recorded in docs/DESIGN_DECISIONS.md.
- Research integrity decisions are not negotiable by convenience: no invented data or citations, placeholders stay marked, negative results are reported (docs/ETHICS_SAFETY.md, docs/BIBLIOGRAPHY_NOTES.md).
- Disagreements: discuss in the issue with evidence (data, references, reproducible runs); the maintainer decides, and the reasoning is written down so it can be revisited.

## Contributions and review

- Pull requests follow the PR template; the maintainer reviews for correctness, consistency with design docs, and reproducibility.
- Changes to results must be recomputable from logs; changes to references must be verified citations.
- Conduct expectations: CODE_OF_CONDUCT.md. Security reports: SECURITY.md (private).

## Releases and versioning

- Milestone-based releases per docs/RELEASE_NOTES.md (v0.1.0 baseline, v0.2.0 predictive DWB, v0.3.0 results, v1.0.0 paper-ready).
- Citation metadata in CITATION.cff is updated at each tagged release.

## Changing this document

Governance changes are proposed in an issue and, if accepted, committed with the rationale. If the project gains regular contributors, revisit roles (e.g. co-maintainers, review requirements) here first.

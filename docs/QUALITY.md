# Quality

Quality standards for docs, code, experiments, and media in this project. Review: docs/REVIEW.md. Testing: docs/TESTING.md. Constraints: docs/CONSTRAINTS.md.

Last updated: 2026-12-30

## Documentation quality

- Commands are copyable and either tested or labeled untested.
- Placeholders are labeled as placeholders; nothing invented (data, citations, DOIs, accounts).
- New or renamed docs are synced into docs/INDEX.md, README, and CHANGELOG.md in the same change.
- Terms follow docs/TERMINOLOGY.md; units are SI with spaces; dates are ISO format.
- Links point to real files; demo material is labeled with which variant it shows.

## Code quality (when ROS code is added)

- Follow docs/STYLE.md and .editorconfig; keep changes small and reviewable.
- The predictive variant falls back to stock DWB behavior when no valid trajectory exists.
- No credentials, personal data, or machine-specific absolute paths in committed code or logs.

## Experiment quality

- Protocol fixed before running (docs/EVALUATION_PROTOCOL.md); every run logged, including failures and negative results.
- Invalid runs only for the listed technical reasons; bad outcomes are valid data.
- Figures and tables are generated from logged data by script, never hand-edited.
- Claims match the evidence: report uncertainty, do not overclaim from 10 runs per cell.

## Media quality

- Videos state the variant shown (original DWB baseline vs predictive) and that it is simulation.
- Captions or a text summary accompany demo media where practical (docs/ACCESSIBILITY.md).

## Quality gates

- Before merging: docs/REVIEW.md checklist passes.
- Before a release: docs/RELEASE_PROCESS.md checklist passes and milestone exit criteria are met with evidence.

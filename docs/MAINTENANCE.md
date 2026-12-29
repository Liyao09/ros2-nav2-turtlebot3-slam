# Maintenance

Maintenance expectations and routines for this repository. Maintainer: @Liyao09. This is a research project, not a production package: maintenance follows the research milestones in docs/ROADMAP.md.

## Current state

- Pre-1.0, documentation-first; no tagged releases yet (docs/RELEASE_NOTES.md, docs/STATUS.md).
- Baseline demo works in simulation; predictive variant and experiment results are not yet in the repository.
- Support is best-effort (docs/SUPPORT.md).

## Routine checks

- Issues and pull requests: triage when they arrive; label bugs, questions, and enhancements; close duplicates with a pointer.
- Docs consistency: when a document is added or renamed, update docs/INDEX.md, the README docs index, and CHANGELOG.md in the same change where practical.
- Placeholders: RESULTS and REFERENCES stay clearly marked until replaced with real data and verified citations; never let a placeholder read as finished.
- Links: periodically check internal doc links and external references (Nav2, SLAM Toolbox, TurtleBot3, ROS 2 docs) for breakage or version drift.
- Dependencies: when ROS 2 / Nav2 / SLAM Toolbox versions change, re-verify docs/SETUP.md commands and docs/PARAMETERS.md values against the installed versions and record them (docs/REPRODUCIBILITY.md).

## Change policy

- Small fixes (typos, broken links, clarifications) can go straight to main with a clear commit message.
- Method, experiment-design, or metric changes: open an issue first, and update the affected design docs (METHOD, EXPERIMENTS, METRICS, DESIGN_DECISIONS) together.
- Parameter changes during an experiment batch start a new batch (docs/EVALUATION_PROTOCOL.md); do not silently retune mid-batch.
- Results are only changed by recomputing from logs, never by editing numbers by hand.

## Releases

Follow the release checklist in docs/RELEASE_NOTES.md: CHANGELOG, release notes, CITATION.cff version, STATUS/README consistency, GitHub tag, recorded environment versions.

## If maintenance pauses

If the project becomes inactive, update docs/STATUS.md and the README to say so, and leave issues/PRs in a state others can pick up. Archived is better than silently stale.

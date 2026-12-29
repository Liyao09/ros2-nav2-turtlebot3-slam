# Reviewer Guide

Guide for reviewers of this repository, a future paper, or a pull request: what to look at, in what order, and what stage the work is at. Current status: baseline simulation complete, predictive variant designed, experiments planned, results and references still placeholders (docs/STATUS.md).

## Reading order (15 minutes)

1. README - what the project is, demo, stack, results so far.
2. docs/STATUS.md and docs/NEXT_STEPS.md - current state and immediate checklist.
3. docs/METHOD.md - predictive DWB design (detection/tracking, multi-frame velocity, 1-2s prediction, scoring).
4. docs/EXPERIMENTS.md and docs/METRICS.md - tiers and metrics.
5. docs/ARCHITECTURE_DIAGRAM.md - system, method, and experiment-loop diagrams.

## Deeper review

- Design rationale: docs/DESIGN_DECISIONS.md, docs/RELATED_WORK.md, docs/RISKS.md.
- Evaluation fairness: docs/EVALUATION_PROTOCOL.md (validity rules, paired conditions), docs/ABLATIONS.md, docs/ANALYSIS.md (small-sample handling).
- Reproducibility: docs/SETUP.md, scripts/README.md, docs/REPRODUCIBILITY.md, docs/DEPENDENCIES.md, docs/PARAMETERS.md.
- Integrity and scope: docs/ETHICS_SAFETY.md, docs/BIBLIOGRAPHY_NOTES.md; placeholders in docs/RESULTS.md and docs/REFERENCES.md are labeled and must not be read as finished.

## What to check in a pull request

- Correctness and consistency with the design docs; design changes update METHOD/EXPERIMENTS/METRICS/DESIGN_DECISIONS together.
- Results recomputable from logs; references verified (authors, venue, year, DOI); no invented numbers or citations.
- Parameters recorded; no silent retuning mid-batch (docs/EVALUATION_PROTOCOL.md).
- Docs index, README index, and CHANGELOG updated when documents change (docs/MAINTENANCE.md).
- Tests per docs/TESTING.md layers that apply; style per docs/STYLE.md.

## Known limitations to keep in mind

- Simulation only so far; simulated pedestrians are more predictable than real people.
- 10 runs per tier is a small sample; claims should match the uncertainty.
- Lidar velocity estimation quality at 1.5 m/s / 5 pedestrians is unproven until measured.
- ROS 2 Lyrical package versions and DWB parameter values still need end-to-end verification (docs/NEXT_STEPS.md).

## Feedback

Open a GitHub issue with specifics (docs/SUPPORT.md). Security concerns go privately per SECURITY.md. Conduct expectations: CODE_OF_CONDUCT.md.

# Continuous Integration

CI plan for this repository. There is no CI workflow yet: the project is documentation-first and the ROS code lands when it is run (docs/STATUS.md, docs/TESTING.md). This file records what CI should do at each stage so it can be added without redesign.

## Stage 1: documentation checks (now)

Cheap checks that fit the current repo, runnable on every push/PR:

- Markdown lint for README and docs/ (headings, lists, trailing whitespace).
- Internal link check: doc-to-doc links, README docs index, docs/INDEX.md entries all resolve.
- CITATION.cff validation against the Citation File Format schema.
- No placeholder regressions: RESULTS/REFERENCES remain marked as placeholders until replaced.

## Stage 2: code checks (with the ROS implementation)

- Build the ROS 2 workspace in a pinned container image matching docs/SETUP.md versions; record the image and package versions.
- Unit tests for pure logic (velocity estimation, prediction, scoring, metrics) per docs/TESTING.md.
- Lint/format checks for the languages used; keep them fast enough to run on every PR.

## Stage 3: simulation checks (selective)

- Headless simulation smoke test (Gazebo + SLAM Toolbox + Nav2, static scene, goal reached) on a schedule or on demand, not necessarily every PR: it is slow and timing-sensitive.
- The full stratified evaluation (180 runs) never runs in CI; it is an experiment batch with its own protocol (docs/EVALUATION_PROTOCOL.md). CI may run one fixed-seed regression scenario.

## Principles

- CI must be reproducible: pinned versions, no dependence on a maintainer's machine state.
- A red check is investigated, not bypassed; flaky simulation checks are quarantined with an issue, not silently retried until green.
- Keep secrets out of workflows; this repo needs none for the checks above.
- When a workflow is added under .github/workflows/, update this file with what it runs, when it triggers, and how to reproduce it locally.

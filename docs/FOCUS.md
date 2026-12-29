# Focus

What this project is focused on now, and what it is deliberately not doing. Planning: docs/PLANNING.md. Status: docs/STATUS.md. Next steps: docs/NEXT_STEPS.md.

Last updated: 2026-12-30

## Current focus

M1: a reproducible baseline. Verify the setup and launch commands end to end on WSL2/Ubuntu/ROS 2 Lyrical, record package versions, and confirm the baseline (3 goals reached) can be repeated from the docs alone.

## Why this, why now

- Every later claim (predictive DWB, stratified results, paper) depends on a baseline others can reproduce.
- The design and protocol are already documented; the missing piece is verified execution.

## Not now

- Predictive DWB implementation (M2) - waits until the baseline is verified and ROS code is run.
- Stratified experiments (M3) - no runs before the protocol can be executed as written.
- Paper drafting (M4) - references stay labeled placeholders until verified.
- Real-robot deployment, new planners, or scope beyond corridor pedestrian avoidance.

## Focus rules

- One milestone at a time; new ideas go to the backlog (docs/PROJECT_BOARD.md), not into the current milestone.
- If work does not serve the current focus, write it down and defer it.
- Changing focus is a decision: record it in docs/DECISION_LOG.md and update this file.

# Planning

How planning works in this project, and the current plan at a glance. Milestones and exit criteria: docs/MILESTONES.md. Immediate tasks: docs/NEXT_STEPS.md. Board: docs/PROJECT_BOARD.md. Weekly rhythm: docs/WEEKLY_LOG.md.

Last updated: 2026-12-29

## Planning horizons

| Horizon | Document | Updated when |
| --- | --- | --- |
| Project | docs/ROADMAP.md, docs/MILESTONES.md | Scope or order changes |
| Milestone | docs/NEXT_STEPS.md | Tasks complete or new ones appear |
| Week | docs/WEEKLY_LOG.md | End of each week |
| Day/session | Issues and the board | As work moves |

## Principles

- Plan in evidence, not dates alone: a milestone ends when its exit criteria are met (docs/MILESTONES.md).
- One milestone at a time; later work stays in the backlog until the current one closes.
- Fix the protocol before running experiments; changes after results exist are recorded in docs/DECISION_LOG.md with reasons.
- Keep the plan honest: slip is recorded with its cause, scope cuts are explicit, and negative results are reported.
- Small, verifiable steps: prefer a checked launch command over a large untested change.

## Current plan

1. M1 reproducible baseline (v0.1.0): verify setup and launch commands end to end, record versions.
2. M2 predictive DWB (v0.2.0): implement 1-2s prediction with lidar multi-frame velocity; stock-DWB fallback.
3. M3 stratified experiments (v0.3.0): 9 tiers, 10 runs per tier per variant, 180 runs; analysis and figures from logs.
4. M4 paper-ready (v1.0.0): verified references, paper draft, release.

## Changing the plan

- Small reordering: update docs/NEXT_STEPS.md and the board.
- Scope, protocol, or milestone changes: open an issue first, then record the decision in docs/DECISION_LOG.md and update the affected docs (INDEX, README, CHANGELOG as needed).

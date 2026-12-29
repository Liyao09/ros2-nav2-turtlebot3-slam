# Reliability

How reliability is pursued and measured in simulation, experiments, and the repository itself. Quality: docs/QUALITY.md. Troubleshooting: docs/TROUBLESHOOTING.md. Reproducibility: docs/REPRODUCIBILITY.md.

Last updated: 2026-12-30

## Simulation reliability

- Known failure modes are documented with fixes: Gazebo (gz) starting paused, RViz software rendering (LIBGL_ALWAYS_SOFTWARE=1 rviz2).
- A run that crashes, stays paused, or loses localization for unrelated reasons is invalid and rerun (docs/EVALUATION_PROTOCOL.md); the reason is logged.
- Record environment and package versions for every experiment batch so failures can be reproduced.

## Navigation reliability

- Baseline first: stock DWB behavior (3 goals reached; pedestrian baseline demo) is the reference every variant is compared against.
- The predictive variant must fall back to stock DWB behavior when no valid trajectory exists, so prediction can only change behavior when it has a valid plan.
- Watch for freezing, oscillation, and recovery behaviors in metrics, not only collisions.

## Experiment reliability

- Fixed tiers and run counts (9 tiers, 10 runs per tier per variant); no cherry-picking runs.
- Raw logs are immutable; analysis and figures are regenerated from logs by script.
- Report variance and negative results; a reliable negative result beats an unreliable positive one.

## Repository reliability

- Docs stay in sync (INDEX, README, CHANGELOG) so links and claims do not rot.
- Placeholders are labeled; a reader can always tell what is verified and what is planned.
- Small commits with clear messages make any change easy to find and revert.

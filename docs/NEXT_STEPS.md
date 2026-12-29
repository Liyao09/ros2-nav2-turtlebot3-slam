# Next Steps

Immediate next steps, in order. Longer-term milestones: docs/ROADMAP.md; current state: docs/STATUS.md. Last updated: 2026-12-29.

Documentation is in place. The next phase is running code: ROS implementation is added when the user runs it, not before.

## 1. Verify the baseline end to end (v0.1.0)

- [ ] On WSL2/Ubuntu, follow docs/SETUP.md and confirm ROS 2 Lyrical package names/versions; record exact versions in docs/REPRODUCIBILITY.md.
- [ ] Run the launch commands in scripts/README.md: Gazebo, SLAM Toolbox, Nav2, RViz; confirm simulation time advances and the map builds.
- [ ] Reproduce the baseline check: send goals, confirm 3 goals reached in the static scene; record TURTLEBOT3_MODEL and rendering mode.
- [ ] Verify docs/PARAMETERS.md values against the installed Nav2 parameter files; correct any drift.
- [ ] Turn verified launch commands into helper scripts if useful.

## 2. Implement the predictive variant (v0.2.0)

- [ ] Lidar cluster detection and tracking with persistent IDs (docs/METHOD.md).
- [ ] Multi-frame velocity estimation; validate separately at 0.5/1.0/1.5 m/s before full experiments.
- [ ] 1-2s constant-velocity prediction and prediction-aware DWB scoring; no valid tracks = stock DWB behavior.
- [ ] Unit/component tests per docs/TESTING.md; record all new parameters.

## 3. Run the stratified experiments (v0.3.0)

- [ ] Corridor scenarios with oncoming pedestrians (docs/SCENARIOS.md); automate reset/launch/logging.
- [ ] 9 tiers (1/3/5 pedestrians x 0.5/1.0/1.5 m/s) x 2 variants x 10 runs per docs/EVALUATION_PROTOCOL.md, paired seeds/conditions.
- [ ] Compute collisions, success rate, completion time, minimum distance, and sway from logs; fill docs/RESULTS.md and figures (docs/FIGURES.md).
- [ ] Run planned ablations (docs/ABLATIONS.md), starting with the prediction-horizon sweep.

## 4. Paper preparation (v1.0.0)

- [ ] Replace docs/REFERENCES.md placeholders with verified citations (docs/BIBLIOGRAPHY_NOTES.md).
- [ ] Draft from docs/PAPER_OUTLINE.md and docs/RELATED_WORK.md; report negative results too.
- [ ] Tag the release and update CITATION.cff (docs/VERSIONING.md, docs/RELEASE_NOTES.md).

## Housekeeping

- [ ] Keep docs/INDEX.md, the README index, and CHANGELOG.md in sync when documents change (docs/MAINTENANCE.md).
- [ ] Update docs/STATUS.md and this file as steps complete; check items off rather than deleting them.

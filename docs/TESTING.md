# Testing

Testing strategy for this project. Currently documentation-first with a simulation baseline; automated tests are added with the ROS code when it is run. This file defines what to test at each layer so implementation work has a target.

## Layers

1. Unit tests (pure logic, no ROS/Gazebo): velocity estimation from synthetic track positions, constant-velocity prediction, prediction scoring/penalty shape, metric computation (collisions, minimum distance, sway) from synthetic logs.
2. Component tests (ROS nodes, no full simulation): detection/tracking node fed recorded or synthetic lidar scans; check tracks, IDs, velocity outputs, timeouts, and fallback when no valid tracks exist (behavior identical to stock DWB).
3. Simulation smoke tests: launch Gazebo + SLAM Toolbox + Nav2 with recorded commands (scripts/README.md); map builds, goals reached in the static scene (baseline check, docs/REPRODUCIBILITY.md).
4. Experiment runs: the stratified evaluation itself (docs/EXPERIMENTS.md, docs/EVALUATION_PROTOCOL.md) - evaluation, not unit testing; do not tune on the full tier set and then report the same runs as unbiased results.

## Key cases to cover

- Velocity estimation accuracy at 0.5/1.0/1.5 m/s, including noisy and occluded tracks; implausible speeds rejected.
- Prediction horizon behavior at 0/1/1.5/2s; penalty increases as predicted distance shrinks; no tracks = baseline behavior.
- Tracking edge cases: merged clusters, association swaps, track birth/death, 5-pedestrian density.
- Metric correctness on hand-checked example logs before trusting batch summaries.
- Regression: a fixed seed/scenario that previously failed (collision or freezing) stays in the test set.

## Practices

- Tests live with the code they test; run instructions are added here when the code lands.
- Record environment and package versions for simulation tests; timing-sensitive tests note real-time factor and rendering mode.
- A failing test is investigated, not deleted or weakened to pass; if a test encodes a wrong expectation, fix it with the rationale in the commit message.
- Docs-only changes: check internal links and that INDEX/README indexes still match (docs/MAINTENANCE.md).

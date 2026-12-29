# Performance

What performance means here, how it will be measured, and what is known so far. Metrics: docs/METRICS.md. Results (placeholder): docs/RESULTS.md. Reliability: docs/RELIABILITY.md.

Last updated: 2026-12-30

## Navigation performance (outcome)

Measured per run and aggregated per tier (docs/EXPERIMENTS.md):

- Collision (yes/no) and goal reached (yes/no)
- Time to goal
- Closest distance to a pedestrian
- Oscillation

Baseline so far: stock DWB reached 3 goals in the baseline simulation, and the pedestrian demo shows stock DWB avoiding a moving pedestrian. No stratified results exist yet; docs/RESULTS.md stays a placeholder until the 180 runs are done.

## Computational performance (cost)

To record when the predictive variant runs:

- Controller cycle time and whether the DWB control frequency is sustained
- Velocity-estimation and prediction overhead per cycle
- CPU load of Gazebo, SLAM Toolbox, and Nav2 on the test machine (WSL2/Ubuntu)
- Simulation real-time factor during experiment batches

Targets: prediction must not starve the control loop; if it does, that is a result to report, not hide.

## Reporting rules

- Compare variants within the same tier; report effect sizes with uncertainty, not only averages.
- State the environment (versions, machine, real-time factor) alongside any timing numbers.
- Negative or null performance results are reported the same way as positive ones.

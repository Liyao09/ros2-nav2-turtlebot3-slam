# Evaluation Protocol

Step-by-step protocol for running the stratified evaluation fairly and repeatably. Design: docs/EXPERIMENTS.md; scenarios: docs/SCENARIOS.md; metrics: docs/METRICS.md; logging: docs/DATA.md; analysis: docs/ANALYSIS.md; per-run checklist: docs/CHECKLIST.md.

## Variants

- Baseline: stock DWB with recorded parameters (docs/PARAMETERS.md).
- Predictive: DWB plus 1-2s dynamic-obstacle prediction with lidar multi-frame velocity estimation (docs/METHOD.md).
- Everything else identical: map, global planner, costmaps, recovery behaviors, robot model, start and goal.

## Tiers

Corridor with oncoming pedestrians, 9 tiers: pedestrian count 1/3/5 x speed 0.5/1.0/1.5 m/s. 10 runs per tier per variant: 180 runs total, plus re-runs for invalid trials.

## Before a batch

1. Record environment: OS/WSL version, ROS 2 distribution and package versions, TURTLEBOT3_MODEL, rendering mode, repository commit (docs/REPRODUCIBILITY.md).
2. Verify the baseline check passes: map built, goals reached in the static scene.
3. Freeze parameters for both variants; any change starts a new batch and is recorded.
4. Prepare the run list with seeds and initial conditions; use paired conditions across variants where possible.

## Each run

1. Reset simulation and robot/pedestrian initial conditions to the run's seed.
2. Confirm simulation time is advancing and localization is healthy before sending the goal (docs/TROUBLESHOOTING.md).
3. Send the goal once; do not intervene unless the run must be aborted for safety of the setup (record aborts).
4. End conditions: goal reached, collision, timeout (set one timeout for all runs and record it), or unrecoverable failure.
5. Log per docs/DATA.md: tier, variant, seed, parameters, outcome, and time series for trajectory/metrics.

## Validity rules

- Invalid and re-run: simulator crash, paused simulation, localization loss unrelated to the controller, wrong parameters/model, external interference.
- Valid even if bad: collisions, freezing, long detours, recovery behaviors, timeouts. Never discard a run because the result looks bad.
- Record every invalid run and its reason; report counts in docs/RESULTS.md.

## Metrics

Per docs/METRICS.md, computed identically for both variants from logs: collisions, success rate, completion time, minimum distance to pedestrians, sway. Report all five together for every tier; no selective reporting.

## Analysis and reporting

- Per docs/ANALYSIS.md: paired comparisons where conditions match, effect sizes and counts for small samples (n=10 per tier), uncertainty intervals, and per-tier breakdowns before pooling.
- Fill docs/RESULTS.md from computed summaries only; keep raw logs unedited.
- Note deviations from this protocol explicitly in the results.

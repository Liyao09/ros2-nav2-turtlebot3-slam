# Method

Method description for the predictive DWB variant. This is a design document: the implementation is added when the ROS code is run, and parameters are recorded per docs/PARAMETERS.md and docs/REPRODUCIBILITY.md. Update this file to match the implementation exactly once it exists.

## Overview

Stock DWB scores sampled velocity commands by simulating short robot trajectories and applying critics (obstacle, path alignment/distance, goal alignment/distance, oscillation) against the current costmap. It has no explicit model of obstacle motion, so oncoming pedestrians are handled reactively: avoidance starts late and can oscillate (sway).

The predictive variant keeps the Nav2 stack, global planner, costmaps, and DWB trajectory generation unchanged, and adds:

1. Pedestrian detection and tracking from lidar.
2. Multi-frame velocity estimation per tracked pedestrian.
3. Short-horizon prediction (1-2s) of pedestrian positions.
4. A prediction-aware scoring term inside DWB that penalizes candidate trajectories that come close to predicted pedestrian positions at the corresponding future times.

## Detection and tracking

- Cluster lidar points that are not part of the static map / known obstacles into candidate pedestrian clusters; filter by plausible size and range.
- Associate clusters across frames (nearest neighbor with gating, or equivalent) to form tracks with persistent IDs.
- Maintain track state (position, velocity, age, missed frames); drop tracks after a short timeout and start new tracks for unassociated clusters.
- Known failure modes: occlusion at 5 pedestrians, merged clusters at close spacing, association swaps at 1.5 m/s (docs/RISKS.md). Log track quality during experiments.

## Velocity estimation

- Estimate velocity from multi-frame track positions: finite differences over a short window, smoothed (e.g. exponential moving average or Kalman filter). Record the window/filter and gains.
- Reject implausible estimates (speed far above the scenario range) and fall back to reactive DWB behavior for that track.
- Validate estimation separately against known simulated pedestrian speeds (0.5/1.0/1.5 m/s) before full experiments.

## Prediction

- Constant-velocity extrapolation over a 1-2s horizon: predicted position = current position + velocity x time.
- Optionally grow an uncertainty radius with prediction time, so distant predictions penalize a wider but softer region.
- Sweep the horizon (e.g. 0s = baseline, 1s, 1.5s, 2s) in experiments; longer is not always better (over-avoidance, freezing).

## Scoring integration

- For each sampled DWB trajectory, at each simulated time step, compute the distance to each pedestrian's predicted position at that time.
- Penalize trajectories whose predicted minimum distance falls below a safety margin, with the penalty increasing as distance shrinks; weight this term relative to existing critics and record the weight.
- Keep all stock critics and baseline parameters unchanged so the comparison isolates prediction (docs/DESIGN_DECISIONS.md).
- If no valid tracks exist, behavior must be identical to stock DWB.

## Parameters to record

- Detection: cluster size/range limits, association gate, track timeout.
- Estimation: frame window, filter type and gains, speed rejection threshold.
- Prediction: horizon, uncertainty growth.
- Scoring: safety margin, penalty shape, critic weight.
- Baseline DWB parameters per docs/PARAMETERS.md, verified against the installed Nav2 version.

## Evaluation link

Experiments follow docs/EXPERIMENTS.md (corridor, oncoming pedestrians 1/3/5 x 0.5/1.0/1.5 m/s, 10 runs per tier per variant) with metrics in docs/METRICS.md (collisions, success rate, completion time, minimum distance, sway) and analysis in docs/ANALYSIS.md.

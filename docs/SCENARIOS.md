# Scenarios

Pedestrian scenarios for the experiments in docs/EXPERIMENTS.md. The base scenario is a corridor with oncoming pedestrians; the robot navigates from a start pose to a goal pose while pedestrians walk toward it.

## Common setup

- Environment: corridor in Gazebo simulation; record the corridor width and length used.
- Robot: TurtleBot3 with SLAM Toolbox mapping and Nav2 navigation (DWB local controller).
- Pedestrians: walk oncoming, roughly parallel to the corridor axis, at a constant speed per tier.
- Density tiers: 1, 3, and 5 pedestrians.
- Speed tiers: 0.5, 1.0, and 1.5 m/s.
- Runs: 10 per tier per variant (original DWB and predictive DWB), with the same start, goal, and pedestrian initial conditions across variants where possible; record any randomization and seeds.

## Scenario A: Single oncoming pedestrian

- Pedestrians: 1.
- Speeds: 0.5, 1.0, 1.5 m/s (tiers 1-3).
- Purpose: baseline head-on avoidance; check passing side, minimum distance, and sway.

## Scenario B: Small group oncoming

- Pedestrians: 3, staggered along the corridor so the robot meets them in sequence or as a loose group.
- Speeds: 0.5, 1.0, 1.5 m/s (tiers 4-6).
- Purpose: repeated avoidance maneuvers and recovery to the global path.

## Scenario C: Dense oncoming flow

- Pedestrians: 5, distributed along the corridor.
- Speeds: 0.5, 1.0, 1.5 m/s (tiers 7-9).
- Purpose: stress test; narrow passing gaps, possible slowing or stopping, and collision risk.

## Variants to record per run

- Controller variant: original DWB or predictive DWB (dynamic obstacle prediction 1-2s, lidar multi-frame velocity).
- DWB parameters in effect: see docs/PARAMETERS.md.
- Metrics: collisions, goal-reached rate, completion time, minimum distance, sway; definitions in docs/METRICS.md.

## Future scenarios

- Crossing pedestrians at an intersection.
- Pedestrian suddenly changing direction or speed.
- Mixed oncoming and same-direction pedestrians.
- Narrow doorway with a pedestrian passing through.

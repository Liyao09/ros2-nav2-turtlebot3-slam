# Metrics

Definitions for the experiments in docs/EXPERIMENTS.md. Each tier is run 10 times per variant (original DWB and predictive DWB); report the mean and standard deviation per tier unless noted otherwise, and record the raw per-run values.

## Collisions

- Definition: number of contacts between the robot footprint and a pedestrian or static obstacle during a run. Count a continuous contact as one collision; a new collision starts only after contact is lost.
- Unit: count per run. Also report the fraction of runs with at least one collision.
- Lower is better; zero is the target.

## Goal-reached rate

- Definition: fraction of runs in which the robot reaches the goal within the goal tolerance (position and, if set, heading) before the time limit, without a collision if that condition is adopted; state the condition used.
- Formula: goal-reached rate = successful runs / total runs.
- Unit: ratio or percent. Higher is better.

## Completion time

- Definition: elapsed simulation time from the goal being sent (or the robot starting to move; state which) until the goal is reached. For failed runs, record the time limit or the time of failure separately and do not average them with successful runs without noting it.
- Unit: seconds (s). Lower is better, interpreted together with safety metrics.

## Minimum distance

- Definition: smallest distance between the robot footprint (or robot center; state which) and the nearest pedestrian over the whole run.
- Formula: minimum distance = min over time of distance(robot, nearest pedestrian).
- Unit: meters (m). Higher is safer, interpreted together with completion time.

## Sway

- Definition: lateral oscillation of the robot while navigating, capturing side-to-side weaving. Use one fixed definition for all runs, for example the standard deviation of the lateral deviation from the global path, or the mean absolute angular velocity, or the number of heading sign changes per meter; state the definition used.
- Unit: meters (m) for lateral deviation, rad/s for angular velocity, or count per meter for sign changes.
- Lower is better (smoother motion).

## Reporting

For every tier and variant, report collisions, goal-reached rate, completion time, minimum distance, and sway in docs/RESULTS.md, together with the DWB parameters from docs/PARAMETERS.md that were in effect.

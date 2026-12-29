# Design Decisions

Key choices in this project, why they were made, and what would change them. Record new decisions here as they are taken.

## Platform

- ROS 2 with Nav2 and SLAM Toolbox, TurtleBot3 in Gazebo: a standard, well-documented stack with a real-robot path, so results can transfer beyond simulation.
- WSL2 + Ubuntu on the development machine: runs the Linux ROS 2 stack without dual-booting; rendering is the main cost (docs/TROUBLESHOOTING.md).
- Simulation first, real robot later: dynamic-obstacle experiments are safer, cheaper, and repeatable in Gazebo; hardware validation is a later milestone (docs/ROADMAP.md).

## Baseline

- Stock DWB as the baseline controller: it is the default Nav2 local controller, so any improvement is measured against what users actually run.
- Baseline parameters stay close to Nav2/TurtleBot3 defaults (docs/PARAMETERS.md); tuning the baseline aggressively would confound the comparison.

## Predictive variant

- Predict dynamic obstacles 1-2s ahead and feed predicted positions into DWB scoring: matches the time scale of oncoming-pedestrian encounters in a corridor at 0.5-1.5 m/s.
- Estimate pedestrian velocity from multi-frame lidar: no extra sensors or ground-truth state, so the method stays deployable on the real robot.
- Modify DWB rather than replace the planner: keeps the global plan, costmaps, and recovery behaviors unchanged, isolating the effect of prediction.

## Experiments

- Corridor with oncoming pedestrians as the main scenario: head-on encounters are where reactive DWB is weakest (late avoidance, sway).
- Stratified tiers: pedestrian count 1/3/5 x speed 0.5/1.0/1.5 m/s, 10 runs per tier per variant, so density and speed effects are separable (docs/EXPERIMENTS.md).
- Metrics: collisions, success rate, completion time, minimum distance, sway. Safety and smoothness are reported alongside speed, never traded silently (docs/METRICS.md).
- Paired conditions and recorded seeds: the same initial conditions for both variants where possible, to reduce variance in a small sample.

## Repository and documentation

- Documentation before code: design, experiments, metrics, and logging format are defined up front; ROS code is added when it is run and verified.
- Placeholders are marked as placeholders (RESULTS, REFERENCES) instead of being filled with invented numbers or citations.
- Large media stays out of git where possible; the demo video is linked from the README.

## Revisit if

- Prediction gains disappear at low density/speed: consider enabling prediction only above a density or closing-speed threshold.
- Lidar velocity estimates are too noisy: consider tracking (e.g. Kalman filtering) before prediction.
- Simulation results do not transfer: add a real-robot validation tier before drawing conclusions.

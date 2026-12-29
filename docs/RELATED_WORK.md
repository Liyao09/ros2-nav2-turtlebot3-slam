# Related Work

Outline of related work for the paper, organized by theme. This is a drafting aid: citations are placeholders until verified per docs/BIBLIOGRAPHY_NOTES.md and docs/REFERENCES.md. Do not copy unverified claims or numbers into the paper.

## Local planning and DWB

- Dynamic Window Approach: sampling velocity commands under dynamic constraints; the foundation of DWB.
- DWB in Nav2: trajectory generation plus critic-based scoring (obstacle, path alignment/distance, goal alignment/distance, oscillation). Reactive to current costmap state; no explicit model of obstacle motion.
- Alternatives for context: TEB (timed elastic band) optimizes trajectories with time and obstacle constraints; MPPI samples and scores many control sequences and can incorporate dynamics. Compare assumptions and compute cost, and why DWB is the baseline here (Nav2 default).

## Dynamic obstacle handling

- Velocity-aware costmaps / dynamic obstacle layers: inflate or shift costs using estimated obstacle velocity.
- Prediction-based planning: roll out obstacle trajectories over a horizon and score candidate robot trajectories against predicted positions. This project's variant: 1-2s prediction inside DWB scoring.
- Tracking front-ends: lidar clustering plus multi-frame association and filtering (e.g. Kalman) to estimate pedestrian position/velocity; errors here bound prediction quality (docs/RISKS.md).

## Pedestrian and social navigation

- Social force and reciprocal velocity obstacle (RVO/ORCA) models: mutual avoidance assumptions that simulated pedestrians may or may not follow.
- Learned trajectory prediction: data-driven forecasts of pedestrian paths; powerful but heavier and dataset-dependent compared with constant-velocity extrapolation.
- Social metrics: personal space / minimum distance, passing side conventions, freezing and sway/oscillation measures; motivates the metric set in docs/METRICS.md.

## Systems

- Nav2: planner/controller servers, costmaps, behavior trees, recovery behaviors.
- SLAM Toolbox: graph-based SLAM and localization used for mapping in this project.
- TurtleBot3 + Gazebo: differential-drive platform and simulation; note the simulation-to-real gap when comparing with real-robot studies.

## Positioning of this project

- Question: does adding short-horizon (1-2s) dynamic-obstacle prediction, with lidar multi-frame velocity estimation, to stock DWB improve corridor navigation against oncoming pedestrians?
- Evaluation: stratified tiers (1/3/5 pedestrians x 0.5/1.0/1.5 m/s, 10 runs per tier per variant) with collisions, success rate, completion time, minimum distance, and sway (docs/EXPERIMENTS.md).
- Difference from prior work to state precisely once references are verified: same-stack A/B against the Nav2 default controller, density/speed stratification, and safety+smoothness metrics reported together.

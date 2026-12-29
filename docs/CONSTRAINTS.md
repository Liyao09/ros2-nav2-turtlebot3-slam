# Constraints

Hard constraints the project works within. Assumptions: docs/ASSUMPTIONS.md. Tradeoffs: docs/TRADEOFFS.md. Ethics and safety: docs/ETHICS_SAFETY.md.

Last updated: 2026-12-30

## Technical constraints

- Platform: TurtleBot3 in Gazebo simulation; ROS 2 (target Lyrical), Nav2 with DWB, SLAM Toolbox.
- Environment: WSL2/Ubuntu; rendering may require software rendering (docs/TROUBLESHOOTING.md).
- Robot limits: TurtleBot3 velocity and footprint limits bound what DWB can command (verify values in docs/PARAMETERS.md against the installed version).
- Sensing: 2D lidar only for pedestrian velocity estimation; no camera-based tracking in scope.

## Experiment constraints

- Fixed design: corridor, oncoming pedestrians, densities 1/3/5, speeds 0.5/1.0/1.5 m/s, 10 runs per tier per variant (180 runs total).
- Protocol fixed before running (docs/EVALUATION_PROTOCOL.md); invalid runs only for the listed technical reasons, never for bad outcomes.
- Raw logs are never hand-edited; figures are generated from logged data by script.

## Process constraints

- Documentation first; ROS implementation code is added when it is run, not before.
- Placeholders (results, references) stay labeled until verified; no invented data, citations, DOIs, or accounts.
- Demo material is labeled honestly: original DWB baseline unless the predictive variant is actually shown.
- English is authoritative; SCI实验分档表.md mirrors docs/EXPERIMENTS.md (docs/I18N.md).
- No personal data or credentials in the repository (docs/PRIVACY.md).

## Scope constraints

- No real-robot deployment claims from simulation results.
- No live-trading or unrelated projects in this repository.
- One milestone at a time (docs/FOCUS.md); scope changes are recorded decisions.

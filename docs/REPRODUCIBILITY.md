# Reproducibility

How to reproduce the baseline simulation and, later, the stratified experiments. Fill in exact versions once the setup is verified end to end.

## Environment to record

- OS: WSL2 + Ubuntu (record the Ubuntu release and WSL version).
- ROS 2 distribution: Lyrical (record exact package versions for Nav2, SLAM Toolbox, TurtleBot3, Gazebo integration).
- TurtleBot3 model: record TURTLEBOT3_MODEL used in every run.
- Hardware: CPU/GPU and whether RViz used software rendering (LIBGL_ALWAYS_SOFTWARE=1), since compute load can distort timing.
- Git commit of this repository used for the runs.

## Setup

Follow docs/SETUP.md for installation, then scripts/README.md for launch commands (Gazebo, SLAM Toolbox, Nav2, RViz, sending goals). docs/CHECKLIST.md is the per-run checklist; docs/TROUBLESHOOTING.md covers the paused-Gazebo and RViz rendering issues.

## Baseline check

Before experiments, reproduce the baseline: launch the simulation, build a map with SLAM Toolbox, and send navigation goals with Nav2/DWB. The README reports 3 goals reached in the demo; a fresh setup should reach goals without collisions in the empty/static scene.

## Experiment protocol

- Scenarios and tiers: docs/SCENARIOS.md and docs/EXPERIMENTS.md (corridor, oncoming pedestrians 1/3/5, speeds 0.5/1.0/1.5 m/s, 10 runs per tier per variant).
- Variants: stock DWB vs predictive DWB (1-2s prediction, lidar multi-frame velocity).
- Parameters: docs/PARAMETERS.md; record the exact parameter files per run.
- Seeds and initial conditions: record them; use paired conditions across variants where possible.
- Logging format: docs/DATA.md (results.csv columns, trajectory logs, directory layout).
- Metrics and analysis: docs/METRICS.md and docs/ANALYSIS.md (collisions, success rate, completion time, minimum distance, sway; effect sizes for small samples).

## Data and artifacts

- Keep raw logs and results.csv with the run metadata; do not edit raw data by hand.
- Large artifacts (rosbags, videos) stay out of git; link them and record checksums or locations in docs/RESULTS.md when results are published.
- Results are placeholders until the experiment batches are run; see docs/STATUS.md for the current state.

## Known reproducibility gaps (to close)

- Exact ROS 2 Lyrical package versions not yet recorded.
- Launch commands in scripts/README.md not yet verified end to end on the target machine; helper scripts are added when the ROS code is run.
- Predictive DWB implementation not yet in the repository; it is added with its parameters and seeds when experiments start.

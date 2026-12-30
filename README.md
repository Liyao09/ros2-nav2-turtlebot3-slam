# ROS 2 Autonomous Navigation with TurtleBot3

Autonomous navigation and mapping with TurtleBot3 in Gazebo simulation using ROS 2, Nav2, and SLAM Toolbox.

## Demo

- `demo-nav2-avoid-pedestrian.mp4` - original DWB dynamic pedestrian baseline: stock DWB avoiding a moving pedestrian in simulation. This is the baseline, not the predictive DWB variant.
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` - earlier baseline demo video.

## Current status and limitations

- Simulation only (Gazebo); no hardware validation has been done.
- Baseline: 3 navigation goals reached in simulation.
- One dynamic-pedestrian baseline demo completed with original (stock) DWB.
- Predictive DWB is designed but not implemented yet.
- Stratified corridor experiments (1/3/5 pedestrians, 0.5/1.0/1.5 m/s) are planned but not run yet; there are no comparative results so far.

## Stack

- ROS 2
- Nav2 (DWB local controller)
- SLAM Toolbox
- TurtleBot3
- Gazebo simulation

## Results

Baseline simulation: 3 navigation goals reached. A dynamic-pedestrian baseline demo with original DWB is included above. No predictive-DWB or stratified-experiment results yet.

## Roadmap

- Verify the reproducible baseline setup end to end and record package versions.
- Implement dynamic obstacle prediction for DWB (1-2s horizon, lidar multi-frame velocity estimation), with stock-DWB fallback.
- Run stratified corridor experiments with oncoming pedestrians and report the results, including negative ones.

## Key documents

- [Documentation index](docs/INDEX.md)
- [Setup](docs/SETUP.md) - WSL2, Ubuntu, ROS 2 Lyrical
- [Architecture](docs/ARCHITECTURE.md) - SLAM, Nav2, DWB pipeline
- [Method](docs/METHOD.md) - predictive DWB design (not yet implemented)
- [Experiments](docs/EXPERIMENTS.md) - stratification table
- [Evaluation protocol](docs/EVALUATION_PROTOCOL.md)
- [Metrics](docs/METRICS.md)
- [Results](docs/RESULTS.md) - placeholder until experiments run
- [Status](docs/STATUS.md) - current state
- [Next steps](docs/NEXT_STEPS.md) - immediate checklist
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Reproduce the DWB baseline](docs/REPRODUCE.md) - exact launch, pedestrian spawn, and goal commands
- [Baseline results record](results/README.md) - how baseline trials are recorded in `results/baseline_runs.csv`
- [Proposal summary](proposal-summary.md)

## Contact

GitHub: @Liyao09

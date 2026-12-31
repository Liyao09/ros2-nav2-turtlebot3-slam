# ROS 2 Autonomous Navigation with TurtleBot3

A small student project: TurtleBot3 navigation and mapping in Gazebo, using ROS 2, Nav2, and SLAM Toolbox. Still a work in progress, and simulation only so far.

## Demo

- `demo-nav2-avoid-pedestrian.mp4` — stock DWB avoiding a moving pedestrian in simulation. This is the baseline, not a predictive DWB variant.
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` — an earlier baseline demo video.

## Where things stand

- Simulation only (Gazebo); no hardware validation has been done.
- Baseline: 3 navigation goals reached in simulation.
- One dynamic-pedestrian baseline demo completed with stock DWB.
- Predictive DWB is designed but not implemented yet.
- Stratified corridor experiments (1/3/5 pedestrians, 0.5/1.0/1.5 m/s) are planned but not run yet, so there are no comparative results so far.

## Stack

ROS 2, Nav2 (DWB local controller), SLAM Toolbox, TurtleBot3, Gazebo simulation.

## Baseline results

Baseline simulation: 3 navigation goals reached. A dynamic-pedestrian baseline demo with stock DWB is included above. No predictive-DWB or stratified-experiment results yet.

## Next

- Verify the reproducible baseline setup end to end and record package versions.
- Implement dynamic obstacle prediction for DWB (1–2 s horizon, lidar multi-frame velocity estimation), with stock-DWB fallback.
- Run the stratified corridor experiments and report the results, including negative ones.

## Core files

- [Reproduce the DWB baseline](docs/REPRODUCE.md) — launch, pedestrian spawn, and goal commands
- [Baseline results record](results/README.md)
- [Scripts](scripts/)
- [Proposal summary](proposal-summary.md)

Older working notes are still under `docs/`, but they may not all be up to date; the links above are the ones I maintain.

## Contact

GitHub: @Liyao09

# ROS 2 Autonomous Navigation with TurtleBot3

A small student project: TurtleBot3 navigation and mapping in Gazebo, using ROS 2, Nav2, and SLAM Toolbox. Still a work in progress, and simulation only so far.

## Demo

- `demo-nav2-avoid-pedestrian.mp4` — stock DWB avoiding a moving pedestrian in simulation. This is the baseline, not a predictive DWB variant.
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` — an earlier baseline demo video.

## Where things stand

- Simulation only (Gazebo); no hardware validation has been done.
- Baseline: 3 navigation goals reached in simulation.
- One dynamic-pedestrian baseline demo completed with stock DWB.
- The predictive critic described below is designed but not yet implemented; it is not running in the demo above.

## Baseline results

The stock-DWB baseline is recorded in `results/baseline_runs.csv`. So far that is a single run (2026-12-29) in which the robot reached the goal with no collision, against one pedestrian moving at a nominal ~0.48 m/s. The pedestrian speed is the nominal value from the motion script, and time-to-goal and minimum distance were not recorded for that run, so it is not yet a measured baseline table. There are no predictive-variant results yet. On 2027-01-01, three formal same-route stock DWB runs (start (-0.5, 0) to goal (2.5, -1), pedestrian crossing at x=1.2) all reached the goal in 36s (4 recoveries), 15s and 11s; recorded in `results/baseline_runs.csv`.

## Planned improvement: predictive critic

Next step: add a predictive critic to DWB that scores trajectories by where a moving pedestrian is expected to be over a short time horizon, rather than only where it is now. The aim is earlier, smoother avoidance of moving obstacles. This is a design at this stage — no code for it is in this repo yet, and it has not been tested against the baseline.

## Stack

- ROS 2, Nav2 (DWB local planner), SLAM Toolbox, TurtleBot3, Gazebo

## How to run

1. Launch the TurtleBot3 Gazebo world.
2. Bring up SLAM Toolbox and Nav2 with the TurtleBot3 configuration.
3. Send a 2D goal pose in RViz and watch the local costmap and planned path.

Exact launch commands and parameters will be added once they are cleaned up.

## Status and limits

- Simulation only; nothing here has been validated on a real robot.
- The predictive critic is planned, not implemented.
- Baseline numbers are from a single run and are not yet a proper measured comparison.

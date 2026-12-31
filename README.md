# ROS 2 Autonomous Navigation with TurtleBot3

A small student project: TurtleBot3 navigation and mapping in Gazebo, using ROS 2, Nav2, and SLAM Toolbox. Still a work in progress, and simulation only so far.

## Demo

- `demo-nav2-avoid-pedestrian.mp4` — stock DWB avoiding a moving pedestrian in simulation. This is the baseline, not a predictive DWB variant.
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` — an earlier baseline demo video.

## Where things stand

- Simulation only (Gazebo); no hardware validation has been done.
- Baseline: 3 navigation goals reached in simulation.
- One dynamic-pedestrian baseline demo recorded.
- Predictive prototype implemented on 2027-01-01 (see below); it is not yet better than the stock DWB baseline.

## What's in this repo

- `demo-nav2-avoid-pedestrian.mp4` — baseline dynamic-pedestrian avoidance demo.
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` — earlier baseline demo.
- `LICENSE` — MIT.
- `scripts/ped_track_gt.py`, `scripts/ped_predict_pub.py`, `scripts/ped_pred_cloud.py` — predictive prototype scripts.
- `results/predictive_runs.csv` and `results/baseline_vs_predictive.md` — predictive run data and comparison with the baseline.

The videos are baseline recordings of stock Nav2 DWB in Gazebo.

## Baseline notes

Stock Nav2 DWB was run against one pedestrian moving at about 0.96 m/s. Time-to-goal and minimum distance to the pedestrian were not recorded as formal metrics for the demo video. Three formal same-route stock DWB runs took 36 s, 15 s, and 11 s.

## Predictive prototype (implemented 2027-01-01)

A first prototype is now implemented: ground-truth pedestrian tracking (`scripts/ped_track_gt.py`), a 1 s constant-velocity prediction (`scripts/ped_predict_pub.py`), and injection of that prediction as a point cloud into the local costmap (`scripts/ped_pred_cloud.py`). This uses simulator ground truth, not real perception, so it is only a prototype.

In three same-route runs it took 17.6 s, 18.4 s, and 49.8 s; the third run had a spin failure. So it is not yet better than the stock DWB baseline (36 s / 15 s / 11 s). Details are in `results/predictive_runs.csv` and `results/baseline_vs_predictive.md`.

## How to run

1. Install ROS 2 and Nav2 for your distribution, and TurtleBot3 simulation packages.
2. Set `TURTLEBOT3_MODEL` (for example `burger` or `waffle`).
3. Launch TurtleBot3 Gazebo simulation, SLAM Toolbox for mapping, then Nav2 navigation.
4. Send a navigation goal in RViz and check that the robot plans and follows a path.

Exact launch commands depend on the ROS 2 distribution and workspace setup, so they are not pinned here yet.

## Status and limits

- Simulation only; no hardware validation.
- Predictive prototype implemented on 2027-01-01 using ground-truth pedestrian tracking; not yet better than stock DWB, and not validated with real perception.
- Baseline numbers are from three same-route runs (36 s / 15 s / 11 s); this is not yet a proper benchmark.

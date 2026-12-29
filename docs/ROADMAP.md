# Roadmap

## Milestone 1: Baseline simulation (done)

- [x] TurtleBot3 in Gazebo with ROS 2, SLAM Toolbox mapping, and Nav2 navigation.
- [x] Demo video and 3 goals reached in simulation.
- [x] Repository docs: architecture, setup, experiments, troubleshooting, references.

## Milestone 2: Reproducible runs

- [ ] Verify the launch commands in scripts/README.md end to end on WSL2, Ubuntu, ROS 2 Lyrical.
- [ ] Add helper launch scripts under scripts/.
- [ ] Record the exact package versions used.

## Milestone 3: Dynamic obstacle prediction

- [ ] Estimate pedestrian velocity from lidar multi-frame data.
- [ ] Predict dynamic obstacle positions 1-2s ahead.
- [ ] Integrate the prediction into the DWB local controller scoring.
- [ ] ROS code to be added when the user runs it.

## Milestone 4: Stratified experiments

- [ ] Run the 9 tiers in docs/EXPERIMENTS.md (1/3/5 pedestrians, 0.5/1.0/1.5 m/s), 10 runs per tier per variant.
- [ ] Compare original DWB vs predictive DWB on collisions, goal-reached rate, completion time, minimum distance, and sway.
- [ ] Fill in docs/RESULTS.md with the measured results.

## Milestone 5: Paper preparation

- [ ] Complete the citations in docs/REFERENCES.md.
- [ ] Produce result tables and figures from the experiment data.
- [ ] Write up the method, experiments, and analysis.

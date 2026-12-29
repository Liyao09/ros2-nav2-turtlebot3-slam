# Outreach Summary

A plain-language summary of this project for sharing outside the repository.

## One-sentence summary

A TurtleBot3 robot learns to navigate a corridor among oncoming pedestrians in simulation, using ROS 2, SLAM Toolbox mapping, and Nav2 planning, with a planned predictive upgrade to its local controller.

## What was built

- Autonomous navigation in Gazebo simulation: the robot builds a map with SLAM Toolbox while Nav2 plans paths and the DWB local controller steers it to goals set in RViz.
- A demo video showing 3 goals reached in simulation.
- Full project documentation: architecture, setup (WSL2, Ubuntu, ROS 2 Lyrical), launch commands, scenarios, experiments, metrics, parameters, troubleshooting, roadmap, and references.

## What is next

- Predictive DWB: estimate pedestrian velocity from lidar over multiple frames and predict positions 1-2s ahead, so the robot starts avoiding earlier and more smoothly.
- Stratified experiments: corridor scenarios with 1/3/5 oncoming pedestrians at 0.5/1.0/1.5 m/s, 10 runs per tier, comparing original vs predictive DWB on collisions, goal-reached rate, completion time, minimum distance, and sway.
- A paper write-up following docs/PAPER_OUTLINE.md.

## Links

- Repository: https://github.com/Liyao09/ros2-nav2-turtlebot3-slam
- Demo: see the mp4 file in the repository and docs/DEMO.md
- Roadmap: docs/ROADMAP.md
- FAQ: docs/FAQ.md

## Suggested post

Sharing a small robotics project: TurtleBot3 + ROS 2 + SLAM Toolbox + Nav2 navigating a corridor in Gazebo, reaching 3 goals while mapping. Next step is predictive DWB dynamic obstacle avoidance for oncoming pedestrians, evaluated over 9 stratified experiment tiers. Code and docs: https://github.com/Liyao09/ros2-nav2-turtlebot3-slam

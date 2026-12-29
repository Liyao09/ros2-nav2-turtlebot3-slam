# FAQ

## What is this project?

Autonomous navigation in simulation using ROS 2, Nav2, SLAM Toolbox, and TurtleBot3 in Gazebo. The robot builds a map while navigating and reaches goals set in RViz. See docs/ARCHITECTURE.md for the SLAM, Nav2, and DWB pipeline.

## How do I install and run it?

Follow docs/SETUP.md for WSL2, Ubuntu, and ROS 2 Lyrical installation, then use the launch commands in scripts/README.md.

## Why is the robot not moving?

Gazebo may have started paused. Press play in the Gazebo window and check that simulation time is advancing. See docs/TROUBLESHOOTING.md.

## Why is RViz slow or black?

Under WSL2 this is often a rendering issue. Try software rendering with LIBGL_ALWAYS_SOFTWARE=1 rviz2. See docs/TROUBLESHOOTING.md.

## What is the difference between original DWB and predictive DWB?

Original DWB scores candidate velocity commands against the current local costmap. The planned predictive variant also estimates pedestrian velocity from lidar multi-frame data and predicts dynamic obstacle positions 1-2s ahead, adding that predicted cost to DWB scoring. See proposal-summary.md and docs/ROADMAP.md.

## How are experiments organized?

Corridor scenarios with oncoming pedestrians are stratified into 9 tiers: 1/3/5 pedestrians at 0.5/1.0/1.5 m/s, 10 runs per tier per variant. See docs/SCENARIOS.md and docs/EXPERIMENTS.md. Metrics are defined in docs/METRICS.md and results will be recorded in docs/RESULTS.md.

## Which DWB parameters are used?

See docs/PARAMETERS.md. Verify the values against the installed Nav2 version and record any changes with the experiment results.

## Is there a demo?

Yes, see the mp4 file in this repository and the Demo section of the README. docs/DEMO.md explains how to record a new demo.

## How can I contribute or report a bug?

See CONTRIBUTING.md. Use the bug report issue template and include your environment, launch commands, and relevant logs.

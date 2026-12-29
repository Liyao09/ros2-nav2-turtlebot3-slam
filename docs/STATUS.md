# Status

Last updated: 2026-12-29.

## Current state

- Baseline simulation working: TurtleBot3 in Gazebo with ROS 2, SLAM Toolbox mapping, and Nav2 navigation (DWB local controller); 3 goals reached in simulation, demo video in the repository.
- Documentation complete for the current phase: architecture, setup, launch commands, scenarios, experiments, metrics, parameters, data logging, analysis plan, troubleshooting, demo guide, roadmap, references, FAQ, glossary, checklist, and index (see INDEX.md).
- Repository hygiene in place: MIT LICENSE, .gitignore, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue and pull request templates, CHANGELOG.

## In progress / next

- Verify the launch commands end to end on WSL2, Ubuntu, ROS 2 Lyrical and record package versions (Milestone 2 in ROADMAP.md).
- Implement predictive DWB: lidar multi-frame pedestrian velocity estimation and 1-2s dynamic obstacle prediction integrated into DWB scoring. ROS code to be added when the user runs it.
- Run the 9 stratified experiment tiers (1/3/5 pedestrians, 0.5/1.0/1.5 m/s, 10 runs per tier per variant) and fill in RESULTS.md.

## Known limitations

- Simulation only; no real-robot validation yet.
- Pedestrian motion in planned experiments is scripted and constant-speed.
- Results table is still a placeholder; references are placeholders to be completed.

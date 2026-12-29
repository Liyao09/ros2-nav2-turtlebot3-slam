# Acknowledgments

This project builds on open-source robotics software and prior research. Thanks to the teams and communities behind:

## Software

- ROS 2 and the Open Source Robotics Foundation / Open Robotics: the middleware and ecosystem this project runs on.
- Nav2 (Navigation2): the navigation stack, including the DWB local controller used as the baseline and the starting point for the predictive variant.
- SLAM Toolbox: mapping and localization.
- TurtleBot3 (ROBOTIS): the robot platform and simulation models.
- Gazebo: the simulation environment.
- RViz: visualization.

## Research

- The Dynamic Window Approach and DWB controller literature, for the local-planning foundation.
- Prior work on dynamic-obstacle prediction and socially aware navigation, which motivates the 1-2s prediction approach. See docs/REFERENCES.md for citations (placeholders to be completed with verified venue, year, and DOI before formal use).

## Community

- The ROS, Nav2, and TurtleBot3 communities: documentation, tutorials, and forum answers that make setups like docs/SETUP.md possible.
- Contributors to this repository, listed in the GitHub contributors graph; see CONTRIBUTING.md to join.

## Notes

- All trademarks and project names belong to their respective owners; this project is not affiliated with or endorsed by them.
- Software used here remains under its own license; this repository itself is MIT licensed (see LICENSE).

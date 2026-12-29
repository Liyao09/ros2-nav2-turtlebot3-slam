# License Notes

Plain-language notes on licensing for this repository. The authoritative text is the LICENSE file at the repository root; this page is not legal advice.

## This project's license

- The code and documentation in this repository are released under the MIT License (see LICENSE, Copyright (c) 2026 Liyao09).
- In short: you may use, copy, modify, merge, publish, distribute, sublicense, and sell copies, provided the copyright and permission notices are included. The software is provided "as is", without warranty.
- Citation is appreciated but separate from licensing: see CITATION.cff.

## Third-party components

This project builds on software it does not own. Each component keeps its own license; using this repository does not relicense them. Verify the exact license and version you install (docs/DEPENDENCIES.md):

- ROS 2 and core packages (Open Robotics) - commonly Apache-2.0.
- Nav2, including the DWB controller - commonly Apache-2.0 / LGPL-2.1-or-later for some parts; check the packages you use.
- SLAM Toolbox - commonly LGPL-2.1.
- TurtleBot3 packages and models (ROBOTIS) - commonly Apache-2.0.
- Gazebo and RViz - commonly Apache-2.0.

These summaries are orientation only. Before redistributing binaries, models, maps, or recorded data, check the license files shipped with the exact versions you use.

## Assets and data

- Demo media in this repository (e.g. the .mp4) is covered by the repository license unless stated otherwise.
- Simulator worlds, robot models, and textures come from their upstream projects under their own terms.
- Experiment logs and results you generate are yours; if you contribute them here, they are offered under the repository license (see CONTRIBUTING.md).

## Contributions

By contributing, you agree your contribution is licensed under the same MIT License, and that you have the right to submit it. Do not paste code, text, or assets you do not have rights to; link to sources and credit them (docs/ACKNOWLEDGMENTS.md).

## Trademarks

ROS, Nav2, TurtleBot3, Gazebo, and other names belong to their respective owners. Mentioning them describes compatibility only; no affiliation or endorsement is implied.

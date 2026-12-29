# Changelog

All notable changes to this project will be documented in this file.

## Unreleased

- Dynamic obstacle avoidance with pedestrian motion prediction (DWB dynamic obstacle prediction 1-2s, lidar multi-frame velocity); ROS code to be added when run.
- Fill in docs/RESULTS.md after running the experiments.

## 2026-12-29

### Added

- SCI experiment stratification table (SCI实验分档表.md) and proposal-summary.md.
- Repository About description and topics: ros2, nav2, slam, turtlebot3.
- MIT LICENSE and .gitignore (ROS template).
- docs/ARCHITECTURE.md describing the SLAM, Nav2, and DWB pipeline.
- docs/EXPERIMENTS.md with the 9-tier stratification table (1/3/5 pedestrians, 0.5/1.0/1.5 m/s, 10 runs per tier per variant).
- CONTRIBUTING.md and docs/SETUP.md with WSL2, Ubuntu, and ROS 2 Lyrical install steps.
- docs/TROUBLESHOOTING.md covering Gazebo (gz) starting paused and RViz software rendering.
- docs/RESULTS.md placeholder.
- docs/REFERENCES.md with DWB, Nav2, and SLAM paper placeholders.
- scripts/README.md with launch commands.
- .github/ISSUE_TEMPLATE/bug.md bug report template.
- docs/ROADMAP.md with project milestones.
- docs/DEMO.md recording guide.
- docs/PARAMETERS.md with DWB parameters.
- docs/METRICS.md with metric definitions.
- docs/SCENARIOS.md with pedestrian scenarios.
- docs/FAQ.md.
- SECURITY.md and CODE_OF_CONDUCT.md (Contributor Covenant).
- .github/pull_request_template.md.
- docs/GLOSSARY.md, docs/DATA.md logging format, and docs/ANALYSIS.md analysis plan.
- docs/PAPER_OUTLINE.md, docs/OUTREACH.md summary, docs/CHECKLIST.md run checklist, and docs/INDEX.md documentation index.

### Changed

- Improved README with Demo, Stack, Results (3 goals reached), Roadmap, and Contact sections.
- Added a Documentation index to the README linking all docs.

## 2026-12-28

### Added

- Initial README and demo video of ROS 2 autonomous navigation with TurtleBot3, Nav2, and SLAM Toolbox in Gazebo simulation.

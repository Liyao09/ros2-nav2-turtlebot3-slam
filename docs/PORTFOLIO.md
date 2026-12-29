# Portfolio

Portfolio-ready summary of this project: what it is, what was built, what it demonstrates, and where to look. Status is stated honestly: baseline simulation complete, predictive variant designed, experiments planned (docs/STATUS.md).

## One-liner

Autonomous navigation for TurtleBot3 in Gazebo with ROS 2, Nav2, and SLAM Toolbox, plus a designed predictive-DWB variant for dynamic obstacle avoidance against oncoming pedestrians.

## What was built

- Baseline simulation: TurtleBot3 maps with SLAM Toolbox while Nav2/DWB navigates to goals in RViz; 3 goals reached; demo video in the repository (docs/DEMO.md, docs/DEMO_SCRIPT.md).
- Research design: corridor scenario with oncoming pedestrians, stratified tiers (1/3/5 people x 0.5/1.0/1.5 m/s, 10 runs per tier per variant), five metrics (collisions, success rate, completion time, minimum distance, sway), evaluation protocol, ablations, and analysis plan.
- Method design: lidar cluster tracking, multi-frame velocity estimation, 1-2s constant-velocity prediction, prediction-aware DWB scoring with stock-DWB fallback (docs/METHOD.md).
- Documentation set: 40+ documents covering architecture, setup, experiments, reproducibility, risks, ethics/safety, and process, indexed in docs/INDEX.md.

## Skills demonstrated

- ROS 2 ecosystem: Nav2 (planner, costmaps, DWB critics, behavior trees), SLAM Toolbox, TF, launch, simulation time.
- Robotics algorithms: dynamic window approach, trajectory scoring, pedestrian tracking and motion prediction.
- Experimental design: stratification, paired conditions, metric design, small-sample analysis, ablation planning.
- Engineering practice: WSL2/Ubuntu development, Git/GitHub workflow, documentation-first design, reproducibility and research-integrity practices.

## Highlights to show

- Demo video and RViz/Gazebo screenshots (map, costmaps, global path).
- Architecture and method diagrams (docs/ARCHITECTURE_DIAGRAM.md).
- Experiment stratification table (docs/EXPERIMENTS.md) and metrics definitions (docs/METRICS.md).
- Once measured: tier heatmaps, paired-difference plots, and trajectory overlays (docs/FIGURES.md) - not before.

## Links

- Repository: https://github.com/Liyao09/ros2-nav2-turtlebot3-slam
- Documentation index: docs/INDEX.md
- Interview talking points: docs/INTERVIEW_NOTES.md
- Plain-language summary: docs/OUTREACH.md

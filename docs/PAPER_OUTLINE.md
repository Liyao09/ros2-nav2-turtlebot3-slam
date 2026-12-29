# Paper Outline

Working title: Predictive DWB for Dynamic Obstacle Avoidance in Corridor Navigation with TurtleBot3, SLAM Toolbox, and Nav2.

## Abstract

- Problem: oncoming pedestrians in a corridor challenge reactive local planning.
- Method: lidar multi-frame velocity estimation and 1-2s dynamic obstacle prediction integrated into DWB scoring.
- Experiments: 9 stratified tiers (1/3/5 pedestrians, 0.5/1.0/1.5 m/s), 10 runs per tier per variant.
- Results: TBD from docs/RESULTS.md.

## 1. Introduction

- Mobile robot navigation among pedestrians.
- Limitations of purely reactive DWB against oncoming pedestrians.
- Contributions of this work.

## 2. Related Work

- Dynamic Window Approach and DWB (docs/REFERENCES.md).
- Nav2 navigation stack.
- SLAM Toolbox and graph-based SLAM.
- Pedestrian motion prediction and socially aware navigation.

## 3. System Overview

- TurtleBot3, Gazebo, ROS 2, SLAM Toolbox, Nav2 pipeline (docs/ARCHITECTURE.md).
- Setup and reproducibility (docs/SETUP.md, scripts/README.md).

## 4. Method

- Pedestrian detection and tracking from lidar.
- Multi-frame velocity estimation.
- Position prediction over a 1-2s horizon.
- Predicted obstacle cost in DWB trajectory scoring; parameters in docs/PARAMETERS.md.

## 5. Experiments

- Scenarios A-C: single, small group, and dense oncoming pedestrians (docs/SCENARIOS.md).
- Stratification table and run protocol (docs/EXPERIMENTS.md).
- Metrics: collisions, goal-reached rate, completion time, minimum distance, sway (docs/METRICS.md).
- Logging format (docs/DATA.md) and analysis plan (docs/ANALYSIS.md).

## 6. Results

- Per-tier comparison tables and figures: TBD.
- Effect of density and speed; trade-offs between safety, time, and smoothness.

## 7. Discussion

- When prediction helps and when it does not.
- Failure cases.
- Threats to validity: simulation only, scripted pedestrians, sample size.

## 8. Conclusion and Future Work

- Summary of findings.
- Real-robot validation, reactive pedestrian models, crossing scenarios (docs/ROADMAP.md).

## References

Complete the entries in docs/REFERENCES.md.

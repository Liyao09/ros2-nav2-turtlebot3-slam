# Architecture Diagram

Visual companion to docs/ARCHITECTURE.md and docs/METHOD.md. Diagrams are Mermaid source so they render on GitHub and stay diffable; export vector versions for the paper per docs/FIGURES.md.

## System pipeline

```mermaid
flowchart LR
    subgraph Sim[Gazebo simulation]
        TB[TurtleBot3]
        PED[Pedestrian actors]
    end
    LIDAR[Lidar] --> SLAM[SLAM Toolbox]
    ODOM[Odometry] --> SLAM
    SLAM --> MAP[Map and localization]
    MAP --> GP[Nav2 global planner]
    GOAL[Goal] --> GP
    GP --> PATH[Global path]
    PATH --> DWB[DWB local controller]
    MAP --> CM[Costmaps]
    LIDAR --> CM
    CM --> DWB
    DWB --> CMD[Velocity commands]
    CMD --> TB
    TB --> LIDAR
    TB --> ODOM
```

## Predictive variant (planned)

The predictive variant adds a perception/prediction branch feeding DWB scoring; everything else is unchanged, and with no valid tracks behavior equals stock DWB (docs/METHOD.md).

```mermaid
flowchart LR
    LIDAR[Lidar scans] --> DET[Cluster detection]
    DET --> TRK[Tracking: IDs, positions]
    TRK --> VEL[Multi-frame velocity estimation]
    VEL --> PRED[Prediction 1-2s: future positions]
    PRED --> SCORE[Prediction-aware DWB scoring]
    PATH[Global path] --> DWB[DWB trajectory sampling and critics]
    CM[Costmaps] --> DWB
    DWB --> SCORE
    SCORE --> CMD[Velocity commands]
    CMD --> TB[TurtleBot3]
```

## Experiment loop

```mermaid
flowchart TD
    CFG[Tier config: pedestrians 1/3/5 x speed 0.5/1.0/1.5 m/s, seed] --> RUN[Run: baseline or predictive]
    RUN --> LOG[Logs per docs/DATA.md]
    LOG --> MET[Metrics: collisions, success, time, min distance, sway]
    MET --> ANA[Paired analysis per docs/ANALYSIS.md]
    ANA --> RES[docs/RESULTS.md and figures]
```

## Notes

- Keep these diagrams in sync with docs/ARCHITECTURE.md and docs/METHOD.md when the implementation lands; node names should match actual ROS node/topic names once they exist.
- Baseline vs predictive must be visually distinguishable in exported figures, not by color alone (docs/FIGURES.md).

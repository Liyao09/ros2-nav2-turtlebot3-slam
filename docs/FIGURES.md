# Figures

Planned figures and tables for the README, docs, and paper. Figures are generated from logged data (docs/DATA.md) by scripts added with the ROS code; do not hand-draw result figures or edit data to fit a plot.

## System and method figures

1. Architecture diagram: lidar/odometry -> SLAM Toolbox -> map/localization -> Nav2 global planner -> DWB (+ predictive variant) -> TurtleBot3 (docs/ARCHITECTURE.md). One diagram, baseline and predictive paths distinguished.
2. Method diagram: lidar clusters -> tracks -> multi-frame velocity -> 1-2s predicted positions -> prediction-aware DWB scoring (docs/METHOD.md). Show predicted pedestrian positions at future times against sampled robot trajectories.
3. Scenario figure: corridor layout, start/goal, oncoming pedestrian paths for 1/3/5 pedestrians (docs/SCENARIOS.md), top-down with scale.
4. Demo stills / video frames: Gazebo + RViz side by side, from docs/DEMO.md recordings; link the video rather than committing large files.

## Results figures (after experiments)

5. Tier heatmaps: 3x3 grids (pedestrian count x speed) per metric, baseline vs predictive side by side or as paired difference. Metrics: collisions, success rate, completion time, minimum distance, sway (docs/METRICS.md).
6. Paired run plots: per-run paired differences (predictive minus baseline) for time, minimum distance, and sway, grouped by tier; shows consistency beyond means at n=10.
7. Trajectory overlays: example runs in the hardest tier (5 pedestrians, 1.5 m/s), baseline vs predictive paths with pedestrian trajectories; include a failure case if one occurs.
8. Distance-over-time curves: minimum pedestrian distance vs time for representative paired runs, marking closest approach.
9. Ablation plots: horizon sweep (0/1/1.5/2s) and critic-weight sweep vs key metrics (docs/ABLATIONS.md).

## Tables

- Main results table: 9 tiers x 2 variants, all five metrics with uncertainty (docs/ANALYSIS.md); mirrors docs/RESULTS.md.
- Parameter table: baseline DWB and predictive-variant parameters (docs/PARAMETERS.md, docs/METHOD.md).
- Ablation table(s) per docs/ABLATIONS.md.

## Style rules

- Colorblind-safe palette, consistent colors for baseline vs predictive across all figures; never encode variant by color alone (add markers/labels).
- Axis labels with units (m, m/s, s), tier labels explicit (pedestrians x speed), sample sizes in captions.
- Captions state what was run, not just what is shown; note invalid/re-run counts where relevant (docs/EVALUATION_PROTOCOL.md).
- Export vector (PDF/SVG) for the paper and PNG for README/docs; keep plotting scripts with the data they read.

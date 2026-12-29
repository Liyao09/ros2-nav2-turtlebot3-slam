# Terminology

Preferred terms for this project, so docs, code, logs, and the paper say the same thing the same way. Definitions live in docs/GLOSSARY.md; this page fixes which term to use. See also docs/STYLE.md and docs/I18N.md.

## Core terms

| Preferred | Meaning | Avoid / note |
| --- | --- | --- |
| baseline | Stock DWB configuration, the control condition | "original", "vanilla" (say baseline DWB) |
| predictive DWB / predictive variant | DWB plus dynamic-obstacle prediction (docs/METHOD.md) | "improved DWB" before results exist |
| tier | One density x speed combination (9 tiers) | "level", "group", "condition" for a tier |
| run | One trial within a tier (10 runs per tier per variant) | "trial" is acceptable in prose; logs use run |
| pedestrian | Simulated oncoming person in the corridor | "human", "actor", "agent" for pedestrians |
| density | Pedestrian count per tier: 1, 3, or 5 | Do not convert to people/m^2 unless defined |
| goal reached | Robot reached the goal within tolerance | "success" alone; define success rate if used |
| collision | Contact between robot and pedestrian/obstacle | "crash", "hit" |
| closest distance | Minimum robot-pedestrian distance in a run | "nearest distance", "min distance" in prose |
| oscillation | Side-to-side swaying / heading reversals (摇摆) | Define the exact measure in docs/METRICS.md |
| prediction horizon | How far ahead obstacles are predicted (1-2s) | "lookahead" (that is a different controller concept) |
| critic | A DWB trajectory-scoring plugin | "cost function" for a single critic |
| trajectory | A candidate velocity sequence scored by DWB | "path" (path = global plan) |
| global path | Path from the Nav2 global planner | "route", "plan" alone where ambiguous |

## Names and capitalization

- ROS 2 (not ROS2 or ros2 in prose), Nav2, SLAM Toolbox, TurtleBot3, Gazebo, RViz, DWB.
- "lidar" lowercase in prose; LIDAR only in quoted titles.
- File and identifier names keep their exact case: docs files are UPPER_SNAKE.md; parameters are snake_case (max_vel_x).
- The Chinese stratification table is SCI实验分档表.md; in English text call it "the stratification table" and link it.

## Numbers and units

- SI units with a space: 0.5 m/s, 1.7 s, 0.22 m/s. The established shorthand "1-2s" for the prediction horizon is the one exception (docs/STYLE.md).
- Speeds are pedestrian speeds unless stated: 0.5 / 1.0 / 1.5 m/s.
- Percentages and rates state their denominator (e.g. goal-reached rate over 10 runs).

## Claims language

- Before measurement: "planned", "designed to", "hypothesis". After measurement: report numbers with tier, variant, and run count.
- Do not call the predictive variant "better" without the metric, tier, and data (docs/ETHICS_SAFETY.md).
- "Placeholder" means content is intentionally incomplete (e.g. docs/RESULTS.md, docs/REFERENCES.md); keep the label until real content replaces it.

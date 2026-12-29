# Risks

Known risks for the project, their impact, and mitigations. Review before each experiment batch and milestone.

## Technical

- Lidar multi-frame velocity estimates may be too noisy at 1.5 m/s or with 5 pedestrians (occlusion, association errors), making predictions worse than the reactive baseline.
  Mitigation: validate velocity estimation on its own first; add tracking/filtering (e.g. Kalman) if needed; keep the baseline fallback.
- Prediction horizon trade-off: 1-2s may be too short at high closing speed or too uncertain at low speed, causing over-avoidance, longer times, or freezing.
  Mitigation: sweep the horizon in experiments; report completion time and freezing alongside safety metrics.
- DWB critic tuning can confound results: improvements may come from tuning rather than prediction.
  Mitigation: keep baseline parameters near defaults, change one thing at a time, record all parameters per run (docs/PARAMETERS.md, docs/DATA.md).
- Compute load in WSL2/Gazebo may slow simulation or drop frames, distorting timing metrics.
  Mitigation: record real-time factor; use software rendering fallback; keep worlds and actor counts minimal.

## Experimental validity

- Small sample: 10 runs per tier limits statistical power, especially for rare collisions.
  Mitigation: paired conditions, effect sizes and counts, cautious claims (docs/ANALYSIS.md); add runs for key tiers if time allows.
- Simulation-to-real gap: Gazebo pedestrians move predictably and lidar is clean; real people and sensors are not.
  Mitigation: state the scope clearly; plan a real-robot validation tier before general claims (docs/ROADMAP.md).
- Scenario overfitting: tuning to one corridor layout may not generalize.
  Mitigation: keep a held-out scenario variant (docs/SCENARIOS.md) for final evaluation.
- Metric gaming: optimizing one metric (e.g. time) can silently hurt safety or smoothness.
  Mitigation: always report collisions, success rate, time, minimum distance, and sway together (docs/METRICS.md).

## Schedule and resources

- ROS 2 Lyrical package availability and version drift may break setup steps.
  Mitigation: record exact package versions once verified; note fallbacks in docs/SETUP.md.
- Experiment volume: 9 tiers x 2 variants x 10 runs = 180 runs, plus failures and re-runs.
  Mitigation: automate launch/reset/logging early (docs/CHECKLIST.md); run tiers in priority order (high density/speed first).
- Documentation placeholders (RESULTS, REFERENCES) may be mistaken for finished work.
  Mitigation: keep placeholders clearly marked until real data and verified citations replace them.

## Safety (real robot, later)

- Any real-robot tests with people nearby need a safety stop, speed limits, and supervision; simulation success is not a safety guarantee.
  Mitigation: staged testing without people first, then controlled trials; document the procedure before starting.

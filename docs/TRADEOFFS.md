# Tradeoffs

The main tradeoffs in this project, what was chosen, and what it costs. Decisions: docs/DESIGN_DECISIONS.md and docs/DECISION_LOG.md. Priorities: docs/PRIORITIES.md.

Last updated: 2026-12-30

## Simulation vs real robot

- Chosen: Gazebo simulation only, for now.
- Gains: safety, repeatability, controlled pedestrian densities and speeds.
- Costs: sim-to-real gap; results do not prove real-robot behavior.
- Revisit: after M3, if hardware and a safe test space are available.

## Predictive DWB vs stock DWB

- Chosen: extend DWB with 1-2s prediction from lidar multi-frame velocity, with stock-DWB fallback.
- Gains: anticipates oncoming pedestrians instead of only reacting.
- Costs: velocity-estimation noise, extra tuning, risk of oscillation or freezing.
- Mitigation: stratified comparison against stock DWB; ablations (docs/ABLATIONS.md).

## Prediction horizon

- Longer horizon: earlier, smoother avoidance; more error from wrong velocity estimates.
- Shorter horizon: more accurate; later reactions.
- Chosen: start at 1-2s and ablate.

## Experiment breadth vs depth

- Chosen: 9 tiers (1/3/5 pedestrians x 0.5/1.0/1.5 m/s), 10 runs per tier per variant, 180 runs total.
- Gains: comparable grid across density and speed.
- Costs: long runtime; 10 runs per cell limits statistical power.
- Mitigation: report effect sizes and uncertainty; do not overclaim.

## Documentation first vs code first

- Chosen: document design and protocol before implementation.
- Gains: protocol fixed before results; fewer post-hoc choices.
- Costs: docs can drift from the eventual implementation.
- Mitigation: align docs/METHOD.md with code when it is run; label placeholders.

## Simplicity vs fidelity in pedestrian modeling

- Chosen: scripted oncoming pedestrians in a corridor.
- Gains: controlled, repeatable tiers.
- Costs: real pedestrians negotiate, hesitate, and group; corridor results may not generalize.

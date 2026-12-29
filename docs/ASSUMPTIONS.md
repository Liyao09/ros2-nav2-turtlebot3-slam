# Assumptions

Explicit assumptions behind the design and experiments, and what breaks if each is wrong. Tradeoffs: docs/TRADEOFFS.md. Risks: docs/RISKS.md.

Last updated: 2026-12-30

## Environment assumptions

- WSL2 with Ubuntu can run ROS 2 Lyrical, Gazebo, and RViz acceptably (software rendering if needed). If wrong: setup steps and timing change; record the working environment in docs/REPRODUCIBILITY.md.
- Package names in docs/SETUP.md exist for the installed ROS 2 distribution. If wrong: correct the docs against the actual package index before claiming reproducibility.
- Simulation time and physics are stable enough across runs for tier comparisons. If wrong: increase runs or report variance honestly.

## Method assumptions

- Pedestrian velocity can be estimated from multi-frame lidar well enough for 1-2s prediction. If wrong: prediction may hurt; the stock-DWB fallback and ablations must show it.
- Pedestrians move at roughly constant velocity over the prediction horizon. If wrong: prediction error grows; uncertainty growth (docs/ABLATIONS.md) matters more.
- A valid predictive trajectory exists in most corridor encounters. If wrong: the variant mostly falls back to stock DWB and gains little.

## Experiment assumptions

- Scripted oncoming pedestrians represent the target scenario (corridor, densities 1/3/5, speeds 0.5/1.0/1.5 m/s). If wrong: results do not generalize beyond this setup; say so.
- 10 runs per tier per variant are enough to see the effects of interest. If wrong: report uncertainty and avoid strong claims.
- Metrics (collision, goal reached, time, closest distance, oscillation) capture what matters. If wrong: add metrics before running, not after seeing results.

## Documentation assumptions

- Parameter values in docs/PARAMETERS.md are starting points to verify against the installed version, not verified values.
- References in docs/REFERENCES.md are placeholders until venue, year, and DOI are verified.
- Demo videos show the original DWB baseline unless explicitly labeled otherwise.

# Lessons Learned

Notes from building the baseline simulation and documentation. Add new lessons as they come up, with dates.

## Simulation

- Gazebo can start paused, which makes SLAM and Nav2 look stuck. Always check that simulation time is advancing before debugging navigation (docs/TROUBLESHOOTING.md).
- use_sim_time must be consistent across SLAM Toolbox, Nav2, and RViz; mismatched time sources cause confusing TF and costmap behavior.
- Set TURTLEBOT3_MODEL in every terminal; a missing or wrong model changes the robot footprint and velocity limits.

## WSL2 and rendering

- RViz under WSL2 can be slow or black due to GPU rendering; software rendering (LIBGL_ALWAYS_SOFTWARE=1) is a stable fallback at lower frame rate.
- Keep WSL and the Windows GPU driver updated, and restart WSL after updates.

## Navigation and DWB

- Reactive DWB only sees current obstacle positions, so oncoming pedestrians trigger late avoidance and sway; this motivates the predictive variant (1-2s prediction, lidar multi-frame velocity).
- DWB critic weights trade off safety, path following, and smoothness; change one parameter at a time and record it (docs/PARAMETERS.md).
- Completion time alone is misleading: always read it together with collisions, minimum distance, and sway (docs/METRICS.md).

## Experiments

- Define tiers, metrics, and logging format before running experiments, not after (docs/EXPERIMENTS.md, docs/METRICS.md, docs/DATA.md).
- Keep start, goal, and pedestrian initial conditions identical across variants where possible, and record seeds, so comparisons are paired and fair.
- 10 runs per tier is a small sample: report effect sizes and counts, not only p-values (docs/ANALYSIS.md).

## Documentation and repository

- Write docs as the project grows: architecture, setup, checklist, and troubleshooting notes save repeated debugging.
- Keep large files (videos, rosbags) out of git or check their size first; link externally hosted media from the README.
- Placeholders are fine, but mark them clearly (RESULTS, REFERENCES) so they are not mistaken for finished results.

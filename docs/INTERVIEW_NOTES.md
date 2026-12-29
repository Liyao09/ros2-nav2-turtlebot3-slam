# Interview Notes

Talking points for explaining this project in interviews, presentations, and Q&A. Keep answers honest about stage: baseline simulation done, predictive variant designed and documented, experiments planned - results only once measured (docs/STATUS.md).

## 30-second pitch

"I built autonomous navigation for TurtleBot3 in Gazebo with ROS 2, Nav2, and SLAM Toolbox - the robot maps while it drives and reaches goals in RViz. On top of that baseline, I'm studying dynamic obstacle avoidance: stock DWB reacts to where pedestrians are now, so against oncoming people it avoids late and sways. My variant estimates pedestrian velocity from multiple lidar frames, predicts 1-2 seconds ahead, and scores DWB trajectories against those predictions. I'm evaluating it across pedestrian densities and speeds."

## Likely questions

### Why DWB, and why modify it instead of replacing the planner?

DWB is the Nav2 default local controller, so improving it is measured against what people actually run. Keeping the global planner, costmaps, and recovery behaviors unchanged isolates the effect of prediction (docs/DESIGN_DECISIONS.md).

### How does the prediction work?

Cluster lidar points into pedestrians, track them across frames, estimate velocity from multi-frame positions, extrapolate 1-2s with a constant-velocity model, and penalize candidate trajectories that come close to predicted positions at matching future times (docs/METHOD.md). With no valid tracks, behavior is identical to stock DWB.

### How will you evaluate it?

Stratified tiers: corridor with oncoming pedestrians, 1/3/5 people x 0.5/1.0/1.5 m/s, 10 runs per tier per variant, paired conditions. Metrics: collisions, success rate, completion time, minimum distance, sway - reported together so safety is never traded silently for speed (docs/EXPERIMENTS.md, docs/METRICS.md).

### What are the main risks?

Lidar velocity estimates may be noisy at high speed/density; the horizon may cause over-avoidance or freezing; 10 runs per tier is a small sample; and simulation pedestrians are more predictable than real people. Mitigations: validate estimation separately, sweep the horizon, report effect sizes, and scope claims to simulation until real-robot validation (docs/RISKS.md).

### What did you learn from the baseline?

Gazebo can start paused and make navigation look stuck; use_sim_time must be consistent across SLAM, Nav2, and RViz; RViz on WSL2 may need software rendering; and defining tiers, metrics, and logging before running experiments saves rework (docs/LESSONS.md).

### What would you do next / with more time?

Verify the baseline end to end with recorded versions, implement the predictive variant, run the 180-run evaluation plus ablations (horizon, oracle velocity, smoothing, gating), then real-robot validation under supervision (docs/NEXT_STEPS.md, docs/ABLATIONS.md).

## Numbers to have ready

- Baseline: 3 goals reached in simulation.
- Design: prediction horizon 1-2s; tiers 1/3/5 pedestrians x 0.5/1.0/1.5 m/s; 10 runs per tier per variant; 180 runs total.
- Stack: ROS 2, Nav2, SLAM Toolbox, TurtleBot3, Gazebo, RViz; WSL2/Ubuntu development.

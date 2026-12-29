# Parameters

DWB local controller parameters used as the baseline for this project. Values below are starting points from common Nav2 and TurtleBot3 configurations; verify them against the installed Nav2 version and the actual parameter file used in each run, and record any changes with the experiment results.

## Velocity and acceleration limits

| Parameter | Value | Unit | Notes |
| --- | ---: | --- | --- |
| max_vel_x | 0.22 | m/s | TurtleBot3 Burger limit; adjust per model |
| min_vel_x | 0.0 | m/s | No reverse motion by default |
| max_vel_y | 0.0 | m/s | Differential drive |
| min_vel_y | 0.0 | m/s | Differential drive |
| max_vel_theta | 1.0 | rad/s | Tune for sway vs responsiveness |
| min_speed_xy | 0.0 | m/s | |
| max_speed_xy | 0.22 | m/s | Match max_vel_x |
| min_speed_theta | 0.0 | rad/s | |
| acc_lim_x | 2.5 | m/s^2 | |
| acc_lim_y | 0.0 | m/s^2 | Differential drive |
| acc_lim_theta | 3.2 | rad/s^2 | |
| decel_lim_x | -2.5 | m/s^2 | |
| decel_lim_theta | -3.2 | rad/s^2 | |

## Sampling and simulation

| Parameter | Value | Unit | Notes |
| --- | ---: | --- | --- |
| vx_samples | 20 | count | More samples, more compute |
| vy_samples | 1 | count | Differential drive |
| vtheta_samples | 40 | count | |
| sim_time | 1.7 | s | Trajectory rollout horizon |
| linear_granularity | 0.05 | m | |
| angular_granularity | 0.025 | rad | |
| trans_stopped_velocity | 0.25 | m/s | |
| short_circuit_trajectory_evaluation | True | bool | |

## Critics

| Critic | Scale | Notes |
| --- | ---: | --- |
| RotateToGoal | 32.0 | Align with goal heading |
| Oscillation | 1.0 | Penalize oscillation (sway) |
| BaseObstacle | 0.02 | Obstacle cost from local costmap |
| GoalAlign | 24.0 | Align with goal |
| PathAlign | 32.0 | Align with global path |
| PathDist | 32.0 | Distance to global path |
| GoalDist | 24.0 | Distance to goal |

## Predictive variant (planned)

| Parameter | Value | Unit | Notes |
| --- | ---: | --- | --- |
| prediction_horizon | 1.0-2.0 | s | Dynamic obstacle prediction horizon |
| lidar_history_frames | TBD | count | Frames used for multi-frame velocity estimation |
| predicted_obstacle_scale | TBD | - | Weight of predicted obstacle cost in DWB scoring |

## How to check the active values

```bash
ros2 param list /controller_server
ros2 param get /controller_server FollowPath.max_vel_x
```

Replace FollowPath with the controller plugin name used in the parameter file.

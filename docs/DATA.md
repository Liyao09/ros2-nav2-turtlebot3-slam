# Data Logging Format

How experiment runs are logged for docs/EXPERIMENTS.md. Keep one row per run in a CSV file, plus the raw rosbag2 recording when available.

## Directory layout

```text
data/
  YYYYMMDD/
    tier01_original_run01/
      run.csv
      bag/            (rosbag2 recording)
      params.yaml     (DWB parameters in effect, see docs/PARAMETERS.md)
      notes.md        (anything unusual about the run)
```

Do not commit large bag files to git; store them externally and record the location in notes.md.

## Per-run CSV format

File name: results.csv, one row per run, UTF-8, comma separated, with a header row.

| Column | Type | Unit | Description |
| --- | --- | --- | --- |
| date | string | - | Run date, YYYY-MM-DD |
| tier | int | - | Experiment tier 1-9 (docs/EXPERIMENTS.md) |
| variant | string | - | original_dwb or predictive_dwb |
| run_id | int | - | Run index within the tier, 1-10 |
| pedestrians | int | count | 1, 3, or 5 |
| pedestrian_speed_mps | float | m/s | 0.5, 1.0, or 1.5 |
| seed | int | - | Random seed, if any |
| goal_reached | bool | - | True if the goal was reached (docs/METRICS.md) |
| collisions | int | count | Number of collisions in the run |
| completion_time_s | float | s | Time to reach the goal; empty or time limit if failed |
| min_distance_m | float | m | Minimum robot-to-pedestrian distance |
| sway | float | - | Sway value with the definition from docs/METRICS.md |
| notes | string | - | Free-text notes, no commas or quoted |

Example:

```csv
date,tier,variant,run_id,pedestrians,pedestrian_speed_mps,seed,goal_reached,collisions,completion_time_s,min_distance_m,sway,notes
2026-12-29,1,original_dwb,1,1,0.5,42,True,0,38.2,0.61,0.04,
```

## Time-series logging

When recording trajectories, log at a fixed rate (for example 10 Hz) with simulation time:

| Column | Type | Unit | Description |
| --- | --- | --- | --- |
| t_s | float | s | Simulation time |
| robot_x_m | float | m | Robot position x in map frame |
| robot_y_m | float | m | Robot position y in map frame |
| robot_yaw_rad | float | rad | Robot heading |
| cmd_vx_mps | float | m/s | Commanded linear velocity |
| cmd_wz_radps | float | rad/s | Commanded angular velocity |
| nearest_pedestrian_m | float | m | Distance to nearest pedestrian |

## Conventions

- Use simulation time, not wall time, for all timestamps.
- Use SI units and include the unit in the column name.
- Keep raw data unchanged; do analysis in separate scripts or notebooks.
- Record the DWB parameters and software versions with every batch of runs.

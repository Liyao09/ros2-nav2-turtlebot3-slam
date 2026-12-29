# Run Checklist

Use this checklist for every simulation or experiment run. Copy it into the run notes (see docs/DATA.md).

## Before the run

- [ ] Environment ready: WSL2, Ubuntu, ROS 2 Lyrical installed (docs/SETUP.md).
- [ ] ROS 2 sourced in every terminal: source /opt/ros/lyrical/setup.bash
- [ ] TURTLEBOT3_MODEL set to the model in use (burger / waffle / waffle_pi).
- [ ] Tier, variant, and run_id decided (docs/EXPERIMENTS.md): tier ___ variant ___ run ___
- [ ] DWB parameters recorded (docs/PARAMETERS.md) and saved as params.yaml.
- [ ] Logging directory created: data/YYYYMMDD/tierXX_<variant>_runYY/

## Starting the simulation

- [ ] Gazebo launched: ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
- [ ] Gazebo unpaused and simulation time advancing (ros2 topic echo /clock --once, checked twice).
- [ ] SLAM Toolbox launched with use_sim_time:=True.
- [ ] Nav2 launched with use_sim_time:=True.
- [ ] RViz open and showing map, lidar, global path, and local costmap (software rendering if needed, docs/TROUBLESHOOTING.md).
- [ ] Pedestrians spawned with the tier's count and speed (docs/SCENARIOS.md).

## During the run

- [ ] Recording started (rosbag2 and/or trajectory CSV, docs/DATA.md).
- [ ] Goal sent from RViz or command line (scripts/README.md); start time noted.
- [ ] Collisions or unusual behavior noted with timestamps.

## After the run

- [ ] Recording stopped and files saved in the run directory.
- [ ] results.csv row filled in: goal_reached, collisions, completion_time_s, min_distance_m, sway (docs/METRICS.md).
- [ ] notes.md written for anything unusual.
- [ ] Large bag files stored externally and location recorded; not committed to git.
- [ ] Repeat until 10 runs per tier per variant are complete, then update docs/RESULTS.md.

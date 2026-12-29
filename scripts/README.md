# Scripts

Launch commands for the TurtleBot3 SLAM and Nav2 simulation. Run each step in a separate terminal after sourcing ROS 2 (see docs/SETUP.md). Helper scripts will be added here when the ROS code is run.

## 0. Environment (every terminal)

```bash
source /opt/ros/lyrical/setup.bash
export TURTLEBOT3_MODEL=burger
```

## 1. Gazebo simulation

```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

If Gazebo starts paused, press play; see docs/TROUBLESHOOTING.md.

## 2. SLAM Toolbox

```bash
ros2 launch slam_toolbox online_async_launch.py use_sim_time:=True
```

## 3. Nav2

```bash
ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True
```

For localization against a saved map instead of SLAM, use the Nav2 bringup launch with a map file:

```bash
ros2 launch nav2_bringup bringup_launch.py use_sim_time:=True map:=/path/to/map.yaml
```

## 4. RViz

```bash
ros2 launch nav2_bringup rviz_launch.py
```

If RViz is slow or black under WSL2, use software rendering:

```bash
LIBGL_ALWAYS_SOFTWARE=1 rviz2
```

## 5. Send a goal

Set a 2D goal pose in RViz, or send one from the command line:

```bash
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "{pose: {header: {frame_id: map}, pose: {position: {x: 1.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}"
```

## Notes

- Adjust TURTLEBOT3_MODEL (burger, waffle, waffle_pi) to the robot model in use.
- Package and launch file names may differ by ROS 2 distribution; check with ros2 pkg list and ros2 launch <package> --show-args.

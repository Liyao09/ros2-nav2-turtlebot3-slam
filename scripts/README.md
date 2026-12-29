# Scripts

Dynamic-pedestrian baseline used for `demo-nav2-avoid-pedestrian.mp4`.

## Files

- `ped1.sdf` — red cylinder pedestrian model (radius 0.18 m, length 1.8 m)
- `ped_move.py` — moves `ped1` along y from -1.5 to 1.5 and back at x=1.2

## Run

Start Nav2 simulation first, then spawn the pedestrian:

```bash
source /opt/ros/lyrical/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch nav2_bringup tb3_simulation_launch.py headless:=True slam:=True use_rviz:=False
```

In another terminal:

```bash
source /opt/ros/lyrical/setup.bash
ros2 run ros_gz_sim create -world default -file scripts/ped1.sdf -name ped1 -x 1.2 -y -1.5 -z 0
python3 scripts/ped_move.py
```

Open RViz, set a Nav2 goal across the pedestrian path, and record whether the robot reaches the goal, collides, gets too close, spins, or gets stuck. Stop the mover with Ctrl+C.

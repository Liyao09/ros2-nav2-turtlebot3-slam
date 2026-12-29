# Troubleshooting

## Gazebo (gz) starts paused

Symptom: the world loads but the robot, map, and simulation time do not advance, so SLAM and Nav2 appear stuck.

1. In the Gazebo window, press the play button to unpause the simulation.
2. Check that simulation time is advancing:

```bash
ros2 topic echo /clock --once
```

Run it twice; the clock value should increase. If it does not, the simulation is still paused.

3. Make sure the nodes that need simulation time are launched with use_sim_time enabled, as in the TurtleBot3 simulation and Nav2 bringup launches.
4. If the world stays paused after pressing play, stop the launch, close Gazebo, and relaunch; check the terminal for gz server errors.

## RViz is slow, black, or crashes (software rendering)

Symptom: RViz renders very slowly, shows a black window, or crashes under WSL2.

1. Try software rendering, which is slower but often more stable under WSL2:

```bash
LIBGL_ALWAYS_SOFTWARE=1 rviz2
```

Or export it for the whole terminal session:

```bash
export LIBGL_ALWAYS_SOFTWARE=1
```

2. Check which renderer is in use:

```bash
glxinfo -B
```

3. Update WSL and the Windows GPU driver, then restart WSL:

```powershell
wsl --update
wsl --shutdown
```

4. Reduce the RViz load: disable unused displays, lower the map and costmap update rates, and close other GPU-heavy windows.

Note: software rendering trades frame rate for stability; if RViz is stable without it, prefer hardware rendering.

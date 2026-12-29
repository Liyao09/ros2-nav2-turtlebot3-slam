# Demo Recording Guide

How to record a demo video of the TurtleBot3 SLAM and Nav2 simulation.

## Before recording

1. Follow docs/SETUP.md (WSL2, Ubuntu, ROS 2 Lyrical) and start the simulation with the commands in scripts/README.md.
2. Make sure Gazebo is unpaused and simulation time is advancing; see docs/TROUBLESHOOTING.md.
3. Arrange the windows so Gazebo and RViz are both visible: RViz should show the map, lidar, global path, and local costmap.
4. Close notifications and unrelated windows. Use a 1920x1080 display or window size if possible.

## Recording tools

- Windows: Xbox Game Bar (Win + G) or OBS Studio.
- OBS Studio is recommended for side-by-side Gazebo and RViz scenes; record at 30 fps or higher and export as mp4.

## Suggested script

1. Show the robot at the start pose and the empty or partial map in RViz.
2. Set the first 2D goal pose in RViz and let the robot navigate to it.
3. Repeat for a total of 3 goals, showing the map filling in as SLAM Toolbox runs.
4. Pause briefly at each reached goal so viewers can see the result.
5. Optionally show the terminal with the launch commands at the start.

## After recording

1. Trim idle time at the beginning and end; keep the video short and focused.
2. Export as mp4 (H.264) and check the file size before committing; large videos should be hosted externally and linked from the README instead.
3. Name the file descriptively, for example demo-3-goals.mp4, and update the Demo section of the README.
4. Note the date, scenario, and any parameters used alongside the video.

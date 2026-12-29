# Baseline run — 2026-12-29

Single dynamic-pedestrian baseline run in Gazebo simulation.

- Robot: TurtleBot3 Burger
- Stack: ROS 2 Lyrical, Nav2 DWB (stock), SLAM Toolbox (`slam:=True`)
- Scenario: one moving pedestrian crossing the robot's path
- Pedestrian spawn: `x=1.2, y=-1.5, z=0`
- Result: robot avoided the pedestrian and continued toward the RViz goal
- Video: `demo-nav2-avoid-pedestrian.mp4` (34 s)
- Pedestrian mover: `scripts/ped_move.py`, 0.12 m step every 0.25 s (nominal 0.48 m/s before service-call latency)
- Not recorded in this run: exact pedestrian speed, time to goal, minimum distance, oscillation

This is a baseline demonstration, not the predictive DWB variant and not a stratified experiment result.

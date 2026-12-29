# Glossary

| Term | Meaning |
| --- | --- |
| ROS 2 | Robot Operating System 2, the middleware used for nodes, topics, services, and actions. |
| Nav2 | The ROS 2 navigation stack: planning, control, costmaps, and recovery behaviors. |
| SLAM | Simultaneous Localization and Mapping: building a map while estimating the robot pose in it. |
| SLAM Toolbox | The SLAM package used here for mapping and localization. |
| DWB | Dynamic Window B, the Nav2 local controller that samples velocity commands and scores simulated trajectories. |
| DWA | Dynamic Window Approach, the original method DWB is based on. |
| Costmap | A grid map where each cell has a cost; the global costmap supports global planning and the local costmap supports local control and obstacle avoidance. |
| Global planner | Computes a path from the robot to the goal over the global costmap. |
| Local controller | Follows the global path while avoiding nearby obstacles, outputting velocity commands. |
| Critic | A DWB scoring component (for example PathAlign, GoalDist, BaseObstacle, Oscillation) that evaluates candidate trajectories. |
| Footprint | The outline of the robot used for collision checking in costmaps. |
| Odometry | Estimate of robot motion from wheel encoders and/or IMU, used by SLAM and navigation. |
| Lidar | Laser scanner providing range measurements, published as scan data. |
| TurtleBot3 | The differential-drive robot platform simulated here (burger, waffle, waffle_pi models). |
| Gazebo (gz) | The simulator that runs the world, robot, and pedestrians. |
| RViz | The ROS visualization tool used to view the map, lidar, path, and costmaps and to set goals. |
| WSL2 | Windows Subsystem for Linux 2, used to run Ubuntu and ROS 2 on Windows. |
| use_sim_time | ROS parameter telling nodes to use simulation time from the /clock topic instead of wall time. |
| Prediction horizon | How far ahead dynamic obstacle positions are predicted; 1-2s in the planned predictive DWB. |
| Multi-frame velocity | Pedestrian velocity estimated from lidar observations over several consecutive frames. |
| Tier | One experiment condition in the stratification table (pedestrian count and speed combination). |
| Sway | Lateral oscillation of the robot while navigating; see docs/METRICS.md. |
| Minimum distance | Smallest robot-to-pedestrian distance during a run; see docs/METRICS.md. |
| Goal-reached rate | Fraction of runs that reach the goal; see docs/METRICS.md. |

# Architecture

  ## Overview

  TurtleBot3 navigates autonomously in Gazebo simulation with ROS 2, SLAM Toolbox for mapping and localization, and Nav2 for planning and control. Goals are set in RViz.

  ## Pipeline

  Lidar and odometry -> SLAM Toolbox -> map and localization -> Nav2 global planner -> global path -> DWB local controller -> velocity commands -> TurtleBot3.

  ## SLAM

  SLAM Toolbox consumes lidar scans and odometry, builds an occupancy grid map, and provides localization so the robot pose is known in the map frame while the map is being built.

  ## Nav2

  Nav2 provides the navigation stack: global and local costmaps from the map and lidar, a global planner that computes a path to the goal, and behavior and recovery handling around planning and control.

  ## DWB

  The DWB local controller samples candidate velocity commands, simulates short trajectories, and scores them against the local costmap, path following, and goal progress. The best scoring command is sent to TurtleBot3.

    ## Roadmap

    Dynamic obstacle avoidance with pedestrian motion prediction: DWB dynamic obstacle prediction 1-2s, lidar multi-frame velocity.
      

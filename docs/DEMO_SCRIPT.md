# Demo Script

Narration and shot script for the project demo video. Recording setup and export guidance: docs/DEMO.md. Plain-language summary: docs/OUTREACH.md. Keep claims to what is shown: baseline simulation now, predictive variant and results only once they exist.

## Format

- Target length: 2-3 minutes for the main demo; optional 30-second cut for sharing.
- Layout: Gazebo and RViz side by side where possible; captions on, narration optional but scripted below.
- Show the map, costmaps, global path, and robot footprint in RViz; keep the terminal visible only briefly when launching.

## Script

### 0:00-0:15 - Hook and setup

Visual: corridor/world overview in Gazebo, TurtleBot3 at start.
Narration: "This is TurtleBot3 navigating autonomously in Gazebo with ROS 2, Nav2, and SLAM Toolbox - building a map while it drives."

### 0:15-0:45 - Mapping and first goal

Visual: launch (brief), SLAM map growing in RViz, first goal sent, robot plans and drives.
Narration: "SLAM Toolbox builds the map from lidar and odometry. Nav2 plans a global path, and the DWB local controller turns it into velocity commands."

### 0:45-1:30 - Goals reached

Visual: remaining goals, path replanning around obstacles; end with the third goal reached.
Narration: "Three goals reached in simulation, with replanning as the map updates."

### 1:30-2:15 - The problem: oncoming pedestrians

Visual: corridor scenario concept - pedestrian actors oncoming (docs/SCENARIOS.md) if available, otherwise the scenario diagram; baseline late avoidance/sway if recorded.
Narration: "Stock DWB reacts to where obstacles are now, not where they are going. Against oncoming pedestrians that means late avoidance and sway - the problem this project studies."

### 2:15-2:45 - The plan and close

Visual: method/architecture diagram (docs/ARCHITECTURE_DIAGRAM.md), repository README/docs index.
Narration: "The plan: estimate pedestrian velocity from multiple lidar frames, predict 1-2 seconds ahead, and score DWB trajectories against those predictions - evaluated across pedestrian densities and speeds. Code, docs, and experiment design are in the repository."

## Honesty checklist

- [ ] No predictive-variant footage or results shown before they are implemented and measured.
- [ ] Speeds/counts stated in narration match what is on screen (tiers: 1/3/5 pedestrians, 0.5/1.0/1.5 m/s).
- [ ] Simulation is labeled as simulation; no real-robot claims (docs/ETHICS_SAFETY.md).
- [ ] Captions checked; large video files linked rather than committed where possible.

# Dependencies

External software this project depends on, what each is used for, and how versions are handled. Installation steps: docs/SETUP.md. Exact verified versions are recorded per release (docs/REPRODUCIBILITY.md, docs/VERSIONING.md); this file is the inventory, not a lockfile.

## Runtime / simulation stack

- ROS 2 (target distribution: Lyrical): middleware, build system (colcon), launch, TF, topics/services/actions.
- Nav2 (Navigation2): global planner, costmaps, behavior trees, recovery behaviors, and the DWB local controller (baseline and predictive-variant host).
- SLAM Toolbox: mapping and localization.
- TurtleBot3 packages (ROBOTIS): robot description, Gazebo models, teleoperation/bringup as needed. TURTLEBOT3_MODEL selects the model.
- Gazebo: simulation, including pedestrian actors for the corridor scenarios.
- RViz: visualization of map, costmaps, plans, and tracks.

## System

- Ubuntu on WSL2 (development environment); a native Ubuntu install should also work.
- GPU/rendering stack for Gazebo/RViz, with software-rendering fallback (LIBGL_ALWAYS_SOFTWARE=1) per docs/TROUBLESHOOTING.md.

## Analysis (when experiments run)

- Python scientific stack for log analysis and figures (e.g. NumPy/pandas/Matplotlib or equivalents), pinned/recorded with the analysis scripts.
- Data formats are plain CSV/logs (docs/DATA.md) so analysis does not depend on proprietary tools.

## Policy

- Prefer dependencies already in the ROS 2/Nav2 ecosystem; new dependencies need a reason recorded in docs/DESIGN_DECISIONS.md.
- No dependency may require personal data, credentials, or network services at experiment runtime.
- Licenses: dependencies keep their own licenses (docs/ACKNOWLEDGMENTS.md); this repository is MIT. Check license compatibility before adding anything copyleft.
- Version drift is a known risk (docs/RISKS.md): when a dependency updates, re-verify setup commands and parameters, and record the new versions before running experiment batches.

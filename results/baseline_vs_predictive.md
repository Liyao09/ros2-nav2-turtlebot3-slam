# Baseline vs predictive prototype (2027-01-01)

Route: start (-0.5, 0.0) -> goal (2.5, -1.0), map frame.
Pedestrian crosses at x=1.2, measured speed about 0.96 m/s (earlier nominal 0.48 m/s was wrong).

## Stock DWB baseline (formal, same route)
| Run | Time | Recoveries | Result |
|---|---|---|---|
| 1 | 36 s | 4 | reached |
| 2 | 15 s | 0 | reached |
| 3 | 11 s | 0 | reached |

Mean 20.7 s. High variance: slowest run is over 3x the fastest.

## Predictive prototype (2027-01-01)
Ground-truth pedestrian pose from Gazebo -> velocity estimate -> 1 s ahead
predicted position published as a point cloud disk (radius 0.25 m) into the
local costmap voxel layer (extra observation source `ped`). Stock DWB then
avoids the predicted obstacle through its cost critic. This is a prototype,
not yet a DWB critic plugin, and tracking uses simulator ground truth, not
lidar perception (lidar scan clustering did not contain the pedestrian).

| Run | Time | Result |
|---|---|---|
| 1 | 17.606 s | succeeded |
| 2 | 18.363 s | succeeded |
| 3 | 49.772 s | succeeded with spin failure (error 703, collision ahead) |

Mean 28.6 s. Not yet better than baseline. First two runs were stable;
third run likely suffered from the predicted disk being too large / clearing
too slowly, trapping the robot into a spin recovery.

## Next tuning
- Predicted disk radius 0.25 m -> 0.15 m
- Prediction horizon 1.0 s -> 0.7 s
- Scale disk by prediction uncertainty (covariance) instead of fixed radius
- Re-run same route three times per setting

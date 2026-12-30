# 结果记录说明

本目录记录原始 Nav2 DWB 基线在 TurtleBot3 World 中的行人避障试验。基线是**非预测式**的：DWB 只对局部代价地图中当前观测到的障碍作出反应，不预测行人的未来位置。因此这里的数据只能作为后续预测式方法（如 MPPI 轨迹代价）的对照，不能用来证明预测能力。

## 文件

- `baseline_runs.csv`：每次试验一行，是汇总数据的唯一来源。
- `baseline_run_2026-12-29.md`：2026-12-29 那次运行的定性记录（环境、障碍、未测指标）。新增运行若有值得说明的异常，可按 `baseline_run_YYYY-MM-DD.md` 命名补一份，但数值仍写入 CSV。

## `baseline_runs.csv` 列定义

| 列 | 含义 |
|---|---|
| `run_id` | 试验编号，如 `dwb-001`；同一配置重复试验时递增，不复用。 |
| `date` | 试验日期（`YYYY-MM-DD`）。 |
| `controller` | 局部控制器，如 `DWB (original baseline, non-predictive)`；改参数或换控制器必须改此列，不要覆盖旧行。 |
| `scenario` | 场景标识，如 `tb3_world + pedestrian cylinder`。 |
| `goal_x_m` / `goal_y_m` | Nav2 目标点在 `map` 坐标系下的坐标（米）。 |
| `pedestrian_speed_mps` | 行人标称速度（米/秒），见下文推导。 |
| `success` | 是否到达目标（`yes`/`no`）；未到达时在 `notes` 写明原因（超时、碰撞、人工停止等）。 |
| `duration_s` | 从发送目标到到达（或放弃）的时长（秒）；未计时留空，不要估算填充。 |
| `min_clearance_m` | 机器人与行人的最小间距（米）；未测留空。 |
| `notes` | 本次试验的特殊情况；含逗号时整格用双引号包裹。 |

留空表示未测量，不表示为零。汇总成功率、平均时长时应排除留空行并注明样本数。

## 如何复现一次基线试验

完整命令见 [`docs/REPRODUCE.md`](../docs/REPRODUCE.md)。要点：

1. 用 `headless:=True slam:=True` 启动 Nav2 仿真，SLAM Toolbox 在线建图，不加载预存地图。
2. 将 `scripts/ped1.sdf` 作为模型 `ped1` 生成到 Gazebo 世界（圆柱体，高 1.7 m、半径 0.25 m）。
3. 运行 `python3 scripts/ped_move.py`，它通过 `/world/default/set_pose` 服务以约 20 Hz 驱动行人沿 x 方向往复。
4. 在 RViz 中用 Nav2 Goal 发送目标，或用命令行发送 `NavigateToPose` 目标；记录目标坐标到 `goal_x_m`/`goal_y_m`。
5. 试验结束后在 CSV 末尾追加一行，不要改写历史行。

## 行人标称速度 0.48 m/s 的来源

`ped_move.py` 中行人位置为 `x = 1.2 * sin(0.4 * t)`（y 固定为 0.5 m）。求导得速度 `0.48 * cos(0.4 * t)` m/s，因此**峰值（标称）速度为 0.48 m/s**，在往复端点降为 0。CSV 的 `pedestrian_speed_mps` 记录的是这个峰值，不是平均速度；比较不同试验时注意行人在端点附近几乎静止。

## 当前状态与仍缺失的指标

截至 2026-12-29，CSV 只有 1 行（`dwb-001`，目标 (1.0, 1.0)，成功到达），且 `duration_s` 与 `min_clearance_m` 均未测。因此目前**不能**得出成功率、效率或安全间距方面的结论。

后续试验至少应补齐：

- 每种配置多次重复（建议 ≥10 次），报告成功率而非单次成败；
- `duration_s`（到达时间）与路径长度；
- `min_clearance_m`（与行人的最小间距）及是否发生碰撞；
- 控制器参数快照（DWB/MPPI 参数文件或提交哈希），保证行与配置可对应；
- 随机种子或行人相位（发送目标时行人在往复周期中的位置），否则重复试验不可比。

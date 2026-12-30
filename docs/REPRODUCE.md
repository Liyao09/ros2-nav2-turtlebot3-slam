# 复现原始 DWB 基线试验

本页给出在 Ubuntu 26.04 + ROS 2 Lyrical 下复现行人避障基线的确切命令。基线使用 Nav2 原始 DWB 局部控制器，是**非预测式**的：它只对局部代价地图中当前观测到的障碍作出反应，不预测行人未来位置。环境安装见 [`SETUP.md`](SETUP.md)，结果记录格式见 [`results/README.md`](../results/README.md)。

以下每个终端都要先执行第 0 步。

## 0. 每个终端的环境

```bash
source /opt/ros/lyrical/setup.bash
export TURTLEBOT3_MODEL=burger
cd ~/ros2-nav2-turtlebot3-slam   # 本仓库根目录，按实际路径调整
```

## 1. 启动仿真 + Nav2 + SLAM（终端 1）

```bash
ros2 launch nav2_bringup tb3_simulation_launch.py headless:=True slam:=True
```

- `headless:=True`：Gazebo 无 GUI 运行，适合 WSLg/无 GPU 环境。
- `slam:=True`：SLAM Toolbox 在线建图并发布 `map -> odom`，不加载预存地图。
- 该启动文件同时启动 RViz；若 RViz 因 OpenGL 报错或黑屏，改用软件渲染重启整个启动命令：

```bash
LIBGL_ALWAYS_SOFTWARE=1 ros2 launch nav2_bringup tb3_simulation_launch.py headless:=True slam:=True
```

等日志出现 Nav2 生命周期节点激活完成、RViz 中能看到激光与代价地图后，再继续。

## 2. 生成行人（终端 2）

```bash
gz service -s /world/default/create --reqtype gz.msgs.EntityFactory --reptype gz.msgs.Boolean --timeout 3000 --req "sdf_filename: '$PWD/scripts/ped1.sdf', name: 'ped1', pose: {position: {x: 0.0, y: 0.5, z: 0.85}}"
```

`scripts/ped1.sdf` 是高 1.7 m、半径 0.25 m 的圆柱体，模型名必须为 `ped1`（下一步脚本按此名移动它）。

## 3. 驱动行人往复运动（终端 3）

```bash
python3 scripts/ped_move.py
```

脚本通过 `/world/default/set_pose` 服务以约 20 Hz 设置行人位置：`x = 1.2 * sin(0.4 * t)`，y 固定 0.5 m，峰值（标称）速度 0.48 m/s。试验全程保持该终端运行，`Ctrl+C` 停止。

## 4. 发送 Nav2 目标（终端 4，或 RViz）

在 RViz 中点击 **Nav2 Goal** 并在地图上选点，或用命令行发送与 `dwb-001` 相同的目标 (1.0, 1.0)：

```bash
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "{pose: {header: {frame_id: map}, pose: {position: {x: 1.0, y: 1.0, z: 0.0}, orientation: {x: 0.0, y: 0.0, z: 0.0, w: 1.0}}}}"
```

观察机器人是否绕开移动的行人到达目标；动作结果返回 `SUCCEEDED` 即为到达。

## 5. 记录结果

在 `results/baseline_runs.csv` 末尾追加一行（列定义与注意事项见 [`results/README.md`](../results/README.md)）：至少填 `run_id`、日期、`controller`、目标坐标、行人标称速度 0.48 与 `success`；`duration_s`、`min_clearance_m` 未测时留空，不要估算。

## 常见问题

- **行人不出现**：确认第 2 步在仿真启动后执行、模型名是 `ped1`，且 `$PWD` 指向仓库根目录。
- **行人不移动**：确认第 3 步脚本仍在运行；它依赖 Gazebo 的 `/world/default/set_pose` 服务，世界名不是 `default` 时需同步修改脚本。
- **目标无响应**：确认第 1 步日志中 Nav2 已激活、SLAM 已发布 `map -> odom`，再重新发送目标。

# Setup

Environment: Windows with WSL2, Ubuntu, and ROS 2 Lyrical.

## 1. Install WSL2 and Ubuntu (Windows PowerShell, as administrator)

```powershell
wsl --install -d Ubuntu
wsl --set-default-version 2
```

Restart Windows if prompted, then open Ubuntu and create your Linux user.

## 2. Update Ubuntu

```bash
sudo apt update
sudo apt upgrade -y
```

## 3. Set locale and enable Universe

```bash
sudo apt install -y locales software-properties-common curl
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
sudo add-apt-repository universe
```

## 4. Add the ROS 2 apt source

Follow the current ROS 2 Lyrical installation page for Ubuntu to add the ROS apt repository and signing key, then refresh apt:

```bash
sudo apt update
```

## 5. Install ROS 2 Lyrical and project packages

```bash
sudo apt install -y ros-lyrical-desktop ros-lyrical-navigation2 ros-lyrical-nav2-bringup ros-lyrical-slam-toolbox ros-lyrical-turtlebot3 ros-lyrical-turtlebot3-msgs ros-lyrical-turtlebot3-simulations python3-colcon-common-extensions
```

If a package name is not available for Lyrical yet, check the ROS 2 Lyrical package index and install the equivalent package.

## 6. Source ROS 2 in every new terminal

```bash
echo "source /opt/ros/lyrical/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## 7. Verify

```bash
ros2 --help
ros2 pkg list | grep -E "nav2|slam|turtlebot3"
```

Then clone this repository, build any workspace packages with colcon, and run the TurtleBot3 simulation, SLAM Toolbox, and Nav2 as described in docs/ARCHITECTURE.md.

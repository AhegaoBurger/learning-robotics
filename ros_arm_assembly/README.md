# SO101 ROS2 Arm Assembly Project

This project implements a ROS2-controlled SO101 robotic arm for electronics/IoT assembly tasks.

## Project Structure

```
ros_arm_assembly/
├── urdf/                   # Robot model files
├── meshes/                 # 3D mesh files for visualization
├── config/                 # Configuration files
├── launch/                 # Launch files
├── worlds/                 # Gazebo world files
├── src/                    # C++ source code
├── scripts/                # Python scripts
└── CMakeLists.txt          # CMake build file
```

## Features

- **ROS2 Control**: Full integration with ROS2 control system
- **Gazebo Simulation**: Physics-based simulation environment
- **Assembly Planning**: Automated pick-and-place sequences
- **Electronics Assembly**: Specialized for PCB component placement
- **IoT Device Assembly**: Configurable for various IoT devices

## Quick Start

1. **Build the project**:
   ```bash
   cd ~/Documents/ros_arm_assembly
   colcon build
   source install/setup.bash
   ```

2. **Launch simulation**:
   ```bash
   ros2 launch ros_arm_assembly assembly_simulation.launch.py
   ```

3. **Run assembly controller**:
   ```bash
   ros2 run ros_arm_assembly assembly_controller.py
   ```

## Assembly Tasks

The system can perform various electronics assembly tasks:
- Component pick and place
- PCB population
- Solder point positioning
- IoT device assembly

## Configuration

Edit `config/ros2_control.yaml` to adjust:
- Joint limits
- Controller parameters
- Safety settings

## Future Enhancements

- Computer vision for component detection
- Force feedback for precise placement
- Multi-arm coordination
- Quality control inspection
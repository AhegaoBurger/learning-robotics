#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
import math
import time

class AssemblyController(Node):
    def __init__(self):
        super().__init__('assembly_controller')
        
        # Publishers for arm and gripper control
        self.arm_publisher = self.create_publisher(
            JointTrajectory, 
            '/arm_controller/joint_trajectory', 
            10
        )
        
        self.gripper_publisher = self.create_publisher(
            JointTrajectory,
            '/gripper_controller/joint_trajectory',
            10
        )
        
        # Status publisher
        self.status_publisher = self.create_publisher(
            String,
            '/assembly_status',
            10
        )
        
        self.get_logger().info('SO101 Assembly Controller initialized')
        
    def move_arm_to_position(self, joints, duration=2.0):
        """Move arm to specified joint positions"""
        trajectory = JointTrajectory()
        trajectory.joint_names = ['Rotation', 'Pitch', 'Elbow', 'Wrist_Pitch', 'Wrist_Roll']
        
        point = JointTrajectoryPoint()
        point.positions = joints
        point.time_from_start.sec = int(duration)
        point.time_from_start.nanosec = int((duration - int(duration)) * 1e9)
        
        trajectory.points.append(point)
        self.arm_publisher.publish(trajectory)
        
    def move_gripper(self, open_amount, duration=1.0):
        """Control gripper (0=closed, 0.8=fully open)"""
        trajectory = JointTrajectory()
        trajectory.joint_names = ['Gripper']
        
        point = JointTrajectoryPoint()
        point.positions = [open_amount]
        point.time_from_start.sec = int(duration)
        point.time_from_start.nanosec = int((duration - int(duration)) * 1e9)
        
        trajectory.points.append(point)
        self.gripper_publisher.publish(trajectory)
        
    def pick_component(self, component_pose):
        """Pick up an electronic component"""
        self.get_logger().info(f'Picking component at position: {component_pose}')
        self.status_publisher.publish(String(data='Moving to component'))
        
        # Open gripper
        self.move_gripper(0.8, 1.0)
        time.sleep(1.5)
        
        # Move to component position (simplified - would need inverse kinematics)
        self.move_arm_to_position([0.0, 0.5, -0.8, 0.3, 0.0], 2.0)
        time.sleep(2.5)
        
        # Close gripper
        self.move_gripper(0.0, 1.0)
        time.sleep(1.5)
        
        # Lift component
        self.move_arm_to_position([0.0, 0.5, -0.8, 0.3, 0.0], 1.0)
        time.sleep(1.5)
        
        self.status_publisher.publish(String(data='Component picked'))
        
    def place_component(self, board_pose):
        """Place component on PCB"""
        self.get_logger().info(f'Placing component at position: {board_pose}')
        self.status_publisher.publish(String(data='Moving to placement position'))
        
        # Move to placement position
        self.move_arm_to_position([0.5, 0.3, -0.6, 0.2, 0.0], 2.0)
        time.sleep(2.5)
        
        # Open gripper
        self.move_gripper(0.8, 1.0)
        time.sleep(1.5)
        
        # Retract arm
        self.move_arm_to_position([0.5, 0.8, -0.4, 0.0, 0.0], 1.5)
        time.sleep(2.0)
        
        self.status_publisher.publish(String(data='Component placed'))
        
    def assembly_sequence(self):
        """Complete assembly sequence for electronics"""
        self.get_logger().info('Starting electronics assembly sequence')
        
        # Home position
        self.move_arm_to_position([0.0, 0.0, 0.0, 0.0, 0.0], 2.0)
        time.sleep(2.5)
        
        # Example: Pick and place resistor
        self.pick_component({'x': 1.5, 'y': 0.5, 'z': 0.5})
        time.sleep(1.0)
        
        self.place_component({'x': 1.0, 'y': 0.0, 'z': 0.8})
        time.sleep(1.0)
        
        # Example: Pick and place capacitor
        self.pick_component({'x': 1.6, 'y': 0.5, 'z': 0.5})
        time.sleep(1.0)
        
        self.place_component({'x': 1.1, 'y': 0.0, 'z': 0.8})
        time.sleep(1.0)
        
        # Return to home
        self.move_arm_to_position([0.0, 0.0, 0.0, 0.0, 0.0], 2.0)
        
        self.get_logger().info('Assembly sequence completed')
        self.status_publisher.publish(String(data='Assembly completed'))

def main(args=None):
    rclpy.init(args=args)
    
    controller = AssemblyController()
    
    # Run assembly sequence
    time.sleep(2.0)  # Wait for system to initialize
    controller.assembly_sequence()
    
    rclpy.spin(controller)
    
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
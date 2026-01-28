#!/usr/bin/env python3
"""
Basit Robot Hareket Testi - Sadeleştirilmiş Versiyon
Her robot için tek joint hareketi test eder.
"""

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from sensor_msgs.msg import JointState
import sys
import time
import math

class SimpleMotionTesterV2(Node):
    def __init__(self):
        super().__init__('simple_motion_tester_v2')
        
        # Robot konfigürasyonları - sadece görünür hareketler
        self.robots = {
            'inspection_robot_1': {
                'joints': ['inspection_robot_1_shoulder_pan_joint', 'inspection_robot_1_shoulder_lift_joint', 'inspection_robot_1_elbow_joint', 'inspection_robot_1_wrist_1_joint', 'inspection_robot_1_wrist_2_joint', 'inspection_robot_1_wrist_3_joint'],
                'test_joint_index': 0,
                'test_angle': math.pi / 4
            },
            'inspection_robot_2': {
                'joints': ['inspection_robot_2_shoulder_pan_joint', 'inspection_robot_2_shoulder_lift_joint', 'inspection_robot_2_elbow_joint', 'inspection_robot_2_wrist_1_joint', 'inspection_robot_2_wrist_2_joint', 'inspection_robot_2_wrist_3_joint'],
                'test_joint_index': 0,
                'test_angle': -math.pi / 4
            },
            'assembly_robot_1': {
                'joints': ['assembly_robot_1_shoulder_pan_joint', 'assembly_robot_1_shoulder_lift_joint', 'assembly_robot_1_elbow_joint', 'assembly_robot_1_wrist_1_joint', 'assembly_robot_1_wrist_2_joint', 'assembly_robot_1_wrist_3_joint'],
                'test_joint_index': 0,
                'test_angle': math.pi / 3
            },
            'assembly_robot_2': {
                'joints': ['assembly_robot_2_shoulder_pan_joint', 'assembly_robot_2_shoulder_lift_joint', 'assembly_robot_2_elbow_joint', 'assembly_robot_2_wrist_1_joint', 'assembly_robot_2_wrist_2_joint', 'assembly_robot_2_wrist_3_joint'],
                'test_joint_index': 0,
                'test_angle': -math.pi / 3
            },
            'gantry_welder': {
                'joints': ['longitudinal_slide_joint', 'transverse_slide_joint', 'vertical_lift_joint'],
                'test_joint_index': 0,
                'test_angle': 0.05
            }
        }
        
        self.action_clients = {}
        self.current_positions = {}
        
        for robot_name in self.robots.keys():
            self.action_clients[robot_name] = ActionClient(
                self, FollowJointTrajectory,
                f'/{robot_name}/joint_trajectory_controller/follow_joint_trajectory'
            )
            self.current_positions[robot_name] = {}
            self.create_subscription(
                JointState, f'/{robot_name}/joint_states',
                lambda msg, name=robot_name: self.joint_state_callback(msg, name), 10
            )
    
    def joint_state_callback(self, msg, robot_name):
        for joint_name in self.robots[robot_name]['joints']:
            if joint_name in msg.name:
                idx = msg.name.index(joint_name)
                if idx < len(msg.position):
                    self.current_positions[robot_name][joint_name] = msg.position[idx]
    
    def get_current_positions(self, robot_name):
        config = self.robots[robot_name]
        return [self.current_positions[robot_name].get(j, 0.0) for j in config['joints']]
    
    def test_robot(self, robot_name):
        config = self.robots[robot_name]
        test_idx = config['test_joint_index']
        target = config['test_angle']
        joint_name = config['joints'][test_idx]
        
        print(f"\n[{robot_name}] - {joint_name}")
        print(f"  Hedef: {target:.4f}")
        
        # Mevcut pozisyonları al
        current = self.get_current_positions(robot_name)
        current_pos = current[test_idx] if len(current) > test_idx else 0.0
        print(f"  Mevcut: {current_pos:.4f}")
        
        # Eğer çok yakınsa farklı hedef seç
        if abs(current_pos - target) < 0.01:
            target = current_pos + (math.pi / 4 if target > 0 else -math.pi / 4)
            print(f"  Yeni hedef: {target:.4f}")
        
        # Trajectory oluştur
        target_positions = current.copy()
        target_positions[test_idx] = target
        
        trajectory = JointTrajectory()
        trajectory.joint_names = config['joints']
        
        start = JointTrajectoryPoint()
        start.positions = current
        start.velocities = [0.0] * len(config['joints'])
        start.time_from_start = Duration(sec=0, nanosec=0)
        trajectory.points.append(start)
        
        end = JointTrajectoryPoint()
        end.positions = target_positions
        end.velocities = [0.0] * len(config['joints'])
        end.time_from_start = Duration(sec=3, nanosec=0)
        trajectory.points.append(end)
        
        goal = FollowJointTrajectory.Goal()
        goal.trajectory = trajectory
        
        # Goal gönder
        client = self.action_clients[robot_name]
        if not client.wait_for_server(timeout_sec=3.0):
            print(f"  ❌ Action server hazır değil")
            return False
        
        future = client.send_goal_async(goal)
        rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        
        if not future.done():
            print(f"  ❌ Timeout")
            return False
        
        handle = future.result()
        if not handle.accepted:
            print(f"  ❌ Goal kabul edilmedi")
            return False
        
        print(f"  ✅ Goal kabul edildi - Robot hareket ediyor!")
        return True
    
    def run_tests(self):
        print("\n" + "="*60)
        print("BASİT HAREKET TESTLERİ")
        print("="*60)
        print("\n⚠️  Robotlar hareket edecek!\n")
        time.sleep(2)
        
        # Joint state'leri bekle
        print("Joint state'ler bekleniyor...")
        for i in range(5):
            time.sleep(0.5)
            rclpy.spin_once(self, timeout_sec=0.1)
        
        results = {}
        for robot_name in self.robots.keys():
            results[robot_name] = self.test_robot(robot_name)
            time.sleep(1)
        
        print("\n" + "="*60)
        print("SONUÇLAR")
        print("="*60)
        for name, success in results.items():
            print(f"  {'✅' if success else '❌'} {name}")
        print("="*60 + "\n")
        
        return all(results.values())

def main():
    rclpy.init()
    tester = SimpleMotionTesterV2()
    success = tester.run_tests()
    tester.destroy_node()
    rclpy.shutdown()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()

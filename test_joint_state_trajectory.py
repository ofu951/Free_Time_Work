#!/usr/bin/env python3
"""
Joint State Publisher ve Trajectory Controller Test Scripti
Her robot kol için joint state'leri ve trajectory controller'ı test eder.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
import sys
import time
from collections import defaultdict

class JointStateTrajectoryTester(Node):
    def __init__(self):
        super().__init__('joint_state_trajectory_tester')
        
        self.robots = [
            'inspection_robot_1',
            'inspection_robot_2',
            'assembly_robot_1',
            'assembly_robot_2',
            'gantry_welder'
        ]
        
        self.joint_states_received = defaultdict(bool)
        self.joint_states_data = defaultdict(dict)
        self.trajectory_actions_available = defaultdict(bool)
        
        # Joint state subscriber'ları oluştur
        for robot_name in self.robots:
            self.create_subscription(
                JointState,
                f'/{robot_name}/joint_states',
                lambda msg, name=robot_name: self.joint_state_callback(msg, name),
                10
            )
    
    def joint_state_callback(self, msg, robot_name):
        """Joint state mesajı geldiğinde çağrılır"""
        self.joint_states_received[robot_name] = True
        self.joint_states_data[robot_name] = {
            'joint_names': msg.name,
            'positions': msg.position,
            'velocities': msg.velocity,
            'timestamp': msg.header.stamp
        }
    
    def check_trajectory_action_servers(self):
        """Trajectory action server'larının mevcut olup olmadığını kontrol et"""
        print("\n" + "="*60)
        print("TRAJECTORY ACTION SERVER KONTROLÜ")
        print("="*60 + "\n")
        
        for robot_name in self.robots:
            print(f"[{robot_name}]")
            print("-" * 60)
            
            action_client = ActionClient(
                self,
                FollowJointTrajectory,
                f'/{robot_name}/joint_trajectory_controller/follow_joint_trajectory'
            )
            
            print(f"  Action server bekleniyor...", end=" ")
            if action_client.wait_for_server(timeout_sec=3.0):
                print("✅")
                self.trajectory_actions_available[robot_name] = True
            else:
                print("❌")
                self.trajectory_actions_available[robot_name] = False
    
    def check_joint_states(self):
        """Joint state'lerin yayınlanıp yayınlanmadığını kontrol et"""
        print("\n" + "="*60)
        print("JOINT STATE PUBLISHER KONTROLÜ")
        print("="*60 + "\n")
        
        # Biraz bekle ki mesajlar gelsin (daha uzun bekleme)
        print("Joint state mesajlarının gelmesi bekleniyor...")
        for i in range(5):
            time.sleep(1)
            received_count = sum(1 for v in self.joint_states_received.values() if v)
            print(f"  {i+1}/5 saniye... ({received_count}/{len(self.robots)} robot mesaj aldı)")
            if received_count == len(self.robots):
                break
        
        all_ok = True
        
        for robot_name in self.robots:
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            if self.joint_states_received[robot_name]:
                print("  ✅ Joint state mesajları alınıyor")
                
                data = self.joint_states_data[robot_name]
                if data:
                    print(f"  Joint sayısı: {len(data.get('joint_names', []))}")
                    print(f"  Position sayısı: {len(data.get('positions', []))}")
                    print(f"  Velocity sayısı: {len(data.get('velocities', []))}")
                    
                    # İlk birkaç joint'i göster
                    joint_names = data.get('joint_names', [])[:5]
                    positions = data.get('positions', [])[:5]
                    
                    if joint_names:
                        print(f"\n  İlk 5 joint durumu:")
                        for i, (name, pos) in enumerate(zip(joint_names, positions)):
                            print(f"    {i+1}. {name}: {pos:.4f} rad")
                else:
                    print("  ⚠️  Joint state verisi boş")
                    all_ok = False
            else:
                print("  ❌ Joint state mesajları alınamıyor!")
                all_ok = False
        
        return all_ok
    
    def print_summary(self):
        """Özet rapor yazdır"""
        print("\n" + "="*60)
        print("ÖZET RAPOR")
        print("="*60 + "\n")
        
        print("Joint State Publisher:")
        for robot_name in self.robots:
            status = "✅" if self.joint_states_received[robot_name] else "❌"
            print(f"  {status} {robot_name}")
        
        print("\nTrajectory Action Server:")
        for robot_name in self.robots:
            status = "✅" if self.trajectory_actions_available[robot_name] else "❌"
            print(f"  {status} {robot_name}")
        
        all_joint_ok = all(self.joint_states_received.values())
        all_trajectory_ok = all(self.trajectory_actions_available.values())
        
        print("\n" + "="*60)
        if all_joint_ok and all_trajectory_ok:
            print("✅ TÜM SİSTEMLER ÇALIŞIYOR!")
        else:
            print("⚠️  BAZI SİSTEMLERDE SORUN VAR!")
        print("="*60 + "\n")
        
        return all_joint_ok and all_trajectory_ok

def main():
    rclpy.init()
    
    tester = JointStateTrajectoryTester()
    
    print("Joint state ve trajectory controller testi başlatılıyor...")
    print("Lütfen simülasyonun çalıştığından emin olun!")
    
    # Trajectory action server'ları kontrol et
    tester.check_trajectory_action_servers()
    
    # Joint state'leri kontrol et
    joint_ok = tester.check_joint_states()
    
    # Özet
    all_ok = tester.print_summary()
    
    tester.destroy_node()
    rclpy.shutdown()
    
    sys.exit(0 if all_ok else 1)

if __name__ == '__main__':
    main()

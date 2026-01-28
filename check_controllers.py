#!/usr/bin/env python3
"""
Robot Controller Durum Kontrol Scripti
Her robot kol için controller'ların yüklenip yüklenmediğini kontrol eder.
"""

import rclpy
from rclpy.node import Node
from controller_manager_msgs.srv import ListControllers
import sys
import time

class ControllerChecker(Node):
    def __init__(self):
        super().__init__('controller_checker')
        
        self.robots = [
            'inspection_robot_1',
            'inspection_robot_2',
            'assembly_robot_1',
            'assembly_robot_2',
            'gantry_welder'
        ]
        
        self.expected_controllers = {
            'inspection_robot_1': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'inspection_robot_2': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'assembly_robot_1': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'assembly_robot_2': ['joint_state_broadcaster', 'joint_trajectory_controller'],
            'gantry_welder': ['joint_state_broadcaster', 'joint_trajectory_controller']
        }
    
    def check_controllers(self):
        """Tüm robotlar için controller durumunu kontrol et"""
        print("\n" + "="*60)
        print("ROBOT CONTROLLER DURUM RAPORU")
        print("="*60 + "\n")
        
        all_ok = True
        
        for robot_name in self.robots:
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            client = self.create_client(
                ListControllers,
                f'/{robot_name}/controller_manager/list_controllers'
            )
            
            if not client.wait_for_service(timeout_sec=5.0):
                print(f"  ❌ Controller manager servisi bulunamadı!")
                all_ok = False
                continue
            
            req = ListControllers.Request()
            future = client.call_async(req)
            rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
            
            if future.done():
                try:
                    response = future.result()
                    expected = self.expected_controllers[robot_name]
                    
                    loaded_controllers = [c.name for c in response.controller]
                    active_controllers = [c.name for c in response.controller if c.state == 'active']
                    
                    print(f"  Beklenen controller'lar: {expected}")
                    print(f"  Yüklenen controller'lar: {loaded_controllers}")
                    print(f"  Aktif controller'lar: {active_controllers}")
                    
                    # Kontrol
                    for exp_ctrl in expected:
                        if exp_ctrl in loaded_controllers:
                            if exp_ctrl in active_controllers:
                                print(f"    ✅ {exp_ctrl}: YÜKLENDİ ve AKTİF")
                            else:
                                print(f"    ⚠️  {exp_ctrl}: YÜKLENDİ ama PASİF")
                                all_ok = False
                        else:
                            print(f"    ❌ {exp_ctrl}: YÜKLENMEDİ")
                            all_ok = False
                    
                    # Beklenmeyen controller'lar
                    unexpected = [c for c in loaded_controllers if c not in expected]
                    if unexpected:
                        print(f"  ⚠️  Beklenmeyen controller'lar: {unexpected}")
                
                except Exception as e:
                    print(f"  ❌ Hata: {e}")
                    all_ok = False
            else:
                print(f"  ❌ Controller listesi alınamadı (timeout)")
                all_ok = False
        
        print("\n" + "="*60)
        if all_ok:
            print("✅ TÜM CONTROLLER'LAR BAŞARIYLA YÜKLENDİ VE AKTİF!")
        else:
            print("⚠️  BAZI CONTROLLER'LARDA SORUN VAR!")
        print("="*60 + "\n")
        
        return all_ok

def main():
    rclpy.init()
    
    checker = ControllerChecker()
    
    # Biraz bekle ki controller'lar yüklensin
    print("Controller'ların yüklenmesi bekleniyor...")
    time.sleep(5)
    
    success = checker.check_controllers()
    
    checker.destroy_node()
    rclpy.shutdown()
    
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()

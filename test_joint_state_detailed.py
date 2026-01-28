#!/usr/bin/env python3
"""
Joint State Publisher Detaylı Test Scripti
Controller durumunu ve joint state yayınlamayı kontrol eder.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from controller_manager_msgs.srv import ListControllers
import sys
import time

class DetailedJointStateTester(Node):
    def __init__(self):
        super().__init__('detailed_joint_state_tester')
        
        self.robots = [
            'inspection_robot_1',
            'inspection_robot_2',
            'assembly_robot_1',
            'assembly_robot_2',
            'gantry_welder'
        ]
        
        self.joint_states_received = {}
        self.joint_states_subscribers = {}
        
        # Her robot için subscriber oluştur
        for robot_name in self.robots:
            self.joint_states_received[robot_name] = False
            self.joint_states_subscribers[robot_name] = self.create_subscription(
                JointState,
                f'/{robot_name}/joint_states',
                lambda msg, name=robot_name: self.joint_state_callback(msg, name),
                10
            )
            self.get_logger().info(f"Subscriber oluşturuldu: /{robot_name}/joint_states")
    
    def joint_state_callback(self, msg, robot_name):
        """Joint state mesajı geldiğinde çağrılır"""
        if not self.joint_states_received[robot_name]:
            self.joint_states_received[robot_name] = True
            self.get_logger().info(f"✅ {robot_name} için ilk joint state mesajı alındı!")
    
    def check_controller_status(self):
        """Controller durumunu kontrol et"""
        print("\n" + "="*60)
        print("CONTROLLER DURUM KONTROLÜ")
        print("="*60 + "\n")
        
        for robot_name in self.robots:
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            client = self.create_client(
                ListControllers,
                f'/{robot_name}/controller_manager/list_controllers'
            )
            
            if not client.wait_for_service(timeout_sec=3.0):
                print(f"  ❌ Controller manager servisi bulunamadı!")
                continue
            
            req = ListControllers.Request()
            future = client.call_async(req)
            rclpy.spin_until_future_complete(self, future, timeout_sec=3.0)
            
            if future.done():
                try:
                    response = future.result()
                    joint_state_broadcaster = None
                    
                    for controller in response.controller:
                        if controller.name == 'joint_state_broadcaster':
                            joint_state_broadcaster = controller
                            break
                    
                    if joint_state_broadcaster:
                        state = joint_state_broadcaster.state
                        print(f"  joint_state_broadcaster durumu: {state}")
                        if state == 'active':
                            print(f"    ✅ AKTİF")
                        elif state == 'inactive':
                            print(f"    ⚠️  PASİF (aktif edilmesi gerekiyor)")
                        else:
                            print(f"    ❌ {state}")
                    else:
                        print(f"  ❌ joint_state_broadcaster bulunamadı!")
                
                except Exception as e:
                    print(f"  ❌ Hata: {e}")
    
    def check_joint_states(self):
        """Joint state'lerin yayınlanıp yayınlanmadığını kontrol et"""
        print("\n" + "="*60)
        print("JOINT STATE YAYINLAMA KONTROLÜ")
        print("="*60 + "\n")
        
        print("Joint state mesajlarının gelmesi bekleniyor...")
        print("(Bu işlem 10 saniye sürebilir)")
        
        start_time = time.time()
        timeout = 10.0
        
        while time.time() - start_time < timeout:
            received_count = sum(1 for v in self.joint_states_received.values() if v)
            elapsed = time.time() - start_time
            
            if received_count == len(self.robots):
                print(f"\n✅ Tüm robotlar için mesajlar alındı! ({elapsed:.1f} saniye)")
                break
            
            if int(elapsed) != int(time.time() - start_time):
                print(f"  {int(elapsed)}/{int(timeout)} saniye... ({received_count}/{len(self.robots)} robot)")
            
            rclpy.spin_once(self, timeout_sec=0.1)
        
        print("\n" + "-" * 60)
        all_ok = True
        
        for robot_name in self.robots:
            status = "✅" if self.joint_states_received[robot_name] else "❌"
            print(f"  {status} {robot_name}")
            if not self.joint_states_received[robot_name]:
                all_ok = False
        
        return all_ok
    
    def print_summary(self):
        """Özet rapor"""
        print("\n" + "="*60)
        print("ÖZET")
        print("="*60)
        
        received_count = sum(1 for v in self.joint_states_received.values() if v)
        print(f"\nJoint State Mesajları: {received_count}/{len(self.robots)} robot")
        
        if received_count == len(self.robots):
            print("✅ TÜM ROBOTLAR JOINT STATE YAYINLIYOR!")
        else:
            print("⚠️  BAZI ROBOTLAR JOINT STATE YAYINLAMIYOR!")
            print("\nOlası nedenler:")
            print("  1. Controller'lar aktif değil")
            print("  2. Hardware interface bağlantısı yok")
            print("  3. Gazebo simülasyonu çalışmıyor")
        
        print("="*60 + "\n")

def main():
    rclpy.init()
    
    tester = DetailedJointStateTester()
    
    print("Detaylı joint state testi başlatılıyor...")
    print("Lütfen simülasyonun çalıştığından ve controller'ların yüklendiğinden emin olun!")
    
    # Controller durumunu kontrol et
    tester.check_controller_status()
    
    # Joint state'leri kontrol et
    joint_ok = tester.check_joint_states()
    
    # Özet
    tester.print_summary()
    
    tester.destroy_node()
    rclpy.shutdown()
    
    sys.exit(0 if joint_ok else 1)

if __name__ == '__main__':
    main()

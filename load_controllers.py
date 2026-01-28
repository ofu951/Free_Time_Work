#!/usr/bin/env python3
"""
Controller'ları manuel olarak yükleyen script
Startup node'u çalışmıyorsa veya controller'lar yüklenmemişse bu script ile yükleyebilirsiniz.
"""

import rclpy
from rclpy.node import Node
from controller_manager_msgs.srv import LoadController, ConfigureController, SwitchController, ListControllers
from rclpy.duration import Duration
import sys
import time

class ControllerLoader(Node):
    def __init__(self):
        super().__init__('controller_loader')
        
        self.robots = {
            'inspection_robot_1': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'inspection_robot_2': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'assembly_robot_1': ['joint_state_broadcaster', 'joint_trajectory_controller', 'gripper_controller'],
            'assembly_robot_2': ['joint_state_broadcaster', 'joint_trajectory_controller'],
            'gantry_welder': ['joint_state_broadcaster', 'joint_trajectory_controller']
        }
    
    def is_controller_loaded(self, robot_name, controller_name):
        """Controller'ın zaten yüklü olup olmadığını kontrol et"""
        list_client = self.create_client(
            ListControllers,
            f'/{robot_name}/controller_manager/list_controllers'
        )
        
        if not list_client.wait_for_service(timeout_sec=2.0):
            return False
        
        req = ListControllers.Request()
        future = list_client.call_async(req)
        rclpy.spin_until_future_complete(self, future, timeout_sec=2.0)
        
        if future.done():
            try:
                response = future.result()
                loaded_controllers = [c.name for c in response.controller]
                return controller_name in loaded_controllers
            except:
                return False
        return False
    
    def load_controllers(self):
        """Tüm robotlar için controller'ları yükle"""
        print("\n" + "="*60)
        print("CONTROLLER YÜKLEME İŞLEMİ")
        print("="*60 + "\n")
        
        all_ok = True
        
        for robot_name, controllers in self.robots.items():
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            # Load controller client
            load_client = self.create_client(
                LoadController,
                f'/{robot_name}/controller_manager/load_controller'
            )
            
            if not load_client.wait_for_service(timeout_sec=5.0):
                print(f"  ❌ Load controller servisi bulunamadı!")
                all_ok = False
                continue
            
            # Her controller'ı yükle
            for controller_name in controllers:
                # Önce kontrol et - zaten yüklüyse atla
                if self.is_controller_loaded(robot_name, controller_name):
                    print(f"  {controller_name}... ✅ (zaten yüklü)")
                    continue
                
                print(f"  Yükleniyor: {controller_name}...", end=" ")
                
                req = LoadController.Request()
                req.name = controller_name
                
                future = load_client.call_async(req)
                rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
                
                if future.done():
                    try:
                        response = future.result()
                        if response.ok:
                            print("✅")
                        else:
                            print(f"❌ Hata")
                            all_ok = False
                    except Exception as e:
                        print(f"❌ Exception: {e}")
                        all_ok = False
                else:
                    print("❌ Timeout")
                    all_ok = False
        
        return all_ok
    
    def configure_controllers(self):
        """Tüm robotlar için controller'ları konfigüre et"""
        print("\n" + "="*60)
        print("CONTROLLER KONFİGÜRASYON İŞLEMİ")
        print("="*60 + "\n")
        
        all_ok = True
        
        for robot_name, controllers in self.robots.items():
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            # Configure controller client
            configure_client = self.create_client(
                ConfigureController,
                f'/{robot_name}/controller_manager/configure_controller'
            )
            
            if not configure_client.wait_for_service(timeout_sec=5.0):
                print(f"  ❌ Configure controller servisi bulunamadı!")
                all_ok = False
                continue
            
            # Her controller'ı konfigüre et
            for controller_name in controllers:
                print(f"  Konfigüre ediliyor: {controller_name}...", end=" ")
                
                req = ConfigureController.Request()
                req.name = controller_name
                
                future = configure_client.call_async(req)
                rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
                
                if future.done():
                    try:
                        response = future.result()
                        # Basit kontrol - response.ok varsa ve True ise başarılı
                        if response.ok:
                            print("✅")
                        else:
                            # response.ok False ise hata var
                            print(f"❌ Hata")
                            all_ok = False
                    except Exception as e:
                        print(f"❌ Exception: {e}")
                        all_ok = False
                else:
                    print("❌ Timeout")
                    all_ok = False
        
        return all_ok
    
    def switch_controllers(self):
        """Tüm robotlar için controller'ları aktif et"""
        print("\n" + "="*60)
        print("CONTROLLER AKTİVASYON İŞLEMİ")
        print("="*60 + "\n")
        
        all_ok = True
        
        for robot_name, controllers in self.robots.items():
            print(f"\n[{robot_name}]")
            print("-" * 60)
            
            # Switch controller client
            switch_client = self.create_client(
                SwitchController,
                f'/{robot_name}/controller_manager/switch_controller'
            )
            
            if not switch_client.wait_for_service(timeout_sec=5.0):
                print(f"  ❌ Switch controller servisi bulunamadı!")
                all_ok = False
                continue
            
            print(f"  Aktif ediliyor: {', '.join(controllers)}...", end=" ")
            
            req = SwitchController.Request()
            req.activate_controllers = controllers
            req.strictness = 1  # STRICT
            req.timeout = Duration(seconds=10).to_msg()
            
            future = switch_client.call_async(req)
            rclpy.spin_until_future_complete(self, future, timeout_sec=15.0)
            
            if future.done():
                try:
                    response = future.result()
                    if response.ok:
                        print("✅")
                    else:
                        print(f"❌ Hata")
                        all_ok = False
                except Exception as e:
                    print(f"❌ Exception: {e}")
                    all_ok = False
            else:
                print("❌ Timeout")
                all_ok = False
        
        return all_ok

def main():
    rclpy.init()
    
    loader = ControllerLoader()
    
    print("Controller'ların yüklenmesi bekleniyor...")
    time.sleep(2)
    
    # 1. Load controllers
    load_ok = loader.load_controllers()
    
    if not load_ok:
        print("\n⚠️  Bazı controller'lar yüklenemedi!")
        loader.destroy_node()
        rclpy.shutdown()
        sys.exit(1)
    
    time.sleep(1)
    
    # 2. Configure controllers
    configure_ok = loader.configure_controllers()
    
    if not configure_ok:
        print("\n⚠️  Bazı controller'lar konfigüre edilemedi!")
        loader.destroy_node()
        rclpy.shutdown()
        sys.exit(1)
    
    time.sleep(1)
    
    # 3. Switch controllers
    switch_ok = loader.switch_controllers()
    
    loader.destroy_node()
    rclpy.shutdown()
    
    print("\n" + "="*60)
    if load_ok and configure_ok and switch_ok:
        print("✅ TÜM CONTROLLER'LAR BAŞARIYLA YÜKLENDİ VE AKTİF EDİLDİ!")
        print("="*60 + "\n")
        sys.exit(0)
    else:
        print("⚠️  BAZI CONTROLLER'LARDA SORUN VAR!")
        print("="*60 + "\n")
        sys.exit(1)

if __name__ == '__main__':
    main()

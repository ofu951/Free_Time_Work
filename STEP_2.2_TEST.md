# Adım 2.2 - Joint State Publisher ve Trajectory Controller Testi

## Test Scripti

Simülasyon çalışırken yeni bir terminalde:

```bash
cd /home/omer/dark_factory_workspace/ariac
source /opt/ros/jazzy/setup.bash
source install/setup.bash
python3 test_joint_state_trajectory.py
```

## Beklenen Sonuçlar

### Joint State Publisher ✅
- Her robot için `/robot_name/joint_states` topic'i yayınlanmalı
- Mesajlar düzenli olarak gelmeli (1000 Hz)
- Position ve velocity bilgileri içermeli

### Trajectory Controller ✅
- Her robot için `/robot_name/joint_trajectory_controller/follow_joint_trajectory` action server mevcut olmalı
- Action server'a goal gönderilebilmeli

## Test Komutları

### Joint State Kontrolü
```bash
# Joint state'leri dinle
ros2 topic echo /inspection_robot_1/joint_states

# Topic hızını kontrol et
ros2 topic hz /inspection_robot_1/joint_states
```

### Trajectory Controller Kontrolü
```bash
# Action server'ı kontrol et
ros2 action list | grep trajectory

# Action server bilgilerini görüntüle
ros2 action info /inspection_robot_1/joint_trajectory_controller/follow_joint_trajectory
```

## Sonraki Adım

Adım 2.3: Her robot kol için workspace (çalışma alanı) sınırlarının belirlenmesi

# Robot Controller Yapılandırma Raporu

## Mevcut Controller Yapılandırmaları

### 1. inspection_robot_1 ✅
**Controller Dosyası:** `ariac_description/config/inspection_robot_1_controllers.yaml`
**Controller'lar:**
- ✅ `joint_state_broadcaster` - Joint durumlarını yayınlar
- ✅ `joint_trajectory_controller` - Trajectory bazlı hareket kontrolü
- ✅ `gripper_controller` - Robotiq gripper kontrolü

**Joint'ler:**
- inspection_robot_1_shoulder_pan_joint
- inspection_robot_1_shoulder_lift_joint
- inspection_robot_1_elbow_joint
- inspection_robot_1_wrist_1_joint
- inspection_robot_1_wrist_2_joint
- inspection_robot_1_wrist_3_joint

**Command Interface:** position
**State Interface:** position, velocity

---

### 2. inspection_robot_2 ✅
**Controller Dosyası:** `ariac_description/config/inspection_robot_2_controllers.yaml`
**Controller'lar:**
- ✅ `joint_state_broadcaster`
- ✅ `joint_trajectory_controller`
- ✅ `gripper_controller`

**Joint'ler:**
- inspection_robot_2_shoulder_pan_joint
- inspection_robot_2_shoulder_lift_joint
- inspection_robot_2_elbow_joint
- inspection_robot_2_wrist_1_joint
- inspection_robot_2_wrist_2_joint
- inspection_robot_2_wrist_3_joint

**Command Interface:** position
**State Interface:** position, velocity

---

### 3. assembly_robot_1 ✅
**Controller Dosyası:** `ariac_description/config/assembly_robot_1_controllers.yaml`
**Controller'lar:**
- ✅ `joint_state_broadcaster`
- ✅ `joint_trajectory_controller`
- ✅ `gripper_controller`

**Joint'ler:**
- assembly_robot_1_shoulder_pan_joint
- assembly_robot_1_shoulder_lift_joint
- assembly_robot_1_elbow_joint
- assembly_robot_1_wrist_1_joint
- assembly_robot_1_wrist_2_joint
- assembly_robot_1_wrist_3_joint

**Command Interface:** position
**State Interface:** position, velocity

---

### 4. assembly_robot_2 ✅
**Controller Dosyası:** `ariac_description/config/assembly_robot_2_controllers.yaml`
**Controller'lar:**
- ✅ `joint_state_broadcaster`
- ✅ `joint_trajectory_controller`
- ❌ `gripper_controller` - YOK (controller_starter.py'de de yok)

**Joint'ler:**
- assembly_robot_2_shoulder_pan_joint
- assembly_robot_2_shoulder_lift_joint
- assembly_robot_2_elbow_joint
- assembly_robot_2_wrist_1_joint
- assembly_robot_2_wrist_2_joint
- assembly_robot_2_wrist_3_joint

**Command Interface:** position
**State Interface:** position, velocity

**Not:** assembly_robot_2'de gripper yok, bu normal olabilir.

---

### 5. gantry_welder ✅
**Controller Dosyası:** `ariac_description/config/gantry_welder_controllers.yaml`
**Controller'lar:**
- ✅ `joint_state_broadcaster`
- ✅ `joint_trajectory_controller`
- ❌ `gripper_controller` - YOK (gantry welder için gerekli değil)

**Joint'ler:**
- longitudinal_slide_joint
- transverse_slide_joint
- vertical_lift_joint

**Command Interface:** position
**State Interface:** position, velocity

---

## Controller Yönetimi

**Controller Starter:** `ariac_setup/ariac_setup/controller_starter.py`

**Yüklenecek Controller'lar:**
- inspection_robot_1: joint_state_broadcaster, joint_trajectory_controller, gripper_controller
- inspection_robot_2: joint_state_broadcaster, joint_trajectory_controller, gripper_controller
- assembly_robot_1: joint_state_broadcaster, joint_trajectory_controller, gripper_controller
- assembly_robot_2: joint_state_broadcaster, joint_trajectory_controller
- gantry_welder: joint_state_broadcaster, joint_trajectory_controller

---

## Kontrol Edilmesi Gerekenler

1. ✅ Tüm controller config dosyaları mevcut
2. ⏳ Simülasyon çalışırken controller'ların yüklenip yüklenmediği
3. ⏳ Her robot için joint state topic'lerinin yayınlanıp yayınlanmadığı
4. ⏳ Controller'ların aktif olup olmadığı

---

## Test Komutları

```bash
# Controller durumunu kontrol et
ros2 control list_controllers --ros-args -r __ns:=/inspection_robot_1
ros2 control list_controllers --ros-args -r __ns:=/inspection_robot_2
ros2 control list_controllers --ros-args -r __ns:=/assembly_robot_1
ros2 control list_controllers --ros-args -r __ns:=/assembly_robot_2
ros2 control list_controllers --ros-args -r __ns:=/gantry_welder

# Joint state'leri kontrol et
ros2 topic echo /inspection_robot_1/joint_states
ros2 topic echo /inspection_robot_2/joint_states
ros2 topic echo /assembly_robot_1/joint_states
ros2 topic echo /assembly_robot_2/joint_states
ros2 topic echo /gantry_welder/joint_states

# Controller action topic'lerini kontrol et
ros2 topic list | grep controller
```

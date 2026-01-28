# Robot Kol Workspace (Çalışma Alanı) Sınırları Raporu

## Adım 2.3 - Her Robot Kol İçin Workspace Sınırları

### 1. inspection_robot_1 (UR3e)

**Model:** Universal Robots UR3e
**Konum:** x=1.6, y=0.6, z=0.4, yaw=π/2

**Joint Limitleri:**
- `shoulder_pan_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `shoulder_lift_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `elbow_joint`: -180° to +180° (≈ -3.14 to +3.14 rad)
- `wrist_1_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_2_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_3_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)

**Kaynak:** `/opt/ros/jazzy/share/ur_description/config/ur3e/joint_limits.yaml`

---

### 2. inspection_robot_2 (UR5e)

**Model:** Universal Robots UR5e
**Konum:** x=2.5, y=1.0, z=0.4, yaw=π

**Joint Limitleri:**
- `shoulder_pan_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `shoulder_lift_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `elbow_joint`: -180° to +180° (≈ -3.14 to +3.14 rad)
- `wrist_1_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_2_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_3_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)

**Kaynak:** `/opt/ros/jazzy/share/ur_description/config/ur5e/joint_limits.yaml`

---

### 3. assembly_robot_1 (UR5e)

**Model:** Universal Robots UR5e
**Konum:** x=5.0, y=5.0, z=0.4, yaw=π

**Joint Limitleri:**
- `shoulder_pan_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `shoulder_lift_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `elbow_joint`: -180° to +180° (≈ -3.14 to +3.14 rad)
- `wrist_1_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_2_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_3_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)

**Kaynak:** `/opt/ros/jazzy/share/ur_description/config/ur5e/joint_limits.yaml`

---

### 4. assembly_robot_2 (UR5e)

**Model:** Universal Robots UR5e
**Konum:** x=3.7, y=5.8, z=0.4, yaw=0.0
**Not:** Bu robot gripper kullanmıyor, tool changer kullanıyor

**Joint Limitleri:**
- `shoulder_pan_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `shoulder_lift_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `elbow_joint`: -180° to +180° (≈ -3.14 to +3.14 rad)
- `wrist_1_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_2_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)
- `wrist_3_joint`: -360° to +360° (≈ -6.28 to +6.28 rad)

**Kaynak:** `/opt/ros/jazzy/share/ur_description/config/ur5e/joint_limits.yaml`

---

### 5. gantry_welder

**Model:** Gantry Welder (Prismatic Joints)
**Konum:** x=4.2, y=6.5, z=0.002

**Joint Limitleri:**
- `longitudinal_slide_joint`: -0.15 m to +0.15 m (Y ekseni)
- `transverse_slide_joint`: -0.25 m to +0.25 m (X ekseni)
- `vertical_lift_joint`: -0.025 m to +0.015 m (Z ekseni)

**Kaynak:** `ariac_description/urdf/gantry_welder_macro.xacro`

---

## Notlar

1. **UR Robotlar:** Revolute joint'ler kullanır, açı cinsinden limitler vardır
2. **Gantry Welder:** Prismatic joint'ler kullanır, mesafe cinsinden limitler vardır
3. **Elbow Joint:** Tüm UR robotlarda -180° ile +180° arası sınırlıdır (fiziksel kısıtlamalar nedeniyle)
4. **Gripper Limitleri:** Robotiq 85 gripper için:
   - `left_knuckle_joint`: 0.0 to 0.8 rad
   - `right_knuckle_joint`: -0.8 to 0.0 rad

## Sonraki Adımlar

- [ ] Her robot için gerçek workspace (erişilebilir alan) hesaplama
- [ ] Gazebo'da görsel olarak workspace sınırlarını test etme
- [ ] Collision detection ile gerçek çalışma alanını belirleme

#!/bin/bash

# ur_description paketi için symlink oluşturma scripti
# Bu scripti çalıştırmak için sudo gerekecek

echo "ur_description paketi için symlink oluşturuluyor..."

# Dizinleri oluştur
mkdir -p /home/omer/ros2_ws/install/ur_description/share

# Symlink oluştur
ln -sf /opt/ros/jazzy/share/ur_description /home/omer/ros2_ws/install/ur_description/share/ur_description

# Kontrol et
if [ -f "/home/omer/ros2_ws/install/ur_description/share/ur_description/urdf/ur_macro.xacro" ]; then
    echo "✓ Symlink başarıyla oluşturuldu!"
else
    echo "✗ Symlink oluşturulamadı. Manuel olarak şu komutu çalıştırın:"
    echo "  sudo mkdir -p /home/omer/ros2_ws/install/ur_description/share"
    echo "  sudo ln -sf /opt/ros/jazzy/share/ur_description /home/omer/ros2_ws/install/ur_description/share/ur_description"
fi

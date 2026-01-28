#!/bin/bash
# ARIAC Simülasyonu Çalıştırma Scripti

cd /home/omer/dark_factory_workspace/ariac
source /opt/ros/jazzy/setup.bash
source install/setup.bash

ros2 launch ariac_gz ariac.launch.py \
    trial_config:=$(pwd)/example_trial.yaml \
    user_config:=$(pwd)/example_user_config.yaml

#!/bin/bash

# 设置 Hugging Face 镜像 (Hugging Face Mirror Setup)
export HF_ENDPOINT=https://hf-mirror.com
export HUGGINGFACE_HUB_CACHE=/tmp/huggingface_cache

# 可选的额外镜像配置 (Optional additional mirror configurations)
# export HF_HUB_ENABLE_HF_TRANSFER=1  # 启用更快的传输 (Enable faster transfers)
# export HF_DATASETS_CACHE=/tmp/huggingface_datasets_cache  # 数据集缓存目录 (Datasets cache directory)
# export TRANSFORMERS_CACHE=/tmp/transformers_cache  # 模型缓存目录 (Models cache directory)

# 设置 Python 路径 (Set Python path)
export PYTHONPATH="${PYTHONPATH}:/home/chenyang/workspace/teleopt/lerobot_diy"

python lerobot/scripts/control_robot.py  --robot.type=robopanoptes_small   --robot.cameras='{}'   --control.type=calibrate   --control.arms='["main_follower"]'
python lerobot/scripts/find_motors_bus_port.py


python lerobot/scripts/configure_motor.py --port COM5 --brand feetech --model sts3215 --baudrate 1000000 --ID 1

python lerobot/scripts/control_robot.py  --robot.type=robopanoptes_small --robot.cameras='{}'  --control.type=teleoperate
python lerobot/scripts/control_robot.py  --robot.type=robopanoptes_small  --control.type=teleoperate --control.display_cameras=false 
python lerobot/scripts/control_robot.py  --robot.type=robopanoptes_small --control.display_data=true  --control.type=teleoperate

python lerobot/common/robot_devices/cameras/opencv.py --images-dir outputs/images_from_opencv_cameras

huggingface-cli login --token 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 --add-to-git-credential
HF_USER=$(huggingface-cli whoami | head -n 1)
echo $HF_USER

python lerobot/scripts/control_robot.py \
  --robot.type=robopanoptes_small \
  --control.type=record \
  --control.fps=30 \
  --control.single_task="Grasp a small cube and put it in the circle." \
  --control.repo_id=${HF_USER}/robopanoptes_test_0818 \
  --control.tags='["so100","tutorial"]' \
  --control.warmup_time_s=5 \
  --control.episode_time_s=120 \
  --control.reset_time_s=30 \
  --control.num_episodes=100 \
  --control.push_to_hub=true \
  --control.display_cameras=false \
  --control.resume=true


python lerobot/scripts/visualize_dataset.py `
  --repo-id "${HF_USER}/robopanoptes_test2" `
  --episode-index 0

python lerobot/scripts/control_robot.py `
  --robot.type=robopanoptes_small `
  --control.type=replay `
  --control.fps=30 ` 
  --control.repo_id=${HF_USER}/robopanoptes_test `
  --control.episode=0
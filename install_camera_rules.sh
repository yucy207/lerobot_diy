#!/bin/bash

# 安装和测试摄像头 udev 规则的脚本

set -e

echo "=== 摄像头 udev 规则安装和测试脚本 ==="

# 检查是否有 sudo 权限
if ! sudo -n true 2>/dev/null; then
    echo "此脚本需要 sudo 权限来安装 udev 规则。"
    echo "请运行: sudo $0"
    exit 1
fi

# 1. 安装 udev 规则
echo "1. 安装 udev 规则..."
sudo cp 99-camera-rules.rules /etc/udev/rules.d/
echo "   ✓ 已复制 99-camera-rules.rules 到 /etc/udev/rules.d/"

# 2. 重新加载 udev 规则
echo "2. 重新加载 udev 规则..."
sudo udevadm control --reload-rules
echo "   ✓ 已重新加载 udev 规则"

# 3. 触发 udev 规则应用
echo "3. 应用 udev 规则到现有设备..."
sudo udevadm trigger --subsystem-match=video4linux
echo "   ✓ 已触发 udev 规则应用"

# 4. 等待设备处理完成
echo "4. 等待设备处理完成..."
sleep 2

# 5. 检查符号链接是否创建成功
echo "5. 检查摄像头符号链接..."
expected_cameras=(
    "/dev/camera_head"
    "/dev/camera_module8_f"
    "/dev/camera_module8_b"
    "/dev/camera_module7_f"
    "/dev/camera_module7_b"
    "/dev/camera_module1_f"
    "/dev/camera_module1_b"
)

found_count=0
for camera in "${expected_cameras[@]}"; do
    if [ -e "$camera" ]; then
        echo "   ✓ 找到: $camera"
        found_count=$((found_count + 1))
    else
        echo "   ✗ 未找到: $camera"
    fi
done

echo ""
echo "找到 $found_count / ${#expected_cameras[@]} 个摄像头符号链接"

# 6. 测试摄像头访问
echo ""
echo "6. 测试摄像头访问..."
python3 -c "
import cv2
import sys

cameras = [
    '/dev/camera_head',
    '/dev/camera_module8_f', 
    '/dev/camera_module8_b',
    '/dev/camera_module7_f',
    '/dev/camera_module7_b',
    '/dev/camera_module1_f',
    '/dev/camera_module1_b'
]

working_cameras = 0
for camera in cameras:
    try:
        cap = cv2.VideoCapture(camera)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f'   ✓ {camera} 工作正常, 分辨率: {frame.shape}')
                working_cameras += 1
            else:
                print(f'   ✗ {camera} 无法读取帧')
            cap.release()
        else:
            print(f'   ✗ {camera} 无法打开')
    except Exception as e:
        print(f'   ✗ {camera} 出错: {e}')

print(f'\\n{working_cameras} / {len(cameras)} 个摄像头工作正常')
"

echo ""
echo "=== 安装完成 ==="
echo ""
echo "如果符号链接创建成功，您可以在 robopanoptes_small 配置中"
echo "取消注释使用 /dev/camera_* 的配置，并注释掉 by-path 的配置。"
echo ""
echo "要使用符号链接，请编辑："
echo "  lerobot/common/robot_devices/robots/configs.py"
echo "  在 robopanoptes_small 类中切换摄像头配置。"

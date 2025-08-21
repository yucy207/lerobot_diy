#!/usr/bin/env python3
"""
测试摄像头udev规则是否生效
"""
import os
import glob

def test_camera_links():
    """测试摄像头符号链接是否创建成功"""
    print("检查摄像头符号链接...")
    
    # 检查预期的符号链接
    expected_cameras = [
        "/dev/camera_head",
        "/dev/camera_module1", 
        "/dev/camera_module2",
        "/dev/camera_module3",
        "/dev/camera_module4",
        "/dev/camera_module5",
        "/dev/camera_module6"
    ]
    
    found_cameras = []
    for camera in expected_cameras:
        if os.path.exists(camera):
            print(f"✓ 找到: {camera}")
            found_cameras.append(camera)
        else:
            print(f"✗ 未找到: {camera}")
    
    print(f"\n找到 {len(found_cameras)} 个摄像头符号链接")
    
    # 检查所有video设备
    print("\n所有video设备:")
    video_devices = glob.glob("/dev/video*")
    for device in sorted(video_devices):
        print(f"  {device}")
    
    # 检查v4l路径
    print("\n检查v4l路径设备:")
    v4l_devices = glob.glob("/dev/v4l/by-path/*")
    for device in sorted(v4l_devices):
        print(f"  {device}")
    
    return found_cameras

def test_camera_access():
    """测试摄像头访问"""
    import cv2
    found_cameras = test_camera_links()
    
    if not found_cameras:
        print("\n没有找到摄像头符号链接，测试原始video设备...")
        # 测试一些常见的video设备
        test_devices = ["/dev/video0", "/dev/video2", "/dev/video4"]
    else:
        test_devices = found_cameras[:3]  # 只测试前3个
    
    print(f"\n测试摄像头访问...")
    for device in test_devices:
        try:
            cap = cv2.VideoCapture(device)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret:
                    print(f"✓ {device} 工作正常, 分辨率: {frame.shape}")
                else:
                    print(f"✗ {device} 无法读取帧")
                cap.release()
            else:
                print(f"✗ {device} 无法打开")
        except Exception as e:
            print(f"✗ {device} 出错: {e}")

if __name__ == "__main__":
    test_camera_access()

#!/usr/bin/env python3
"""
脚本：检测摄像头的USB信息，用于创建udev规则
"""

import subprocess
import re

def get_camera_info():
    """获取摄像头的USB信息"""
    camera_paths = [
        "/dev/v4l/by-path/pci-0000:0a:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:0b:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:0c:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:0d:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:0e:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:08:00.0-usb-0:2:1.0-video-index0",
        "/dev/v4l/by-path/pci-0000:09:00.0-usb-0:2:1.0-video-index0",
    ]
    
    # 摄像头名称映射
    camera_names = [
        "camera_head",
        "camera_module1",
        "camera_module2", 
        "camera_module3",
        "camera_module4",
        "camera_module5",
        "camera_module6"
    ]
    
    udev_rules = []
    
    for i, path in enumerate(camera_paths):
        try:
            # 检查设备是否存在
            import os
            if not os.path.exists(path):
                print(f"摄像头 {i+1}: {path} 不存在")
                continue
                
            # 获取设备信息
            result = subprocess.run(
                ['udevadm', 'info', '--name=' + path, '--attribute-walk'],
                capture_output=True, text=True
            )
            
            if result.returncode == 0:
                print(f"\n=== 摄像头 {i+1}: {path} ===")
                
                # 提取 vendor ID, product ID, index
                vendor_match = re.search(r'ATTRS\{idVendor\}=="([^"]+)"', result.stdout)
                product_match = re.search(r'ATTRS\{idProduct\}=="([^"]+)"', result.stdout)
                index_match = re.search(r'ATTR\{index\}=="([^"]+)"', result.stdout)
                
                if vendor_match and product_match and index_match:
                    vendor_id = vendor_match.group(1)
                    product_id = product_match.group(1)
                    index = index_match.group(1)
                    
                    print(f"Vendor ID: {vendor_id}")
                    print(f"Product ID: {product_id}")
                    print(f"Index: {index}")
                    
                    # 生成 udev 规则
                    camera_name = camera_names[i] if i < len(camera_names) else f"camera_{i+1}"
                    udev_rule = f'KERNEL=="video*", SUBSYSTEM=="video4linux", ATTRS{{idVendor}}=="{vendor_id}", ATTRS{{idProduct}}=="{product_id}", ATTR{{index}}=="{index}", SYMLINK+="{camera_name}"'
                    udev_rules.append(udev_rule)
                    print(f"udev 规则: {udev_rule}")
                else:
                    print("无法获取完整的USB信息")
            else:
                print(f"摄像头 {path} 无法访问")
                
        except Exception as e:
            print(f"检测摄像头 {path} 时出错: {e}")
    
    # 生成完整的 udev 规则文件
    print("\n" + "="*80)
    print("完整的 udev 规则文件内容:")
    print("="*80)
    for rule in udev_rules:
        print(rule)
    
    # 创建 udev 规则文件
    if udev_rules:
        rules_content = "# LeRobot 摄像头 udev 规则\n"
        rules_content += "# 为每个摄像头创建固定的设备符号链接\n\n"
        for rule in udev_rules:
            rules_content += rule + "\n"
        
        with open("99-lerobot-cameras.rules", "w") as f:
            f.write(rules_content)
        
        print(f"\n✓ udev 规则文件已保存为: 99-lerobot-cameras.rules")
        print("\n要应用这些规则，请运行以下命令:")
        print("sudo cp 99-lerobot-cameras.rules /etc/udev/rules.d/")
        print("sudo udevadm control --reload-rules")
        print("sudo udevadm trigger")
        print("\n然后重新插拔USB摄像头或重启系统。")
    
    for i, path in enumerate(camera_paths):
        try:
            # 获取设备信息
            result = subprocess.run(
                ['udevadm', 'info', '--name=' + path, '--attribute-walk'],
                capture_output=True, text=True
            )
            
            if result.returncode == 0:
                print(f"\n=== 摄像头 {i+1}: {path} ===")
                
                # 提取 vendor ID, product ID, index
                vendor_match = re.search(r'ATTRS\{idVendor\}=="([^"]+)"', result.stdout)
                product_match = re.search(r'ATTRS\{idProduct\}=="([^"]+)"', result.stdout)
                index_match = re.search(r'ATTR\{index\}=="([^"]+)"', result.stdout)
                
                if vendor_match and product_match and index_match:
                    vendor_id = vendor_match.group(1)
                    product_id = product_match.group(1)
                    index = index_match.group(1)
                    
                    print(f"Vendor ID: {vendor_id}")
                    print(f"Product ID: {product_id}")
                    print(f"Index: {index}")
                    
                    # 生成 udev 规则
                    camera_name = camera_names[i] if i < len(camera_names) else f"camera_{i+1}"
                    
                    # 如果是同一个摄像头的不同接口，需要根据USB端口来区分
                    pci_path = path.split("pci-")[1].split("-usb")[0]
                    udev_rule = f'KERNEL=="video*", SUBSYSTEM=="video4linux", ATTRS{{idVendor}}=="{vendor_id}", ATTRS{{idProduct}}=="{product_id}", KERNELS=="*{pci_path}*", ATTR{{index}}=="{index}", SYMLINK+="{camera_name}"'
                    
                    udev_rules.append(udev_rule)
                    print(f"udev 规则: {udev_rule}")
                else:
                    print("无法获取完整的USB信息")
            else:
                print(f"摄像头 {path} 不存在或无法访问")
                
        except Exception as e:
            print(f"检测摄像头 {path} 时出错: {e}")
    
    return udev_rules

def create_udev_rules_file(rules):
    """创建udev规则文件"""
    rules_content = "# 摄像头udev规则 - 自动生成\n"
    rules_content += "# 使用方法：sudo cp 99-camera-rules.rules /etc/udev/rules.d/\n"
    rules_content += "# 然后运行：sudo udevadm control --reload-rules && sudo udevadm trigger\n\n"
    
    for rule in rules:
        rules_content += rule + "\n"
    
    # 写入文件
    with open("99-camera-rules.rules", "w") as f:
        f.write(rules_content)
    
    print(f"\n=== udev 规则文件已创建：99-camera-rules.rules ===")
    print(rules_content)
    
    print("\n=== 安装说明 ===")
    print("1. 复制规则文件到系统目录：")
    print("   sudo cp 99-camera-rules.rules /etc/udev/rules.d/")
    print("\n2. 重新加载udev规则：")
    print("   sudo udevadm control --reload-rules")
    print("   sudo udevadm trigger")
    print("\n3. 重新插拔USB摄像头或重启系统")
    print("\n4. 验证符号链接：")
    print("   ls -la /dev/camera_*")

if __name__ == "__main__":
    rules = get_camera_info()
    
    if rules:
        create_udev_rules_file(rules)
        
        print("\n=== 生成的Python配置 ===")
        print("# 更新您的机器人配置文件中的摄像头部分：")
        print("cameras: dict[str, CameraConfig] = field(")
        print("    default_factory=lambda: {")
        
        camera_names = [
            "head",
            "module1", 
            "module2",
            "module3",
            "module4", 
            "module5",
            "module6"
        ]
        
        for i, name in enumerate(camera_names):
            if i < len(rules):
                print(f'        "{name}": OpenCVCameraConfig(')
                print(f'            camera_index="/dev/camera_{name}",')
                print(f'            fps=30,')
                print(f'            width=640,')
                print(f'            height=480,')
                print(f'        ),')
        
        print("    }")
        print(")")
    else:
        print("\n未找到可用的摄像头规则")

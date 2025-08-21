import cv2

# List of camera indices to open
camera_indices = [
    # "/dev/v4l/by-path/pci-0000:0c:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:0a:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:0b:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:0c:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:0d:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:0e:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:08:00.0-usb-0:2:1.0-video-index0",
    "/dev/v4l/by-path/pci-0000:09:00.0-usb-0:2:1.0-video-index0",
    ]
camera_indices = [
    "/dev/camera_head",
    "/dev/camera_module1_b",
    "/dev/camera_module1_f",
    "/dev/camera_module7_b",
    "/dev/camera_module7_f",
    "/dev/camera_module8_b",
    "/dev/camera_module8_f",
]
# camera_indices = [0,2, 4, 6,14,16]
# Open all cameras
camera_captures = []
for idx in camera_indices:
    cap = cv2.VideoCapture(idx,cv2.CAP_V4L2)
    # cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    # cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    # cap.set(cv2.CAP_PROP_FPS,30)
    if cap.isOpened():
        camera_captures.append(cap)
    else:
        print(f"Warning: Could not open camera at index {idx}")

try:
    while True:
        for i, cap in enumerate(camera_captures):
            # Read frame from current camera
            ret, frame = cap.read()
            
            if ret:
                # Display frame in a window named after the camera index
                window_name = f"Camera {camera_indices[i]}"
                cv2.imshow(window_name, frame)
            
        # Exit on pressing 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    # Release all camera resources and close windows
    for cap in camera_captures:
        cap.release()
    cv2.destroyAllWindows()


# from lerobot.common.robot_devices.cameras.configs import OpenCVCameraConfig
# from lerobot.common.robot_devices.cameras.opencv import OpenCVCamera

# config = OpenCVCameraConfig(camera_index=4)
# camera = OpenCVCamera(config)
# camera.connect()
# color_image = camera.read()

# print(color_image.shape)
# print(color_image.dtype)


# Resolved camera index: 26
# Resolved camera index: 0
# Resolved camera index: 4
# Resolved camera index: 5
# Resolved camera index: 2
# Resolved camera index: 32
# Resolved camera index: 30
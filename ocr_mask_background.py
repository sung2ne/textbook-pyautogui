import cv2
import numpy as np
import pyautogui

def remove_background_color(pil_image, lower_hsv, upper_hsv):
    """특정 HSV 색 범위의 배경을 흰색으로 대체합니다."""
    img_rgb = np.array(pil_image)
    img_hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)

    mask = cv2.inRange(img_hsv, np.array(lower_hsv), np.array(upper_hsv))
    img_rgb[mask > 0] = [255, 255, 255]   # 배경을 흰색으로
    return img_rgb


screen = pyautogui.screenshot(region=(0, 0, 800, 300))
# 파란 배경 제거 (HSV 기준: H=100~130, S=100~255, V=100~255)
result = remove_background_color(screen, [100, 100, 100], [130, 255, 255])
cv2.imwrite("no_blue_bg.png", cv2.cvtColor(result, cv2.COLOR_RGB2BGR))

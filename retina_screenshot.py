import pyautogui
from PIL import Image

# pyautogui.size() — 논리 해상도 반환
w, h = pyautogui.size()
print(f"논리 해상도: {w} x {h}")   # 예: 1440 x 900

# screenshot() — 물리 픽셀 크기로 반환 (Retina에서 2배)
screenshot = pyautogui.screenshot()
print(f"스크린샷 크기: {screenshot.width} x {screenshot.height}")
# Retina Mac: 2880 x 1800

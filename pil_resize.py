import pyautogui
from PIL import Image

img = pyautogui.screenshot()

# 절대 크기로 리사이즈
small = img.resize((960, 540))
small.save("half.png")

# 비율 유지하며 리사이즈
original_w, original_h = img.size
ratio = 0.5
resized = img.resize(
    (int(original_w * ratio), int(original_h * ratio)),
    resample=Image.LANCZOS  # 고품질 다운샘플링
)
resized.save("half_quality.png")

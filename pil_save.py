from PIL import Image
import pyautogui

img = pyautogui.screenshot()

# PNG 저장 (무손실)
img.save("screen.png")

# JPEG 저장 (손실 압축, 파일 크기 작음)
img.save("screen.jpg", quality=85)

# 형식 명시 없이 확장자로 자동 판별
img.save("screen.bmp")

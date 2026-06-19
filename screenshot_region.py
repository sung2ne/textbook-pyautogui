import pyautogui

# 화면 왼쪽 상단 400x300 영역만 캡처
img = pyautogui.screenshot(region=(0, 0, 400, 300))
print(img.size)  # (400, 300)

# 화면 오른쪽 하단 일부 캡처
# 1920x1080 화면 기준으로 오른쪽 하단 500x400 영역
img2 = pyautogui.screenshot(region=(1420, 680, 500, 400))
img2.save("bottom_right.png")

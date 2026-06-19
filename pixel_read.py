import pyautogui

# 좌표 (100, 200)의 픽셀 색상을 (R, G, B) 튜플로 반환
r, g, b = pyautogui.pixel(100, 200)
print(f"R={r}, G={g}, B={b}")

# 현재 마우스 위치의 픽셀 색상
x, y = pyautogui.position()
color = pyautogui.pixel(x, y)
print(f"마우스 위치 색상: {color}")

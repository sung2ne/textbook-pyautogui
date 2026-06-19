import pyautogui

width, height = pyautogui.size()
print(f"화면 크기: {width} x {height}")

# 화면 중앙 좌표
center_x = width // 2
center_y = height // 2
print(f"화면 중앙: ({center_x}, {center_y})")

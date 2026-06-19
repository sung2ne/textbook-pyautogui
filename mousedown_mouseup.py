import pyautogui
import time

# 드래그 시작 위치로 이동
pyautogui.moveTo(300, 200, duration=0.3)

# 버튼 누름
pyautogui.mouseDown()

# 중간 경유지를 거쳐 이동 (일반 moveTo 사용)
pyautogui.moveTo(450, 200, duration=0.3)
pyautogui.moveTo(450, 350, duration=0.3)
pyautogui.moveTo(600, 350, duration=0.3)

# 버튼 놓음
pyautogui.mouseUp()

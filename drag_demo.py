import pyautogui
import time

# 현재 마우스 위치에서 (800, 400)으로 드래그
pyautogui.dragTo(800, 400, duration=1.0)

# 시작 위치를 지정하려면 먼저 이동
pyautogui.moveTo(300, 200)
time.sleep(0.2)
pyautogui.dragTo(600, 400, duration=1.0)

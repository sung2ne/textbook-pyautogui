import pyautogui
import time

# 방법 1: 이동 후 클릭 (두 단계)
pyautogui.moveTo(500, 300, duration=0.5)
time.sleep(0.1)  # 이동 후 짧은 대기
pyautogui.click()

# 방법 2: 좌표와 함께 클릭 (한 단계)
pyautogui.click(500, 300, duration=0.5)

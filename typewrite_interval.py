import pyautogui
import time

pyautogui.click(500, 300)
time.sleep(0.2)

# 너무 빠름 — 글자 누락 가능
pyautogui.typewrite("test message", interval=0.0)

time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("delete")

# 안정적인 속도
pyautogui.typewrite("test message", interval=0.05)

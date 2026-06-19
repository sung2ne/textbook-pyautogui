import pyautogui
import time

# Shift를 누른 채로 화살표 키 — 텍스트 범위 선택
pyautogui.keyDown("shift")
for _ in range(5):
    pyautogui.press("right")   # 오른쪽으로 5글자 선택
    time.sleep(0.05)
pyautogui.keyUp("shift")

# Ctrl+A: 전체 선택
pyautogui.keyDown("ctrl")
pyautogui.press("a")
pyautogui.keyUp("ctrl")

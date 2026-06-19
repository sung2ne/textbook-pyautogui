import pyautogui

# Tab을 3번 눌러 세 번째 필드로 이동
pyautogui.press("tab", presses=3)

# 방향키를 5번 빠르게 누름
pyautogui.press("down", presses=5, interval=0.05)

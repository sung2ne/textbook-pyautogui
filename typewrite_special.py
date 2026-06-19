import pyautogui
import time

pyautogui.click(500, 300)
time.sleep(0.2)

# 지원되는 특수문자 예시
pyautogui.typewrite("email@example.com", interval=0.05)

time.sleep(0.3)

# 탭 키나 엔터도 문자열에 포함 가능
pyautogui.typewrite(["h", "e", "l", "l", "o", "tab", "w", "o", "r", "l", "d"])

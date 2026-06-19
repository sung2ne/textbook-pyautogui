import pyautogui
import time

# 좌표 추적기로 미리 찾아둔 좌표
LOGIN_BUTTON     = (856, 420)
USERNAME_FIELD   = (640, 300)
PASSWORD_FIELD   = (640, 360)
SUBMIT_BUTTON    = (640, 440)

pyautogui.PAUSE = 0.3

# 실행
pyautogui.click(*USERNAME_FIELD)
pyautogui.typewrite("user@example.com", interval=0.05)

pyautogui.click(*PASSWORD_FIELD)
pyautogui.typewrite("password123", interval=0.05)

pyautogui.click(*SUBMIT_BUTTON)
time.sleep(2)  # 로그인 처리 대기

print("로그인 완료")

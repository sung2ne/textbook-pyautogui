import pyautogui
import time

pyautogui.PAUSE = 0.3   # 기본 지연 300ms

# 로그인 버튼 클릭
pyautogui.click(800, 500)

# 로그인 처리 완료까지 추가 대기
time.sleep(2.0)

# 이후 동작은 PAUSE=0.3이 적용됨
pyautogui.click(400, 200)

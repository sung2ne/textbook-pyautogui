import pyautogui

# 화면 좌표 (500, 300)으로 이동
pyautogui.moveTo(500, 300)

# duration: 이동에 걸리는 시간 (초). 생략하면 즉시 이동
pyautogui.moveTo(500, 300, duration=1.0)

# tween: 이동 속도 곡선 (가속/감속 패턴)
pyautogui.moveTo(500, 300, duration=1.0, tween=pyautogui.easeInOutQuad)

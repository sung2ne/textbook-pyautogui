import pyautogui
import time

# 현재 위치에서 오른쪽으로 100, 아래로 50 이동
pyautogui.moveRel(100, 50)

# 음수를 사용하면 반대 방향
pyautogui.moveRel(-100, -50)  # 왼쪽으로 100, 위로 50

# 실용 예제: 마우스를 사각형 경로로 이동
start_x, start_y = 400, 300
pyautogui.moveTo(start_x, start_y, duration=0.3)

for _ in range(3):  # 3번 반복
    pyautogui.moveRel(200, 0, duration=0.3)    # 오른쪽
    pyautogui.moveRel(0, 150, duration=0.3)    # 아래
    pyautogui.moveRel(-200, 0, duration=0.3)   # 왼쪽
    pyautogui.moveRel(0, -150, duration=0.3)   # 위
    time.sleep(0.2)

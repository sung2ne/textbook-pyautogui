import pyautogui
import time

# 특정 위치의 색상으로 버튼 상태를 감지하는 예제
# 예: 녹색이면 '처리 완료', 빨간색이면 '오류' 상태
STATUS_X, STATUS_Y = 850, 420

GREEN = (76, 175, 80)   # Material Design green
RED   = (244, 67, 54)   # Material Design red

print("상태 감지 시작. Ctrl+C로 종료.")
while True:
    if pyautogui.pixelMatchesColor(STATUS_X, STATUS_Y, GREEN, tolerance=30):
        print("상태: 완료")
        break
    elif pyautogui.pixelMatchesColor(STATUS_X, STATUS_Y, RED, tolerance=30):
        print("상태: 오류 발생!")
        break
    else:
        print("처리 중...")
        time.sleep(1)

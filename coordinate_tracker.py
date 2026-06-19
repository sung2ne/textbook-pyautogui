import pyautogui
import time

print("좌표 추적을 시작합니다.")
print("마우스를 원하는 위치로 이동하세요.")
print("10초 후 자동 종료됩니다. Ctrl+C로 일찍 종료할 수 있습니다.")
print("=" * 45)

try:
    for second in range(10, 0, -1):
        x, y = pyautogui.position()
        print(f"[{second:2d}초 남음] 현재 위치: ({x:4d}, {y:4d})")
        time.sleep(1)
except KeyboardInterrupt:
    x, y = pyautogui.position()
    print(f"\n[종료] 마지막 위치: ({x}, {y})")

print("추적 종료.")

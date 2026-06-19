import pyautogui
import time

print("마우스를 움직여 보세요. Ctrl+C로 종료합니다.")
print("-" * 40)

try:
    while True:
        x, y = pyautogui.position()
        # \r은 같은 줄을 덮어씀 (줄이 쌓이지 않음)
        print(f"\r현재 위치: x={x:4d}, y={y:4d}", end="", flush=True)
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\n종료합니다.")

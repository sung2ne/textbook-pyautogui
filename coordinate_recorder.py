import pyautogui
import time
import threading

saved_positions = []
running = True

def track_position():
    """백그라운드에서 현재 좌표를 실시간 출력."""
    while running:
        x, y = pyautogui.position()
        print(f"\r현재: ({x:4d}, {y:4d})  — 엔터로 저장, q+엔터로 종료", end="", flush=True)
        time.sleep(0.1)

# 백그라운드 추적 시작
tracker = threading.Thread(target=track_position, daemon=True)
tracker.start()

print("마우스 좌표 레코더 시작")
print("마우스를 원하는 위치로 이동 후 엔터를 누르세요.")
print()

while True:
    user_input = input()
    if user_input.lower() == "q":
        running = False
        break
    x, y = pyautogui.position()
    label = f"위치 {len(saved_positions) + 1}"
    saved_positions.append((label, x, y))
    print(f"\n저장: {label} = ({x}, {y})")

print("\n\n저장된 좌표 목록:")
print("-" * 30)
for label, x, y in saved_positions:
    print(f"  {label}: ({x}, {y})")

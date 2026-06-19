import pyautogui
import time

print("3초 후 현재 마우스 위치를 출력합니다. 원하는 지점으로 마우스를 이동하세요.")
time.sleep(3)

x, y = pyautogui.position()
print(f"현재 좌표: ({x}, {y})")
print(f"region 예시: region=({x}, {y}, 400, 300)")

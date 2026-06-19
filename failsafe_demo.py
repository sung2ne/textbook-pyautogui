import pyautogui
import time

pyautogui.FAILSAFE = True

print("마우스를 화면 왼쪽 상단으로 이동하면 중단됩니다.")

try:
    for i in range(100):
        # 화면을 가로지르며 이동
        pyautogui.moveTo(500, 300, duration=0.3)
        pyautogui.moveTo(1000, 600, duration=0.3)
        print(f"반복 {i + 1}회")
        time.sleep(0.2)
except pyautogui.FailSafeException:
    print("\nFAILSAFE 발동! 마우스가 (0,0) 근처로 이동했습니다.")
    print("스크립트를 안전하게 종료합니다.")

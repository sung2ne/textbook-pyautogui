import pyautogui
import time

# 텍스트 편집기가 열려 있다고 가정
# 줄의 시작 좌표와 끝 좌표를 미리 파악해둠
LINE_START = (200, 350)
LINE_END   = (650, 350)

# 드래그로 텍스트 선택
pyautogui.moveTo(*LINE_START, duration=0.3)
time.sleep(0.1)
pyautogui.dragTo(*LINE_END, duration=0.5)

# 선택된 텍스트 복사
pyautogui.hotkey("ctrl", "c")
time.sleep(0.2)

print("텍스트를 선택하고 복사했습니다.")

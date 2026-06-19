import pyautogui

# 기본 (0,0) 외에 오른쪽 상단 모서리도 FAILSAFE 지점으로 추가
screen_width, screen_height = pyautogui.size()
pyautogui.FAILSAFE_POINTS = [(0, 0), (screen_width - 1, 0)]

print("왼쪽 상단 또는 오른쪽 상단으로 이동하면 중단됩니다.")

import pyautogui

# 메인 모니터 해상도 확인
screen_w, screen_h = pyautogui.size()
print(f"메인 모니터: {screen_w} x {screen_h}")

# 2번째 모니터 (오른쪽에 배치된 경우) 중앙으로 이동
second_monitor_center_x = screen_w + screen_w // 2   # 1920 + 960 = 2880
second_monitor_center_y = screen_h // 2               # 540

pyautogui.moveTo(second_monitor_center_x, second_monitor_center_y, duration=0.5)
print(f"2번째 모니터 중앙 이동: ({second_monitor_center_x}, {second_monitor_center_y})")

# 2번째 모니터 (왼쪽에 배치된 경우) — 음수 좌표
pyautogui.moveTo(-500, 300, duration=0.5)
print("왼쪽 모니터 (−500, 300)으로 이동")

# 2번째 모니터에서 클릭
pyautogui.click(2400, 400)
print("2번째 모니터 (2400, 400) 클릭")

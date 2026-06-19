import pyautogui

# 좌표 (500, 300)이 빨간색인지 확인
is_red = pyautogui.pixelMatchesColor(500, 300, (255, 0, 0))
print(f"빨간색 여부: {is_red}")

# tolerance: 허용 오차. 0이면 완전 일치, 클수록 유사한 색도 True
is_near_red = pyautogui.pixelMatchesColor(500, 300, (255, 0, 0), tolerance=20)
print(f"빨간 계열 여부 (오차 20): {is_near_red}")

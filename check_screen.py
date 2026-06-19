import pyautogui

# 화면 크기 가져오기
screen_width, screen_height = pyautogui.size()
print(f"화면 크기: {screen_width} x {screen_height}")

# 각 모서리 좌표 계산
print(f"오른쪽 상단: ({screen_width - 1}, 0)")
print(f"왼쪽 하단: (0, {screen_height - 1})")
print(f"오른쪽 하단: ({screen_width - 1}, {screen_height - 1})")

# 화면 4분면의 중심 좌표
q1_center = (screen_width * 3 // 4, screen_height // 4)
q2_center = (screen_width // 4, screen_height // 4)
q3_center = (screen_width // 4, screen_height * 3 // 4)
q4_center = (screen_width * 3 // 4, screen_height * 3 // 4)

print(f"\n4분면 중심 좌표:")
print(f"  1사분면 (오른쪽 상단 영역): {q1_center}")
print(f"  2사분면 (왼쪽 상단 영역):  {q2_center}")
print(f"  3사분면 (왼쪽 하단 영역):  {q3_center}")
print(f"  4사분면 (오른쪽 하단 영역): {q4_center}")

import pyautogui

def ratio_click(ratio_x: float, ratio_y: float) -> None:
    """
    화면 크기의 비율로 좌표를 계산해 클릭합니다.
    ratio_x=0.5, ratio_y=0.5 → 화면 정중앙 클릭
    """
    screen_w, screen_h = pyautogui.size()
    x = int(screen_w * ratio_x)
    y = int(screen_h * ratio_y)
    pyautogui.click(x, y)
    print(f"클릭: ({x}, {y})  [비율: {ratio_x}, {ratio_y}]")

# 화면 중앙 클릭 (모든 해상도에서 동일)
ratio_click(0.5, 0.5)

# 화면 우하단 30% 지점 클릭
ratio_click(0.7, 0.8)

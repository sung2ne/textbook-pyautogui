import pygetwindow as gw
import pyautogui
import time

def activate_window(title_keyword: str) -> bool:
    """제목에 keyword가 포함된 창을 활성화합니다."""
    windows = gw.getWindowsWithTitle(title_keyword)
    if not windows:
        print(f"'{title_keyword}' 창을 찾지 못했습니다.")
        return False

    win = windows[0]

    # 최소화 상태면 복원
    if win.isMinimized:
        win.restore()
        time.sleep(0.3)

    # 창을 앞으로 가져오기
    win.activate()
    time.sleep(0.3)

    print(f"활성화 완료: {win.title}")
    return True


def position_window(title_keyword: str, x: int, y: int, width: int, height: int) -> None:
    """창을 특정 위치와 크기로 이동/리사이즈합니다."""
    windows = gw.getWindowsWithTitle(title_keyword)
    if not windows:
        return

    win = windows[0]
    win.moveTo(x, y)
    win.resizeTo(width, height)
    print(f"창 배치 완료: ({x}, {y}) {width}x{height}")


# 사용 예시
activate_window('Chrome')
time.sleep(0.5)
pyautogui.hotkey('ctrl', 't')   # 새 탭 열기

# 메모장을 화면 왼쪽 절반에 배치
screen_w, screen_h = pyautogui.size()
position_window('메모장', 0, 0, screen_w // 2, screen_h)

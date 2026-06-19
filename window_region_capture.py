import pyautogui
import pygetwindow as gw
import time
from pathlib import Path

def capture_window(title_keyword: str, save_path: str) -> bool:
    """제목에 keyword가 포함된 창을 찾아 캡처합니다."""
    windows = gw.getWindowsWithTitle(title_keyword)
    if not windows:
        print(f"'{title_keyword}' 창을 찾지 못했습니다.")
        return False

    win = windows[0]
    # 창이 최소화되어 있으면 복원
    if win.isMinimized:
        win.restore()
        time.sleep(0.3)

    region = (win.left, win.top, win.width, win.height)
    img = pyautogui.screenshot(region=region)
    img.save(save_path)
    print(f"캡처 완료: {save_path} ({win.width}x{win.height})")
    return True


# 사용 예시
capture_window("메모장", "notepad_capture.png")
capture_window("Chrome", "chrome_capture.png")

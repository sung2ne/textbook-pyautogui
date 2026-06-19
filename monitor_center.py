import pyautogui
from screeninfo import get_monitors

def get_monitor_center(monitor_index: int = 0) -> tuple[int, int]:
    """
    지정한 인덱스 모니터의 중앙 좌표를 반환합니다.
    monitor_index=0: 첫 번째 모니터 (일반적으로 메인)
    """
    monitors = get_monitors()
    if monitor_index >= len(monitors):
        raise ValueError(f"모니터 인덱스 {monitor_index} 없음. 연결된 모니터 수: {len(monitors)}")
    m = monitors[monitor_index]
    cx = m.x + m.width // 2
    cy = m.y + m.height // 2
    return (cx, cy)


def move_to_monitor(monitor_index: int = 1) -> None:
    """마우스 커서를 지정한 모니터의 중앙으로 이동합니다."""
    cx, cy = get_monitor_center(monitor_index)
    pyautogui.moveTo(cx, cy, duration=0.5)
    print(f"모니터 {monitor_index} 중앙 ({cx}, {cy})으로 이동")


# 2번째 모니터 중앙으로 이동
move_to_monitor(1)

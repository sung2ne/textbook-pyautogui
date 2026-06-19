import pyautogui
from PIL import Image

def get_retina_scale() -> float:
    """Retina 스케일 비율을 반환합니다. 일반 모니터는 1.0."""
    logical_w, _ = pyautogui.size()
    screenshot = pyautogui.screenshot()
    physical_w = screenshot.width
    return physical_w / logical_w   # Retina: 2.0, 일반: 1.0


def physical_to_logical(px: int, py: int) -> tuple[int, int]:
    """물리 픽셀 좌표를 논리 좌표(pyautogui 사용 좌표)로 변환합니다."""
    scale = get_retina_scale()
    return int(px / scale), int(py / scale)


def logical_to_physical(lx: int, ly: int) -> tuple[int, int]:
    """논리 좌표를 물리 픽셀 좌표로 변환합니다."""
    scale = get_retina_scale()
    return int(lx * scale), int(ly * scale)


# 사용 예
if __name__ == "__main__":
    scale = get_retina_scale()
    print(f"Retina 스케일: {scale}x")   # Mac Retina: 2.0

    # 스크린샷에서 특정 물리 픽셀 위치 (1440, 900)를
    # pyautogui 논리 좌표로 변환
    lx, ly = physical_to_logical(1440, 900)
    print(f"논리 좌표: ({lx}, {ly})")   # (720, 450)
    pyautogui.click(lx, ly)

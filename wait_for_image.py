import time
import pyautogui

class ImageTimeoutError(Exception):
    """지정한 시간 안에 이미지를 찾지 못했을 때 발생합니다."""
    pass

def wait_for_image(
    image_path: str,
    timeout: float = 10.0,
    interval: float = 0.5,
    confidence: float = 0.9
) -> tuple[int, int]:
    """
    화면에서 이미지가 나타날 때까지 기다립니다.

    Args:
        image_path: 찾을 이미지 파일 경로
        timeout: 최대 대기 시간 (초)
        interval: 재시도 간격 (초)
        confidence: 이미지 매칭 신뢰도 (0~1)

    Returns:
        이미지 중심의 (x, y) 좌표 튜플

    Raises:
        ImageTimeoutError: timeout 초 안에 이미지를 찾지 못하면 발생
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            location = pyautogui.locateCenterOnScreen(
                image_path, confidence=confidence
            )
            if location:
                return (location.x, location.y)
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(interval)

    # timeout 초과
    screenshot_path = f"timeout_{int(time.time())}.png"
    pyautogui.screenshot(screenshot_path)
    raise ImageTimeoutError(
        f"'{image_path}'을(를) {timeout}초 안에 찾지 못했습니다. "
        f"스크린샷: {screenshot_path}"
    )


def wait_and_click(
    image_path: str,
    timeout: float = 10.0,
    interval: float = 0.5
) -> None:
    """이미지가 나타날 때까지 기다렸다가 클릭합니다."""
    x, y = wait_for_image(image_path, timeout=timeout, interval=interval)
    pyautogui.click(x, y)
    print(f"클릭 완료: ({x}, {y})")


# 사용 예
if __name__ == "__main__":
    try:
        wait_and_click("login_button.png", timeout=15)
        x, y = wait_for_image("home_icon.png", timeout=20)
        print(f"홈 아이콘 발견: ({x}, {y})")
    except ImageTimeoutError as e:
        print(f"[실패] {e}")

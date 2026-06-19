import pyautogui
import time

pyautogui.FAILSAFE = True   # 마우스 좌상단 이동 시 긴급 종료
pyautogui.PAUSE = 0.1       # 모든 PyAutoGUI 호출 사이 기본 딜레이

def safe_click(image_path: str, timeout: int = 10) -> bool:
    """이미지를 찾을 때까지 기다렸다가 클릭합니다."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        location = pyautogui.locateCenterOnScreen(image_path, confidence=0.9)
        if location:
            pyautogui.click(location)
            return True
        time.sleep(0.5)
    return False

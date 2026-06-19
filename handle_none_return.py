import pyautogui

def find_and_click(image_path: str) -> bool:
    """이미지를 찾으면 클릭 후 True, 없으면 False를 반환합니다."""
    location = pyautogui.locateOnScreen(image_path, confidence=0.85)
    if location is None:
        print(f"[경고] {image_path} 을(를) 화면에서 찾지 못했습니다.")
        return False
    center = pyautogui.center(location)
    pyautogui.click(center)
    return True

# 사용 예
if not find_and_click("submit_button.png"):
    # 대체 처리: 키보드로 폴백
    pyautogui.hotkey("enter")

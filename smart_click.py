import pyautogui

def smart_click(image_path: str, fallback_ratio: tuple[float, float]) -> None:
    """이미지 인식 실패 시 비율 좌표로 클릭합니다."""
    try:
        loc = pyautogui.locateCenterOnScreen(image_path, confidence=0.88)
        if loc:
            pyautogui.click(loc)
            return
    except pyautogui.ImageNotFoundException:
        pass

    # 폴백: 비율 기반 좌표
    w, h = pyautogui.size()
    x = int(w * fallback_ratio[0])
    y = int(h * fallback_ratio[1])
    pyautogui.click(x, y)
    print(f"[비율 폴백] ({x}, {y})")

smart_click("ok_button.png", fallback_ratio=(0.5, 0.55))

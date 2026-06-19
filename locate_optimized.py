import pyautogui

def locate_fast(image_path: str, region=None, confidence: float = 0.9):
    """색상 무관한 요소는 grayscale로 빠르게, 그 외는 컬러로."""
    # 아이콘, 로고, 텍스트 기반 버튼 → grayscale
    gray_targets = ('icon_', 'logo_', 'text_')
    use_gray = any(image_path.startswith(p) for p in gray_targets)

    return pyautogui.locateOnScreen(
        image_path,
        region=region,
        confidence=confidence,
        grayscale=use_gray
    )

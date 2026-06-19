import pyautogui

def find_with_confidence(image_path: str, start: float = 0.95, step: float = 0.05):
    """confidence를 낮춰가며 찾을 수 있는 최솟값을 탐색합니다. (디버깅용)"""
    confidence = start
    while confidence >= 0.5:
        result = pyautogui.locateOnScreen(image_path, confidence=confidence)
        if result:
            print(f"confidence={confidence:.2f} 에서 찾음: {result}")
            return result, confidence
        print(f"confidence={confidence:.2f}: 못 찾음")
        confidence -= step
    print("0.5 이하로도 찾지 못했습니다. 이미지 자체를 확인하세요.")
    return None, None


location, used_confidence = find_with_confidence('target.png')

import pyautogui
from pathlib import Path

def debug_locate(image_path: str, confidence: float = 0.9) -> None:
    """이미지 인식 실패 시 원인을 단계별로 진단합니다."""
    path = Path(image_path)

    # 1단계: 파일 존재 확인
    if not path.exists():
        print(f"[오류] 파일이 없습니다: {path.resolve()}")
        return
    print(f"[1] 파일 존재: {path.resolve()}")

    # 2단계: 이미지 크기 확인
    from PIL import Image
    template = Image.open(path)
    screen_w, screen_h = pyautogui.size()
    print(f"[2] 템플릿 크기: {template.size}, 화면 크기: ({screen_w}, {screen_h})")

    if template.size[0] > screen_w or template.size[1] > screen_h:
        print("    [경고] 템플릿이 화면보다 큽니다. 이미지를 다시 촬영하세요.")
        return

    # 3단계: confidence를 낮춰가며 매칭 시도
    print(f"[3] 매칭 시도 (confidence: {confidence} → 0.6)")
    c = confidence
    while c >= 0.6:
        result = pyautogui.locateOnScreen(image_path, confidence=c)
        if result:
            print(f"    → confidence={c:.2f}에서 찾음: {result}")
            return
        print(f"    confidence={c:.2f}: 실패")
        c = round(c - 0.1, 1)

    # 4단계: 현재 화면 저장해서 직접 눈으로 확인
    debug_path = "debug_screen.png"
    pyautogui.screenshot(debug_path)
    print(f"[4] 현재 화면을 '{debug_path}'에 저장했습니다. 직접 확인하세요.")
    print("    찾으려는 UI가 화면에 실제로 있는지 눈으로 확인해주세요.")


debug_locate('submit_button.png')

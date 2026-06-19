import pyautogui
import pytesseract
from PIL import Image
import numpy as np

# 설정: 기준 해상도에서 측정한 하드코딩 좌표
FALLBACK_COORDS: dict[str, tuple[int, int]] = {
    "submit_button.png": (960, 540),
    "cancel_button.png": (860, 540),
    "login_button.png": (960, 620),
}

def find_by_ocr(label: str, confidence: float = 0.8) -> tuple[int, int] | None:
    """
    화면에서 OCR로 텍스트 위치를 찾습니다.
    label: 찾을 버튼 텍스트 (예: "확인", "Submit")
    """
    screenshot = pyautogui.screenshot()
    img_array = np.array(screenshot)

    # pytesseract로 텍스트와 위치 정보 추출
    data = pytesseract.image_to_data(
        img_array,
        output_type=pytesseract.Output.DICT,
        lang="kor+eng"
    )
    for i, text in enumerate(data["text"]):
        if label.lower() in text.lower():
            x = data["left"][i] + data["width"][i] // 2
            y = data["top"][i] + data["height"][i] // 2
            return (x, y)
    return None


def fallback_click(
    image_path: str,
    ocr_label: str | None = None,
    confidence: float = 0.88
) -> str:
    """
    3단계 폴백 전략으로 클릭을 시도합니다.

    Returns:
        사용된 전략: "image", "coords", "ocr"

    Raises:
        RuntimeError: 모든 전략 실패 시
    """
    # 1단계: 이미지 인식
    try:
        loc = pyautogui.locateCenterOnScreen(image_path, confidence=confidence)
        if loc:
            pyautogui.click(loc)
            print(f"[이미지] 클릭 완료: ({loc.x}, {loc.y})")
            return "image"
    except pyautogui.ImageNotFoundException:
        print(f"[이미지] 인식 실패: {image_path}")

    # 2단계: 하드코딩 좌표
    coords = FALLBACK_COORDS.get(image_path)
    if coords:
        pyautogui.click(coords)
        print(f"[좌표] 폴백 클릭: {coords}")
        return "coords"
    print("[좌표] 등록된 좌표 없음")

    # 3단계: OCR 텍스트 검색
    if ocr_label:
        ocr_result = find_by_ocr(ocr_label)
        if ocr_result:
            pyautogui.click(ocr_result)
            print(f"[OCR] '{ocr_label}' 클릭: {ocr_result}")
            return "ocr"
        print(f"[OCR] '{ocr_label}' 텍스트 없음")

    # 모든 전략 실패
    pyautogui.screenshot(f"fallback_failed_{image_path.replace('/', '_')}.png")
    raise RuntimeError(f"모든 폴백 전략 실패: {image_path}")


# 사용 예
if __name__ == "__main__":
    strategy = fallback_click(
        image_path="submit_button.png",
        ocr_label="확인"
    )
    print(f"사용된 전략: {strategy}")

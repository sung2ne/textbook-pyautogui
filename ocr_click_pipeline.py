import easyocr
import pyautogui
import numpy as np
import time
from typing import Optional, Tuple

# Reader는 프로그램 시작 시 한 번만 초기화 (매번 생성하면 느림)
reader = easyocr.Reader(['ko', 'en'], gpu=False)


def find_text_on_screen(
    target_text: str,
    region=None,
    min_confidence: float = 0.6,
    partial_match: bool = True,
) -> Optional[Tuple[int, int]]:
    """
    화면(또는 지정 region)에서 target_text를 찾아 중앙 좌표를 반환합니다.
    partial_match=True이면 포함 여부로 판단합니다.
    """
    img = pyautogui.screenshot(region=region)
    results = reader.readtext(np.array(img))

    # region 오프셋: region이 있으면 좌표를 화면 절대 좌표로 변환
    offset_x = region[0] if region else 0
    offset_y = region[1] if region else 0

    for (bbox, text, conf) in results:
        if conf < min_confidence:
            continue
        match = (target_text in text) if partial_match else (text == target_text)
        if match:
            x1, y1 = bbox[0]
            x2, y2 = bbox[2]
            cx = int((x1 + x2) / 2) + offset_x
            cy = int((y1 + y2) / 2) + offset_y
            print(f"'{text}' 발견 @ ({cx}, {cy}), 신뢰도: {conf:.2f}")
            return cx, cy

    return None


def click_text(target_text: str, region=None, retries: int = 3, delay: float = 1.0) -> bool:
    """
    target_text를 화면에서 찾아 클릭합니다.
    retries회 재시도하며, 찾으면 True, 실패하면 False를 반환합니다.
    """
    for attempt in range(1, retries + 1):
        pos = find_text_on_screen(target_text, region=region)
        if pos:
            pyautogui.click(pos[0], pos[1])
            print(f"클릭 완료: '{target_text}' @ {pos}")
            return True
        print(f"시도 {attempt}/{retries}: '{target_text}' 찾지 못함. {delay}초 후 재시도...")
        time.sleep(delay)

    print(f"실패: '{target_text}'를 {retries}회 시도 후 찾지 못했습니다.")
    return False


# --- 사용 예시 ---
# 화면 전체에서 '저장' 버튼 텍스트를 찾아 클릭
click_text('저장', retries=3)

# 특정 영역 안에서 '확인' 텍스트 클릭
click_text('확인', region=(600, 400, 400, 200))

# 팝업에서 특정 버튼 클릭 후 다음 동작
if click_text('동의합니다'):
    time.sleep(0.5)
    click_text('다음')

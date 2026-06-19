import easyocr
import numpy as np
import pyautogui

reader = easyocr.Reader(['ko', 'en'], gpu=False)

def extract_text_with_positions(region=None, min_confidence: float = 0.5):
    """지정 영역을 캡처하고 신뢰도 필터링 후 텍스트와 좌표를 반환합니다."""
    img = pyautogui.screenshot(region=region)
    results = reader.readtext(np.array(img))

    filtered = []
    for (bbox, text, conf) in results:
        if conf >= min_confidence and text.strip():
            # bbox: [[x1,y1],[x2,y1],[x2,y2],[x1,y2]] 형태
            x1, y1 = bbox[0]
            x2, y2 = bbox[2]
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)
            filtered.append({'text': text, 'cx': cx, 'cy': cy, 'conf': round(conf, 3)})
    return filtered


items = extract_text_with_positions(region=(0, 0, 1000, 500), min_confidence=0.6)
for item in items:
    print(f"'{item['text']}' @ ({item['cx']}, {item['cy']}) 신뢰도: {item['conf']}")

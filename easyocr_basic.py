import easyocr
import pyautogui
import numpy as np

# Reader 초기화 (처음 실행 시 모델 다운로드. 수십 초 소요)
# ['ko', 'en']: 한국어 + 영어
reader = easyocr.Reader(['ko', 'en'], gpu=False)

# 화면 일부 캡처
screen = pyautogui.screenshot(region=(0, 0, 800, 400))
screen_np = np.array(screen)

# 텍스트 인식
results = reader.readtext(screen_np)

# 결과: [(bounding_box, text, confidence), ...]
for (bbox, text, conf) in results:
    print(f"텍스트: '{text}' | 신뢰도: {conf:.2f}")

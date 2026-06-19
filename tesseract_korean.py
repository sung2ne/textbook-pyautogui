import pytesseract
from PIL import Image
import pyautogui

# lang='kor': 한국어
# lang='kor+eng': 한국어 + 영어 혼용
screen = pyautogui.screenshot(region=(100, 100, 600, 300))
text_kor = pytesseract.image_to_string(screen, lang='kor')
print(text_kor)

# 상세 정보 포함 출력 (좌표, 신뢰도)
data = pytesseract.image_to_data(screen, lang='kor+eng', output_type=pytesseract.Output.DICT)
for i, word in enumerate(data['text']):
    if word.strip() and int(data['conf'][i]) > 60:
        x = data['left'][i]
        y = data['top'][i]
        print(f"'{word}' @ ({x}, {y}), 신뢰도: {data['conf'][i]}%")

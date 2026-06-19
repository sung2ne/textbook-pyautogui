import pytesseract
from PIL import Image
import pyautogui

# Windows에서는 tesseract 경로를 명시해야 함
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# 이미지에서 텍스트 추출
img = Image.open('text_area.png')
text = pytesseract.image_to_string(img)
print(text)

# 화면 캡처 후 바로 OCR
screen = pyautogui.screenshot(region=(0, 0, 800, 200))
result = pytesseract.image_to_string(screen)
print(result)

import cv2
import numpy as np
import pytesseract
import pyautogui
from PIL import Image

def preprocess_for_ocr(pil_image: Image.Image) -> np.ndarray:
    """OCR 정확도를 높이기 위한 이미지 전처리 파이프라인."""
    # PIL → OpenCV (흑백)
    img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2GRAY)

    # 1. 확대: 텍스트가 작으면 2배로 확대
    scale = 2
    img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    # 2. 노이즈 제거: GaussianBlur
    img = cv2.GaussianBlur(img, (3, 3), 0)

    # 3. 이진화: 밝은 배경 + 어두운 텍스트
    _, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    return img


def preprocess_dark_bg(pil_image: Image.Image) -> np.ndarray:
    """어두운 배경 + 밝은 텍스트용 전처리."""
    img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2GRAY)
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    # THRESH_BINARY_INV: 밝고 어두운 것을 반전
    _, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return img


# 전처리 적용 후 OCR
region_img = pyautogui.screenshot(region=(100, 100, 600, 200))

# 일반 밝은 배경
processed = preprocess_for_ocr(region_img)
text = pytesseract.image_to_string(processed, lang='kor+eng')
print("일반 전처리 결과:")
print(text)

# 전처리 결과 저장해서 직접 확인 (디버깅)
cv2.imwrite("preprocessed_debug.png", processed)
print("전처리 이미지 저장: preprocessed_debug.png")

import cv2
import numpy as np

# imread는 BGR 순서로 읽음 (RGB 아님)
img = cv2.imread('screen.png')
template = cv2.imread('button.png')

print(f"이미지 크기: {img.shape}")       # (height, width, channels)
print(f"템플릿 크기: {template.shape}")

# 흑백으로 읽기
img_gray = cv2.imread('screen.png', cv2.IMREAD_GRAYSCALE)
template_gray = cv2.imread('button.png', cv2.IMREAD_GRAYSCALE)

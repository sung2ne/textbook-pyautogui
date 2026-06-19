import pyautogui
import cv2
import pytesseract
import requests
import pandas as pd

# 이 모든 라이브러리를 같은 스크립트에서 자유롭게 사용
screenshot = pyautogui.screenshot()
# OpenCV로 전처리, pytesseract로 텍스트 추출, pandas로 저장, requests로 전송

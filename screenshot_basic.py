import pyautogui

# 화면 전체 캡처 → PIL Image 반환
img = pyautogui.screenshot()

print(type(img))    # <class 'PIL.Image.Image'>
print(img.size)     # (가로, 세로) 픽셀 수. 예: (1920, 1080)
print(img.mode)     # 'RGB'

# 특정 경로에 바로 저장
pyautogui.screenshot('capture.png')

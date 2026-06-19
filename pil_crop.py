import pyautogui

img = pyautogui.screenshot()

# (left, upper, right, lower) 좌표로 영역 지정
# 이미지 좌상단 기준의 픽셀 좌표
cropped = img.crop((100, 50, 600, 350))
print(cropped.size)  # (500, 300)
cropped.save("cropped.png")

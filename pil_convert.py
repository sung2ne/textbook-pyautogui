import pyautogui

img = pyautogui.screenshot()

# 'L' 모드: 8비트 흑백(Luminance)
gray = img.convert('L')
gray.save("gray.png")

# '1' 모드: 1비트 이진화 (흑/백만 존재)
binary = img.convert('1')
binary.save("binary.png")

# show(): 기본 이미지 뷰어로 바로 열기 (디버깅용)
gray.show()

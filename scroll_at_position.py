import pyautogui

# x, y 좌표: 스크롤할 위치로 마우스를 먼저 이동시킨 뒤 스크롤
pyautogui.scroll(5, x=800, y=400)

# 위치를 생략하면 현재 마우스 위치에서 스크롤
pyautogui.moveTo(800, 400)
pyautogui.scroll(5)

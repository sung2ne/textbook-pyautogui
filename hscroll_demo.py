import pyautogui

# 오른쪽으로 가로 스크롤 (양수)
pyautogui.hscroll(3)

# 왼쪽으로 가로 스크롤 (음수)
pyautogui.hscroll(-3)

# 특정 위치에서 가로 스크롤
pyautogui.hscroll(5, x=600, y=300)

import pyautogui

# 현재 위치에서 오른쪽으로 200, 아래로 100 드래그
pyautogui.dragRel(200, 100, duration=0.8)

# 왼쪽으로 드래그
pyautogui.dragRel(-200, 0, duration=0.8)

import pyautogui

# 더블클릭
pyautogui.doubleClick(500, 300)

# clicks와 interval로 직접 제어하는 방법
pyautogui.click(500, 300, clicks=2, interval=0.1)

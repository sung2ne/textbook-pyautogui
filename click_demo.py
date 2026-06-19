import pyautogui

# 현재 마우스 위치에서 클릭
pyautogui.click()

# 특정 좌표로 이동하면서 클릭 (moveTo + click을 한 번에)
pyautogui.click(500, 300)

# duration: 이동 시간 지정 가능
pyautogui.click(500, 300, duration=0.3)

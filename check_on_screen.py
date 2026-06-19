import pyautogui

print(pyautogui.onScreen(100, 200))    # True
print(pyautogui.onScreen(-1, 200))     # False (음수 좌표)
print(pyautogui.onScreen(99999, 200))  # False (화면 밖)

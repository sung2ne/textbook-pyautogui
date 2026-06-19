import pyautogui

try:
    pyautogui.keyDown("shift")
    pyautogui.press("home")       # Shift+Home: 줄 처음까지 선택
finally:
    pyautogui.keyUp("shift")      # 예외가 발생해도 반드시 뗌

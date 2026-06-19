import pyautogui

# hotkey — 동시에 누름 (권장)
pyautogui.hotkey("ctrl", "a")

# keyDown/press/keyUp 조합 — 직접 제어
pyautogui.keyDown("ctrl")
pyautogui.press("a")
pyautogui.keyUp("ctrl")

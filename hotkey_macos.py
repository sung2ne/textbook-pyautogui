import pyautogui
import platform

os_name = platform.system()

if os_name == "Darwin":  # macOS
    pyautogui.hotkey("command", "c")   # 복사
    pyautogui.hotkey("command", "v")   # 붙여넣기
    pyautogui.hotkey("command", "z")   # 실행 취소
else:                    # Windows / Linux
    pyautogui.hotkey("ctrl", "c")
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("ctrl", "z")

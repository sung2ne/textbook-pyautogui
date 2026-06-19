import pyautogui

# 편집 관련
pyautogui.press("backspace")   # 한 글자 지우기
pyautogui.press("delete")      # Delete 키
pyautogui.press("home")        # 줄 처음으로
pyautogui.press("end")         # 줄 끝으로
pyautogui.press("pageup")      # 페이지 위로
pyautogui.press("pagedown")    # 페이지 아래로

# 수정자 키 (단독으로는 거의 안 씀)
pyautogui.press("ctrl")
pyautogui.press("shift")
pyautogui.press("alt")
pyautogui.press("win")         # Windows 키 (Windows만)
pyautogui.press("command")     # Command 키 (macOS만)

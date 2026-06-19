import pyautogui

# confidence 없음 → 실패 시 None 반환 (예외 아님)
result = pyautogui.locateOnScreen("button.png")
print(result)   # None 또는 Box(left, top, width, height)

# 주의: None에 .center() 호출 시 AttributeError 발생
if result:
    pyautogui.click(pyautogui.center(result))

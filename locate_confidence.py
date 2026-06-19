import pyautogui

# confidence=0.9: 90% 이상 일치하는 위치를 찾음
location = pyautogui.locateOnScreen('button.png', confidence=0.9)

if location:
    print(f"찾음: {location}")
    pyautogui.click(pyautogui.center(location))
else:
    print("찾지 못함")

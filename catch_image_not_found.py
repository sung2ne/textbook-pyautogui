import pyautogui

try:
    location = pyautogui.locateCenterOnScreen(
        "button_ok.png",
        confidence=0.9
    )
    pyautogui.click(location)
    print("버튼 클릭 완료")
except pyautogui.ImageNotFoundException:
    print("버튼을 찾을 수 없습니다. 스크린샷을 저장합니다.")
    pyautogui.screenshot("debug_not_found.png")

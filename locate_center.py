import pyautogui

# 찾기 + 중앙 좌표 계산을 한 번에
point = pyautogui.locateCenterOnScreen('ok_button.png')

if point:
    pyautogui.click(point)
    print(f"클릭 완료: {point}")
else:
    print("버튼을 찾지 못했습니다.")

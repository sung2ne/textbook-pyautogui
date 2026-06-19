import pyautogui

# 이미지 인식이 필수인 상황:
# - 여러 PC에서 동일한 스크립트를 실행해야 할 때
# - 창 위치가 실행마다 달라질 때
# - UI 요소가 조건에 따라 다른 위치에 나타날 때
# - 동적 리스트에서 특정 항목을 찾을 때

# 예: 리스트에서 '저장' 버튼이 어디 있는지 모를 때
save_btn = pyautogui.locateOnScreen('save_icon.png', confidence=0.9)
if save_btn:
    pyautogui.click(pyautogui.center(save_btn))

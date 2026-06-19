import pyautogui

# 아래 두 버튼이 같은 모양이지만 색만 다를 때
# grayscale=True를 쓰면 둘을 구분하지 못함
# - green_ok_button.png (녹색 확인 버튼)
# - red_cancel_button.png (빨간색 취소 버튼)

# 잘못된 사용: grayscale=True라면 둘 다 비슷한 밝기로 매칭될 수 있음
loc = pyautogui.locateOnScreen('green_ok_button.png', grayscale=True)

# 올바른 사용: 색상이 구분의 핵심이라면 컬러 매칭 사용
loc = pyautogui.locateOnScreen('green_ok_button.png', confidence=0.9)

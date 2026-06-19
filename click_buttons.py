import pyautogui

# 왼쪽 클릭 (기본값)
pyautogui.click(500, 300, button="left")

# 오른쪽 클릭 — 컨텍스트 메뉴 열기
pyautogui.click(500, 300, button="right")

# 가운데 클릭 — 링크 새 탭으로 열기 등
pyautogui.click(500, 300, button="middle")

# 단축 함수
pyautogui.rightClick(500, 300)
pyautogui.middleClick(500, 300)

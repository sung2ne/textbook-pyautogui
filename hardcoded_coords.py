import pyautogui

# 언제나 같은 위치에 있는 요소
# - 전체 화면 앱 (게임, kiosk)
# - 해상도·DPI가 고정된 서버 환경
# - 절대 바뀌지 않는 시스템 트레이 아이콘

BUTTON_X, BUTTON_Y = 960, 540   # 항상 같은 위치

pyautogui.click(BUTTON_X, BUTTON_Y)

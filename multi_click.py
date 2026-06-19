import pyautogui

# 3번 클릭 (트리플 클릭 — 텍스트 단락 전체 선택)
pyautogui.click(500, 300, clicks=3, interval=0.1)

# 5번 빠르게 클릭
pyautogui.click(500, 300, clicks=5, interval=0.05)

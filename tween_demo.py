import pyautogui

# 사용 가능한 tween 함수들
tweens = [
    pyautogui.linear,          # 일정 속도
    pyautogui.easeInQuad,      # 처음엔 느리게, 점점 빠르게
    pyautogui.easeOutQuad,     # 처음엔 빠르게, 점점 느리게
    pyautogui.easeInOutQuad,   # 느리게 시작, 빠르게, 느리게 끝 (가장 자연스러움)
    pyautogui.easeInBounce,    # 도착점 근처에서 튕기는 효과
]

for tween in tweens:
    pyautogui.moveTo(200, 300, duration=1.0, tween=tween)
    pyautogui.moveTo(800, 300, duration=1.0, tween=tween)

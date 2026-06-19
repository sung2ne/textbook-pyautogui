import pyautogui
import time

# 컬러 매칭 (기본)
start = time.perf_counter()
loc_color = pyautogui.locateOnScreen('button.png', confidence=0.9)
elapsed_color = time.perf_counter() - start

# 흑백 매칭
start = time.perf_counter()
loc_gray = pyautogui.locateOnScreen('button.png', confidence=0.9, grayscale=True)
elapsed_gray = time.perf_counter() - start

print(f"컬러 매칭: {elapsed_color:.3f}초  결과: {loc_color}")
print(f"흑백 매칭: {elapsed_gray:.3f}초  결과: {loc_gray}")

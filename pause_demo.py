import pyautogui
import time

# 빠른 실행 — 각 동작 후 0.1초 대기
pyautogui.PAUSE = 0.1

start = time.time()
for _ in range(5):
    pyautogui.moveTo(500, 300)
    pyautogui.moveTo(1000, 600)
elapsed_fast = time.time() - start

# 느린 실행 — 각 동작 후 0.5초 대기
pyautogui.PAUSE = 0.5

start = time.time()
for _ in range(5):
    pyautogui.moveTo(500, 300)
    pyautogui.moveTo(1000, 600)
elapsed_slow = time.time() - start

print(f"PAUSE=0.1 — 10회 이동: {elapsed_fast:.2f}초")
print(f"PAUSE=0.5 — 10회 이동: {elapsed_slow:.2f}초")

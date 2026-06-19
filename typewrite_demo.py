import pyautogui
import time

# 입력 필드를 먼저 클릭해서 포커스를 줘야 함
pyautogui.click(500, 300)
time.sleep(0.2)

# 문자열 입력
pyautogui.typewrite("hello world")

# interval: 글자 사이 입력 간격 (초). 기본값은 0.0
pyautogui.typewrite("hello world", interval=0.05)

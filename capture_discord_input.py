import pyautogui
import time
from pathlib import Path

Path("assets").mkdir(exist_ok=True)

print("5초 안에 디스코드 창으로 이동하세요...")
time.sleep(5)

# 화면 하단 1/4 영역에서 채팅 입력창을 수동으로 찾아 캡처
x, y = pyautogui.position()
# 실제 좌표는 본인 화면에서 직접 확인
region = (x - 200, y - 20, 400, 40)
screenshot = pyautogui.screenshot(region=region)
screenshot.save("assets/discord_chat_input.png")
print("저장 완료")

import pyautogui
import time

# 3초 안에 캡처할 버튼 위에 마우스를 올려두세요
time.sleep(3)
x, y = pyautogui.position()

# 버튼 주변 60×30 픽셀 영역 저장
region = (x - 30, y - 15, 60, 30)
screenshot = pyautogui.screenshot(region=region)
screenshot.save("assets/btn_download.png")
print(f"저장 완료: {x}, {y}")

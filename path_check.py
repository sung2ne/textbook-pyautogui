import pyautogui
from pathlib import Path

# 상대 경로는 스크립트 실행 위치에 따라 달라짐
# 의도치 않은 동작을 막으려면 절대 경로 사용 권장
script_dir = Path(__file__).parent
image_path = script_dir / "images" / "button.png"

result = pyautogui.locateOnScreen(str(image_path), confidence=0.9)
print(result)

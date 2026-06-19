import pyautogui
from datetime import datetime
from pathlib import Path

# 저장 폴더 준비
save_dir = Path("captures")
save_dir.mkdir(exist_ok=True)

# 타임스탬프 파일명: 2024-03-15_143022.png 형태
timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
filepath = save_dir / f"{timestamp}.png"

img = pyautogui.screenshot(str(filepath))
print(f"저장 완료: {filepath}")
print(f"해상도: {img.size[0]}x{img.size[1]}")

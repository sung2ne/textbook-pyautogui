import pyautogui
import pyperclip
import time

# 폼 라벨('이름:')을 이미지로 찾고, 그 오른쪽 입력 필드를 클릭
label = pyautogui.locateOnScreen('label_name.png', confidence=0.9)
if label:
    center = pyautogui.center(label)
    # 라벨 오른쪽 150픽셀 = 입력 필드
    pyautogui.click(center.x + 150, center.y)
    # 한글은 typewrite()가 지원되지 않으므로 클립보드를 통해 입력 (PART 03 Ch 08 참고)
    pyperclip.copy('홍길동')
    time.sleep(0.05)
    pyautogui.hotkey('ctrl', 'v')

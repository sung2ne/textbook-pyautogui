import pyautogui

# 화면에 있는 모든 'checkbox.png' 위치 찾기
locations = list(pyautogui.locateAllOnScreen('checkbox.png', confidence=0.9))

print(f"찾은 개수: {len(locations)}")
for i, loc in enumerate(locations):
    print(f"  [{i+1}] {loc}")

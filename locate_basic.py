import pyautogui

# 'submit_button.png' 이미지를 화면에서 찾기
location = pyautogui.locateOnScreen('submit_button.png')

if location is None:
    print("이미지를 화면에서 찾지 못했습니다.")
else:
    print(f"찾은 위치: {location}")
    # Box(left=850, top=420, width=120, height=40) 형태

    # center(): Box의 중앙 좌표를 Point(x, y)로 반환
    center = pyautogui.center(location)
    print(f"중앙 좌표: {center}")  # Point(x=910, y=440)

    pyautogui.click(center)

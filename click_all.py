import pyautogui
import time

def click_all(image_path: str, confidence: float = 0.9, delay: float = 0.3) -> int:
    """화면에 있는 이미지와 일치하는 모든 위치를 순서대로 클릭합니다."""
    locations = list(pyautogui.locateAllOnScreen(image_path, confidence=confidence))

    if not locations:
        print(f"'{image_path}'를 화면에서 찾지 못했습니다.")
        return 0

    print(f"{len(locations)}개 발견. 순서대로 클릭합니다.")
    for loc in locations:
        center = pyautogui.center(loc)
        pyautogui.click(center)
        print(f"  클릭: {center}")
        time.sleep(delay)

    return len(locations)


# 예: 화면에 있는 모든 체크박스 체크
clicked = click_all('checkbox_unchecked.png')
print(f"총 {clicked}개 클릭 완료")

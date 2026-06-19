import pyautogui
from math import hypot

def deduplicate(locations, min_distance: float = 10.0):
    """중앙 좌표 기준 min_distance 픽셀 이내는 중복으로 제거합니다."""
    unique = []
    centers = []
    for loc in locations:
        c = pyautogui.center(loc)
        if all(hypot(c.x - p.x, c.y - p.y) >= min_distance for p in centers):
            unique.append(loc)
            centers.append(c)
    return unique


raw = list(pyautogui.locateAllOnScreen('icon.png', confidence=0.85))
cleaned = deduplicate(raw, min_distance=15)
print(f"원래 {len(raw)}개 → 중복 제거 후 {len(cleaned)}개")

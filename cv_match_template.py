import cv2
import numpy as np
import pyautogui
from PIL import Image

def find_template(template_path: str, threshold: float = 0.9):
    """템플릿 이미지를 현재 화면에서 찾아 (x, y) 좌표를 반환합니다."""
    # 화면 캡처 → OpenCV 배열
    screen_pil = pyautogui.screenshot()
    screen = cv2.cvtColor(np.array(screen_pil), cv2.COLOR_RGB2BGR)
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # 템플릿 읽기
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    if template is None:
        raise FileNotFoundError(f"템플릿 파일 없음: {template_path}")

    h, w = template.shape

    # TM_CCOEFF_NORMED: 정규화된 상관계수. 1.0이 완전 일치
    result = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)

    # 최솟값·최댓값과 그 위치 추출
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
    print(f"최대 유사도: {max_val:.4f} (위치: {max_loc})")

    if max_val >= threshold:
        # max_loc은 템플릿 좌상단. 중앙 좌표 계산
        center_x = max_loc[0] + w // 2
        center_y = max_loc[1] + h // 2
        return center_x, center_y

    return None


pos = find_template('save_button.png', threshold=0.9)
if pos:
    print(f"찾은 위치: {pos}")
    pyautogui.click(pos[0], pos[1])
else:
    print("찾지 못했습니다.")

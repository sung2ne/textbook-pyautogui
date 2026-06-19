import cv2
import numpy as np
import pyautogui
from PIL import Image
from dataclasses import dataclass
from typing import Optional

@dataclass
class MatchResult:
    center_x: int
    center_y: int
    confidence: float
    scale: float

def multi_scale_find(
    template_path: str,
    scale_range: tuple = (0.5, 2.0),
    scale_step: float = 0.1,
    threshold: float = 0.8,
) -> Optional[MatchResult]:
    """
    템플릿을 여러 스케일로 리사이즈해가며 화면에서 찾습니다.
    가장 높은 유사도를 보인 스케일의 결과를 반환합니다.
    """
    # 화면 캡처
    screen_pil = pyautogui.screenshot()
    screen = cv2.cvtColor(np.array(screen_pil), cv2.COLOR_RGB2BGR)
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # 템플릿 로드
    template_orig = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    if template_orig is None:
        raise FileNotFoundError(f"템플릿 없음: {template_path}")

    orig_h, orig_w = template_orig.shape
    best: Optional[MatchResult] = None

    # 스케일 목록 생성: 0.5, 0.6, ..., 2.0
    scales = np.arange(scale_range[0], scale_range[1] + scale_step, scale_step)

    for scale in scales:
        new_w = int(orig_w * scale)
        new_h = int(orig_h * scale)

        # 너무 작거나 화면보다 커지면 건너뜀
        if new_w < 5 or new_h < 5:
            continue
        if new_w > screen_gray.shape[1] or new_h > screen_gray.shape[0]:
            continue

        resized = cv2.resize(template_orig, (new_w, new_h), interpolation=cv2.INTER_AREA)
        result = cv2.matchTemplate(screen_gray, resized, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            if best is None or max_val > best.confidence:
                cx = max_loc[0] + new_w // 2
                cy = max_loc[1] + new_h // 2
                best = MatchResult(cx, cy, round(float(max_val), 4), round(float(scale), 2))

    return best


# 사용 예시
match = multi_scale_find('button.png', scale_range=(0.7, 1.5), threshold=0.85)
if match:
    print(f"찾음: ({match.center_x}, {match.center_y}) | 유사도: {match.confidence} | 스케일: {match.scale}x")
    pyautogui.click(match.center_x, match.center_y)
else:
    print("모든 스케일에서 찾지 못했습니다.")

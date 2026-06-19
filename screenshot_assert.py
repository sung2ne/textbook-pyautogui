import pyautogui
import numpy as np
from PIL import Image
from pathlib import Path
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


def capture_region(region: tuple | None = None) -> np.ndarray:
    """현재 화면(또는 지정 영역)을 numpy 배열로 반환합니다."""
    screenshot = pyautogui.screenshot(region=region)
    return np.array(screenshot)


def load_golden_image(image_path: str) -> np.ndarray:
    """기준 이미지를 numpy 배열로 로드합니다."""
    with Image.open(image_path) as img:
        return np.array(img.convert("RGB"))


def compare_images(
    current: np.ndarray,
    golden: np.ndarray,
    threshold: float = 5.0,
) -> tuple[bool, float]:
    """두 이미지를 비교합니다.

    Returns:
        (일치여부, 평균픽셀차이)
    """
    # 크기가 다르면 현재 이미지를 기준 이미지 크기로 리사이즈
    if current.shape != golden.shape:
        h, w = golden.shape[:2]
        current_pil = Image.fromarray(current).resize((w, h), Image.LANCZOS)
        current = np.array(current_pil)

    diff = np.abs(current.astype(int) - golden.astype(int))
    mean_diff = diff.mean()
    passed = mean_diff <= threshold
    return passed, round(mean_diff, 2)


def assert_screen_matches(
    golden_path: str,
    region: tuple | None = None,
    threshold: float = 5.0,
    save_diff: bool = True,
) -> dict:
    """현재 화면이 기준 이미지와 일치하는지 검증합니다.

    Args:
        golden_path: 기준 이미지 경로
        region: 검증할 화면 영역 (None이면 전체 화면)
        threshold: 평균 픽셀 차이 허용 임계값 (0~255)
        save_diff: 실패 시 차이 이미지 저장 여부

    Returns:
        {"passed": bool, "diff": float, "diff_image": str | None}
    """
    current = capture_region(region)
    golden  = load_golden_image(golden_path)
    passed, diff = compare_images(current, golden, threshold)

    result = {"passed": passed, "diff": diff, "diff_image": None}

    if not passed and save_diff:
        diff_path = _save_diff_image(current, golden, golden_path)
        result["diff_image"] = diff_path
        logger.warning(f"화면 불일치: {golden_path} (diff={diff:.2f}, threshold={threshold})")
    else:
        logger.info(f"화면 일치: {golden_path} (diff={diff:.2f})")

    return result


def _save_diff_image(current: np.ndarray, golden: np.ndarray, label: str) -> str:
    """차이를 시각화한 이미지를 저장합니다."""
    Path("logs/diffs").mkdir(parents=True, exist_ok=True)
    ts    = datetime.now().strftime("%Y%m%d_%H%M%S")
    name  = Path(label).stem
    path  = f"logs/diffs/{name}_{ts}.png"

    diff_arr = np.abs(current.astype(int) - golden.astype(int)).astype(np.uint8)
    # 차이를 더 잘 보이도록 밝기 증폭
    diff_arr = np.clip(diff_arr * 10, 0, 255).astype(np.uint8)
    Image.fromarray(diff_arr).save(path)
    return path


def create_golden_image(output_path: str, region: tuple | None = None) -> None:
    """현재 화면을 기준 이미지로 저장합니다. 최초 1회 실행합니다."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    screenshot = pyautogui.screenshot(region=region)
    screenshot.save(output_path)
    logger.info(f"Golden image 저장: {output_path}")


# ── 사용 예시 ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if "--create-golden" in sys.argv:
        # 기준 이미지 생성 모드
        import time
        print("5초 후 현재 화면을 기준 이미지로 저장합니다...")
        time.sleep(5)
        create_golden_image("expected/main_screen.png")
    else:
        # 검증 모드
        result = assert_screen_matches(
            "expected/main_screen.png",
            threshold=5.0,
        )
        print(f"결과: {'PASS' if result['passed'] else 'FAIL'}")
        print(f"차이: {result['diff']}")
        if result["diff_image"]:
            print(f"차이 이미지: {result['diff_image']}")

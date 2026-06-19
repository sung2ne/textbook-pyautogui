import pyautogui
import functools
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


def capture_on_error(func):
    """함수 실행 중 예외 발생 시 자동으로 스크린샷을 저장합니다."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            path = _save_screenshot(func.__name__)
            logger.error(f"[{func.__name__}] 예외 발생: {e}")
            logger.error(f"  스크린샷: {path}")
            raise
    return wrapper


def _save_screenshot(context: str) -> str:
    Path("logs/screenshots").mkdir(parents=True, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:19]
    path = f"logs/screenshots/{context}_{ts}.png"
    pyautogui.screenshot(path)
    return path


# ── 사용 예시 ─────────────────────────────────────────────────────────
@capture_on_error
def click_download_button():
    loc = pyautogui.locateCenterOnScreen("assets/btn_download.png", confidence=0.85)
    if not loc:
        raise RuntimeError("다운로드 버튼을 찾지 못했습니다")
    pyautogui.click(loc)


@capture_on_error
def fill_form_fields(data: dict):
    for field, value in data.items():
        loc = pyautogui.locateCenterOnScreen(f"assets/field_{field}.png", confidence=0.85)
        if not loc:
            raise RuntimeError(f"필드를 찾지 못했습니다: {field}")
        pyautogui.click(loc)
        pyautogui.typewrite(value, interval=0.05)

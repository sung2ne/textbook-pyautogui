import pyautogui
import time
import logging
from functools import wraps
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


def with_retry(max_attempts: int = 3, delay: float = 1.0):
    """함수 실패 시 자동으로 재시도하는 데코레이터입니다."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logger.warning(f"{func.__name__} 실패 ({attempt}/{max_attempts}): {e}")
                    if attempt == max_attempts:
                        _save_error_screenshot(func.__name__)
                        raise
                    time.sleep(delay * attempt)
        return wrapper
    return decorator


def _save_error_screenshot(context: str) -> None:
    Path("logs/screenshots").mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"logs/screenshots/{context}_{ts}.png"
    pyautogui.screenshot(path)
    logger.info(f"에러 스크린샷: {path}")

import pyautogui
import time
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/automation.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


def wait_and_click(image_path: str, timeout: int = 15, confidence: float = 0.85) -> bool:
    """이미지가 화면에 나타날 때까지 기다렸다가 클릭합니다."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            location = pyautogui.locateCenterOnScreen(image_path, confidence=confidence)
            if location:
                pyautogui.click(location)
                logger.info(f"클릭 성공: {image_path} @ {location}")
                return True
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(0.5)
    logger.warning(f"타임아웃: {image_path} ({timeout}초)")
    return False


def ensure_dirs(*dirs: str) -> None:
    """필요한 디렉토리를 생성합니다."""
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)

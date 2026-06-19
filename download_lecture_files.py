import pyautogui
import time
import logging
import numpy as np
from PIL import Image
from pathlib import Path
from datetime import datetime

# ── 설정 ──────────────────────────────────────────────────────────
DOWNLOAD_BTN_IMG = "assets/btn_download.png"
SAVE_BTN_IMG     = "assets/btn_save.png"      # 저장 대화상자의 저장 버튼
SAVE_DIR         = Path("downloads")
LOG_FILE         = "logs/downloader.log"
MAX_FILES        = 50     # 안전장치: 최대 다운로드 횟수
CONFIDENCE       = 0.85   # 이미지 인식 임계값

# ── 로깅 설정 ──────────────────────────────────────────────────────
SAVE_DIR.mkdir(parents=True, exist_ok=True)
Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3


def find_all_download_buttons() -> list:
    """화면에 보이는 모든 다운로드 버튼 위치를 반환합니다."""
    try:
        locations = list(pyautogui.locateAllOnScreen(
            DOWNLOAD_BTN_IMG,
            confidence=CONFIDENCE,
        ))
        return locations
    except pyautogui.ImageNotFoundException:
        return []


def handle_save_dialog() -> bool:
    """저장 대화상자가 열리면 기본 폴더에 저장합니다."""
    # 저장 버튼이 나타날 때까지 최대 5초 대기
    deadline = time.time() + 5
    while time.time() < deadline:
        try:
            save_btn = pyautogui.locateCenterOnScreen(SAVE_BTN_IMG, confidence=CONFIDENCE)
            if save_btn:
                pyautogui.click(save_btn)
                time.sleep(0.5)
                return True
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(0.3)

    # 저장 버튼 이미지를 찾지 못한 경우 Enter 키로 폴백
    logger.warning("저장 버튼 이미지 미발견 — Enter 키로 폴백")
    pyautogui.press("enter")
    time.sleep(0.5)
    return True


def scroll_to_find_more() -> bool:
    """페이지를 아래로 스크롤해서 더 많은 버튼을 찾습니다."""
    before = pyautogui.screenshot()
    pyautogui.scroll(-500)   # 아래로 스크롤
    time.sleep(0.8)
    after = pyautogui.screenshot()

    # 스크롤 전후 화면이 같으면 페이지 끝에 도달한 것
    arr_before = np.array(before)
    arr_after  = np.array(after)
    diff = np.abs(arr_before.astype(int) - arr_after.astype(int)).mean()
    return diff > 1.0   # 화면이 바뀌었으면 True


def run_downloader() -> None:
    logger.info("=== 강의 자료 다운로더 시작 ===")
    downloaded = 0
    scroll_attempts = 0
    max_scroll = 20

    while downloaded < MAX_FILES and scroll_attempts < max_scroll:
        buttons = find_all_download_buttons()

        if not buttons:
            logger.info(f"버튼 없음 — 스크롤 시도 ({scroll_attempts + 1}/{max_scroll})")
            if not scroll_to_find_more():
                logger.info("페이지 끝 도달. 종료합니다.")
                break
            scroll_attempts += 1
            continue

        # 발견된 버튼을 위에서 아래 순서로 클릭
        scroll_attempts = 0
        for btn_region in buttons:
            center = pyautogui.center(btn_region)
            logger.info(f"[{downloaded + 1}] 다운로드 버튼 클릭: {center}")
            pyautogui.click(center)
            time.sleep(1.0)

            handle_save_dialog()
            downloaded += 1
            time.sleep(0.5)

            if downloaded >= MAX_FILES:
                break

    logger.info(f"=== 완료: 총 {downloaded}개 다운로드 ===")


if __name__ == "__main__":
    logger.info("3초 후 시작합니다. LMS 페이지로 이동하세요.")
    time.sleep(3)
    run_downloader()

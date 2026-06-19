import pyautogui
import time
import logging
import subprocess
import sys
from pathlib import Path
from glob import glob

# ── 설정 ──────────────────────────────────────────────────────────
INPUT_DIR    = Path("input_images")    # 원본 이미지 폴더
OUTPUT_DIR   = Path("output_images")   # 결과 저장 폴더
APP_PATH     = r"C:\Program Files\GIMP 2\bin\gimp-2.10.exe"  # GIMP 경로
EXTENSIONS   = ["*.jpg", "*.jpeg", "*.png"]
DELAY_OPEN   = 3.0    # 파일 열릴 때까지 대기 (초)
DELAY_SAVE   = 2.0    # 저장 완료 대기 (초)
CONFIDENCE   = 0.85

# ── 이미지 에셋 (메뉴 항목 스크린샷) ──────────────────────────────
MENU_FILE        = "assets/gimp_menu_file.png"
MENU_EXPORT_AS   = "assets/gimp_menu_export_as.png"
BTN_EXPORT       = "assets/gimp_btn_export.png"

# ── 로깅 ──────────────────────────────────────────────────────────
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/batch_process.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3


def collect_images() -> list[Path]:
    """입력 폴더에서 이미지 파일 목록을 수집합니다."""
    files = []
    for ext in EXTENSIONS:
        files.extend(Path(INPUT_DIR).glob(ext))
    files.sort()
    logger.info(f"총 {len(files)}개 파일 발견")
    return files


def open_in_gimp(file_path: Path) -> bool:
    """GIMP로 파일을 엽니다."""
    subprocess.Popen([APP_PATH, str(file_path)])
    time.sleep(DELAY_OPEN)
    return True


def export_as_jpeg(output_path: Path) -> bool:
    """파일 → 다른 이름으로 내보내기로 JPEG 저장합니다."""
    # File 메뉴 클릭
    if not _click_image(MENU_FILE, timeout=5):
        return False
    time.sleep(0.3)

    # Export As 클릭
    if not _click_image(MENU_EXPORT_AS, timeout=5):
        pyautogui.press("escape")
        return False
    time.sleep(0.5)

    # 저장 경로 입력
    pyautogui.hotkey("ctrl", "a")
    pyautogui.typewrite(str(output_path), interval=0.03)
    time.sleep(0.3)
    pyautogui.press("enter")
    time.sleep(0.5)

    # Export 버튼 클릭
    if not _click_image(BTN_EXPORT, timeout=5):
        pyautogui.press("enter")   # 폴백: Enter로 확인
    time.sleep(DELAY_SAVE)
    return True


def close_current_image() -> None:
    """현재 이미지를 닫습니다. 변경 사항 저장 여부는 무시합니다."""
    pyautogui.hotkey("ctrl", "w")
    time.sleep(0.5)
    # "저장하지 않고 닫기" 대화상자가 뜰 수 있음
    try:
        discard = pyautogui.locateCenterOnScreen("assets/gimp_btn_discard.png", confidence=CONFIDENCE)
        if discard:
            pyautogui.click(discard)
    except pyautogui.ImageNotFoundException:
        pass
    time.sleep(0.3)


def _click_image(image_path: str, timeout: int = 10) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            loc = pyautogui.locateCenterOnScreen(image_path, confidence=CONFIDENCE)
            if loc:
                pyautogui.click(loc)
                return True
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(0.5)
    logger.warning(f"이미지 찾기 실패: {image_path}")
    return False


def process_all() -> None:
    images = collect_images()
    if not images:
        logger.error(f"처리할 이미지가 없습니다: {INPUT_DIR}")
        return

    success = 0
    fail    = 0

    for i, img_path in enumerate(images, 1):
        output_path = OUTPUT_DIR / img_path.name
        logger.info(f"[{i}/{len(images)}] 처리 중: {img_path.name}")

        try:
            open_in_gimp(img_path)
            if export_as_jpeg(output_path):
                success += 1
                logger.info(f"  저장 완료: {output_path}")
            else:
                fail += 1
                logger.error(f"  저장 실패: {img_path.name}")
        except Exception as e:
            fail += 1
            logger.error(f"  예외 발생: {e}")
        finally:
            close_current_image()

    logger.info(f"=== 완료: 성공 {success}개, 실패 {fail}개 ===")


if __name__ == "__main__":
    logger.info("5초 후 시작합니다. GIMP를 열어두세요.")
    time.sleep(5)
    process_all()

import pyautogui
import pyperclip
import time
import csv
import logging
from pathlib import Path
from datetime import datetime

# ── 설정 ──────────────────────────────────────────────────────────
CSV_FILE        = "data.csv"
START_CELL_IMG  = "assets/excel_start_cell.png"   # 첫 번째 입력 셀 스크린샷
COLUMNS         = 4      # 한 행의 컬럼 수
ROW_DELAY       = 0.3    # 행 입력 후 대기 (초)
CELL_DELAY      = 0.1    # 셀 이동 후 대기 (초)
CONFIDENCE      = 0.85

# ── 로깅 ──────────────────────────────────────────────────────────
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/excel_input.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15


def load_csv(file_path: str) -> list[dict]:
    """CSV 파일을 읽어 딕셔너리 리스트로 반환합니다."""
    with open(file_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    logger.info(f"CSV 로드: {len(rows)}행")
    return rows


def find_start_cell(timeout: int = 15) -> tuple | None:
    """첫 번째 입력 셀 위치를 이미지 인식으로 찾습니다."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            loc = pyautogui.locateCenterOnScreen(START_CELL_IMG, confidence=CONFIDENCE)
            if loc:
                logger.info(f"시작 셀 발견: {loc}")
                return loc
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(0.5)
    logger.error("시작 셀을 찾지 못했습니다.")
    return None


def type_cell(value: str) -> None:
    """셀에 값을 입력하고 Tab으로 다음 셀로 이동합니다."""
    # 한글 입력을 위해 pyperclip으로 붙여넣기 사용
    pyperclip.copy(value)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(CELL_DELAY)
    pyautogui.press("tab")
    time.sleep(CELL_DELAY)


def input_row(row_data: dict) -> None:
    """한 행의 데이터를 순서대로 입력합니다."""
    for key, value in row_data.items():
        type_cell(str(value))
    # 마지막 Tab 후 Enter로 다음 행 이동
    # Tab을 이미 눌렀으므로 현재 커서가 다음 행 첫 셀에 있도록 보정
    # 컬럼 수만큼 Tab을 쳤으면 자동으로 다음 행 처음으로 넘어감
    # 단, 마지막 컬럼에서 Enter를 치면 더 확실하게 다음 행으로 이동
    time.sleep(ROW_DELAY)


def run_input() -> None:
    rows = load_csv(CSV_FILE)
    if not rows:
        logger.error("입력할 데이터가 없습니다.")
        return

    # 시작 셀 찾기
    start = find_start_cell()
    if not start:
        return

    pyautogui.click(start)
    time.sleep(0.5)

    success = 0
    fail    = 0

    for i, row in enumerate(rows, 1):
        logger.info(f"[{i}/{len(rows)}] 입력 중: {row}")
        try:
            input_row(row)
            success += 1
        except Exception as e:
            logger.error(f"입력 실패: {e}")
            fail += 1

    # 저장
    pyautogui.hotkey("ctrl", "s")
    time.sleep(1.0)
    logger.info(f"=== 완료: 성공 {success}행, 실패 {fail}행 ===")


if __name__ == "__main__":
    logger.info("5초 후 시작합니다. Excel을 열고 시작 셀 위치로 이동하세요.")
    time.sleep(5)
    run_input()

import os
import sys
import pyautogui
import logging
from pathlib import Path

# 스케줄러 실행 시 작업 디렉토리를 스크립트 위치로 고정
SCRIPT_DIR = Path(__file__).parent
os.chdir(SCRIPT_DIR)

# 이후 상대 경로가 올바르게 동작함
LOG_FILE = SCRIPT_DIR / "logs" / "report.log"
IMAGE_DIR = SCRIPT_DIR / "images"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

def run_report() -> None:
    logging.info("보고서 수집 시작.")
    try:
        # 실제 자동화 코드 작성
        save_btn = IMAGE_DIR / "save_button.png"
        loc = pyautogui.locateCenterOnScreen(str(save_btn), confidence=0.85)
        if loc:
            pyautogui.click(loc)
            logging.info("저장 버튼 클릭 완료.")
        else:
            logging.warning("저장 버튼을 찾지 못했습니다.")
    except Exception as exc:
        logging.error("보고서 수집 실패: %s", exc, exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    run_report()

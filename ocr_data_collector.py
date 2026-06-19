import pyautogui
import easyocr
import schedule
import time
import csv
import logging
import re
from pathlib import Path
from datetime import datetime

# ── 설정 ──────────────────────────────────────────────────────────
# 캡처할 화면 영역 (x, y, width, height) — 직접 측정하거나 PART 01 capture_button.py 활용
CAPTURE_REGION  = (100, 200, 400, 150)
COLLECT_INTERVAL = 5   # 분 단위
OUTPUT_CSV      = "data/monitoring_data.csv"
SCREENSHOT_DIR  = Path("data/screenshots")
LANGUAGES       = ["ko", "en"]

# ── 초기화 ──────────────────────────────────────────────────────────
Path("data").mkdir(exist_ok=True)
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/ocr_collector.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

pyautogui.FAILSAFE = True

# EasyOCR 리더 초기화 (모델 로드에 10~30초 소요)
logger.info("OCR 모델 로딩 중...")
reader = easyocr.Reader(LANGUAGES, gpu=False)
logger.info("OCR 모델 로드 완료")


def capture_region() -> str:
    """지정 영역을 캡처하고 파일 경로를 반환합니다."""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = str(SCREENSHOT_DIR / f"capture_{ts}.png")
    screenshot = pyautogui.screenshot(region=CAPTURE_REGION)
    screenshot.save(path)
    return path


def run_ocr(image_path: str) -> list[str]:
    """이미지에서 텍스트를 추출합니다."""
    results = reader.readtext(image_path, detail=0)   # detail=0이면 텍스트만 반환
    texts = [r.strip() for r in results if r.strip()]
    return texts


def extract_numbers(texts: list[str]) -> dict:
    """추출된 텍스트에서 숫자 패턴을 찾아 딕셔너리로 반환합니다."""
    data = {}
    for i, text in enumerate(texts):
        # 숫자(정수 또는 소수)를 포함하는 텍스트 추출
        numbers = re.findall(r"-?\d+(?:\.\d+)?", text)
        if numbers:
            # 키: text_0, text_1 형식 (실제 사용 시 의미 있는 키로 변경)
            data[f"value_{i}"] = numbers[0]
    return data


def save_to_csv(data: dict) -> None:
    """데이터를 CSV 파일에 추가합니다."""
    file_exists = Path(OUTPUT_CSV).exists()
    fieldnames  = ["timestamp"] + list(data.keys())

    with open(OUTPUT_CSV, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        row = {"timestamp": datetime.now().isoformat()} | data
        writer.writerow(row)


def collect_once() -> None:
    """한 번의 데이터 수집 사이클을 실행합니다."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logger.info(f"수집 시작: {ts}")

    try:
        image_path = capture_region()
        texts      = run_ocr(image_path)
        data       = extract_numbers(texts)

        if data:
            save_to_csv(data)
            logger.info(f"저장 완료: {data}")
        else:
            logger.warning("추출된 숫자 없음")

    except Exception as e:
        logger.error(f"수집 실패: {e}")


def run_collector() -> None:
    schedule.every(COLLECT_INTERVAL).minutes.do(collect_once)
    logger.info(f"수집 시작: {COLLECT_INTERVAL}분 간격")

    # 시작 직후 한 번 즉시 실행
    collect_once()

    while True:
        schedule.run_pending()
        time.sleep(10)


if __name__ == "__main__":
    run_collector()

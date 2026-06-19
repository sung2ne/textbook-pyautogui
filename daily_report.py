import pyautogui
import easyocr
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import schedule
import time
import logging
import re
from pathlib import Path
from datetime import datetime, date

# ── 설정 ──────────────────────────────────────────────────────────
REPORT_DIR      = Path("reports")
REPORT_TIME     = "08:00"
CAPTURE_REGIONS = {
    "생산량":  (50,  150, 200, 40),
    "불량률":  (50,  200, 200, 40),
    "가동률":  (50,  250, 200, 40),
    "에너지":  (50,  300, 200, 40),
}
LANGUAGES = ["ko", "en"]

# ── 초기화 ──────────────────────────────────────────────────────────
REPORT_DIR.mkdir(exist_ok=True)
Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/daily_report.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)
pyautogui.FAILSAFE = True

reader = easyocr.Reader(LANGUAGES, gpu=False)


# ── 데이터 수집 ──────────────────────────────────────────────────────
def capture_and_ocr(region: tuple) -> str:
    """영역을 캡처하고 OCR 결과를 반환합니다."""
    screenshot = pyautogui.screenshot(region=region)
    # 메모리에서 직접 처리 (파일 저장 없이)
    import io
    import numpy as np
    buf = io.BytesIO()
    screenshot.save(buf, format="PNG")
    buf.seek(0)

    results = reader.readtext(buf.read(), detail=0)
    text = " ".join(results).strip()
    return text


def collect_screen_data() -> dict:
    """화면에서 모든 데이터를 수집합니다."""
    data = {}
    for label, region in CAPTURE_REGIONS.items():
        text = capture_and_ocr(region)
        # 숫자만 추출
        numbers = re.findall(r"-?\d+(?:\.\d+)?", text)
        data[label] = numbers[0] if numbers else "N/A"
        logger.info(f"  {label}: {data[label]}")
    return data


# ── 엑셀 보고서 생성 ─────────────────────────────────────────────────
HEADER_FILL   = PatternFill("solid", fgColor="2E5F9A")
HEADER_FONT   = Font(bold=True, color="FFFFFF", size=11)
DATA_FILL_ODD = PatternFill("solid", fgColor="EEF3FA")
CENTER_ALIGN  = Alignment(horizontal="center", vertical="center")
THIN_BORDER   = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)


def create_report(data: dict, report_date: date) -> Path:
    """openpyxl로 일일 보고서를 생성합니다."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "일일 보고서"

    # 제목
    ws.merge_cells("A1:C1")
    title_cell = ws["A1"]
    title_cell.value = f"일일 생산 현황 보고서 — {report_date.strftime('%Y년 %m월 %d일')}"
    title_cell.font      = Font(bold=True, size=14)
    title_cell.alignment = CENTER_ALIGN
    ws.row_dimensions[1].height = 30

    # 헤더
    headers = ["항목", "수집값", "단위"]
    units   = {"생산량": "EA", "불량률": "%", "가동률": "%", "에너지": "kWh"}

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=header)
        cell.fill      = HEADER_FILL
        cell.font      = HEADER_FONT
        cell.alignment = CENTER_ALIGN
        cell.border    = THIN_BORDER

    ws.row_dimensions[2].height = 22

    # 데이터 행
    for row_idx, (label, value) in enumerate(data.items(), 3):
        row_fill = DATA_FILL_ODD if row_idx % 2 == 1 else PatternFill()
        row_data = [label, value, units.get(label, "")]

        for col, val in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col, value=val)
            cell.fill      = row_fill
            cell.alignment = CENTER_ALIGN
            cell.border    = THIN_BORDER
        ws.row_dimensions[row_idx].height = 20

    # 열 너비 조정
    ws.column_dimensions["A"].width = 15
    ws.column_dimensions["B"].width = 15
    ws.column_dimensions["C"].width = 10

    # 저장
    filename = REPORT_DIR / f"daily_{report_date.strftime('%Y%m%d')}.xlsx"
    wb.save(filename)
    logger.info(f"보고서 저장: {filename}")
    return filename


# ── 메인 실행 ────────────────────────────────────────────────────────
def generate_daily_report() -> None:
    today = date.today()
    logger.info(f"=== 일일 보고서 생성 시작: {today} ===")

    try:
        data = collect_screen_data()
        report_path = create_report(data, today)
        logger.info(f"완료: {report_path}")
    except Exception as e:
        logger.error(f"보고서 생성 실패: {e}")
        pyautogui.screenshot(f"logs/error_{int(time.time())}.png")


def run_scheduler() -> None:
    schedule.every().day.at(REPORT_TIME).do(generate_daily_report)
    logger.info(f"스케줄러 시작: 매일 {REPORT_TIME}에 보고서 생성")

    # 시작 즉시 한 번 실행
    generate_daily_report()

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    import sys
    if "--now" in sys.argv:
        generate_daily_report()
    else:
        run_scheduler()

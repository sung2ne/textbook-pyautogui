import schedule
import time
import logging
import pyautogui
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def collect_report() -> None:
    """매일 09:00에 실행되는 보고서 수집 작업."""
    logging.info("보고서 수집 시작.")
    try:
        loc = pyautogui.locateCenterOnScreen("images/export_btn.png", confidence=0.9)
        if loc:
            pyautogui.click(loc)
            logging.info("내보내기 버튼 클릭.")
        else:
            logging.warning("내보내기 버튼 미발견.")
    except Exception as exc:
        logging.error("보고서 수집 오류: %s", exc)


def weekly_cleanup() -> None:
    """매주 월요일 08:30에 실행되는 정리 작업."""
    logging.info("주간 정리 시작.")
    # 정리 로직 작성
    logging.info("주간 정리 완료.")


# 스케줄 등록
schedule.every().day.at("09:00").do(collect_report)
schedule.every().monday.at("08:30").do(weekly_cleanup)

# 매 30분마다 실행
schedule.every(30).minutes.do(lambda: logging.info("30분 주기 체크."))

logging.info("스케줄러 시작. 종료하려면 Ctrl+C.")

while True:
    schedule.run_pending()
    time.sleep(1)        # 1초마다 대기 목록 확인

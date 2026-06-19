import schedule
import time
import threading
import logging

logging.basicConfig(level=logging.INFO)


def run_scheduler() -> None:
    """별도 스레드에서 스케줄러를 실행합니다."""
    while True:
        schedule.run_pending()
        time.sleep(1)


def my_job() -> None:
    logging.info("백그라운드 작업 실행.")


schedule.every(5).seconds.do(my_job)

# 데몬 스레드: 메인 스레드 종료 시 함께 종료됨
scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
scheduler_thread.start()

logging.info("메인 스레드는 다른 작업을 계속합니다.")

# 메인 스레드의 다른 작업 (예: GUI 이벤트 루프, HTTP 서버)
try:
    while True:
        time.sleep(10)
        logging.info("메인 스레드 동작 중.")
except KeyboardInterrupt:
    logging.info("종료.")

import pyautogui
import schedule
import time
import logging
from datetime import datetime
from pathlib import Path

# ── 설정 ──────────────────────────────────────────────────────────
CHAT_INPUT_IMG   = "assets/discord_chat_input.png"   # 채팅 입력창 스크린샷
ATTENDANCE_MSG   = "출석!"                            # 전송할 메시지
ATTENDANCE_TIME  = "09:00"                            # 매일 실행 시각
CONFIDENCE       = 0.80

# ── 로깅 ──────────────────────────────────────────────────────────
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/attendance.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


def find_chat_input() -> tuple | None:
    """디스코드 채팅 입력창 위치를 반환합니다."""
    try:
        location = pyautogui.locateCenterOnScreen(CHAT_INPUT_IMG, confidence=CONFIDENCE)
        return location
    except pyautogui.ImageNotFoundException:
        return None


def send_attendance() -> bool:
    """출석 메시지를 전송합니다."""
    logger.info(f"출석 시작: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # 채팅 입력창 찾기 (최대 10초 대기)
    deadline = time.time() + 10
    chat_input = None
    while time.time() < deadline:
        chat_input = find_chat_input()
        if chat_input:
            break
        time.sleep(0.5)

    if not chat_input:
        logger.error("채팅 입력창을 찾지 못했습니다. 디스코드가 열려 있는지 확인하세요.")
        capture_error_screenshot()
        return False

    # 입력창 클릭 후 메시지 입력
    pyautogui.click(chat_input)
    time.sleep(0.3)

    # 기존 내용이 있을 수 있으므로 전체 선택 후 덮어쓰기
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)
    pyautogui.typewrite(ATTENDANCE_MSG, interval=0.05)
    time.sleep(0.2)
    pyautogui.press("enter")

    logger.info(f"출석 완료: '{ATTENDANCE_MSG}' 전송")
    return True


def capture_error_screenshot() -> None:
    """실패 시 스크린샷을 저장합니다."""
    Path("logs/screenshots").mkdir(parents=True, exist_ok=True)
    filename = f"logs/screenshots/error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    pyautogui.screenshot(filename)
    logger.info(f"에러 스크린샷 저장: {filename}")


def run_scheduler() -> None:
    schedule.every().day.at(ATTENDANCE_TIME).do(send_attendance)
    logger.info(f"스케줄러 시작: 매일 {ATTENDANCE_TIME}에 출석 메시지 전송")
    logger.info("종료하려면 Ctrl+C를 누르세요.")

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--now":
        # 즉시 테스트 실행: python discord_attendance.py --now
        logger.info("즉시 실행 모드")
        send_attendance()
    else:
        run_scheduler()
